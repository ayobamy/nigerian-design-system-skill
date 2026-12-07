# Lockup
The coat of arms, or the organisation’s own logo, with the organisation’s name. It sits at the left of the header’s organisation bar, and at the top of the footer, and links to the home page.

Source: https://www.design.gov.ng/components/lockup/

## HTML
```html
<a class="nds-lockup nds-lockup--ministry nds-lockup--desktop" href="/" aria-label="Federal Ministry of Communications, Innovation and Digital Economy, home">
<img class="nds-lockup__coat-of-arms" src="/images/coat-of-arms.png" width="66" height="56" alt="">
<span class="nds-lockup__divider" aria-hidden="true">
</span>
<span class="nds-lockup__text">
<span class="nds-lockup__prefix">
Federal Ministry of
</span>
<span class="nds-lockup__name">
Communications, Innovation and Digital Economy
</span>
</span></a>
```
## React
```tsx
import { Lockup } from "@nigerian-design-system/react";
  <Lockup type="ministry" name="Interior" href="/" />
```
Added 16 November 2026 · New
## Overview
Every government site shows whose site it is in the same way: the coat of arms or the organisation’s logo, with its full name, at the top left of the header. Organisations don’t pick a type; their setup answers decide it.
### Use the lockup for
- The header’s organisation bar and the top of the footer
- Linking to the site’s home page
- Showing the organisation’s full official name
### Don’t use the lockup for
- The page body, heroes or cards
- A redrawn, recoloured or animated coat of arms
- Acronyms on their own, taglines or coloured words
## Types
One type per organisation, chosen by the WordPress setup answers. Shown at full size.
### Federal Ministry of Communications, Innovation and Digital Economy Ministry
Every federal ministry. Coat of arms, a divider, “FEDERAL MINISTRY OF” and the ministry’s name.
### Corporate Affairs Commission Agency
Agencies without their own logo. Coat of arms, a divider and the agency’s name.
### Logo with name
Agencies whose logo already includes their name. Coat of arms, a divider and the full logo, 44px high.
### Independent Corrupt Practices and Other Related Offences Commission Seal + name
Agencies whose seal or logo has no name. The seal (72px) and the name. No coat of arms.
### Government service
Approved list only, such as NIPOST. The logo alone, 56px high; the parent ministry is named in the banner above.
## Specifications
The properties of the lockup. The same in HTML, WordPress and React.
| Lockup properties | Property | Type | Possible values | Description
| | type | string |
- "ministry"
- "agency"
- "logo-with-name"
- "seal-name"
- "government-service"
| | Required. Comes from the WordPress setup answers, not picked per page.
| | name | string |
- any text
| | Required. The full official name, without “Federal Ministry of” for ministries.
| | logo | object |
- src
- alt
| | Logo with name, Seal + name and Government service only. The organisation’s official file.
| | size | string |
- "desktop"
- "mobile"
| | Set by the screen width. Mobile is 249px wide and the name wraps.
| | href | string |
- any URL
| | Optional. Defaults to "/", the site’s home page.
Typography is an approved exception: the lockup keeps the type from masthead v3 instead of Typography tokens. Colour, spacing and font family still use tokens.
### Tokens
| Lockup tokens and contrast | Part | Token | Contrast on the page
| | Name | text/primary · Inter Bold 22/23, −3% (mobile 17/19) · font-family | 17.6:1
| | Prefix | text/secondary · Inter Bold 10/12, capitals · font-family | 6.6:1
| | Divider | border/divider · 1px, 48px tall (36px mobile) | Decoration
| | Gaps | spacing/200 desktop · spacing/150 mobile · spacing/050 prefix to name | —
| | Coat of arms | Full colour version · 66×56 desktop, 47×40 mobile | —
| | Seal and logos | Seal 72px / 52px · logos 44px / 30px high (56px / 40px for Government service) | —
## Use cases
### Do
Federal Ministry of Communications, Innovation and Digital Economy Use the coat of arms component and write the name in full, in text/primary.
### Don’t
Federal Ministry of MCIDE: Driving digital growth Don’t colour the name, shorten it to an acronym or add a tagline.
## Layout
Where the lockup goes and how big it is.
Header and footer only
At the left of the header’s organisation bar, and at the top of the footer. Not in the page body, heroes or cards.
Always links home
The whole lockup is one link to the site’s home page.
Fixed sizes
Use the Desktop and Mobile sizes as they are. Never stretch or scale the parts separately.
Name wraps, never shrinks
The name wraps at 440px (520px for Seal + name). Mobile is 249px wide.
Official files only
Logos and seals come from the organisation’s own files, pasted as an image fill.
## Copywriting
How to write the organisation’s name.
The full official name
As the organisation writes it on official documents.
Leave out “Federal Ministry of”
The prefix adds it for ministries. Write “Interior”, not “Federal Ministry of Interior”.
No acronyms on their own
“Corporate Affairs Commission”, not “CAC”.
No taglines
The lockup names the organisation. Slogans go in the page content.
No coloured words
The name is text/primary. The prefix is text/secondary.
Real text, not an image
Type the name so it can be read, translated and zoomed. Only Logo with name uses an image.
### Examples
| Lockup name copy examples | Write | Don’t write | Why
| | Interior | Federal Ministry of Interior | The prefix already says “Federal Ministry of”.
| | Corporate Affairs Commission | CAC | People may not know the acronym.
| | Communications, Innovation and Digital Economy | MCIDE: Driving digital growth | No acronym or tagline.
| | Independent Corrupt Practices and Other Related Offences Commission | ICPC | Write the full name, even when it’s long. It wraps.
| | Nigerian Postal Service (as the logo) | NIPOST typed next to the logo | Government service uses the logo alone.
## Accessibility
The lockup is one link to the home page, named after the organisation.
| Keyboard interaction for the lockup | Key | What it does
| | Tab | Moves to the lockup link, the first link after the banner.
| | Enter | Follows the link to the home page.
- One link to the home page, named after the organisation, for example “Federal Ministry of Interior, home”.
- The coat of arms is decorative (alt=""), and so is the seal in Seal + name, because the name is already written next to them.
- For Logo with name and Government service, the name is only in the logo, so the logo’s alt text is the full official name, for example “Nigerian Postal Service”, not “NIPOST”.
- The name is real text: 17.6:1 for the name and 6.5:1 for the prefix.
- The coat of arms never spins, pulses or animates, including while the page loads.
