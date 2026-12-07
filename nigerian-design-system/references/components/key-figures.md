# Key figures
A row of numbers with short labels that shows results at a glance.

Source: https://www.design.gov.ng/components/key-figures/

## HTML
```html
<div class="nds-key-figures" data-count-up="true">
<ul class="nds-key-figures__list">
<li class="nds-key-figures__item">
<span class="nds-sr-only">30,000 fellows trained in phase 1, from December 2023</span>
<p class="nds-key-figures__value nds-key-figures__value--display" aria-hidden="true">30,000</p>
<p class="nds-key-figures__label" aria-hidden="true">fellows trained in phase 1, from December 2023</p>
</li>
<li class="nds-key-figures__item">
<span class="nds-sr-only">270,000 places in phase 2, across three cohorts</span>
<p class="nds-key-figures__value nds-key-figures__value--display" aria-hidden="true">270,000</p>
<p class="nds-key-figures__label" aria-hidden="true">places in phase 2, across three cohorts</p>
</li>
<li class="nds-key-figures__item">
<span class="nds-sr-only">36 states plus the FCT. states where training runs</span>
<p class="nds-key-figures__value nds-key-figures__value--display" aria-hidden="true">36 + FCT</p>
<p class="nds-key-figures__label" aria-hidden="true">states where training runs</p>
</li>
</ul>
<p class="nds-key-figures__source">Source: 3MTT programme website, November 2026.</p></div>
```
## React
```tsx
import { KeyFigures } from "@nigerian-design-system/react";
  <KeyFigures
  divider={true}
  align="center"
  source="Source: 3MTT programme website, November 2026."
  countUp={true}
  items={[/* value, label, fullValue */]}/>
```
## Overview
Use key figures to surface a few headline numbers people can scan quickly — programme results, service reach or impact. Keep labels plain and cite the source.
### Use key figures for
- Impact on a landing or about page, such as people served or places covered
- Programme outcomes with a clear source and date
- Three headline numbers, or four on mobile when the extra figure matters
### Don’t use key figures for
- Long explanations (use body copy or a table)
- Vanity metrics with no source
- More than four figures in one row
## Variants and states
Desktop row, mobile stack, center or left alignment, and dividers on or off.
- 30,000 fellows trained in phase 1, from December 2023
30,000
fellows trained in phase 1, from December 2023
- 270,000 places in phase 2, across three cohorts
270,000
places in phase 2, across three cohorts
- 36 states plus the FCT. states where training runs
36 + FCT
states where training runs
Source: 3MTT programme website, November 2026.
### Desktop · Divider on · Center
Default. Three figures in a row with vertical dividers and a source line.
- 30,000 fellows trained in phase 1, from December 2023
30,000
fellows trained in phase 1, from December 2023
- 270,000 places in phase 2, across three cohorts
270,000
places in phase 2, across three cohorts
- 36 states plus the FCT. states where training runs
36 + FCT
states where training runs
Source: 3MTT programme website, November 2026.
### Desktop · Divider off · Center
No lines between figures. Use inside cards or when dividers add noise.
- 30,000 fellows trained in phase 1, from December 2023
30,000
fellows trained in phase 1, from December 2023
- 270,000 places in phase 2, across three cohorts
270,000
places in phase 2, across three cohorts
- 36 states plus the FCT. states where training runs
36 + FCT
states where training runs
Source: 3MTT programme website, November 2026.
### Desktop · Divider on · Left
Left-aligned row with vertical dividers.
- 30,000 fellows trained in phase 1, from December 2023
30,000
fellows trained in phase 1, from December 2023
- 270,000 places in phase 2, across three cohorts
270,000
places in phase 2, across three cohorts
- 36 states plus the FCT. states where training runs
36 + FCT
states where training runs
Source: 3MTT programme website, November 2026.
### Desktop · Divider off · Left
Left-aligned without dividers, for compact cards.
- 30,000 fellows trained in phase 1, from December 2023
30,000
fellows trained in phase 1, from December 2023
- 270,000 places in phase 2, across three cohorts
270,000
places in phase 2, across three cohorts
- 36 states plus the FCT. states where training runs
36 + FCT
states where training runs
- 12 tech skills in phase 1
12
tech skills in phase 1
Source: 3MTT programme website, November 2026.
### Mobile · Divider on
Four figures stack. Horizontal dividers between items.
- 30,000 fellows trained in phase 1, from December 2023
30,000
fellows trained in phase 1, from December 2023
- 270,000 places in phase 2, across three cohorts
270,000
places in phase 2, across three cohorts
- 36 states plus the FCT. states where training runs
36 + FCT
states where training runs
- 12 tech skills in phase 1
12
tech skills in phase 1
Source: 3MTT programme website, November 2026.
### Mobile · Divider off · Left
Stacked layout, left-aligned, no dividers.
## Specifications
The properties of the nds-key-figures component. The same in HTML, WordPress and React.
| Key figures properties | Property | Type | Possible values | Description
| | align | string |
- center default
- left
| | Center on full-width sections. Left inside cards or left-aligned sections.
| | divider | boolean |
- true default
- false
| | Lines between figures. Off inside cards.
| | source | string | any text | Where the figures come from, and the date. Shown under the row.
| | countUp | boolean |
- true default
- false
| | Animates numeric values once when the row enters the viewport. Off with reduced motion.
| | items | array | value, label, optional fullValue | One list item per figure. Use fullValue when the display value is abbreviated.
In code, key figures are a <ul> with one <li> per figure. The page section gives the heading, padding and background. Screen readers read the full phrase from .nds-sr-only; display values use aria-hidden="true".
### Tokens
| Key figures tokens and contrast | Part | Token | Contrast on the page
| | Figure value | text/primary · Headline/large | 17.6:1
| | Label | text/muted · Body/medium | 6.6:1
| | Source | text/secondary · Body/small | 6.6:1
| | Spacing | spacing/300 between row and source · spacing/100 between value and label | Item padding uses spacing/300 on desktop
| | Dividers | border/divider · 1px | Decorative separation between figures
## Use cases
### Do
- 1.2 trillion naira. invested in broadband since 2023
₦1.2T
invested in broadband since 2023
- 98% of schools connected in phase 1
98%
of schools connected in phase 1
- 1,748 IT centres established
1,748
IT centres established
Source: Federal Ministry of Communications, Innovation and Digital Economy, November 2026.
Give exact figures with a unit, say what each one counts, and add a source with a date.
### Don’t
- 1.2 Investment
1.2
Investment
- Over 1,000 Centres
Over 1,000
Centres
- 100% Target coverage by 2030
100%
Target coverage by 2030
Don’t drop units, use rounded numbers with no context, or show targets as if they were results.
## Layout
How the row sits in a section and how much room each figure takes.
Three on desktop, up to four on mobile
Figures sit in a row from 768px. On smaller screens they stack. Use four only when the extra figure matters.
Center on the page
Default alignment for full-width impact sections. Switch to left inside cards or left-aligned copy.
Dividers between figures
Vertical on desktop, horizontal on mobile. Turn dividers off inside cards or dense layouts.
Source under the row
Name where the numbers come from and when they were published.
The section owns the heading
This component is the figure row only. Padding, background and section titles live on the parent section.
## Copywriting
How to write numbers, labels and sources.
Exact figures
“1,748”, not “over 1,700”.
Always show the unit
In the number or the label: “₦1.2T”, “98%”.
Say what it counts
“IT centres established”, in a few words.
Give a source and date
“Source: 3MTT programme website, November 2026.”
Results, not targets
Don’t show a target as if it were a result.
Sentence case
“People trained”, not “People Trained”.
### Examples
| Key figures copy examples | Write | Don’t write | Why
| | 30,000 | 30K+ | Exact, no guessing.
| | ₦1.2 trillion | 1.2 | Shows the unit.
| | fellows trained in phase 1 | Fellows | Says what it counts.
| | 36 + FCT | 37 | Clear about what’s included.
| | Source: 3MTT, November 2026 | No source | People can check it.
## Accessibility
Everyone gets the final value, whether or not they see the count.
| Keyboard interaction for key figures | Key | What it does
| | Tab | Key figures are not interactive. No focus stop, no tabindex. Tab moves on to the next link or control.
- The figures are a list (`<ul>`), one `<li>` per figure, with the number and label together.
- Each number exists twice: a hidden copy with the final value, and the animated copy with `aria-hidden="true"`.
- There is no `aria-live`, `role="status"` or `role="timer"`. The count would be read out digit by digit.
- Short values have a full hidden version: “36 + FCT” is read as “36 states plus the FCT”.
- The count runs once, takes under 5 seconds and respects `prefers-reduced-motion` (WCAG 2.2.2, 2.3.3).
- Number 17.6:1 and label 6.6:1 on surface/canvas. Dividers are decorative CSS borders.
- At 200% and 400% zoom the desktop row switches to the mobile stack. Nothing is cut off.
- If the tab is hidden mid-count, the final value shows at once.
