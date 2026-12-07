# Video embed
A 16:9 slot for a video, with a title and an optional description. The browser’s own player supplies play, captions and the other controls.

Source: https://www.design.gov.ng/components/video-embed/

## HTML
```html
<figure class="nds-video-embed nds-video-embed--desktop">
<div class="nds-video-embed__media">
<video class="nds-video-embed__video" controls preload="none" width="640" height="360" poster="/media/register-business-poster.jpg" >
<source src="/media/register-business.mp4" type="video/mp4" />
<track kind="captions" src="/media/register-business-captions.vtt" srclang="en" label="English" />
</video>
</div>
<figcaption class="nds-video-embed__body">
<p class="nds-video-embed__title">
How to register a business name
</p>
<p class="nds-video-embed__description">
A walk-through of the online steps, from creating an account to paying the fee.
</p>
</figcaption></figure>
```
## React
```tsx
import { VideoEmbed } from "@nigerian-design-system/react";
  <VideoEmbed
  title="How to register a business name"
  description="A walk-through of the online steps, from creating an account to paying the fee."/>
```
## Overview
Use a video when moving pictures explain something text can’t, like a process or a place. Always give a text alternative, and only if it’s worth the data on a slow or metered connection.
### Use a video embed for
- A process people need to see, like registering online
- A short public address, with a transcript
- Showing a place, like how to find an office
### Don’t use a video embed for
- Simple instructions (use numbered steps)
- Decorative or looping clips
- Live streams or webinars (link to the platform)
## Variants
Desktop or mobile, with or without a description.
How to register a business name
A walk-through of the online steps, from creating an account to paying the fee.
### Desktop
Title and a one-line description under the video.
How to register a business name
### Desktop · no description
Title only when space is tight.
How to register a business name
A walk-through of the online steps, from creating an account to paying the fee.
### Mobile
Full width with 16px margins on the page.
How to register a business name
### Mobile · no description
The shortest version, for lists of videos.
## Specifications
| Video embed properties | Property | Type | Possible values | Description
| | title | string | any text | Names the video and is the player’s accessible title.
| | description | string | any text | Optional. One line on what the video shows.
| | device | string |
- desktop default
- mobile
| | Desktop or mobile width behaviour.
| | posterUrl | string | any text | Poster image shown before play. Only the poster loads with the page.
| | videoSrc | string | any text | MP4 source URL. Load when people press play when hosted off-page.
| | captionsSrc | string | any text | WebVTT captions file for speech.
| | transcriptHref | string | any text | Link to a transcript when the video has speech.
In code, use video with controls and preload="none" and a poster, plus track kind="captions", inside a figure with the title in the figcaption. Only the poster loads with the page, and nothing plays on its own. For a hosted video, load the player only when people press play.
## Use cases
How-to video
Walk people through a process they need to see.
Public address
A short clip with a published transcript link.
Office tour
Show a place when words are not enough.
## Layout
16:9 slot
The video area keeps a 16:9 aspect ratio at every width.
Text under the video
Title and optional description sit in the body area with card padding.
Mobile
The component is full width; page margins stay 16px on a phone.
## Copywriting
Title
Say what the video shows, not “Video 1”.
Description
One line on what people will learn or see.
Transcript
Link to a transcript when someone speaks.
## Accessibility
| Keyboard interaction for the video player | Key | What it does
| | Tab | Moves into the video and its native controls.
| | Space or Enter | Play or pause when the video control has focus.
- Use a title that names the video; it is the accessible name for the player.
- Provide WebVTT captions when someone speaks.
- Add a transcript link when speech is not fully covered by captions.
- Use preload="none" so video data does not load until play.
- Do not autoplay.
