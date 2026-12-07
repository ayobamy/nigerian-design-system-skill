# Stepper
Use a stepper when a task is split over several pages, so people can see how many steps there are and how far they’ve got.

Source: https://www.design.gov.ng/components/stepper/

## HTML
```html
<ol class="nds-stepper nds-stepper--inline" aria-label="Progress">
<li class="nds-stepper__step nds-stepper__step--complete">
<span class="nds-sr-only">
Completed:
</span>
<span class="nds-stepper__marker" aria-hidden="true">
<svg class="nds-stepper__icon" focusable="false">
<use href="#nds-icon-check">
</use>
</svg>
</span>
<span class="nds-stepper__label">
Check the name
</span>
</li>
<li class="nds-stepper__step nds-stepper__step--current" aria-current="step">
<span class="nds-stepper__marker" aria-hidden="true">
<span class="nds-stepper__number">
2
</span>
</span>
<span class="nds-stepper__label">
Fill in the form
</span>
</li>
<li class="nds-stepper__step nds-stepper__step--upcoming">
<span class="nds-stepper__marker" aria-hidden="true">
<span class="nds-stepper__number">
3
</span>
</span>
<span class="nds-stepper__label">
Pay the fee
</span>
</li>
<li class="nds-stepper__step nds-stepper__step--upcoming">
<span class="nds-stepper__marker" aria-hidden="true">
<span class="nds-stepper__number">
4
</span>
</span>
<span class="nds-stepper__label">
Get your certificate
</span>
</li></ol>
```
Added 23 Nov 2026 · New
## Overview
Use a stepper when a task is split over several pages, so people can see how many steps there are and how far they’ve got. Without a current step, it explains a short process as numbered steps.
### Use a stepper for
- A task split over 3 to 5 pages, like setting up a site
- Showing where someone is, and what’s left
- A short “How it works” explainer
### Don’t use a stepper for
- A one-page form (there are no steps to show)
- More than 5 steps (group them or split the task)
- Moving between unrelated pages (use tabs or links)
## Variants
Four layouts. Inline and Compact show progress; Stacked (explainers only) and Vertical add a description to each step. Any step can show an error.
- Completed: Check the name
- 2Fill in the form
- 3Pay the fee
### Inline · progress
For a flow on desktop. Keep labels to 1–3 words.
- Completed: Verify key
- There’s a problem: Your organisation
- 3Finish
### Step with a problem
Set the step’s State to Error when its page has an error, so people can see where the problem is.
- 1Check the nameSearch the register to see if the name is free.
- 2Fill in the formAdd owners, directors and your address.
- 3Pay the feePay online with a card or bank transfer.
- 4Get your certificateDownload it as soon as it’s approved.
### Stacked · explainer
For a “How it works” section on desktop: title and description under each number.
- Completed: Check the nameSearch the register to see if the name is free.
- 2Fill in the formAdd owners, directors and your address.
- 3Pay the feePay online with a card or bank transfer.
- 4Get your certificateDownload it as soon as it’s approved.
### Vertical · progress
Shows progress with a short description under each step.
- 1Check the nameSearch the register to see if the name is free.
- 2Fill in the formAdd owners, directors and your address.
- 3Pay the feePay online with a card or bank transfer.
### Vertical · explainer
How to apply: no progress states, only numbered steps.
Step 2 of 4
Fill in the form
### Compact
Progress on mobile: “Step 2 of 4” with a bar.
## Specifications
The properties of the stepper. The same in HTML, WordPress and React.
| Stepper properties | Property | Type | Possible values | Description
| | layout | string |
- inline
- stacked
- vertical
- compact
| | How the steps are laid out. Use compact for progress on mobile.
| | steps | array |
- 3 to 5 items
| | Each step has a label and, for stacked and vertical, an optional description.
| | currentStep | number |
- 1–5, or empty
| | The step people are on. Earlier steps show as done. Leave empty for an explainer.
| | label | string |
- any text
| | Names the list for screen readers, like “Progress” or “How it works”.
In code, the stepper is an <ol>. In a flow, the current step has aria-current="step", done steps start with hidden text “Completed:” and a step with an error starts with “There’s a problem:”. Steps are not links: people move with Continue and Back.
### Tokens
| Stepper tokens and contrast | Part | Token | Contrast on the page
| | Done marker | action/primary/default fill · icon/Check in text/white | Meets 3:1 against the page
| | Current marker | action/primary/border, 2px (border/width/thick) · number in text/primary | Meets 3:1 against the page
| | Upcoming marker | border/strong, 2px · number and label in text/secondary | 6.6:1
| | Labels | Label/medium (Inline), Label/medium-emphasized for the current step · Title/small (Stacked, Vertical) · Body/medium for descriptions | 17.6:1
| | Connector | action/primary/border when done, border/default otherwise · 2px | Decorative
| | Spacing | 12px between inline steps · 16px from marker to text · 8px between title and description | —
## Use cases
### Do
Step 2 of 3
Your organisation
On small screens, use Compact: it says which step people are on and how far they’ve got in one line.
### Don’t
- Completed: Verify key
- 2Your organisation
- 3Finish
Don’t squeeze the Inline layout onto a small screen. Labels get cut off and the steps stop making sense.
## Layout
Where the stepper sits on a page.
Above the page heading
In a flow, put it under the header and above the H1 of every step.
Same place on every step
So people see it change as they move through the task.
Compact on mobile
Switch Inline to Compact below 768px. Stacked switches to Vertical.
Explainers fill the content width
Stacked columns share the width equally.
No more than 5 steps
Group related questions into one step, or split the task.
## Copywriting
How to write step labels and descriptions.
Name the step, not the action
“Your organisation”, not “Enter details”.
Match the page heading
The step label and the H1 of that page use the same words.
1–3 words in Inline
Longer labels belong in Stacked or Vertical.
Sentence case
“Choose a template”, not “Choose A Template”.
Descriptions say what happens
One sentence, in explainers only.
Say where people are
Compact reads “Step 2 of 4”.
### Examples
| Stepper copywriting examples | Write | Don’t write | Why
| | Your organisation | Step 2 | Says what the step is.
| | Verify key | Enter Your License Key Here | Short, sentence case.
| | Check the name | Name availability verification | Plain words.
| | Step 2 of 4 | 2/4 | Easier to read and hear.
| | Get your certificate | Completion | Specific.
## Accessibility
People must know how many steps there are, which one they’re on and which are done, without relying on colour.
| Keyboard interaction for the stepper | Key | What it does
| | Tab | The stepper has no controls of its own. Tab moves on to the form on the page.
| | Shift + Tab | Moves back.
| | Enter or Space | Not used. People move between steps with the Continue and Back buttons.
- The steps are an ordered list, so screen readers announce how many there are (WCAG 1.3.1).
- The current step has <code>aria-current="step"</code> (WCAG 4.1.2).
- Done steps say “Completed” in hidden text, not only with a check icon (WCAG 1.1.1, 1.4.1).
- The page title also names the step: “Your organisation – Step 2 of 3” (WCAG 2.4.2).
- Markers and connectors meet 3:1 against the page (WCAG 1.4.11).
- A step with an error says “There’s a problem” in hidden text, not only with the red icon (WCAG 1.4.1).
