# Figma handoff

Live file: https://www.figma.com/design/ALTFpxUe0C7dKWnNaTmdwB

Open the clickable mockup from the repo root with any static server. The HTML is the source of the layout. The Figma file is the same system, with frames the team can edit.

## Frames

| Frame | Page | What it is |
| --- | --- | --- |
| Color tokens | Foundations | Token chips |
| Note / Tacoma is the truck | Foundations | Hero rule |
| Home / Desktop 1440 — structure | Desktop | Built frame. Photo slot is `photo/tacoma-hero` |
| Home / Desktop 1440 | Desktop | Full homepage. Hero is the Tacoma |
| Services / Desktop 1440 | Desktop | Services index |
| Pest / Desktop 1440 | Desktop | Pest control |
| Termite / Desktop 1440 | Desktop | Termite control |
| Rodent / Desktop 1440 | Desktop | Rodent control |
| Weed / Desktop 1440 | Desktop | Weed control |
| About / Desktop 1440 | Desktop | About |
| Areas / Desktop 1440 | Desktop | Service areas |
| Contact / Desktop 1440 | Desktop | Contact |
| Offers / Desktop 1440 | Desktop | Special offers |
| FAQ / Desktop 1440 | Desktop | FAQ |
| Home / Mobile 390 | Mobile | Homepage at 390px |

Name any new frame `Page / Desktop 1440` or `Page / Mobile 390`. The Starter plan allows three pages, so extra frames sit beside each other. Do not add a fourth page.

## The truck

Hero photography is the Toyota Tacoma. The desert-road tailgate shot is the homepage hero. The Ford F-150 house photo is not part of this design.

## Color variables

Collection: Greenleaf.

| Name | Hex |
| --- | --- |
| paper | #f3eee4 |
| paper-raised | #fbf7f0 |
| paper-deep | #e7e0d2 |
| ink | #14241c |
| muted | #3e4a43 |
| green | #143226 |
| green-deep | #0e241b |
| leaf | #6ca038 |
| leaf-ink | #3e6b22 |
| line | #ddd4c4 |
| cream | #fbf7f0 |

`leaf` is decorative. `leaf-ink` is the only leaf green used for text.

## Space

4, 8, 12, 16, 24, 32, 48, 64, 96, 128. The Figma collection has floats for 8, 16, 24, 32, 48, 64, and 96.

## Type

Outfit for headings and text. Headlines are weight 700 with tight tracking. The homepage hero is a split: green panel for the type, Tacoma photo beside it, nothing overlapping the nav.

The frames already in this file are from the first layout. The HTML in the repo is the current design.

## Components

- **Nav.** Height 76. Fill paper-raised. Logo at left, links, phone as a green button. Sticky. Never over a photo. Below 1040px, links move into a panel opened by the menu button.
- **Button.** Height 48, padding 0 18, radius 8. Primary is green with cream text. Secondary is transparent with a green border.
- **Service row.** Two columns: a 4:5 photo at 300px, then the heading and text. The photo keeps its file ratio.
- **Review.** Quote, name, city. No invented stars.
- **FAQ.** Question as the summary, answer as crawlable text underneath.
- **Offer.** One card per published offer. Dates and license stay visible.
- **Field.** Label above the control. The form does not post.
- **Footer.** Fill green-deep, cream text, logo inverted so the dark wordmark reads on the dark ground.

## Photos in the mockup

| File | Drive original | Drive id | Where |
| --- | --- | --- | --- |
| desert-truck.jpg | _LEC7106.jpg | 1T25JA9CJfAmzA6J1br8VH5zpZjTCw_dS | Homepage hero. Tacoma, rear. |
| tacoma-desert.jpg | _LEC7076.jpg | 1ioghfBzCQTCxv4yZWYHwT_mM2l5hk3HR | Homepage, second wide shot. Tacoma, front. |
| fleet-sunset.jpg | DJI_20240119073209_0226_D.jpg | 1-BJeuWSx7bhZOcV0tc1MCRmI9UMdsxRy | About. Team and truck row at sunset. |
| spray-foundation.jpg | _LEC7012_4x5.jpg | 1A-X3VMVaomyaKlhF3wFfRVUuS-UjyRrF | Home, pest. |
| termite-trench.jpg | _LEC8080_trench_4x5.jpg | 1fSqaeoLHYM9mN8Oe4p8zazVfQ8tBae1I | Termite. |
| garage-treatment.jpg | DJI_0021_aerial_4x5.jpg | 1fwG6SmNz9-szbfovNqklzxQOwM-CIZQM | Home photo row. |
| weed-spreader.jpg | templates__LEC0112_greenleaf_4x5.jpg | 1iVUbzQLGYQmNTTl8JOTYtIxOZntVM1qU | Weed. |
| tech-walk.jpg | templates__LEC9138-2_greenleaf_4x5.jpg | 1YEtqWdTOJOSVxnJ1K2B9OQtJk3XQ7KK5 | Rodent, about. |
| paver-spray.jpg | _LEC7819_4x5.jpg | 1Z6iiKbiQCeCPg_pjo5fCAAl60OZMrpN9 | Home photo row. |
| bougainvillea.jpg | templates__LEC8663_greenleaf_4x5.jpg | 1k3xbr2B9pOEwbTWz96_CVf1uhCLDhkhT | Home, services. |
| equipment-spray.jpg | _LEC7128_4x5.jpg | 1LedZCSvH572tHJcSRPfVbKgxDLY0tzAJ | Services. |
| desert-pool.jpg | 2026-12-11_EricScott_IMG_4206.jpg | 1oLU__cV4hXKFtjP0nPdKj83-gsFV2sKS | Areas. |

Not used: `_LEC7228.jpg` (1sMus2UOf-mGfGp63sxyn_olOE2zz35z_), the Ford at a house. Also skipped a bait-station photo and a gravel close-up.

Folder: Greenleaf Photos, https://drive.google.com/drive/folders/18o0VKLi-n9aNHAYDo1-BEEs3K_l3j2vF
