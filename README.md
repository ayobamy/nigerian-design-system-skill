# Nigerian Design System skill for AI agents

An unofficial [Agent Skill](https://agentskills.io) that helps AI coding agents build and review
Nigerian government websites with the [Nigerian Design System (NDS)](https://www.design.gov.ng).
It follows the open Agent Skills format, so it works in any agent that supports it: Claude Code,
OpenAI Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode, Windsurf, Goose, Amp, Cline, Roo
Code and others. Agents without skill support can still read it as plain Markdown.

![Installing the skill with npx skills add, then the NDS service page an AI agent built with it for a fictional agency](docs/media/nds-skill-install.gif)

*Installing the skill, then a one-page demo an agent built with it. The agency is fictional;
the page uses the official NDS CSS and icons.*

With the skill installed, your agent:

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

### Any agent, with the `skills` installer

The [`skills` CLI](https://github.com/vercel-labs/skills) installs Agent Skills into whichever
agents you use. It needs Node.js 22.20 or later.

```bash
# into the current project, for the agents it detects
npx skills add ayobamy/nigerian-design-system-skill

# for your user account, in every project
npx skills add ayobamy/nigerian-design-system-skill -g

# for specific agents
npx skills add ayobamy/nigerian-design-system-skill -a codex -a cursor -a github-copilot
```

Agent ids include `claude-code`, `codex`, `cursor`, `github-copilot`, `gemini-cli`, `opencode`,
`windsurf`, `goose`, `amp`, `cline` and `roo`. Pass `-a '*'` for all of them. The CLI's
own [agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) is the
authority if an id changes.

When you install for several agents at once, the installer writes one copy to
`.agents/skills/nigerian-design-system/`, which Codex, Cursor, GitHub Copilot and Gemini CLI read
directly. Agents with their own folder, such as Claude Code (`.claude/skills/`), Windsurf, Goose
and Roo Code, get a symlink to that copy. If you install for just one of those agents, it gets a
real folder. Add `--copy` if you want a separate real copy in each agent's folder, for example on
Windows, or when your tooling or repository doesn't handle symlinks well:

```bash
npx skills add ayobamy/nigerian-design-system-skill -a claude-code -a codex --copy
```

### By hand

The skill is the folder [`skills/nigerian-design-system/`](skills/nigerian-design-system). Copy it
into the skills folder your agent reads:

```bash
git clone https://github.com/ayobamy/nigerian-design-system-skill.git
cp -R nigerian-design-system-skill/skills/nigerian-design-system <skills-folder>/
```

| Agent | In a project (commit it to share with your team) | For your user account |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.agents/skills/` | `~/.cursor/skills/` |
| GitHub Copilot | `.agents/skills/` | `~/.copilot/skills/` |
| Gemini CLI | `.agents/skills/` | `~/.gemini/skills/` |
| OpenCode | `.agents/skills/` | `~/.config/opencode/skills/` |
| Windsurf | `.windsurf/skills/` | `~/.codeium/windsurf/skills/` |
| Goose | `.goose/skills/` | `~/.config/goose/skills/` |
| Amp | `.agents/skills/` | `~/.config/agents/skills/` |
| Cline | `.agents/skills/` | `~/.agents/skills/` |
| Roo Code | `.roo/skills/` | `~/.roo/skills/` |

Many agents share the project folder `.agents/skills/`, so one copy there serves all of them.
These paths come from the `skills` CLI's
[agent table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) as of December 2026.
If your agent isn't listed, check its docs for "Agent Skills" or "SKILL.md".

Start a new agent session afterwards. The skill loads on its own when you mention NDS,
design.gov.ng, a `.gov.ng` site or a Nigerian ministry or agency website, or when your project
uses `@nigerian-design-system/*` packages or `nds-*` classes. You can also ask for it by name:
"use the nigerian-design-system skill".

### Agents without skill support

Copy the folder into your project, for example to `docs/nds/`, then point your agent's
instructions file at it (`AGENTS.md`, `.cursorrules`, `.github/copilot-instructions.md`,
`GEMINI.md`, `CLAUDE.md` or similar):

```markdown
## Nigerian Design System
This project follows the Nigerian Design System. Before building or reviewing any page, read
docs/nds/SKILL.md and follow it, opening the files under docs/nds/references/ that it names.
Before calling a page done, run: python3 docs/nds/scripts/nds_check.py <changed files>
```

## Try it

- "Build a 'Renew your driver's licence' start page for a fictional federal agency using NDS."
- "Review src/pages/apply.tsx against the Nigerian Design System and fix what's wrong."
- "Which NDS component should I use to let people pick their LGA?"

## The checker

`skills/nigerian-design-system/scripts/nds_check.py` is a static checker. It needs only Python 3.10+ and
has no dependencies. You can use it without any agent, in a terminal or in CI.

```bash
python3 skills/nigerian-design-system/scripts/nds_check.py path/to/site
python3 skills/nigerian-design-system/scripts/nds_check.py --json --max-kb 700 index.html src/
```

It scans `.html`, `.htm`, `.css`, `.scss`, `.jsx`, `.tsx` and `.vue` files. Inside a folder it skips
`node_modules`, `.git`, `dist`, `build`, `.next`, `out` and `vendor`. It exits `1` if any error is
found, `2` on bad usage (missing path, unsupported file, bad option) and `0` otherwise. It never runs
code from the files and makes no network requests, so it's safe on untrusted repositories.

A file counts as a full page, so the page-level rules apply, when it has `<!doctype html>`, `<html>`,
`<head>` or `<body>`. Fragments and components only get the component rules.

| Rule | Level | What it catches |
|---|---|---|
| `official-banner` | error | Full page with no `nds-banner--official` |
| `skip-link` / `skip-link-target` | error | No skip link, or its target is empty or an id that doesn't exist |
| `skip-link-class` / `skip-link-order` | warn | Skip link without the NDS class, or not first in focus order |
| `raw-colour` | error | Hex or colour functions (`rgb()`, `hsl()`, `oklch()`…) in CSS/SCSS values, `<style>`, `style=""`, Vue `:style`, JSX `style={{}}` or styled-components. A bare hex string elsewhere in JSX is a warning |
| `raw-colour-fallback` | warn | Raw colour used only as a `var(--nds-…, #fff)` fallback |
| `img-alt` | error | `<img>` without `alt` (a warning in JSX when props are spread in) |
| `multiple-h1` | error (HTML) / warn (JSX) | More than one page title |
| `heading-skip` / `no-h1` | warn | `h2` → `h4`, or a page with no `h1` |
| `multiple-primary` | warn | More than one primary button |
| `page-weight` | error | Page plus local CSS, JS, images, `srcset` (largest candidate), video posters and fonts or images pulled in through `url()` over 700 KB |
| `page-weight-unmeasured` | warn | Local assets it couldn't count: missing on disk, unreadable, or outside the site root |
| `google-fonts` | error | Inter loaded from Google Fonts (HTML, CSS `@import` or JSX) instead of your own servers |
| `px-font-size`, `italic`, `justify` | warn | Pixel font sizes, italic emphasis, justified text |
| `naira-format` | warn | `N5,000`, `NGN 5,000` or `₦ 5,000` instead of `₦5,000` |
| `link-text` | warn | "click here", "here", "read more" |
| `unreadable` | error | A file it could not read (permissions, or not UTF-8) |

What it can't check: colour contrast, keyboard behaviour, screen-reader output, zoom and reflow,
and real load time on 3G. Test those in a browser with axe or Lighthouse and a keyboard.

Known limitations: it reads JSX and CSS with patterns, not a full parser. A template string right
after a keyword (`` return `/* … */` ``) can have comment-like text inside it blanked, and a lone
backtick straight after a word in JSX text (``word` key``) can make later comments count as code.
Both are rare. They can only cause a missed finding inside that span or an extra warning, and never
turn a failing file into a pass.

## What's inside

```text
skills/nigerian-design-system/   ← the skill (copy this folder)
├── SKILL.md                     ← rules, page shell, component picker, workflow
├── references/
│   ├── tokens.md                ← every --nds-* variable with values and use
│   ├── content-and-brand.md     ← principles, writing, languages, naira, coat of arms, licence
│   └── components/*.md          ← 35 components: HTML, React, properties, guidance, a11y
└── scripts/
    ├── nds_check.py             ← the checker
    └── test_nds_check.py        ← its tests
tools/                           ← refresh.sh and the generators that rebuild references/components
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

The generator checks every page has a title and a code sample before it writes anything, and it
removes files for components that no longer exist. Read the diff before committing. `tokens.md`, `content-and-brand.md` and `SKILL.md` are kept up
to date by hand: compare them with the
[Foundations](https://www.design.gov.ng/foundations/) pages when NDS announces changes.

## Development

```bash
(cd skills/nigerian-design-system/scripts && python3 -m unittest -v test_nds_check)
(cd tools && python3 -m unittest -v test_tools)
```

GitHub Actions runs both suites on Python 3.10 to 3.13 for every push and pull request.

Contributions are welcome, especially:

- corrections where the skill disagrees with design.gov.ng (link the page)
- new checker rules, each with a test that fails without the rule
- reports of how the skill behaves on real government projects

## Licence

The code and the original docs in this repository are [MIT](LICENSE). The NDS material quoted
in `references/` belongs to the Federal Government of Nigeria and has no published licence yet.
See [NOTICE.md](NOTICE.md) before reusing it.
