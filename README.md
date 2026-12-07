# Nigerian Design System skill for Claude

An unofficial [Claude](https://claude.com/claude-code) skill that helps an AI assistant build
and review Nigerian government websites with the
[Nigerian Design System (NDS)](https://www.design.gov.ng).

With the skill installed, Claude:

- builds pages with the correct NDS page shell (skip link, official banner, header, footer)
- uses NDS colour, type and spacing tokens instead of raw values
- picks the right NDS component and copies its documented HTML or React markup
- follows the NDS content rules: plain language, sentence case, `₦5,000`, real Hausa, Yorùbá and
  Igbo letters
- respects the coat-of-arms rules and never draws or alters the arms
- runs a checker for the NDS rules before calling a page done

> **Not official.** This project is not made or endorsed by the Federal Government of Nigeria,
> NITDA or the NDS team. The official docs at design.gov.ng always win. See [NOTICE.md](NOTICE.md).

## Install

### Claude Code: for all your projects

```bash
git clone https://github.com/ayobamy/nigerian-design-system-skill.git
mkdir -p ~/.claude/skills
cp -R nigerian-design-system-skill/nigerian-design-system ~/.claude/skills/
```

### Claude Code: for one project (shared with your team through git)

```bash
mkdir -p .claude/skills
cp -R /path/to/nigerian-design-system-skill/nigerian-design-system .claude/skills/
```

Start a new Claude Code session afterwards. The skill loads on its own when you mention NDS,
design.gov.ng, a `.gov.ng` site or a Nigerian ministry or agency website, or when your project
uses `@nigerian-design-system/*` packages or `nds-*` classes. You can also ask for it by name:
"use the nigerian-design-system skill".

### Other assistants

`SKILL.md` and everything under `references/` is plain Markdown. Point any assistant that reads
project files at `nigerian-design-system/SKILL.md`.

## Try it

```text
Build a "Renew your driver's licence" start page for a fictional federal agency using NDS.
```
```text
Review src/pages/apply.tsx against the Nigerian Design System and fix what's wrong.
```
```text
Which NDS component should I use to let people pick their LGA?
```

## The checker

`nigerian-design-system/scripts/nds_check.py` is a static checker. It needs only Python 3.10+ and
has no dependencies. You can use it without Claude, in a terminal or in CI.

```bash
python3 nigerian-design-system/scripts/nds_check.py path/to/site
python3 nigerian-design-system/scripts/nds_check.py --json --max-kb 700 index.html src/
```

It scans `.html`, `.htm`, `.css`, `.scss`, `.jsx`, `.tsx` and `.vue` files, skipping
`node_modules`, `dist` and `build`. It exits `1` if any error is found, `2` on bad usage and `0`
otherwise.

| Rule | Level | What it catches |
|---|---|---|
| `official-banner` | error | Full page with no `nds-banner--official` |
| `skip-link` / `skip-link-target` | error | No skip link, or it points to an id that doesn't exist |
| `skip-link-class` / `skip-link-order` | warn | Skip link without the NDS class, or not first in focus order |
| `raw-colour` | error | Hex, `rgb()` or `hsl()` in CSS, `<style>`, `style=""`, JSX inline styles or styled-components |
| `raw-colour-fallback` | warn | Raw colour used only as a `var(--nds-…, #fff)` fallback |
| `img-alt` | error | `<img>` without `alt` |
| `multiple-h1` | error (HTML) / warn (JSX) | More than one page title |
| `heading-skip` / `no-h1` | warn | `h2` → `h4`, or a page with no `h1` |
| `multiple-primary` | warn | More than one primary button |
| `page-weight` | error | Page plus local CSS, JS and images over 700 KB |
| `page-weight-unmeasured` | warn | Local assets it couldn't find on disk, so couldn't count |
| `google-fonts` | error | Inter loaded from Google Fonts instead of your own servers |
| `px-font-size`, `italic`, `justify` | warn | Pixel font sizes, italic emphasis, justified text |
| `naira-format` | warn | `N5,000`, `NGN 5,000` or `₦ 5,000` instead of `₦5,000` |
| `link-text` | warn | "click here", "here", "read more" |

What it can't check: colour contrast, keyboard behaviour, screen-reader output, zoom and reflow,
and real load time on 3G. Test those in a browser with axe or Lighthouse and a keyboard.

## What's inside

```text
nigerian-design-system/          ← the skill (copy this folder)
├── SKILL.md                     ← rules, page shell, component picker, workflow
├── references/
│   ├── tokens.md                ← every --nds-* variable with values and use
│   ├── content-and-brand.md     ← principles, writing, languages, naira, coat of arms, licence
│   └── components/*.md          ← 35 components: HTML, React, properties, guidance, a11y
└── scripts/
    ├── nds_check.py             ← the checker
    └── test_nds_check.py        ← its tests
tools/                           ← scripts that rebuild references/components from design.gov.ng
```

The references are a snapshot of design.gov.ng taken on **7 December 2026**. The CSS variable
names were checked against the stylesheet the site serves.

## Keeping it up to date

NDS is new and still changing. Several of its pages are marked "to confirm". To refresh the
component references:

```bash
tools/refresh.sh
git diff --stat
```

Read the diff before committing. `tokens.md`, `content-and-brand.md` and `SKILL.md` are kept up
to date by hand: compare them with the
[Foundations](https://www.design.gov.ng/foundations/) pages when NDS announces changes.

## Development

```bash
cd nigerian-design-system/scripts
python3 -m unittest -v test_nds_check
```

GitHub Actions runs the same tests on every push and pull request.

Contributions are welcome, especially:

- corrections where the skill disagrees with design.gov.ng (link the page)
- new checker rules, each with a test that fails without the rule
- reports of how the skill behaves on real government projects

## Licence

The code and the original docs in this repository are [MIT](LICENSE). The NDS material quoted
in `references/` belongs to the Federal Government of Nigeria and has no published licence yet.
See [NOTICE.md](NOTICE.md) before reusing it.
