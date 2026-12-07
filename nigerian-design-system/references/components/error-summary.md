# Error summary
Lists every error on the page after a submit fails, with a link to each field, so people can find and fix them.

Source: https://www.design.gov.ng/components/error-summary/

## HTML
```html
<div class="nds-error-summary" role="alert" tabindex="-1">
<div class="nds-error-summary__inner">
<div class="nds-error-summary__heading">
<span class="nds-error-summary__icon" aria-hidden="true">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="none" focusable="false" aria-hidden="true">
<path d="M10 5.5v5.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
<circle cx="10" cy="14.5" r="1" fill="currentColor"/>
</svg>
</span>
<h2 class="nds-error-summary__title">
There is a problem
</h2>
</div>
<ul class="nds-error-summary__list">
<li>
<a class="nds-error-summary__link" href="#first-name">
Enter your first name
</a>
</li>
<li>
<a class="nds-error-summary__link" href="#last-name">
Enter your last name
</a>
</li>
</ul>
</div></div>
```
## React
```tsx
import { ErrorSummary } from "@nigerian-design-system/react";
  <ErrorSummary
  title="There is a problem"
  errors={[{ href: "#first-name", text: "Enter your first name" }, { href: "#last-name", text: "Enter your last name" }]}/>
```
## Error summary There is a problem
- Enter your first name
- Enter your last name
| Controls | Property | Control | What it does
| | Title | | Keep “There is a problem”
| | Errors | | One link per error, with the same words as the field’s error
Error summary
HTML
WordPress
Usage
Usage
## Overview
Show the error summary just above the submit button when a submit fails and there is at least one error. It lists every error as a link to its field, in the same words as the error under the field.
### Use an error summary for
- Any submit that fails with at least one error
- One-question pages as well as long forms
- Errors found when the form is checked on the server
### Don’t use an error summary for
- Checking while people type (check on submit)
- Success messages (use an alert or a toast)
- Errors without a message under the field (show both)
## Examples
It looks the same for one error or many. Only the number of links changes.
## There is a problem
- Enter your first name
- Enter your last name
### Several errors
One link per error, in the same order as the fields.
## There is a problem
- Enter your first name
### One error
Still shown for a single error, so people always find it.
## Specifications
The properties of the error summary. The same in HTML and React.
| Error summary properties | Property | Type | Possible values | Description
| | title | string |
- There is a problem default
| | Optional. Defaults to “There is a problem”. Keep it.
| | errors | array | text + href | Required. One link per error, going to its field, in the same order as the fields.
The summary has role="alert" and tabindex="-1". After a failed submit, move focus to it and start the page <title> with “Error: ”. Each link targets the field’s id (for radios or checkboxes, the first option in the set).
### Tokens
| Error summary tokens and contrast | Part | Token | Contrast on the page
| | Container | surface/canvas · status/error/surface border, 2px (border/width/thick) | 4.9:1
| | Icon | 20px (size/icon/md) status/error/surface disc · icon/exclamation (text/white) at 12px (spacing/150) | 4.9:1 · exclamation 4.9:1
| | Title | Title/medium · text/primary | 17.6:1
| | Links | Body/small-emphasized · status/error/surface, underlined | 4.9:1
| | Padding | spacing/300 — 24px on every side | —
| | Gaps | spacing/200 16px (title block to links) · spacing/100 8px (icon to title) | —
| | Width | Fills the form column (560px in the component) | —
## Use cases
### Do
## There is a problem
- Enter your first name
- Enter your last name
List every error, in the same words as the error under the field.
### Don’t
## There is a problem
- Please correct the errors below
Don’t give a vague message. Each link names the field and how to fix it.
## Layout
Where the error summary goes and how it behaves.
Just above the submit button
Where people pressed it, after a submit fails.
Fills the form column
The same width as the fields.
Same order as the fields
Top to bottom, so people fix them in order.
Errors stay under the fields
Each link goes to the message under its field.
Remove it when the form is submitted with no errors.
## Copywriting
How to write the title and error links.
Keep the title
“There is a problem”.
Match the field error
Use the same words in the summary as under the field.
Name the field and the fix
“Enter your first name”.
Be calm
Not “Oops”, “Sorry”, “Please” or “Invalid”.
Don’t blame
“Date of birth must be in the past”, not “You entered an invalid date”.
Prefix the page title
When there are errors, start the page title with “Error: ”, for example “Error: Contact us”.
### Examples
| Error summary copywriting examples | Write | Don’t write | Why
| | Enter your first name | This field is required | Names the field and the fix.
| | Enter an email address in the correct format, like name@example.com | Invalid email | Says how to fix it.
| | Select how you want to be contacted | Please select an option | Says what to do.
| | Business name must be 120 characters or fewer | Too many characters | Gives the limit.
| | There is a problem | Oops! Something went wrong | Calm and plain.
## Accessibility
After a failed submit, focus moves to the summary, so people hear the errors first.
| Keyboard interaction for the error summary | Key | What it does
| | Tab | Moves through the error links in order.
| | Shift + Tab | Moves back.
| | Enter | Follows the link and moves focus to the field.
- Focus moves to the summary after a failed submit, and the page title starts with “Error: ” (WCAG 3.3.1, 2.4.2).
- role="alert" makes screen readers announce it (WCAG 4.1.3).
- Each link goes to its field and uses the same words as the field’s error (WCAG 2.4.4, 3.3.3).
- Errors use an icon, words, and a red border, never colour alone (WCAG 1.4.1).
- Title 17.6:1; links and border 4.9:1 (WCAG 1.4.3, 1.4.11).
