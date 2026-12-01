---
created: 2026-12-01
updated: 2026-12-01
type: reference
status: v1.0
tags: [fawha, design-tokens, design-system]
---

# Tokens: Fawha, Clean Pantry v1.0

**The code is the source of truth:** `after/fawha-ds.css`. The visual reference is `after/design-system.html`. This file explains the decisions. If the three ever disagree, the CSS wins, and this file gets fixed.

**How pages use it:** each page carries an inlined copy of the CSS between `<!-- ds:start -->` and `<!-- ds:end -->`. After editing `fawha-ds.css`, run `python build-ds.py` in `after/` to sync every page.

## Decisions (Sabbir, 2026-12-01)

- New brand: **Clean Pantry**. The old cream, forest and clay palette and Playfair Display are retired.
- **Three colours only:** ink, white and saffron. Every grey is a tint of ink, and every warm tone is a tint of saffron. The only exception is an error red, used on forms and nowhere else.
- New **f. mark** (`after/assets/fawha-mark.svg`). It still needs client approval.
- Jar, box and packing are **included in the price per 100g**. No packaging line appears in the UI.

## Layers

1. **Primitives:** raw values (`--ink-900`, `--saffron-500`). Never used in components.
2. **Semantic tokens:** roles (`--c-text`, `--c-action`, `--t-h2`, `--s-4`). Components use only these.
3. **Base:** element defaults and type roles (`.t-display` to `.t-overline`).
4. **Layout:** `.wrap`, a 12-column `.grid`, and `.sec`.
5. **Components:** section header, button, chip, segmented control, tile, card, stepper, steps, hint and notice, badge, meter, accordion and bag bar.

## Colour: 60-30-10

| Role | Token | Value | Contrast on white |
|---|---|---|---|
| Page | `--c-bg` | white | |
| Surface, image wells | `--c-surface` | `#f7f6f3` | |
| Text, primary button, dark sections | `--c-text` / `--c-action` / `--c-inverse` | ink `#141414` | 18.4:1 |
| Secondary text | `--c-text-2` | `#5a5853` | 7.1:1 |
| Input borders | `--c-line-strong` | `#8c8880` | 3.5:1 |
| Dividers | `--c-line` | `#e4e1da` | decorative |
| Accent fill: accent button, badge, meter, ticks | `--c-accent` | saffron `#e3a21a` | fill only (2.2:1), always behind ink text (8.3:1) |
| Selected, hint | `--c-highlight` | `#fbf4e2` | |
| Accent text, warning | `--c-text-accent` / `--c-warning` | `#7a5200` | 6.9:1 |
| Error (forms only) | `--c-error` | `#b3261e` | 6.5:1 |

Success is shown with ink and a ✓, not with green.

## Type: one pair, four weights, eight roles

| Role | Class | Font | Size |
|---|---|---|---|
| Display (hero only) | `.t-display` | Manrope 300 and 600 | 36 to 68 (fluid) |
| H1 (dark statements) | `.t-h1` | Manrope 300 and 600 | 32 to 52 |
| H2 (section titles) | `.t-h2` | Manrope 600 | 28 to 36 |
| H3 (panels, cards) | `.t-h3` | Manrope 600 | 18 |
| Lead | `.t-lead` | Inter 300 | 18 |
| Body | default | Inter 400 | 16 |
| Small | `.t-small` | Inter 400 | 14 |
| Caption | `.t-caption` | Inter 400 | 12, the smallest size anywhere |
| Overline | `.t-overline` | Inter 500, uppercase, 0.22em | 11 |

The only weights are 300, 400, 500 and 600. The only tracking values are display −0.04, heading −0.03, title −0.01, overline 0.22 and button 0.06.

## Space: 4px base, nine steps

`--s-1` 4 · `--s-2` 8 · `--s-3` 12 · `--s-4` 16 · `--s-5` 24 · `--s-6` 32 · `--s-7` 48 · `--s-8` 64 · `--s-9` 96. Sections are 64px on mobile and 96px on desktop.

**Grid:** 12 columns, 1280px max width, gutter 16, 24 or 40px. The splits used are 7 + 5 (hero), 8 + 4 (builder) and 5 + 7 (Why Fawha, FAQ).

## Size, shape and motion

- **Heights:** lg 52 · md 44 · sm 36. On touch screens sm grows to 44, so every tap target meets 44px.
- **Radius:** control 4 · card 6 · sheet 16 · pill.
- **Shadow:** one only, on the bag bar.
- **Motion:** 120 / 200 / 320ms with one easing. Buttons scale to 0.98 when pressed, and the bag count bumps when something is added. Everything is off under reduced motion.

## Components

| Component | Variants | Rule |
|---|---|---|
| Button | primary (ink), accent (saffron), secondary (outline), text link × lg / md / sm, plus block and split (label + price) | At most one accent button per screen. Labels never wrap |
| Chip | default, selected | Filters and quick picks |
| Segmented | default, quiet | Choose 1 of 2 or 3. The quiet version is for pack size on cards |
| Tile | default, selected, disabled | A choice with a picture: jar slots, sizes, ingredients |
| Card | plain, padded | A 1px line, radius 6, white |
| Steps | todo, now, done | Progress through the builder |
| Hint / Notice | hint, warning, error | Hints have a saffron edge; errors use red text |
| Badge, Meter, Stepper, Accordion, Bag bar | | See `design-system.html` |

## Content rules

- Sentence case; uppercase only on buttons and overlines.
- Money is written ৳183 or ৳1,000, with no decimals. Weight is written 50g, 250g or 1kg.
- Buttons are a verb plus the thing ("Add 250g", "Add 6-jar box to bag").
- Messages say what happened and what to do next, with no exclamation marks.
