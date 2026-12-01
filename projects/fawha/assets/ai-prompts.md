# AI image prompts: Fawha

Every AI image used for Fawha, with its exact prompt, so a series can be regenerated in the same style. The rules come from `../photo-brief.md`: match the real product, use daylight from the left, linen or stone, and no flying nuts.

## 01 · Hero glass jar (test, 2026-12-01)

- **Tool:** Figma `generate_image`, model `gemini-3.1-flash-lite-image` (the cheapest), placed in the Fawha Figma file.
- **Size requested:** 1024 × 1280 (4:5 portrait).
- **Prompt:**

> Product photograph, natural and realistic. A clear glass jar with a gold metal screw lid, about 500 grams, filled to the top with a mix of whole almonds, cashews, dark soft dates and golden raisins. No label on the jar. The lid is off, resting beside the jar. A few almonds and cashews are scattered in front. The jar stands on a light, warm grey matte stone slab, with a soft off-white linen cloth behind it. Soft diffused daylight from a window on the left, with a gentle natural shadow to the right. Neutral warm white background. True-to-life colours, fresh food, shallow depth of field, shot at eye level with a 50mm lens. No text, no logos, no hands, no flying or floating nuts, no dark or moody lighting, no plants, no green.

- **Result:** see below.
- **Result (2026-12-01):** 928 × 1152 JPEG, Figma node `5:2` in the Fawha file. Review against the brief:
  - **Matches:** a clear glass jar with a gold lid, stone and linen, window light from the left, no text, no floating nuts, a calm and true-to-life look.
  - **Check:** the jar is a generic mason-jar shape, so it must be compared with Fawha's real glass jar. *(Corrected after viewing the full-resolution file: the almonds, cashews, dates and golden raisins are all clearly visible, and the exposure is bright and airy. The first note came from the 256px thumbnail.)* The lid is a regular mason-jar lid, not a deep gold cap.
  - **Next prompt fix:** name the real jar shape once known. Keep the prompt as it is; only change the jar and lid description when the real jar is known.
  - **Saved:** `assets/ai/fawha-ai-01-hero-jar-test.jpg` (928 × 1152, 112KB). It also stays in the Figma file.

## 02 · Six-cup box with seal strips (2026-12-01)

- **Tool:** Figma `generate_image`, `gemini-3.1-flash-lite-image`, node `7:2`. Saved as `assets/ai/fawha-ai-02-six-cup-box.jpg` (1152 × 928).
- **Prompt:** six small clear round plastic canisters (50g) with white lids in an open matte black box (2 × 3); a different snack in each; a round white lid sticker with a small black circle logo, and a narrow white seal strip down the side with one thin golden-yellow line; off-white linen on light stone; daylight from the left; seen from 45° above; no ribbons, plants, flying nuts or dark light.
- **Result:** very close to the brief, and the contents match the menu. **Issue:** the logo is an AI stand-in (a "C"), not the f. mark. **Used in:** the home hero.

## 03 · Glass jar with over-the-lid tag label (2026-12-01)

- **Tool:** same model, node `7:3`. Saved as `assets/ai/fawha-ai-03-glass-jar-label.jpg` (928 × 1152).
- **Prompt:** a straight-sided 500g glass jar with a gold lid, full of almonds, cashews, dates and raisins; a tall narrow white tag label over the lid and down the front, with a small black circle logo and a thin golden-yellow line, minimal type with no readable words; stone and linen; daylight from the left; eye level.
- **Result:** the format reads well. **Issues:** the AI printed unreadable fake text on the label, and the logo is an "O". On home, the fake text is covered with real type (Energy · 500g) by a CSS overlay. **Used in:** Why Fawha. **Before launch:** composite the real label in Figma.

## Composites in Figma (2026-12-01)

- **`8:2` "Fawha · 6-cup box · real mark":** a copy of 02 with the real f. mark placed over each of the six AI stand-in logos. It reads clean at full size.
- **`8:33` "Fawha · glass jar · real label":** a copy of 03 with the real mark, FAWHA, "Energy", the ingredient line and 500g placed over the AI logo and the fake text. **Known flaw:** the cover panels are a flat tone, while the real label is shaded by the window light, so the patches show up close. **Clean fix:** regenerate 03 with a *blank* tag label, then place the label artwork as a layer with a gradient (or with Multiply blending).
- Originals 02 (`7:2`) and 03 (`7:3`) are kept untouched beside them.
- **To use on the site:** export `8:2` and `8:33` from Figma as JPG at 1× and save them to `assets/ai/`. Home still uses 02 with the stand-in logos, and 03 with the CSS overlay.
