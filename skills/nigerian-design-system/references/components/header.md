# Header
The header names the organisation and links to the main sections of its site. Keep it consistent across pages so people can find their way around. Search and the ReportGov link are optional.

Source: https://www.design.gov.ng/components/header/

## HTML
```html
<header class="nds-header nds-header--desktop" role="banner">
<div class="nds-header__inner">
<div class="nds-header__identity-row">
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
</span>
</a>
<div class="nds-header__search">
<form class="nds-text-input nds-text-input--search" role="search" action="/search" method="get">
<label class="nds-text-input__label nds-sr-only" for="header-site-search">
Search website
</label>
<div class="nds-text-input__control-wrap">
<input class="nds-text-input__control" type="search" id="header-site-search" name="q" placeholder="Search website" />
<button type="submit" class="nds-text-input__search-action" aria-label="Search">
<svg class="nds-text-input__search-icon" aria-hidden="true" focusable="false">
<use href="#nds-icon-search">
</use>
</svg>
</button>
</div>
</form>
</div>
</div>
<div class="nds-header__divider" aria-hidden="true">
</div>
<div class="nds-header__nav-row">
<nav class="nds-primary-nav" aria-label="Main">
<ul class="nds-primary-nav__list nds-primary-nav__list--desktop">
<li class="nds-primary-nav__item">
<a class="nds-primary-nav__link nds-primary-nav__link--current" href="/" aria-current="page">
Home
</a>
</li>
<li class="nds-primary-nav__item">
<a class="nds-primary-nav__link" href="/services">
Services
</a>
</li>
<li class="nds-primary-nav__item">
<a class="nds-primary-nav__link" href="/contact">
Contact
</a>
</li>
</ul>
</nav>
<a class="nds-button nds-button--special nds-button--sm" href="https://reportgov.ng/">
ReportGov
</a>
</div>
<div class="nds-header__divider" aria-hidden="true">
</div>
</div>
<div class="nds-header__brand-rule" aria-hidden="true">
</div></header>
```
## React
```tsx
<Header
  device="desktop"
  organisation={{ type: "ministry", name: "Communications, Innovation and Digital Economy", href: "/" }}
  navigationItems={[
  { label: "Home", href: "/", current: true },
  { label: "Services", href: "/services" },
  { label: "Contact", href: "/contact" },
  ]}
  showSearch
  showReportGov/>
```
Added 18 November 2026 · New
## Overview
### Use the header for
- Every page of every government site
- Showing whose site it is, linking to the home page
- Linking to the main sections of the site and offering site-wide search when available
### Don’t use the header for
- Banners, adverts, social links or sign-in
- A second menu, or moving around inside one page
- Site-specific colours, images or fonts
## Examples
Desktop examples are shown at 50%. Use the same header on every page of a site.
### Federal Ministry of Communications, Innovation and Digital Economy Search website ReportGov Desktop · with search
The lockup and search field share the identity row. Below them, ReportGov sits beside the main menu.
### Federal Ministry of Communications, Innovation and Digital Economy ReportGov Desktop · without search
Use this layout when the site does not offer search. Keep the lockup and primary navigation in their usual positions.
### Federal Ministry of Communications, Innovation and Digital Economy Mobile
The lockup sits above the Menu button. The search button is beside the navigation. This example omits the optional ReportGov link.
### Loading
Skeleton blocks replace the name, search, menu and ReportGov at the same height. The coat of arms stays and never animates.
## Primary navigation
The main menu links to the site’s top-level sections. These examples illustrate open menu states; the HTML template supplies the markup, not the interaction.
### Sub-menu · List
A simple list of links under a section button. Use it when link labels are enough to explain the destinations.
### Sub-menu · Rich
Add a short heading above related links. This design example groups destinations such as Passports and Visas under “Identity and travel”.
### More
If you implement an overflow menu, keep the remaining links in their original order under More. The core template does not move items automatically.
Menu Identity and travel
- Passports
- Visas and permits
- Citizenship
Civil registration
- Marriage registration
- Birth certificates
Help with an application
- Track an application
- Fees and payments
### Mobile menu · drill-down
A full-page overlay. Tapping a section replaces the list with its links and a “← Section” back row. Use for Rich sub-menus and long lists.
- Menu Home
- About us
- Passports
- Visas and permits
- Citizenship
- Marriage registration
- Publications
- Contact
### Mobile menu · dropdown
The section’s links open in place, indented under it. Use for short lists with no groups. Pick one style per site.
Keep the top level short
Five to seven items is a guide, not a minimum. A small site may only need Home, Services and Contact. If important tasks disappear behind More, review the top-level sections.
Home first, Contact last
The sections people use most come next. Keep the same order on every page.
One level of sub-menus
A sub-menu never has its own sub-menu. In More, an item with a sub-menu becomes a link to its section page.
Open on click, not hover
Use a button to open each sub-menu. Support click, tap, Enter and Space. Let Escape close the panel and return focus to its button.
Mark the current page
Use the current-link style and aria-current=“page” only on the link to the page being viewed. The underline distinguishes it without relying on colour alone.
## Specifications
These are the core design options. See For developers for how each platform renders the header.
| Header properties | Core property | Type or allowed values | Default | Description | Next React kit (unreleased)
| | device | desktop · mobile | desktop | Desktop shows inline navigation. Mobile uses a menu trigger and full-width rows. | device: "desktop" | "mobile"
| | organisation | object | — | Required. Composed lockup markup (see Lockup) linking to the site home page. | organisation: HeaderOrganisation. Supply type and name; href defaults to /. A custom lockup slot takes precedence.
| | search | boolean | true | Optional. Desktop: search field in the identity row. Mobile: 44px search button in the nav row. | Pass showSearch for the default desktop field or mobile search button.
| | showReportGov | boolean | true | Optional. When true, shows the red ReportGov special button at the end of the nav row. | Pass showReportGov for the default link, or supply custom JSX with reportGov.
| | navigation | array | — | Required. Top-level sections. Each item has a label, href and optional subMenu. | Pass navigationItems directly to Header. A navigation slot or trusted navigationHtml overrides the items.
| | subMenu | list · rich | — | Per navigation item. List is a simple link list. Rich adds a short heading above the links. | Set subMenu on a navigation item, with type and links. Mobile flattens sub-links into the menu.
| | mobileMenu | drill-down · dropdown | drill-down | Mobile only. Drill-down pushes a full-screen panel per section. Dropdown opens sections in place. | mobileMenu: "drill-down" | "dropdown" on Header
| | state | default · loading | default | Loading shows skeleton placeholders and aria-busy on the banner. | loading: boolean. For skeletons, also supply placeholder content in the slots.
The masthead is a <header role="banner">. Its navigation row contains <nav aria-label="Main">, followed by the optional ReportGov link and any navigation tools, such as the mobile search button. The specification calls for a 44px search button; the current stylesheet uses --nds-spacing-500 (40px).
### Tokens
| Header tokens and contrast | Part | Token | Contrast
| | Background | surface/canvas | —
| | Site name and menu items | Label/large · text/primary · items 48px tall | 17.6:1
| | Current section | action/primary/default text and a 4px bar | 5.8:1
| | Dividers | border/subtle · border/width/thin | Decoration
| | Brand rule | Present in the HTML template; hidden by the current core stylesheet | —
| | Side margins | grid/margin — set by the site layout, not the header CSS | —
| | ReportGov | nds-button Special · text/white on static/naija-red | 4.9:1
## Use cases
### Do
Federal Ministry of Communications, Innovation and Digital Economy Search website ReportGov Put the organisation lockup first and the main navigation beneath it. Keep that order across pages.
### Don’t
Federal Ministry of Communications, Innovation and Digital Economy Search website ReportGov Don’t replace the header colours or add a background image behind the lockup and navigation.
## Layout
Where the header goes and what it holds.
One masthead per page
Put the identity row first and the navigation row beneath it. The template retains a decorative rule after both rows, but the current stylesheet hides it.
Identity top left
The lockup always links to the home page. Never redraw it or change its colours.
ReportGov beside the menu
When included, put ReportGov after the primary navigation in the same row. Keep it outside the menu list on desktop and mobile.
Keep notices separate
Place service alerts in the page outside the masthead.
One at a time on mobile
Opening the menu closes search, and opening search closes the menu.
## Copywriting
How to name the menu items and buttons.
1 to 3 words
In the words people use: “Passports”, not “Immigration Services Directorate”.
Match the page
Each item has the same name as the heading of the page it opens.
Sentence case
“News and media”, not “NEWS AND MEDIA”.
Say what’s there
Avoid “Miscellaneous”, “Other”, “Resources” and “Click here”.
Put the state in words
The mobile button says “Menu” when closed and “Close” when open.
Name the home link
The lockup link names the organisation, for example “Federal Ministry of Interior – home”.
### Examples
| Header copywriting examples | Write | Don’t write | Why
| | Passports | Immigration Services Directorate | The words people use, not the organisation chart.
| | News and media | NEWS & MEDIA | Sentence case is easier to read.
| | About us | Miscellaneous | Says what’s on the page.
| | Menu, then Close | An icon with no words | The state is in the words, not just the icon.
| | All services | Click here for services | Makes sense on its own, as the first link in a sub-menu.
## Accessibility
Test these interactions after connecting the menu and search controls. Keyboard users should be able to reach every visible link and dismiss any panel they open.
| Keyboard interaction for the header | Key | What it does
| | Tab / Shift+Tab | Move between the home link, search and navigation controls in page order, skipping closed panels.
| | Enter | Follow a focused link or activate a focused button.
| | Space | Activate a focused button, such as a menu toggle.
| | Esc | Closes the open sub-menu or overlay and puts focus back on its button.
- Use one site-wide banner landmark with a <nav aria-label="Main"> for the primary menu.
- Use aria-current="page" on the link to the current page and a visible indicator other than colour.
- Match each menu toggle’s aria-controls to its panel ID. Update aria-expanded and the panel’s visibility together.
- If a mobile panel is modal, keep focus inside until it closes. An inline dropdown must not trap focus.
- Give the search field a label and give an icon-only search button an accessible name.
- Set aria-busy="true" on the header while loading, hide decorative skeletons from screen readers and clear the busy state when ready.
- The coat of arms is decorative (alt=""), because the home link already names the organisation. See Lockup for logos and seals.
- Check target size and spacing for each link and button, including ReportGov when it is present.
