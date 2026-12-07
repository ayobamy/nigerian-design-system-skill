# Content, brand and governance

Summarised from design.gov.ng (Principles, Typography, Coat of arms, Terms, Accessibility),
read 7 December 2026.

## Seven principles

Foundations (ground every decision in these):
1. **Start with people.** Know who uses the service, what they need and what limits them before
   choosing technology.
2. **Make it for everyone.** Whatever their ability, age, literacy, language or device.
   WCAG 2.2 AA is the floor.

Enablers (use them as checks while building and reviewing):
3. **Build for low connectivity.** Slow networks, low-cost phones: essential content in 3 s on
   3G, pages under 700 KB.
4. **Keep it simple.** Plain language, clear layouts, one task per page.
5. **Create familiar experiences.** Shared patterns so every government site is recognisable.
   Consistent, not uniform.
6. **Secure by design.** `.gov.ng` domains, HTTPS, and only the data the service needs.
7. **Earn trust.** Be open about status, progress and how data is used, and act on feedback.

The components and patterns are required. Any deviation must be documented and reviewed. When two
principles conflict, say so, look for a way to meet both, and record which one won and why.

## Writing

- Plain words, no hype. Write "Start your application", not "Commence the application procedure".
- Sentence case everywhere. Overline is the only uppercase style.
- Front-load what changes for people. Say what and when.
- Button labels start with a verb and say what happens ("Send application", not "Submit" or "OK").
- Link text names the destination ("Read the notice", never "Click here").
- One H1 per page, then H2, H3, H4 in order without skipping a level. Headings are real heading
  elements, not bold text.
- Emphasis uses the `-emphasized` type styles: no italics, and no underline (underline means a link).
- Left-align running text; never centre or justify it. Lines of about 60–75 characters.
- No text inside images.

## Nigerian languages and naira

- Type the real letters: ɓ ɗ ƙ ƴ (Hausa), ẹ ọ ṣ (Yorùbá), ị ụ ṅ (Igbo). Never fake them with a
  full stop or apostrophe.
- Keep Yorùbá tone marks; they change the meaning.
- Translations can be about a third longer than English, so never fix the widths of buttons, tabs
  or labels.
- Write naira as `₦5,000` or `₦1,250.50`: the ₦ sign, no space, comma thousands. Use tabular
  figures in tables so amounts line up.
- Get a native speaker to check new translated content before it goes live.

## Accessibility baseline (beyond component docs)

- Text zooms to 200% with nothing cut off; text-spacing overrides don't break layout.
- Reflows to one column at 320px with no sideways scrolling.
- Tap targets are at least 24 × 24px, and 44 × 44px for main mobile actions (menu, close). At
  least 8px between targets.
- Reading order in the code matches the visual order at every screen size.
- Respect `prefers-reduced-motion`.
- The site works with only a keyboard and with screen readers. Every page has a skip link first.
- Publish an accessibility statement: the docs site has one at /accessibility/ that you can use
  as a model.

## Coat of arms

Protected by the Flags and Coat of Arms Act. These rules come before any design decision.

Approved versions: Full colour (default; the **only** version allowed in the masthead), Greyscale,
Mono black, Mono green, Reversed on green, and Reversed on dark. The Outline versions are a work in
progress and must not ship.

| Background | Use |
|---|---|
| White or light | Full colour |
| Naija Green | Reversed on green |
| Black or very dark | Reversed on dark |
| Photo, pattern or gradient | Full colour on a white panel; never straight on the image |
| One-colour print | Mono black, or Mono green with green ink |

- Clear space (proposed): a quarter of the arms' height on every side.
- Minimum height (proposed): 32px on screens; 40px in the mobile masthead and 56px on desktop;
  15mm in print. Never use it as a favicon or app icon.
- Set the height, not the width, so it never stretches.
- Alt text: "Coat of arms of Nigeria". When the arms share one home link with the organisation
  name (as in the lockup), use `alt=""` so the name isn't read twice.
- Never recolour, stretch, crop, rotate, outline, redraw, animate, add shadows, glows, gradients
  or reduced opacity, or use artwork from outside the NWDS library.
- In code, use inline SVG (`nds-coat-of-arms`), and PNG only where SVG isn't supported, such as
  email. The official files are linked from https://www.design.gov.ng/foundations/coat-of-arms/.
  Never generate or trace the artwork yourself.

## Licence and governance (as of 7 December 2026)

- npm `@nigerian-design-system/styles` (v1.2.0) and `@nigerian-design-system/react` (v1.1.0) are
  published as **MIT** by the `nwdsng` maintainer. The GitHub repositories they list were not
  public when this was written.
- The design.gov.ng **Terms page is a draft pending legal review**. It says "Licence to
  confirm. Do not assume an open-source licence until it is published here."
- WordPress Kit: for approved government teams only, and access can be withdrawn.
- Coat of arms: use is restricted to government services.
- New colours, type styles, spacing values or component changes go to the NDS team. They are never
  added locally in a project.
