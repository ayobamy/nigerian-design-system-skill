# Modal
A panel over a dimmed page for one focused task: a decision people must make, or a notice they must see.

Source: https://www.design.gov.ng/components/modal/

## HTML
```html
<div class="nds-modal-host">
<div class="nds-modal-scrim" aria-hidden="true"></div>
<dialog    class="nds-modal nds-modal--dialog"    open     aria-labelledby="modal-demo-title"    aria-modal="true"  >
<div class="nds-modal__panel">
<header class="nds-modal__header">
<div class="nds-modal__title-row"><h2 class="nds-modal__title" id="modal-demo-title">Submit your application?</h2></div>
<button type="button" class="nds-modal__close" aria-label="Close">
<svg class="nds-modal__close-icon" width="20" height="20" focusable="false" aria-hidden="true">
<use href="#nds-icon-close"></use>
</svg>
</button>
</header>
<div class="nds-modal__body">
<div class="nds-modal__content">
<div class="nds-modal__slot">
<div class="nds-checkbox">
<input class="nds-checkbox__input" type="checkbox" id="modal-demo-confirm" name="modal-demo-confirm" value="1" />
<label class="nds-checkbox__label" for="modal-demo-confirm">
<span class="nds-checkbox__control" aria-hidden="true"></span>
<span class="nds-checkbox__text">I confirm the details are correct</span>
</label>
</div>
</div>
</div>
</div>
<footer class="nds-modal__footer">
<div class="nds-modal__footer-actions">
<button type="button" class="nds-button nds-button--tertiary nds-button--sm">Disagree</button>
<button type="button" class="nds-button nds-button--primary nds-button--sm">Agree</button>
</div>
</footer>
</div>
</dialog></div>
```
## React
```tsx
import { Modal } from "@nigerian-design-system/react";
  <Modal
  type="dialog"
  title="Submit your application?"
  showTitle={true}
  confirmLabel="Agree"
  showCancel={true}>
  {/* Your content */}</Modal>
```
## Modal Submit your application?
Check your details before you continue. You cannot change them after you submit.
| I confirm the details are correct Controls | Property | Control | What it does
| | Type |
Select an option
- Dialog
- Alert
| | Dialog asks for a decision. Alert gives a notice.
| | Screen |
Select an option
- Desktop
- Mobile
| | 414 wide on desktop, 300 on mobile
| | Title | | Names the modal. Shown in the header.
| | Show title | On Off | Off when the content speaks for itself.
| | Cancel button | On Off | Dialog only. Shows Cancel next to the main action.
Modal
Copy and paste
Wire with your theme or block — the Kit does not ship a modal block yet.
Use the native dialog ref with showModal(). Mark the page inert while open.
## Overview
A modal takes focus to show content worth leaving the page for. Use it sparingly and keep it short.
### Use a modal for
- A decision that needs an answer, such as confirming a submission
- A notice people must see, such as a changed deadline
- Short terms people must read before they continue
### Don’t use a modal for
- Feedback after an action, like “saved”. Use a toast
- Marketing, newsletter sign-ups or surveys
- Long forms, or content that needs scrolling
## Variants and states
Dialog and Alert types, with desktop and mobile widths.
## Submit your application?
Check your details before you continue. You cannot change them after you submit.
### I confirm the details are correct Dialog
A decision people must make. Confirm, and an optional Cancel, in the footer.
## Terms of service
By continuing you confirm that the information you gave is correct and complete. Giving false information is an offence under the law.
We use your details only to process this application and to contact you about it. We do not share them with other organisations unless the law requires it.
You can ask to see or correct your details at any time by contacting the office. Corrections take up to five working days.
Fees are not refundable once the application has been processed. Keep your receipt and reference number safe, because you will need them for any follow-up.
If you close this window now, nothing is saved and you will start again the next time you apply.
Read the full terms on the services page before you continue. If something is unclear, call the helpline or visit an office before you submit.
### Dialog · long content
The panel grows with its content. Scrolling isn’t designed yet, so keep it short.
## Application received
Your application has been received. We will send a confirmation to your email address.
### Alert
A notice people only need to know. A message and the dismiss button. No footer.
### Alert · title off
When the content speaks for itself, such as an image. Name it with aria-label.
## Submit your application?
Check your details before you continue. You cannot change them after you submit.
### I confirm the details are correct Mobile · Dialog
300 wide. The footer buttons fill the width.
### Mobile · Alert · title off
300 wide. The dismiss button stays on the right.
## Specifications
The properties of the nds-modal component. The same in HTML, WordPress and React.
| Modal properties | Property | Type | Possible values | Description
| | type | string |
- dialog default
- alert
| | Dialog asks for a decision and has footer buttons. Alert gives a notice.
| | title | string | any text | Names the modal. Shown in the header.
| | showTitle | boolean | true, false | Off when the content speaks for itself. Then give the modal an aria-label.
| | showCancel | boolean | true, false | Dialog only. Shows Cancel next to the main action.
| | confirmLabel | string | any text | The main action, for example Submit. Never OK.
| | onClose | function | — | Runs on the dismiss button, Escape and Cancel. Escape never confirms.
Use the native <dialog> element with showModal(). While the modal is open, mark the rest of the page inert.
### Tokens
| Modal tokens and contrast | Part | Token | Contrast on the page
| | Panel | surface/canvas · border/subtle · 1px · radius/100 | 414 wide on web, 300 on mobile
| | Title | text/primary · Title/medium | 17.63:1 on surface/canvas
| | Body text | text/secondary | 6.57:1 on surface/canvas
| | Spacing | spacing/200 · spacing/150 · spacing/100 · spacing/300 | Header, body and footer padding, and the gap between buttons
| | Focus ring | border/focus | 2.95:1, just under 3:1. The token needs darkening
| | Scrim (proposed) | Black at 50% | Not built yet. Needs a new overlay token
## Use cases
### Do
## Submit your application?
Check your details before you continue. You cannot change them after you submit.
I confirm the details are correct Name the choice: “Submit” and “Cancel”, not “OK” and “No”. Return focus to the button that opened the modal.
### Don’t
## Application received
Your application has been received. We will send a confirmation to your email address.
Don’t open a modal from a modal, or use one for marketing. One layer at a time, only for what matters now.
## Layout
Where the modal sits and how much room it takes.
Centred over a dimmed page
Uses a scrim. The rest of the page is inert while the modal is open.
414 wide on web, 300 on mobile
Height grows with content. Keep it short — scrolling is not designed yet.
Footer buttons on the right
On mobile they fill the width.
One at a time
Do not open a modal from a modal.
Keep it short
Long content belongs on a page, not in a modal.
## Copywriting
How to write the title, content and buttons.
The title asks or tells
“Submit your application?” or “Deadline changed”.
Name the action
“Submit” and “Cancel”, not “OK” and “No”.
Say what happens next
“You cannot change your details after you submit.”
Sentence case
“Reject request”, not “Reject Request”.
One message
One question or one notice per modal.
Say if a box must be ticked
If people must tick a box to continue, say so in the text.
| Modal copy examples | Write | Don’t write | Why
| | Submit your application? | Are you sure? | Says what will happen.
| | Submit | OK | Names the action.
| | Cancel | No | Clear about what it does.
| | Deadline changed | Important notice! | Plain words, no shouting.
| | Reject request | Reject Request | Sentence case.
## Accessibility
Focus moves in when the modal opens. The page behind is inert until it closes.
| Keyboard interaction for modals | Key | What it does
| | Tab | Moves focus to the next control inside the panel. Wrap at the end.
| | Shift + Tab | Moves focus to the previous control. Wrap at the start.
| | Enter or Space | Activates the focused button.
| | Escape | Closes the modal. Always cancels — never confirms.
- When the modal opens, focus moves inside. When it closes, focus returns to what opened it.
- While open, the page behind is inert: unreachable by keyboard, pointer, touch or screen readers.
- With a visible title, link it with aria-labelledby. With title off, use aria-label on the dialog.
- The dismiss control is a button with aria-label="Close". Every modal has one.
- Dialogs do not close when people click the scrim. Alerts may close from the scrim when nothing is lost.
- Every interactive control shows a visible focus ring. Never remove it.
