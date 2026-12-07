---
name: nigerian-design-system
description: Build or review Nigerian government websites and services with the Nigerian Design System (NDS, design.gov.ng). Use when the user mentions NDS, design.gov.ng, NITDA, a .gov.ng site, or a Nigerian federal ministry, department or agency (MDA) website or online service; when a project depends on @nigerian-design-system/react or @nigerian-design-system/styles, or its markup uses nds-* classes or --nds-* CSS variables; or when asked to check a page against NDS rules (masthead, WCAG 2.2 AA, 700 KB, 3G).
license: MIT for SKILL.md and scripts; references quote design.gov.ng material that has no published licence (see references/content-and-brand.md)
compatibility: Works with any Agent Skills client. scripts/nds_check.py needs Python 3.10+ (standard library only); everything else is Markdown.
metadata:
  version: "1.1.0"
  source: "https://www.design.gov.ng"
  snapshot: "2026-12-07"
  repository: "https://github.com/ayobamy/nigerian-design-system-skill"
---

# Nigerian Design System (NDS)

The NDS is the Federal Government of Nigeria's design system for government websites, published
at https://www.design.gov.ng. This skill holds its rules, tokens and component markup as they
stood on 7 December 2026. It is an unofficial helper, not an NITDA product.

The source docs are versioned and still changing (several pages are marked "to confirm"). When a
detail matters, open the component's `Source:` URL and check it before you rely on it.

## Files in this skill

- `references/tokens.md`: every colour, type, spacing, grid, radius, icon and motion token, with
  its CSS variable. Read it before writing any CSS.
- `references/components/<name>.md`: one file per component, with HTML and React markup,
  properties, when to use it, copywriting and accessibility. Read the file for each component you
  use; don't write NDS markup from memory.
- `references/content-and-brand.md`: principles, writing rules, Nigerian languages and naira, coat
  of arms and masthead rules, licence status.
- `scripts/nds_check.py`: a static checker for HTML, JSX/TSX, CSS and Vue files. Run it before you
  call any NDS page finished.

## Setup: pick one way to build

**HTML.** Teams host the files themselves (there is no public CDN). Add them once in `<head>`:
```html
<link rel="stylesheet" href="/assets/nds/nds.css">
<script src="/assets/nds/nds.js" defer></script>
```
The paths are the docs' examples of where your own copy lives. They are not a URL to load from
design.gov.ng (it returns 404 there). The docs say the `@nigerian-design-system/styles` package
holds the same tokens and CSS as the HTML version, so take the files from that package. Check the
package contents for the exact file names.

**React (18 or 19, including Next.js and Vite).**
```bash
npm install @nigerian-design-system/react @nigerian-design-system/styles
```
```tsx
import "@nigerian-design-system/styles";            // once, in the entry file, before your own CSS
import { Button } from "@nigerian-design-system/react";
<Button variant="primary">Continue</Button>
```
Props use the property names from each component file. Some components (combo box, input group,
search field, stepper) show only HTML on the docs site. For those, check the package's exports
before assuming a React component exists, and fall back to the HTML markup.

**WordPress.** The WordPress Kit (theme `nds`, plugin `nds-blocks`) is only for approved
government teams. Access is requested from NITDA. Don't install it or suggest scraping it for
anyone who isn't an approved team; it also adds the masthead and footer and runs `wp nds check`.

## Every page: the required shell

In this order, on every page:
```html
<body>
  <a class="nds-skip-link" href="#main">Skip to main content</a>
  <!-- optional: one site-wide banner (references/components/banner.md) -->
  <section class="nds-banner nds-banner--official" aria-label="Official website">…</section>
  <header class="nds-header" role="banner">…</header>   <!-- lockup, search, main nav -->
  <main id="main">…</main>
  <footer class="nds-footer" aria-label="Site footer">…</footer>
</body>
```
- The **official banner** ("An official website of the Federal Government of Nigeria") sits
  above the header on every page and can't be dismissed. Full markup: `components/banner.md`.
- The **header** carries the lockup (coat of arms plus organisation name) top left. Full markup:
  `components/header.md` and `components/lockup.md`.
- The **footer** says who runs the site, with contact details and policies: `components/footer.md`.

## The four rules every NDS site must pass

1. **Accessibility:** WCAG 2.2 Level AA. This is the floor, not the goal.
2. **Page weight:** each page under 700 KB, everything included.
3. **Speed:** essential content loads in 3 seconds on 3G.
4. **Masthead:** the official masthead at the top of every page.

## Hard rules

**Tokens**
- Use colour **roles** (`var(--nds-color-text-primary)` and so on) and never raw hex, rgb or hsl
  values, primitives or the brand scale. Raw values break dark mode and brand modes.
- Don't add colours, type styles or spacing values in a project. If nothing fits, choose the
  nearest token and tell the user; new tokens come from the NDS team.
- Type: Inter only, from the site's own servers (not Google Fonts). Pick a type style and never a
  pixel size. Body text uses `body-medium` (16px).
- Control outlines use `border-strong` or `border-dark` and never `border-default` or
  `border-subtle`. Status colour always comes with an icon and words.

**Components**
- Use the NDS component whenever one exists, with its markup and classes as documented. Don't
  restyle components or override their CSS. If one needs a change, that's a request to the NDS team.
- One primary button per page (or group). The button order on desktop is tertiary, secondary,
  primary, right-aligned. On mobile, stack them full width with primary on top, 12px apart.
- Buttons do things; links go places. Never use a button to navigate.
- Forms: one question per page where you can, a visible label on every field, hints in
  `form-field`, and an error summary at the top after a failed submit, linking to each field.
  Prefer enabled buttons plus error messages over disabled buttons.
- The "special" button is only for ReportGov in the masthead, never next to a submit button.

**Content** (detail in `references/content-and-brand.md`)
- Plain language, sentence case, one H1 (`headline-large`), headings in order with none skipped.
- Naira is written `₦5,000`: the ₦ sign and no space. Not `N5,000`, `NGN 5,000` or `₦ 5,000`.
  Use tabular figures in tables.
- Keep real Hausa, Yorùbá and Igbo letters and Yorùbá tone marks. Never fix the width of buttons,
  tabs or labels: translations run about a third longer.
- Left-align running text. Keep lines to 60–75 characters.

**Coat of arms** (protected by the Flags and Coat of Arms Act)
- Use only the approved NWDS artwork, never a copy from the internet. Never draw it, recolour
  it, stretch it, crop it, animate it, add effects to it or place it on a photo.
- Only Full colour in the masthead. Don't generate, trace or embed coat-of-arms artwork yourself:
  leave a clearly marked placeholder and tell the user to fetch the official files from
  https://www.design.gov.ng/foundations/coat-of-arms/.
- Don't build a site that poses as a real ministry or agency unless the user works for it or is
  building it for that body. For demos, use a clearly fictional organisation name.

## Choosing a component

| Need | Component |
|---|---|
| Start, submit, save, open a dialog | `button` |
| Go to another page or site | `link` |
| Where am I / go up a level | `breadcrumb` |
| Long page, scan and open sections | `accordion` (`tabs` for switching related panels) |
| Message about this page or form | `alert` |
| Time-bound message for the whole site | `banner` (site-wide) |
| Confirm an action that just happened | `toast` |
| Decision people must make now | `modal` (use sparingly) |
| Status, category or count label | `badge` |
| One self-contained item with summary | `card` |
| Headline numbers | `key-figures` |
| Tabular figures, fees, offices | `data-table` |
| Long list split into pages | `pagination` |
| Multi-page task progress | `stepper` |
| Short text answer | `text-input` (in `form-field`) |
| Long text answer | `textarea` |
| One question, several fields (names) | `input-group` |
| Date | `date-input` |
| Pick one, short list | `radio` |
| Pick one, medium list (state, LGA) | `select` |
| Pick one, long list, type to filter | `combo-box` |
| Pick several / confirm one | `checkbox` |
| Setting that saves immediately | `toggle` |
| Attach a file | `file-upload` |
| Search the site or a list | `search-field` |
| Errors after submit | `error-summary` |
| Contact details and hours | `contact-block` |
| Cookie consent | `cookie` |
| Language choice | `language-switcher` |
| Video | `video-embed` |
| Organisation identity | `lockup`, inside `header` |

Patterns on the docs site (not separate files here): FAQ, Meet the leadership, Office location.

## Workflow

1. **Building:** set up as above, then build the page shell, then read the component files you
   need and copy their markup or React usage. Style your own layout only with tokens.
2. **Reviewing an existing site:** run the checker, read the findings, then check by hand what a
   static scan can't see (see below).
3. **Before you say it's done:** run
   ```bash
   python3 <skill-dir>/scripts/nds_check.py <files or folders>
   ```
   Fix every `error`. Explain or fix every `warn`. The checker exits 1 when it finds errors.

What the checker can't prove, so state it as unverified unless you tested it: colour contrast in
both themes, keyboard paths and focus order, screen-reader output, zoom to 200% and reflow at
320px, real load time on 3G, and full page weight with images and fonts served (it only measures
files on disk). Use a real browser plus tools like axe or Lighthouse for those.

## Licence status (tell the user when it matters)

The npm packages are published as MIT by the `nwdsng` maintainer. The design.gov.ng terms page
is still a draft and says not to assume an open-source licence until one is published there.
The WordPress Kit is restricted to approved government teams. Coat-of-arms use is restricted to
government services. If the user plans a commercial or public product built on NDS, point out this
mismatch and suggest they confirm with NITDA.
