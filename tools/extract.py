"""Flatten the <main> of each saved NDS page into compact markdown-ish text."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

BLOCK = {"h1", "h2", "h3", "h4", "p", "li", "tr", "pre", "figcaption", "dt", "dd"}
SKIP = {"script", "style", "svg", "button", "select", "option", "nav"}


class Flat(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = 0
        self.skip = 0
        self.stack = []  # open block tags
        self.buf = []
        self.out = []
        self.pre = 0

    def flush(self, tag):
        text = "".join(self.buf)
        self.buf = []
        if tag == "pre":
            text = text.strip("\n")
            if text.strip():
                self.out.append("```\n" + text + "\n```")
            return
        text = re.sub(r"\s+", " ", text).strip()
        if not text:
            return
        prefix = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### ", "li": "- ", "tr": "| "}.get(tag, "")
        line = prefix + text
        if not self.out or self.out[-1] != line:
            self.out.append(line)

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.in_main += 1
            return
        if not self.in_main:
            return
        if tag in SKIP and not self.pre:
            self.skip += 1
            return
        if self.skip:
            return
        if tag == "pre":
            if self.stack:
                self.flush(self.stack[-1])
            self.pre += 1
            self.stack.append("pre")
            return
        if self.pre:
            return
        if tag in BLOCK:
            if self.stack:
                self.flush(self.stack[-1])
            self.stack.append(tag)
        elif tag in ("td", "th") and self.stack and self.stack[-1] == "tr":
            self.buf.append(" | ")
        elif tag == "br":
            self.buf.append(" ")

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main -= 1
            return
        if not self.in_main:
            return
        if tag in SKIP and self.skip and not self.pre:
            self.skip -= 1
            return
        if self.skip:
            return
        if tag == "pre" and self.pre:
            self.pre -= 1
            self.flush("pre")
            if self.stack and self.stack[-1] == "pre":
                self.stack.pop()
            return
        if self.pre:
            return
        if tag in BLOCK and self.stack and self.stack[-1] == tag:
            self.flush(tag)
            self.stack.pop()

    def handle_data(self, data):
        if self.in_main and not self.skip:
            self.buf.append(data)


def main(src_dir: str, out_dir: str) -> int:
    src = Path(src_dir)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    failures = 0
    for f in sorted(src.glob("*.html")):
        p = Flat()
        try:
            p.feed(f.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError) as e:
            print(f"UNREADABLE: {f.name}: {e}", file=sys.stderr)
            failures += 1
            continue
        if not p.out:
            print(f"NO MAIN CONTENT: {f.name}", file=sys.stderr)
            failures += 1
            continue
        (out / (f.stem + ".md")).write_text("\n".join(p.out) + "\n", encoding="utf-8")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
