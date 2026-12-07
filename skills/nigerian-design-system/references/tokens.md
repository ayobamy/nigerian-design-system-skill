# NDS tokens

Every value comes from https://www.design.gov.ng/foundations/ (colour, typography, spacing),
read 7 December 2026. The CSS variable names were checked against the stylesheet design.gov.ng
itself ships. Hex values are the **Light** theme. Each colour role also has a Dark value, so use
the variable and never copy the hex into your code.

Token name → CSS variable: replace `/` with `-` and prefix `--nds-`.
`color/action/primary/default` → `var(--nds-color-action-primary-default)`.

## Colour roles (the only colours you use)

### Text
| Variable | Light | Use |
|---|---|---|
| `--nds-color-text-primary` | #171717 | Headings, body text, icons (17.6:1) |
| `--nds-color-text-secondary` | #5C5C5C | Descriptions, hints, supporting text |
| `--nds-color-text-muted` | #5C5C5C | Captions, timestamps, placeholders |
| `--nds-color-text-disabled` | #A3A3A3 | Text on disabled controls only |
| `--nds-color-text-white` | #FDFDFD | Text/icons on solid fills (primary button) |
| `--nds-color-text-link` | #007345 | Links |

### Surfaces
| Variable | Light | Use |
|---|---|---|
| `--nds-color-surface-canvas` | #FDFDFD | Page background |
| `--nds-color-surface-subtle` | #FAFAFA | Panels; hover/selected table rows |
| `--nds-color-surface-muted` | #F5F5F5 | Table header rows; alternating sections |
| `--nds-color-surface-container` | #EBEBEB | Containers needing an edge without a border |

### Borders
| Variable | Light | Use |
|---|---|---|
| `--nds-color-border-divider` | #EBEBEB | Lines inside components (decorative) |
| `--nds-color-border-subtle` | #EBEBEB | Disabled control outlines, quiet containers |
| `--nds-color-border-default` | #D1D1D1 | Outer edge of cards, tables, tiles (decorative, **not** for controls) |
| `--nds-color-border-strong` | #7B7B7B | Form field and control outlines (4.2:1) |
| `--nds-color-border-dark` | #292929 | High-contrast edges |
| `--nds-color-border-focus` | #008751 | Keyboard focus ring |

### Actions: `--nds-color-action-{primary|secondary|tertiary}-{state}`
States: `default`, `hover`, `pressed`, `disabled`, `text`, `border`, `subtle`.

| Role | default | hover | pressed | disabled | text | border | subtle |
|---|---|---|---|---|---|---|---|
| primary | #007345 | #005C37 | #00452A | #EBEBEB | #FDFDFD | #007345 | #E6F5EE |
| secondary | #292929 | #333333 | #1C1C1C | #EBEBEB | #FDFDFD | #333333 | #F5F5F5 |
| tertiary | #FAFAFA | #EBEBEB | #D1D1D1 | #EBEBEB | #1C1C1C | #EBEBEB | #F5F5F5 |

Use the component (`nds-button` and others) rather than these colours whenever one exists.

### Status: `--nds-color-status-{success|warning|info|error}-{surface|bg|border}`
| Status | surface (solid) | bg (panel) | border |
|---|---|---|---|
| success | #007345 | #E6F5EE | #99D5B8 |
| warning | #A16207 | #FFFBEB | #FEF08A |
| info | #235BE6 | #F4F7FE | #D5E1FA |
| error | #D32F2F | #FFF5F5 | #FDD8D8 |

Always pair a status colour with an icon **and** words. Put dark text on warning, never white.
Also present: `--nds-color-status-info-hover`, `--nds-color-status-info-pressed`.

### Brand scale: `--nds-color-brand-{50…950}`
Follows the site's brand mode (Naija Green by default; Naija Red or Naija Yellow). It is applied
through the action roles, so you rarely use it directly. Green values: 50 #E6F5EE, 100 #C2E7D5,
200 #99D5B9, 300 #6FBF98, 400 #3DA778, 500 #008751, 600 #007345, 700 #005C37, 800 #00452A,
900 #002F1B, 950 #001C10.

### Static (the same in every theme): `--nds-color-static-*`
`naija-green` #007345, `naija-red` #D32F2F, `naija-yellow` #CA8A04, `white` #FDFDFD, `black` #171717.
For brand moments and the coat of arms only, never for text. Naija Yellow needs dark text.

**Don't add colours in a project.** If nothing fits, the NDS team adds and contrast-checks it.

## Typography

Typeface: Inter (Regular 400, Medium 500, Semi Bold 600), served from your own servers, not
Google Fonts. Family: `var(--nds-typography-family-sans)`.

Each style exposes four variables:
`--nds-typography-{style}-{size|line-height|weight|letter-spacing}`, where `{style}` is the
style name in kebab case, for example `body-medium` or `label-medium-emphasized`. Sizes are rem
and switch per breakpoint automatically: pick the style, never a pixel size.

| Style | Mobile | Tablet | Desktop | Weight | Use |
|---|---|---|---|---|---|
| display-large | 36/44 | 60/68 | 72/80 | 600 | Campaign headlines (rare on services) |
| display-medium | 32/40 | 48/56 | 60/68 | 600 | |
| display-small | 28/36 | 40/48 | 48/56 | 600 | |
| headline-large | 26/32 | 36/44 | 40/48 | 600 | **Page title (H1)** |
| headline-medium | 24/32 | 30/36 | 32/40 | 600 | |
| headline-small | 22/28 | 26/32 | 28/36 | 600 | |
| title-large | 20/28 | 24/32 | 24/32 | 600 | Section heading (H2) |
| title-medium | 18/24 | 20/28 | 20/28 | 600 | Sub-section (H3), card titles |
| title-small | 18/24 | 18/24 | 18/24 | 600 | Small heading (H4) |
| body-large | 18/28 | | | 400 | Lead paragraph |
| body-medium | 16/24 | | | 400 | **Default body text** |
| body-small | 14/20 | | | 400 | Hints, table cells, metadata |
| label-large / medium / small | 16/20 · 14/20 · 12/16 | | | 500 | Buttons, form labels, tabs, nav |
| utility-caption | 12/16 | | | 400 | Captions, timestamps |
| utility-overline | 12/16 | | | 600 | Category label above a heading (the only uppercase style) |

Variants with the same sizes as their base style: `title-{large|medium|small}-regular` (400),
`body-{large|medium|small}-emphasized` (500), `label-{large|medium|small}-regular` (400),
`label-{large|medium|small}-emphasized` (600). Use the `-emphasized` styles for emphasis;
don't use italics or underline (underline means a link).

## Spacing (fixed on every device): `--nds-spacing-*`
| Variable | px | Use |
|---|---|---|
| `0` | 0 | Resets |
| `025` | 2 | Optical nudges only |
| `050` | 4 | Icon to label |
| `075` | 6 | Optical padding only |
| `100` | 8 | Small gaps; **minimum space between tap targets** |
| `150` | 12 | Control padding, list row gaps, gap between buttons |
| `200` | 16 | Default component padding and gap |
| `250` | 20 | Comfortable control padding |
| `300` | 24 | Card internals, stacked fields |
| `400` | 32 | Groups inside a component |
| `500` | 40 | Large separation inside a component |
| `600` | 48 | Feature blocks in a section |
| `800` | 64 | Large feature spacing |
| `1000` | 80 | Hero and campaign separation |

Most layouts need only 8, 16, 24 and 32.

## Layout (responsive): `--nds-layout-*`
| Variable | Mobile | Tablet | Desktop |
|---|---|---|---|
| `section-gap` | 48 | 64 | 96 |
| `block-gap` | 24 | 32 | 48 |
| `card-padding` | 16 | 24 | 24 |
| `nav-height` | 56 | 64 | 72 |

## Grid and breakpoints
| | Mobile 0–767 | Tablet 768–1279 | Desktop ≥1280 |
|---|---|---|---|
| `--nds-grid-columns` | 4 | 8 | 12 |
| `--nds-grid-gutter` | 16px | 24px | 24px |
| `--nds-grid-margin` | 16px | 32px | 64px |

`--nds-grid-container-max`: 1200px, centred. `--nds-breakpoint-tablet`: 768px,
`--nds-breakpoint-desktop`: 1280px. CSS custom properties don't work inside media queries, so
write the numbers there: `@media (min-width: 768px)` and `@media (min-width: 1280px)`.
Design mobile-first at 375px (low-cost Android phones).

## Radius, borders, icons, motion
- `--nds-radius-025` 2px (panels inside a card) · `-050` 4px (cards, tables, tiles, tags) ·
  `-100` 8px (controls, media) · `-200` 16px (large containers)
- `--nds-border-width-thin` 1px (default) · `--nds-border-width-thick` 2px (emphasis)
- `--nds-size-icon-sm` 16px (next to 14px text) · `--nds-size-icon-md` 20px (next to 16px text, default)
- `--nds-motion-duration-fast` 120ms · `-normal` 200ms · `-slow` 320ms. Respect
  `prefers-reduced-motion`.

## Icons
Phosphor 2.1.1, Fill weight by default, from the NDS SVG sprite: `<svg aria-hidden="true"
focusable="false"><use href="#nds-icon-NAME"></use></svg>`. Names: search, menu, close, caret,
arrow-right, external-link, plus-small, minus-small, check, info, success, warning, error,
spinner, phone, mail, map-pin, clock, calendar, file, download, copy, globe, shield-check, sun,
moon, social-facebook, social-instagram, social-linkedin, social-x, social-youtube.
Icons support words and never replace them, except search, menu, close and phone, and those need
an accessible name.
