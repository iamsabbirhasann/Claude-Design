---
created: 2026-12-01
type: brief
status: draft
tags: [fawha, photography, brief, client]
---

# Photo brief: Fawha

**For:** Fawha, and the photographer they hire. **From:** Sabbir.
**Why this matters:** every premium food brand we looked at wins on photography, not layout. All of their photos share one light, one surface and one angle. Fawha's redesign is built around photos like these. Until they exist, the site uses placeholders (one 415px reference photo and the product cut-outs from the current site).

## The look in one line

**Daylight on a warm surface, real product, nothing staged to look fake.** Calm, clean, appetising. The jar and the food carry the colour; everything around them stays neutral.

## Fixed rules for every shot

| Rule | Spec |
|---|---|
| Light | One soft daylight source from the left (a window with diffusion), with a gentle shadow to the right. No flash, no coloured gels |
| Surfaces | Only two, used across the whole set: **warm off-white linen** and **light warm stone** (matte, never glossy) |
| Background colours | White, warm off-white or light stone only. **No green, brown, black or coloured backdrops**: the brand uses ink, white and saffron only |
| Props | Few. A linen napkin, a plain ceramic bowl, a wooden scoop at most. No plastic, no logos from other brands |
| Food | Fresh, whole, hand-sorted pieces. No broken cashews or dusty almonds in the hero shots |
| Hands | Clean, natural nails, no jewellery and no visible sleeves. Hands appear in shots 3 and 5 only |
| Editing | True-to-life colour, so the buyer receives what they saw. No heavy filters, no AI generation, no added flying nuts |
| Labels | The jar label with the new f. mark, once the client approves it. Until then, shoot without a label, so nothing has to be reshot later |

## Shot list, in priority order

| # | Shot | Where it is used | Frame |
|---|---|---|---|
| 1 | **The glass jar, hero.** A 500g glass jar with a gold lid, full of the Energy mix, on stone, lid off and beside it, a few pieces spilled in front | Home hero (desktop and mobile) | Portrait 4:5 **and** square 1:1, with room above the jar so the page can crop it |
| 2 | **The 6-jar box, top-down.** The open box with 6 filled 50g cups, each one different (3 singles, 3 mixes), on linen | Home hero badge, builder intro, social ads | Square 1:1 and landscape 3:2 |
| 3 | **Hand holding one 50g cup**, lid open, mix visible | Builder, to show the real size of 50g | Portrait 4:5 |
| 4 | **The three glass jar sizes** (250g, 500g, 1kg) side by side, same mix, same light | Glass-jar size picker | Landscape 3:2 |
| 5 | **Packing by hand:** a person weighing nuts into a cup on a scale, the face out of frame | Why Fawha ("weighed by hand in Dhaka") | Landscape 3:2 |
| 6 | **The 12 ingredients, one by one:** each on pure white, the same angle (about 30° above), the same scale | Shop cards, builder tiles | Square 1:1, on white **and** as a cut-out |
| 7 | **Single loose pieces** of each ingredient (2 or 3 per ingredient), shot from above | The jar fill drawing in the builder | Cut-out, transparent |
| 8 | **The delivered order:** a closed box with its label, on a doorstep or table | Order confirmation, social proof | Square 1:1 |

Shots 1, 2 and 6 are essential for launch. 3, 4 and 5 make the site feel premium. 7 and 8 can follow.

## Files to deliver

| Item | Spec |
|---|---|
| Format | **WebP** for the site, plus the original full-resolution JPG |
| Size | Long edge at least **2400px** for shots 1 to 5 and 8. **1200 × 1200px** for shot 6. **400 × 400px** for shot 7 |
| Cut-outs | Transparent PNG or WebP with clean edges, no white halo |
| Colour | sRGB |
| Naming | `fawha-<shot>-<variant>.webp`, for example `fawha-hero-jar-portrait.webp`, `fawha-ingredient-almond.webp`, `fawha-piece-almond-1.webp` |
| Weight | Hero under 300KB as WebP. Product images under 120KB. Buyers are on mobile data |
| Rights | Fawha owns full rights for web, social and print |

## What we will not use

- Stock photos of nuts, or of people smiling at food.
- AI images that show something Fawha does not sell: other packaging, other ingredients, or a fuller or glossier product than the real one.
- Dark, moody or cinematic setups (this direction was decided against on 2026-12-01).
- Packaging other than Fawha's real cups, box and glass jars.

## Decisions (Sabbir, 2026-12-01)

1. **Images are made with AI, at no cost**, not by a photographer.
2. The **jar labels and the 6-jar box** are designed in `after/packaging.html` (proposal v1). The AI images show this packaging, so the label and box design have to be approved before generating.

## Rules for AI images

The buyer pays cash at the door. If the box they receive looks worse than the picture, the order comes back, and failed orders are already 7%. So:

- **Match the real product.** The same 12 ingredients, the real cup and jar shapes, the real label. Fawha checks every image against a real jar before it goes live.
- **Product cards and builder tiles keep real photos.** The cut-outs from the current site, or phone photos (shot 6, at no cost). AI is for the hero, lifestyle and social images only.
- **Keep the fixed rules above:** daylight from the left, linen or stone, no flying nuts, no dark setup.
- **Write every prompt down** in `assets/ai-prompts.md`, so a series can be regenerated in the same style.
- **The free route, honestly:** AI tools with a free tier have daily limits and may change their terms. Claude Code in this session cannot draw photorealistic images by itself. The routes it can use are the Figma connector's image tool and a Gemini key on Sabbir's own account (through the `design` skill). Whether either one stays free depends on that account.
