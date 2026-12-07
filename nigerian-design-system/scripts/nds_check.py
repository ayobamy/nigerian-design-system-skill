#!/usr/bin/env python3
"""Static checks for Nigerian Design System (NDS) rules.

Usage:
    python3 nds_check.py [--root DIR] [--max-kb 700] [--json] PATH [PATH ...]

PATH may be a file or a folder (scanned recursively for .html, .htm, .css, .scss,
.jsx, .tsx, .vue). Prints one finding per line as "file:line: level rule: message"
and exits 1 if any finding has level "error", 2 on bad usage, else 0.

It is a static scan. It cannot measure contrast, keyboard behaviour, screen-reader
output, reflow or real network speed; check those in a browser.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path

SCAN_EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "vendor"}
DEFAULT_MAX_KB = 700

RAW_COLOUR = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgb|rgba|hsl|hsla)\(")
# A raw colour used only as a var() fallback, e.g. var(--nds-x, #fff)
VAR_FALLBACK = re.compile(r"var\(\s*--[\w-]+\s*,\s*(#[0-9a-fA-F]{3,8}|(?:rgb|rgba|hsl|hsla)\([^)]*\))\s*\)")
PX_FONT_SIZE = re.compile(r"font-size\s*:\s*\d+(?:\.\d+)?px", re.I)
ITALIC = re.compile(r"font-style\s*:\s*italic", re.I)
JUSTIFY = re.compile(r"text-align\s*:\s*justify", re.I)
GOOGLE_FONTS = re.compile(r"fonts\.(?:googleapis|gstatic)\.com", re.I)
# Naira written wrongly: N5,000 / NGN 5,000 / ₦ 5,000
BAD_NAIRA = [
    (re.compile(r"(?<![\w#&])N\d{1,3}(?:,\d{3})+(?:\.\d+)?\b"), "N5,000"),
    (re.compile(r"\bNGN\s?\d"), "NGN 5,000"),
    (re.compile(r"₦\s+\d"), "₦ 5,000"),
]
CLICK_HERE = re.compile(r">\s*(?:click here|here|read more)\s*<", re.I)


@dataclass
class Finding:
    file: str
    line: int
    level: str  # "error" | "warn"
    rule: str
    message: str


def line_of(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def strip_css_comments(text: str) -> str:
    # Replace comment bodies with spaces but keep newlines so line numbers stay right.
    return re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group()), text, flags=re.S)


def check_css_text(path: str, text: str, base_line: int, level_colour: str) -> list[Finding]:
    out: list[Finding] = []
    text = strip_css_comments(text)
    fallback_spans = [m.span(1) for m in VAR_FALLBACK.finditer(text)]
    for m in RAW_COLOUR.finditer(text):
        ln = base_line + line_of(text, m.start()) - 1
        if any(a <= m.start() < b for a, b in fallback_spans):
            out.append(Finding(path, ln, "warn", "raw-colour-fallback",
                               f"raw colour {m.group()!r} used as a var() fallback; it will show if the token is missing"))
            continue
        out.append(Finding(path, ln, level_colour, "raw-colour",
                           f"raw colour {m.group()!r}: use a colour role such as var(--nds-color-text-primary)"))
    for m in PX_FONT_SIZE.finditer(text):
        out.append(Finding(path, base_line + line_of(text, m.start()) - 1, "warn", "px-font-size",
                           "pixel font size: use a type style, e.g. var(--nds-typography-body-medium-size)"))
    for m in ITALIC.finditer(text):
        out.append(Finding(path, base_line + line_of(text, m.start()) - 1, "warn", "italic",
                           "italics: NDS emphasises with the -emphasized type styles, not italics"))
    for m in JUSTIFY.finditer(text):
        out.append(Finding(path, base_line + line_of(text, m.start()) - 1, "warn", "justify",
                           "justified text is harder to read: left-align running text"))
    return out


def check_text_content(path: str, text: str) -> list[Finding]:
    out: list[Finding] = []
    for rx, example in BAD_NAIRA:
        for m in rx.finditer(text):
            out.append(Finding(path, line_of(text, m.start()), "warn", "naira-format",
                               f"{m.group().strip()!r} looks like {example}: write naira as ₦5,000 (sign, no space)"))
    for m in GOOGLE_FONTS.finditer(text):
        out.append(Finding(path, line_of(text, m.start()), "error", "google-fonts",
                           "Google Fonts: NDS serves Inter from the site's own servers"))
    for m in CLICK_HERE.finditer(text):
        out.append(Finding(path, line_of(text, m.start()), "warn", "link-text",
                           "vague link text: name the destination"))
    return out


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.has_body = False
        self.headings: list[tuple[int, int]] = []  # (level, line)
        self.imgs_no_alt: list[int] = []
        self.primary_buttons: list[int] = []
        self.official_banner = False
        self.skip_link_line: int | None = None
        self.first_focusable_line: int | None = None
        self.main_ids: set[str] = set()
        self.skip_target: str | None = None
        self.style_blocks: list[tuple[int, str]] = []
        self.style_attrs: list[tuple[int, str]] = []
        self.local_assets: list[str] = []
        self.skip_link_nds = False
        self._pending_anchor: tuple[int, dict] | None = None
        self._anchor_text: list[str] = []
        self._in_style = False
        self._style_line = 0
        self._style_buf: list[str] = []

    def _take_skip_link(self, ln: int, a: dict, nds: bool) -> None:
        self.skip_link_line = ln
        self.skip_target = a.get("href", "").lstrip("#") or None
        self.skip_link_nds = nds
        self._pending_anchor = None

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        ln = self.getpos()[0]
        cls = a.get("class", "").split()
        if tag == "body":
            self.has_body = True
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append((int(tag[1]), ln))
        if tag == "img" and "alt" not in a:
            self.imgs_no_alt.append(ln)
        if "nds-button--primary" in cls:
            self.primary_buttons.append(ln)
        if "nds-banner--official" in cls:
            self.official_banner = True
        if tag == "a" and self.skip_link_line is None and a.get("href", "").startswith("#"):
            if "nds-skip-link" in cls or any("skip" in c.lower() for c in cls):
                self._take_skip_link(ln, a, nds="nds-skip-link" in cls)
            else:
                self._pending_anchor = (ln, a)  # may still be a skip link, judged by its text
                self._anchor_text = []
        if self.first_focusable_line is None and (
            (tag == "a" and "href" in a) or tag in ("button", "input", "select", "textarea")
        ):
            self.first_focusable_line = ln
        if a.get("id"):
            self.main_ids.add(a["id"])  # a skip link may target any element id
        if "style" in a:
            self.style_attrs.append((ln, a["style"]))
        if tag == "style":
            self._in_style, self._style_line, self._style_buf = True, ln, []
        for key in ("src", "href"):
            v = a.get(key, "")
            if key == "href" and tag != "link":
                continue
            if v and not re.match(r"^(?:[a-z]+:)?//|^data:|^mailto:|^tel:|^#", v, re.I):
                self.local_assets.append(v.split("?")[0].split("#")[0])

    def handle_endtag(self, tag):
        if tag == "style" and self._in_style:
            self.style_blocks.append((self._style_line, "".join(self._style_buf)))
            self._in_style = False
        if tag == "a" and self._pending_anchor is not None:
            ln, a = self._pending_anchor
            self._pending_anchor = None
            if "".join(self._anchor_text).strip().lower().startswith("skip"):
                self._take_skip_link(ln, a, nds=False)

    def handle_data(self, data):
        if self._in_style:
            self._style_buf.append(data)
        if self._pending_anchor is not None:
            self._anchor_text.append(data)


def resolve_asset(ref: str, page: Path, root: Path) -> Path | None:
    p = (root / ref.lstrip("/")) if ref.startswith("/") else (page.parent / ref)
    try:
        p = p.resolve()
    except OSError:
        return None
    return p if p.is_file() else None


def check_html(path: Path, text: str, root: Path, max_kb: int) -> list[Finding]:
    f = str(path)
    p = PageParser()
    p.feed(text)
    p.close()
    out = check_text_content(f, text)

    for ln, css in p.style_blocks:
        out += check_css_text(f, css, ln, "error")
    for ln, css in p.style_attrs:
        out += check_css_text(f, css, ln, "error")
    for ln in p.imgs_no_alt:
        out.append(Finding(f, ln, "error", "img-alt", "<img> without alt: describe it, or alt=\"\" if decorative"))

    h1s = [ln for lvl, ln in p.headings if lvl == 1]
    if len(h1s) > 1:
        for ln in h1s[1:]:
            out.append(Finding(f, ln, "error", "multiple-h1", "more than one <h1>: one page title per page"))
    prev = 0
    for lvl, ln in p.headings:
        if prev and lvl > prev + 1:
            out.append(Finding(f, ln, "warn", "heading-skip", f"heading jumps from h{prev} to h{lvl}"))
        prev = lvl
    if len(p.primary_buttons) > 1:
        for ln in p.primary_buttons[1:]:
            out.append(Finding(f, ln, "warn", "multiple-primary",
                               "more than one primary button: use one per page or group"))

    if p.has_body:  # a full page, so page-level rules apply
        if not h1s:
            out.append(Finding(f, 1, "warn", "no-h1", "page has no <h1>"))
        if not p.official_banner:
            out.append(Finding(f, 1, "error", "official-banner",
                               "no official banner (nds-banner--official) above the header"))
        if p.skip_link_line is None:
            out.append(Finding(f, 1, "error", "skip-link", "no skip link (a.nds-skip-link) before the banner and header"))
        else:
            if not p.skip_link_nds:
                out.append(Finding(f, p.skip_link_line, "warn", "skip-link-class",
                                   "skip link found but without the nds-skip-link class"))
            if p.first_focusable_line is not None and p.first_focusable_line < p.skip_link_line:
                out.append(Finding(f, p.skip_link_line, "warn", "skip-link-order",
                                   "skip link is not the first focusable element"))
            if p.skip_target and p.skip_target not in p.main_ids:
                out.append(Finding(f, p.skip_link_line, "error", "skip-link-target",
                                   f"skip link points to #{p.skip_target}, but no element has that id"))

        total = len(text.encode("utf-8"))
        missing = []
        for ref in dict.fromkeys(p.local_assets):
            a = resolve_asset(ref, path, root)
            if a is None:
                missing.append(ref)
            else:
                total += a.stat().st_size
        kb = total / 1024
        if kb > max_kb:
            out.append(Finding(f, 1, "error", "page-weight",
                               f"page plus local assets is {kb:.0f} KB, over the {max_kb} KB budget"))
        if missing:
            out.append(Finding(f, 1, "warn", "page-weight-unmeasured",
                               f"{len(missing)} local asset(s) not found on disk, so not counted: "
                               + ", ".join(missing[:5]) + ("…" if len(missing) > 5 else "")))
    return out


JSX_IMG = re.compile(r"<img\b(?![^>]*\balt\s*=)[^>]*>", re.S)
JSX_H1 = re.compile(r"<h1\b")
JSX_PRIMARY = re.compile(r"variant\s*=\s*[\"']primary[\"']|nds-button--primary")
JSX_STYLE_COLOUR = re.compile(r"style\s*=\s*\{\{[^}]*?(#[0-9a-fA-F]{3,8}\b|(?:rgb|rgba|hsl|hsla)\()", re.S)
JSX_HEX_STRING = re.compile(r"[\"'`](#[0-9a-fA-F]{3,8})[\"'`]")


def check_jsx(path: Path, text: str) -> list[Finding]:
    f = str(path)
    out = check_text_content(f, text)
    for m in JSX_IMG.finditer(text):
        out.append(Finding(f, line_of(text, m.start()), "error", "img-alt", "<img> without alt"))
    h1s = [m.start() for m in JSX_H1.finditer(text)]
    for s in h1s[1:]:
        out.append(Finding(f, line_of(text, s), "warn", "multiple-h1",
                           "more than one <h1> in this file: check the rendered page has one"))
    prim = [m.start() for m in JSX_PRIMARY.finditer(text)]
    for s in prim[1:]:
        out.append(Finding(f, line_of(text, s), "warn", "multiple-primary",
                           "more than one primary button in this file: one per page or group"))
    flagged = set()
    for m in JSX_STYLE_COLOUR.finditer(text):
        ln = line_of(text, m.start(1))
        flagged.add(ln)
        out.append(Finding(f, ln, "error", "raw-colour",
                           f"raw colour {m.group(1)!r} in an inline style: use var(--nds-color-…)"))
    for m in JSX_HEX_STRING.finditer(text):
        ln = line_of(text, m.start(1))
        if ln not in flagged:
            out.append(Finding(f, ln, "warn", "raw-colour",
                               f"hex string {m.group(1)!r}: if it styles UI, use a colour role instead"))
    # CSS-in-JS blocks (styled-components, css``) are checked like CSS, as warnings
    for m in re.finditer(r"(?:styled\.[\w]+|css|styled\([^)]*\))`([^`]*)`", text, re.S):
        out += [x for x in check_css_text(f, m.group(1), line_of(text, m.start(1)), "error")]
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
        return check_css_text(str(path), text, 1, "error")
    if ext in (".jsx", ".tsx"):
        return check_jsx(path, text)
    if ext == ".vue":
        out = check_html(path, text, root, max_kb)
        return [x for x in out if x.rule not in ("official-banner", "skip-link", "no-h1", "page-weight")]
    return []


def iter_files(paths: list[Path]):
    for p in paths:
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and f.suffix.lower() in SCAN_EXTS and not (set(f.parts) & SKIP_DIRS):
                    yield f


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Check files against Nigerian Design System rules.")
    ap.add_argument("paths", nargs="+", type=Path)
    ap.add_argument("--root", type=Path, help="site root for resolving /absolute asset paths (default: each path given)")
    ap.add_argument("--max-kb", type=int, default=DEFAULT_MAX_KB, help="page weight budget in KB (default 700)")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    args = ap.parse_args(argv)

    missing = [str(p) for p in args.paths if not p.exists()]
    if missing:
        print("path not found: " + ", ".join(missing), file=sys.stderr)
        return 2

    findings: list[Finding] = []
    count = 0
    for given in args.paths:
        root = (args.root or (given if given.is_dir() else given.parent)).resolve()
        for f in iter_files([given]):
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
            print(f"{x.file}:{x.line}: {x.level} {x.rule}: {x.message}")
        print(f"\n{count} file(s) checked: {errors} error(s), {warns} warning(s).")
        print("Not checked: contrast, keyboard, screen readers, reflow/zoom, real 3G speed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
