#!/usr/bin/env python3
"""Static checks for Nigerian Design System (NDS) rules.

Usage:
    python3 nds_check.py [--root DIR] [--max-kb 700] [--json] PATH [PATH ...]

PATH may be a file or a folder (scanned recursively for .html, .htm, .css, .scss,
.jsx, .tsx, .vue). Prints one finding per line as "file:line: level rule: message"
and exits 1 if any finding has level "error", 2 on bad usage, else 0.

It is a static scan. It cannot measure contrast, keyboard behaviour, screen-reader
output, reflow or real network speed; check those in a browser. It never runs code
from the files it reads and makes no network requests. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

SCAN_EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "vendor"}
DEFAULT_MAX_KB = 700

_HEX = r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})"
_FUNC = r"(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color)\("
# A colour inside a declaration value. The guards stop "#add-to-cart" or "#feed1" matching.
COLOUR = re.compile(rf"(?<![\w-]){_HEX}(?![\w-])|(?<![\w-]){_FUNC}", re.I)
# property: value  (also matches harmless selector pseudo-classes like a:hover, which hold no colours)
DECLARATION = re.compile(r"(?<![\w-])(-{0,2}[a-zA-Z][\w-]*)\s*:\s*([^;{}]*)")
VAR_FALLBACK = re.compile(rf"var\(\s*--[\w-]+\s*,\s*({_HEX}|{_FUNC}[^)]*\))\s*\)", re.I)
PX_FONT_SIZE = re.compile(r"font-size\s*:\s*\d+(?:\.\d+)?px", re.I)
ITALIC = re.compile(r"font-style\s*:\s*italic", re.I)
JUSTIFY = re.compile(r"text-align\s*:\s*justify", re.I)
GOOGLE_FONTS = re.compile(r"fonts\.(?:googleapis|gstatic)\.com", re.I)
CSS_URL = re.compile(r"url\(\s*(['\"]?)([^'\")]+)\1\s*\)", re.I)
CSS_IMPORT = re.compile(r"@import\s+(['\"])([^'\"]+)\1", re.I)
# Naira written wrongly: N5,000 / NGN 5,000 / ₦ 5,000
BAD_NAIRA = [
    (re.compile(r"(?<![\w#&])N\d{1,3}(?:,\d{3})+(?:\.\d+)?\b"), "N5,000"),
    (re.compile(r"\bNGN\s?\d"), "NGN 5,000"),
    (re.compile(r"₦\s+\d"), "₦ 5,000"),
]
CLICK_HERE = re.compile(r">\s*(?:click here|here|read more)\s*<", re.I)
ASSET_RELS = {"stylesheet", "icon", "preload", "modulepreload", "manifest", "apple-touch-icon"}
NON_LOCAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", re.I)  # http:, data:, mailto:, //cdn, #frag


@dataclass
class Finding:
    file: str
    line: int
    level: str  # "error" | "warn"
    rule: str
    message: str


def line_of(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def blank(m: re.Match) -> str:
    """Replace a match with spaces, keeping newlines so line numbers stay right."""
    return re.sub(r"[^\n]", " ", m.group())


QUOTE_OPENERS = set("=({[,:?!&|+;") | {""}  # an apostrophe after these starts a string


def strip_comments(text: str, line_comments: bool) -> str:
    """Blank out /* */ comments (and // comments if line_comments), skipping quoted strings.

    Double quotes and backticks always open a string. An apostrophe opens one only after
    an operator or bracket, so prose like "Don't" in JSX text does not hide later code.
    Single- and double-quoted strings end at a line break.
    """
    out = list(text)
    i, n, quote, prev = 0, len(text), "", ""
    while i < n:
        c = text[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote or (c == "\n" and quote != "`"):
                quote = ""
            i += 1
            continue
        if c == "/" and text.startswith("/*", i):
            end = text.find("*/", i + 2)
            end = n if end == -1 else end + 2
            for j in range(i, end):
                if out[j] != "\n":
                    out[j] = " "
            i = end
            continue
        # "//" after ":" or "(" is a URL (http://, url(//cdn)), not a comment
        if line_comments and c == "/" and text.startswith("//", i) and prev not in (":", "("):
            while i < n and text[i] != "\n":
                out[i] = " "
                i += 1
            continue
        # A backtick opens a template after an operator/bracket, or straight after a tag
        # name as in css`...` or styled.div`...`; a lone backtick in prose does not.
        tagged = i > 0 and (text[i - 1].isalnum() or text[i - 1] in "_)$")
        if c == '"' or (c == "'" and prev in QUOTE_OPENERS) or (c == "`" and (prev in QUOTE_OPENERS or tagged)):
            quote = c
        if not c.isspace():
            prev = c
        i += 1
    return "".join(out)


def check_css_text(path: str, text: str, base_line: int, line_comments: bool = False) -> list[Finding]:
    out: list[Finding] = []
    text = strip_comments(text, line_comments)

    def ln(i: int) -> int:
        return base_line + line_of(text, i) - 1

    fallback_spans = [m.span(1) for m in VAR_FALLBACK.finditer(text)]
    for d in DECLARATION.finditer(text):
        if text[d.end():d.end() + 1] == "{":
            continue  # "a:hover, #bad {" is a selector, not a declaration
        for m in COLOUR.finditer(d.group(2)):
            pos = d.start(2) + m.start()
            shown = m.group() if m.group().startswith("#") else m.group() + "…)"
            if any(a <= pos < b for a, b in fallback_spans):
                out.append(Finding(path, ln(pos), "warn", "raw-colour-fallback",
                                   f"raw colour {shown!r} used as a var() fallback; it shows if the token is missing"))
            else:
                out.append(Finding(path, ln(pos), "error", "raw-colour",
                                   f"raw colour {shown!r}: use a colour role such as var(--nds-color-text-primary)"))
    for rx, rule, msg in (
        (PX_FONT_SIZE, "px-font-size", "pixel font size: use a type style, e.g. var(--nds-typography-body-medium-size)"),
        (ITALIC, "italic", "italics: NDS emphasises with the -emphasized type styles, not italics"),
        (JUSTIFY, "justify", "justified text is harder to read: left-align running text"),
    ):
        for m in rx.finditer(text):
            out.append(Finding(path, ln(m.start()), "warn", rule, msg))
    for m in GOOGLE_FONTS.finditer(text):
        out.append(Finding(path, ln(m.start()), "error", "google-fonts",
                           "Google Fonts: NDS serves Inter from the site's own servers"))
    return out


def check_text_content(path: str, text: str) -> list[Finding]:
    """Content rules on text with comments and scripts already blanked out."""
    out: list[Finding] = []
    for rx, example in BAD_NAIRA:
        for m in rx.finditer(text):
            out.append(Finding(path, line_of(text, m.start()), "warn", "naira-format",
                               f"{m.group().strip()!r} looks like {example}: write naira as ₦5,000 (sign, no space)"))
    for m in CLICK_HERE.finditer(text):
        out.append(Finding(path, line_of(text, m.start()), "warn", "link-text",
                           "vague link text: name the destination"))
    return out


def blank_html_noise(text: str) -> str:
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    return re.sub(r"(<script\b[^>]*>)(.*?)(</script\s*>)",
                  lambda m: m.group(1) + re.sub(r"[^\n]", " ", m.group(2)) + m.group(3), text, flags=re.S | re.I)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.full_page = False
        self.headings: list[tuple[int, int]] = []  # (level, line)
        self.imgs_no_alt: list[int] = []
        self.primary_buttons: list[int] = []
        self.official_banner = False
        self.skip_link_pos: tuple[int, int] | None = None
        self.skip_target: str | None = None
        self.skip_link_nds = False
        self.first_focusable_pos: tuple[int, int] | None = None
        self.ids: set[str] = set()
        self.style_blocks: list[tuple[int, str]] = []
        self.style_attrs: list[tuple[int, str]] = []
        self.assets: list[str] = []          # single local refs
        self.srcsets: list[list[str]] = []   # candidate groups: only the largest is counted
        self._pending_anchor: tuple[tuple[int, int], dict] | None = None
        self._anchor_text: list[str] = []
        self._in_style = False
        self._style_line = 0
        self._style_buf: list[str] = []

    def handle_decl(self, decl):
        if decl.lower().startswith("doctype html"):
            self.full_page = True

    def _take_skip_link(self, pos: tuple[int, int], a: dict, nds: bool) -> None:
        self.skip_link_pos = pos
        self.skip_target = a.get("href", "").lstrip("#")
        self.skip_link_nds = nds
        self._pending_anchor = None

    def _add_ref(self, ref: str) -> None:
        ref = ref.strip()
        if ref and not NON_LOCAL.match(ref):
            self.assets.append(unquote(ref.split("?")[0].split("#")[0]))

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        pos = self.getpos()
        ln = pos[0]
        cls = a.get("class", "").split()
        if tag in ("html", "head", "body"):
            self.full_page = True
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append((int(tag[1]), ln))
        if tag == "img" and "alt" not in a:
            self.imgs_no_alt.append(ln)
        if "nds-button--primary" in cls:
            self.primary_buttons.append(ln)
        if "nds-banner--official" in cls:
            self.official_banner = True
        if tag == "a" and self.skip_link_pos is None and a.get("href", "").startswith("#"):
            if any("skip" in c.lower() for c in cls):
                self._take_skip_link(pos, a, nds="nds-skip-link" in cls)
            else:
                self._pending_anchor = (pos, a)  # may still be a skip link, judged by its text
                self._anchor_text = []
        if self.first_focusable_pos is None and (
            (tag == "a" and "href" in a) or tag in ("button", "input", "select", "textarea")
        ):
            self.first_focusable_pos = pos
        if a.get("id"):
            self.ids.add(a["id"])
        for key in ("style", ":style", "v-bind:style"):
            if key in a:
                self.style_attrs.append((ln, a[key]))
        if tag == "style":
            self._in_style, self._style_line, self._style_buf = True, ln, []
        # Assets that count toward page weight
        if tag == "link":
            rels = set(a.get("rel", "").lower().split())
            if rels & ASSET_RELS:
                self._add_ref(a.get("href", ""))
        elif tag != "iframe":
            self._add_ref(a.get("src", ""))
        if tag == "video":
            self._add_ref(a.get("poster", ""))
        if "srcset" in a:
            group = [unquote(g.split("?")[0]) for g in srcset_urls(a["srcset"]) if not NON_LOCAL.match(g)]
            if group:
                self.srcsets.append(group)

    def handle_endtag(self, tag):
        if tag == "style" and self._in_style:
            self.style_blocks.append((self._style_line, "".join(self._style_buf)))
            self._in_style = False
        if tag == "a" and self._pending_anchor is not None:
            pos, a = self._pending_anchor
            self._pending_anchor = None
            if "".join(self._anchor_text).strip().lower().startswith("skip"):
                self._take_skip_link(pos, a, nds=False)

    def handle_data(self, data):
        if self._in_style:
            self._style_buf.append(data)
        if self._pending_anchor is not None:
            self._anchor_text.append(data)


def resolve_asset(ref: str, base_dir: Path, root: Path) -> tuple[Path | None, str]:
    """Return (path, "") for a local file inside root, else (None, reason)."""
    p = (root / ref.lstrip("/")) if ref.startswith("/") else (base_dir / ref)
    try:
        p = p.resolve()
    except (OSError, RuntimeError, ValueError):  # ValueError: e.g. a NUL byte from %00
        return None, "unresolvable"
    if not p.is_relative_to(root):
        return None, "outside site root"
    if not p.is_file():
        return None, "not found"
    return p, ""


def file_size(p: Path) -> int | None:
    try:
        return p.stat().st_size
    except OSError:
        return None


def css_urls(css: str) -> list[str]:
    css = strip_comments(css, line_comments=False)
    refs = [m.group(2).strip() for rx in (CSS_URL, CSS_IMPORT) for m in rx.finditer(css)]
    return [unquote(r.split("?")[0].split("#")[0]) for r in refs if not NON_LOCAL.match(r)]


def srcset_urls(value: str) -> list[str]:
    """URLs in a srcset, per the HTML parsing rules: a URL runs to whitespace, so commas
    inside it (as in data: URLs) are kept; trailing commas end the candidate."""
    urls, i, n = [], 0, len(value)
    while i < n:
        while i < n and (value[i].isspace() or value[i] == ","):
            i += 1
        start = i
        while i < n and not value[i].isspace():
            i += 1
        url = value[start:i]
        ended = url.endswith(",")
        url = url.rstrip(",")
        if url:
            urls.append(url)
        if not ended:  # skip descriptors up to the next comma
            while i < n and value[i] != ",":
                i += 1
    return urls


def measure_weight(path: Path, text: str, p: PageParser, root: Path) -> tuple[int, list[str]]:
    total = len(text.encode("utf-8"))
    counted: set[Path] = set()
    missing: list[str] = []

    def add(ref: str, base_dir: Path) -> Path | None:
        a, why = resolve_asset(ref, base_dir, root)
        if a is None:
            missing.append(f"{ref} ({why})")
            return None
        if a in counted:
            return a
        size = file_size(a)
        if size is None:
            missing.append(f"{ref} (unreadable)")
            return None
        counted.add(a)
        nonlocal total
        total += size
        return a

    inline_css = [css for _, css in p.style_blocks] + [css for _, css in p.style_attrs]
    for css in inline_css:
        for ref in css_urls(css):
            add(ref, path.parent)
    for ref in dict.fromkeys(p.assets):
        a = add(ref, path.parent)
        if a is not None and a.suffix.lower() == ".css":  # one level: fonts and images a stylesheet pulls in
            try:
                sheet = a.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                missing.append(f"{ref} (could not read to find its url() assets)")
                continue
            for inner in css_urls(sheet):
                add(inner, a.parent)
    for group in p.srcsets:  # a browser downloads one candidate: count the largest
        sizes = []
        for ref in group:
            a, why = resolve_asset(ref, path.parent, root)
            size = file_size(a) if a else None
            if size is None:
                missing.append(f"{ref} ({why or 'unreadable'})")
            elif a not in counted:
                sizes.append((size, a))
        if sizes:
            size, a = max(sizes)
            counted.add(a)
            total += size
    return total, missing


def check_html(path: Path, text: str, root: Path, max_kb: int) -> list[Finding]:
    f = str(path)
    p = PageParser()
    p.feed(text)
    p.close()
    out = check_text_content(f, blank_html_noise(text))
    for m in GOOGLE_FONTS.finditer(re.sub(r"<!--.*?-->", blank, text, flags=re.S)):
        out.append(Finding(f, line_of(text, m.start()), "error", "google-fonts",
                           "Google Fonts: NDS serves Inter from the site's own servers"))

    for ln, css in p.style_blocks:
        out += [x for x in check_css_text(f, css, ln) if x.rule != "google-fonts"]
    for ln, css in p.style_attrs:
        out += [x for x in check_css_text(f, css, ln) if x.rule != "google-fonts"]
    for ln in p.imgs_no_alt:
        out.append(Finding(f, ln, "error", "img-alt", "<img> without alt: describe it, or alt=\"\" if decorative"))

    h1s = [ln for lvl, ln in p.headings if lvl == 1]
    for ln in h1s[1:]:
        out.append(Finding(f, ln, "error", "multiple-h1", "more than one <h1>: one page title per page"))
    prev = 0
    for lvl, ln in p.headings:
        if prev and lvl > prev + 1:
            out.append(Finding(f, ln, "warn", "heading-skip", f"heading jumps from h{prev} to h{lvl}"))
        prev = lvl
    for ln in p.primary_buttons[1:]:
        out.append(Finding(f, ln, "warn", "multiple-primary", "more than one primary button: use one per page or group"))

    if p.full_page:
        if not h1s:
            out.append(Finding(f, 1, "warn", "no-h1", "page has no <h1>"))
        if not p.official_banner:
            out.append(Finding(f, 1, "error", "official-banner",
                               "no official banner (nds-banner--official) above the header"))
        if p.skip_link_pos is None:
            out.append(Finding(f, 1, "error", "skip-link", "no skip link (a.nds-skip-link) before the banner and header"))
        else:
            sl = p.skip_link_pos[0]
            if not p.skip_link_nds:
                out.append(Finding(f, sl, "warn", "skip-link-class", "skip link found but without the nds-skip-link class"))
            if p.first_focusable_pos is not None and p.first_focusable_pos < p.skip_link_pos:
                out.append(Finding(f, sl, "warn", "skip-link-order", "skip link is not the first focusable element"))
            if not p.skip_target:
                out.append(Finding(f, sl, "error", "skip-link-target", "skip link has an empty target (href=\"#\")"))
            elif p.skip_target not in p.ids:
                out.append(Finding(f, sl, "error", "skip-link-target",
                                   f"skip link points to #{p.skip_target}, but no element has that id"))

        total, missing = measure_weight(path, text, p, root)
        kb = total / 1024
        if kb > max_kb:
            out.append(Finding(f, 1, "error", "page-weight",
                               f"page plus local assets is {kb:.0f} KB, over the {max_kb} KB budget"))
        if missing:
            out.append(Finding(f, 1, "warn", "page-weight-unmeasured",
                               f"{len(missing)} local asset(s) not counted: "
                               + ", ".join(missing[:5]) + ("…" if len(missing) > 5 else "")))
    return out


JSX_H1 = re.compile(r"<h1\b")
JSX_PRIMARY = re.compile(r"variant\s*=\s*[\"']primary[\"']|nds-button--primary")
JSX_STYLE = re.compile(r"style\s*=\s*\{\{(.*?)\}\}", re.S)
JSX_HEX_STRING = re.compile(rf"(?:([\w-]+)\s*[=:]\s*)?[\"'`]({_HEX})[\"'`]")
NOT_COLOUR_ATTRS = {"href", "to", "id", "htmlFor", "for", "key", "name", "target", "selector"}


def jsx_tags(text: str, name: str):
    """Yield (start, attribute_text) for each <name ...> tag, skipping '>' inside {} and quotes."""
    for m in re.finditer(rf"<{name}(?=[\s/>])", text):
        i, depth, quote = m.end(), 0, ""
        while i < len(text):
            c = text[i]
            if quote:
                if c == quote:
                    quote = ""
            elif c in "\"'`":
                quote = c
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            elif c == ">" and depth <= 0:
                break
            i += 1
        yield m.start(), text[m.end():i]


def check_jsx(path: Path, text: str) -> list[Finding]:
    f = str(path)
    code = strip_comments(text, line_comments=True)
    out = check_text_content(f, code)
    for m in GOOGLE_FONTS.finditer(code):
        out.append(Finding(f, line_of(code, m.start()), "error", "google-fonts",
                           "Google Fonts: NDS serves Inter from the site's own servers"))
    for start, attrs in jsx_tags(code, "img"):
        if re.search(r"(?<![\w-])alt\s*=", attrs):
            continue
        if "{..." in attrs.replace(" ", ""):
            out.append(Finding(f, line_of(code, start), "warn", "img-alt",
                               "<img> with spread props and no alt: make sure alt is passed"))
        else:
            out.append(Finding(f, line_of(code, start), "error", "img-alt", "<img> without alt"))
    for s in [m.start() for m in JSX_H1.finditer(code)][1:]:
        out.append(Finding(f, line_of(code, s), "warn", "multiple-h1",
                           "more than one <h1> in this file: check the rendered page has one"))
    for s in [m.start() for m in JSX_PRIMARY.finditer(code)][1:]:
        out.append(Finding(f, line_of(code, s), "warn", "multiple-primary",
                           "more than one primary button in this file: one per page or group"))
    styled_lines: set[int] = set()
    for m in JSX_STYLE.finditer(code):
        found = check_css_text(f, m.group(1), line_of(code, m.start(1)))
        styled_lines.update(x.line for x in found)
        out += found
    # CSS-in-JS blocks (styled.div`...`, css`...`, styled(X)`...`) get the CSS rules
    for m in re.finditer(r"(?:styled\.\w+|\bcss|styled\([^)]*\))`([^`]*)`", code, re.S):
        found = check_css_text(f, m.group(1), line_of(code, m.start(1)), line_comments=True)
        styled_lines.update(x.line for x in found)
        out += found
    for m in JSX_HEX_STRING.finditer(code):
        ln = line_of(code, m.start(2))
        if ln in styled_lines or (m.group(1) or "") in NOT_COLOUR_ATTRS:
            continue
        out.append(Finding(f, ln, "warn", "raw-colour",
                           f"hex string {m.group(2)!r}: if it styles UI, use a colour role instead"))
    return out


def check_file(path: Path, root: Path, max_kb: int) -> list[Finding]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        return [Finding(str(path), 1, "error", "unreadable", f"could not read file: {e}")]
    ext = path.suffix.lower()
    if ext in (".html", ".htm"):
        return check_html(path, text, root, max_kb)
    if ext in (".css", ".scss"):
        return check_css_text(str(path), text, 1, line_comments=(ext == ".scss"))
    if ext in (".jsx", ".tsx"):
        return check_jsx(path, text)
    # .vue: a component, never a full page
    out = check_html(path, text, root, max_kb)
    page_rules = {"official-banner", "skip-link", "skip-link-target", "skip-link-class",
                  "skip-link-order", "no-h1", "page-weight", "page-weight-unmeasured"}
    return [x for x in out if x.rule not in page_rules]


def iter_files(given: Path):
    if given.is_file():
        yield given
        return
    for f in sorted(given.rglob("*")):
        rel_dirs = set(f.relative_to(given).parts[:-1])  # only folders below the one given
        if f.is_file() and f.suffix.lower() in SCAN_EXTS and not (rel_dirs & SKIP_DIRS):
            yield f


def printable(s: str) -> str:
    """Replace control and bidi-override characters so file names can't rewrite the terminal."""
    return re.sub(r"[\x00-\x1f\x7f-\x9f\u200e\u200f\u202a-\u202e\u2066-\u2069]", "?", s)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Check files against Nigerian Design System rules.")
    ap.add_argument("paths", nargs="+", type=Path)
    ap.add_argument("--root", type=Path, help="site root for resolving /absolute asset paths (default: each path given)")
    ap.add_argument("--max-kb", type=int, default=DEFAULT_MAX_KB, help="page weight budget in KB (default 700)")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    args = ap.parse_args(argv)

    problems = [f"path not found: {p}" for p in args.paths if not p.exists()]
    problems += [f"unsupported file type: {p} (use {', '.join(sorted(SCAN_EXTS))})"
                 for p in args.paths if p.is_file() and p.suffix.lower() not in SCAN_EXTS]
    if args.max_kb <= 0:
        problems.append("--max-kb must be a positive number")
    if args.root is not None and not args.root.is_dir():
        problems.append(f"--root is not a folder: {args.root}")
    if problems:
        print("\n".join(printable(x) for x in problems), file=sys.stderr)
        return 2

    findings: list[Finding] = []
    count = 0
    for given in args.paths:
        root = (args.root or (given if given.is_dir() else given.parent)).resolve()
        for f in iter_files(given):
            count += 1
            findings += check_file(f, root, args.max_kb)

    if count == 0:
        print("no .html/.css/.scss/.jsx/.tsx/.vue files found", file=sys.stderr)
        return 2

    findings.sort(key=lambda x: (x.file, x.line, x.rule))
    errors = sum(1 for x in findings if x.level == "error")
    warns = len(findings) - errors
    if args.json:
        print(json.dumps({"files": count, "errors": errors, "warnings": warns,
                          "findings": [asdict(x) for x in findings]}, ensure_ascii=False, indent=2))
    else:
        for x in findings:
            print(printable(f"{x.file}:{x.line}: {x.level} {x.rule}: {x.message}"))
        print(f"\n{count} file(s) checked: {errors} error(s), {warns} warning(s).")
        print("Not checked: contrast, keyboard, screen readers, reflow/zoom, real 3G speed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
