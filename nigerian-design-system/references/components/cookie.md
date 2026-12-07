# Cookie banner
Asks people to accept or reject non-essential cookies before anything is stored. By default it sits fixed at the bottom right without covering the task, and stays until people choose.

Source: https://www.design.gov.ng/components/cookie/

## HTML
```html
<section class="nds-cookie" aria-labelledby="cookie-title">
<div class="nds-cookie__frame">
<div class="nds-cookie__strip" aria-hidden="true">
</div>
<div class="nds-cookie__panel">
<div class="nds-cookie__inner">
<div class="nds-cookie__content">
<h2 class="nds-cookie__title" id="cookie-title">
We use cookies to improve this website
</h2>
<p class="nds-cookie__message">
<span class="nds-cookie__message-lead">
We’d like to use cookies to understand how people use this site and improve it. You can accept or reject them. Read our&nbsp;
</span>
<a class="nds-link nds-link--md" href="/privacy">
Privacy Policy
</a>
<span class="nds-cookie__message-tail">
.
</span>
</p>
</div>
<div class="nds-cookie__actions">
<button type="button" class="nds-button nds-button--secondary nds-button--md">
Accept
</button>
<button type="button" class="nds-button nds-button--tertiary nds-button--md">
Reject
</button>
</div>
</div>
</div>
</div></section>
```
## React
```tsx
import { CookieBanner } from "@nigerian-design-system/react";
  <CookieBanner
  privacyHref="/privacy"/>
```
## Cookie banner We use cookies to improve this website
We’d like to use cookies to understand how people use this site and improve it. You can accept or reject them. Read our Privacy Policy.
| Controls | Property | Control | What it does
| | Title | | One line that says what the banner is about
| | Message | | What is stored and why, with the Privacy Policy link
Cookie banner
HTML
Block
Usage
## Overview
Show the cookie banner once per visitor, the first time they arrive, until they make a choice. It asks for a choice, so Accept and Reject are always both there.
### Use a cookie banner for
- Asking permission to store non-essential cookies, like analytics
- Asking again after the cookie policy changes
- Asking again after people clear their choice
### Don’t use a cookie banner for
- A site that only uses strictly necessary cookies (link the policy from the footer)
- A change to the privacy policy or terms (use a banner)
- Feedback on an action (use a toast)
## Layouts
The same component on every screen. On desktop it sits at the bottom right (default) or the bottom left; on mobile it fills the width.
## We use cookies to improve this website
We’d like to use cookies to understand how people use this site and improve it. You can accept or reject them. Read our Privacy Policy.
### Desktop · bottom right (default)
360px wide, at the bottom right of the page. Use this unless something important already sits there.
## We use cookies to improve this website
We’d like to use cookies to understand how people use this site and improve it. You can accept or reject them. Read our Privacy Policy.
### Desktop · bottom left (option)
The same size and behaviour, at the bottom left. Use it when the bottom right holds a chat button, back-to-top or key actions.
## We use cookies to improve this website
We’d like to use cookies to understand how people use this site and improve it. You can accept or reject them. Read our Privacy Policy.
### Mobile
Fills the width between the 16px page margins, at the bottom.
## Specifications
The properties of the nds-cookie component. The same in HTML, WordPress and React.
| Cookie banner properties | Property | Type | Possible values | Description
| | title | string |
- any text
| | Optional. One line. Defaults to “We use cookies to improve this website”.
| | message | string |
- any text
| | Optional. Two or three sentences: what is stored and why. Defaults to the standard wording.
| | privacyHref | string |
- any URL
| | Required. Where the Privacy Policy link goes.
| | onAccept onReject | function |
- your handler
| | Required. Store the choice, then remove the banner. Only Accept allows non-essential cookies.
| | placement | enum |
- bottom-right (default)
- bottom-left
| | Fixed corner on the page. Default is bottom-right. Add nds-cookie--bottom-left for bottom-left. Docs demos centre the banner for viewing only.
In code, the banner is a labelled region: <section aria-labelledby="cookie-title">. Don’t use aria-modal and don’t trap focus. Accept and Reject are both <button type="button">, with the same weight. Put the banner early in the page, after the skip link. By default it is fixed to the bottom right; add nds-cookie--bottom-left for the bottom left. Docs demos centre it for viewing only — that centring is not part of the exported styles.
### Tokens
| Cookie banner tokens and contrast | Part | Token | Contrast on the page
| | Container | surface/canvas · border/subtle 1px (top, right, bottom) · radius/050 | Border is decorative
| | Strip (6px, top) | Naija Green (brand style, not a token yet) | 5.9:1
| | Title | Label/large · text/primary | 17.6:1
| | Message | Body/small · text/secondary | 6.6:1
| | Privacy Policy link | status/info/surface, always underlined (like nds-link) | 5.6:1
| | Accept · Reject | nds-button Secondary md · Tertiary md, 40px tall | See the Button page
| | Padding · gap | layout/card-padding 16px · spacing/150 12px between the buttons | —
## Use cases
### Do
## We use cookies to improve this website
We’d like to use cookies to understand how people use this site and improve it. You can accept or reject them. Read our Privacy Policy.
Offer Accept and Reject together, with a link to the policy.
### Don’t
## We use cookies to improve this website
Our site enables script (e.g. cookies) that reads and stores information. By using our website, you’re agreeing to our Privacy Policy.
Don’t treat using the site as consent, or use jargon like “script”. Only a click on Accept counts.
## Layout
Where the cookie banner sits and how it behaves.
Bottom right on desktop
360px wide, at the bottom right. Move it to the bottom left when that corner holds a chat button, back-to-top or key actions.
Bottom left on desktop
Same size and behaviour as bottom right. Add nds-cookie--bottom-left when the bottom right corner is already in use.
Full width on mobile
Fills the width between the 16px page margins, at the bottom.
Never over the task
Don’t hide the field, link or button someone is using, and don’t cover the page with an overlay.
Remember the choice
Store it, so the banner doesn’t come back on every page (proposed).
A way back
Add a “Cookie settings” link in the footer so people can change their choice (proposed).
## Copywriting
How to write the cookie banner. Say what you store and why, in plain words, and offer a real choice.
Say what and why
“We’d like to use cookies to understand how people use this site and improve it.”
Offer a real choice
“You can accept or reject them.” Both buttons are on the first layer.
No consent by use
Never say that using or scrolling the site means people agree.
Link the policy
“Read our Privacy Policy.” The link goes to the full policy.
Plain words
Say “cookies” and what they do, not “script that reads and writes information”.
Keep it short
A one-line title and two or three sentences.
### Examples
| Cookie banner copywriting examples | Write | Don’t write | Why
| | We’d like to use cookies to understand how people use this site | Our site enables script (e.g. cookies) that is able to read, store, and write information | Plain words.
| | You can accept or reject them | By using our website, you’re agreeing to the collection of data | Using the site isn’t consent.
| | Read our Privacy Policy | Click here | The link says where it goes.
| | Accept · Reject | OK · More options | Two clear, equal choices.
| | Reject | Not now | Says what happens.
## Accessibility
The banner has to be reachable without a mouse, and it must never trap anyone.
| Keyboard interaction for the cookie banner | Key | What it does
| | Tab | Moves to the Privacy Policy link, then Accept, then Reject, then on into the page.
| | Shift + Tab | Moves back.
| | Enter or Space | On a button, records the choice and closes the banner. Enter on the link opens the policy.
- It is a labelled region, not a modal: no aria-modal and no focus trap (WCAG 2.1.2).
- It never hides the field, link or button someone is using (WCAG 2.4.11).
- Focus doesn’t move when the banner appears. After a choice, it goes to the next sensible element (WCAG 2.4.3).
- Accept and Reject are real buttons with the same weight in code (WCAG 4.1.2).
- Title 17.6:1, message 6.6:1, link 5.6:1 and strip 5.9:1 on the banner (WCAG 1.4.3, 1.4.11).
