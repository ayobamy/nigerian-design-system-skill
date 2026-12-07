"""Turn flattened NDS component pages into compact per-component reference files.

Keeps: intro, guidance sections, specifications, tokens, copywriting, accessibility,
plus the HTML and React code samples. Drops: live-example controls, WordPress and
PHP samples, references and docs-site navigation text.
"""
import re
import sys
from pathlib import Path

DROP_SECTIONS = ("live example", "for developers", "references", "wordpress kit")
NOISE = (
    "Haven't added the NDS stylesheet yet?",
    "Read the installation guide",
    "Copy the code for HTML, WordPress or React",
)


def tidy_html(code: str) -> str:
    code = code.strip()
    code = re.sub(r">\s{2,}<", ">\n<", code)
    code = re.sub(r">\s{2,}([^<\s])", r">\n\1", code)
    code = re.sub(r"([^>\s])\s{2,}<", r"\1\n<", code)
    return code


def tidy_react(code: str) -> str:
    code = code.strip()
    code = code.replace("// Import the component", "").replace("// Use it", "\n")
    code = re.sub(r";\s*<", ";\n\n<", code)
    code = re.sub(r"\s{2,}", lambda m: "\n  " if len(m.group()) >= 2 else m.group(), code)
    return code.strip()


def split_blocks(lines):
    """Yield ('code', text) and ('line', text) items, keeping fenced code intact."""
    i = 0
    while i < len(lines):
        if lines[i].startswith("```"):
            j = i + 1
            body = []
            while j < len(lines) and not lines[j].startswith("```"):
                body.append(lines[j])
                j += 1
            yield ("code", "\n".join(body))
            i = j + 1
        else:
            yield ("line", lines[i])
            i += 1


def convert(text: str, slug: str) -> str:
    items = list(split_blocks(text.splitlines()))
    html_code = next((c for k, c in items if k == "code" and c.strip().startswith("<") and not c.strip().startswith("<!-- wp")), "")
    react_code = next((c for k, c in items if k == "code" and "@nigerian-design-system/react" in c), "") or next(
        (c for k, c in items if k == "code" and re.match(r"\s*<[A-Z]", c)), ""
    )

    out = []
    dropping = False
    for kind, val in items:
        if kind == "code":
            continue
        line = val
        if any(n in line for n in NOISE):
            # headings that were merged with noise text: keep the real heading tail
            m = re.search(r"(Overview|Specifications|Accessibility|Use cases)$", line)
            if line.startswith("## ") and m:
                line = "## " + m.group(1)
            else:
                continue
        if line.startswith("## "):
            title = line[3:].strip().lower()
            dropping = any(title.startswith(d) for d in DROP_SECTIONS)
            if dropping:
                continue
        if dropping:
            continue
        if line.startswith("Updated "):
            continue
        out.append(line)

    # The first line is the H1; keep intro right after it, then code.
    head, body = out[:2], out[2:]
    parts = head + [f"\nSource: https://www.design.gov.ng/components/{slug}/\n"]
    if html_code:
        parts.append("## HTML\n```html\n" + tidy_html(html_code) + "\n```")
    if react_code:
        parts.append("## React\n```tsx\n" + tidy_react(react_code) + "\n```")
    parts.extend(body)
    return "\n".join(parts).strip() + "\n"


def main(src_dir: str, out_dir: str) -> int:
    src, out = Path(src_dir), Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(src.glob("components_*.md"))
    if not files:
        print("no component files found", file=sys.stderr)
        return 1
    for f in files:
        slug = f.stem.removeprefix("components_")
        (out / f"{slug}.md").write_text(convert(f.read_text(encoding="utf-8"), slug), encoding="utf-8")
    print(f"wrote {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
