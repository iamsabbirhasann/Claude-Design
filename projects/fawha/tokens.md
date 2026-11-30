---
created: 2026-12-01
updated: 2026-12-01
type: reference
status: draft
tags: [fawha, design-tokens, design-system, rebrand]
---

# Tokens: Fawha, "Clean Pantry"

**What this file is for:** the named values every Fawha screen is made of, storefront and admin. Figma variables and the CSS both come from this file, and when the two disagree, this file wins.

**Direction (decided by Sabbir, 2026-12-01):** a new brand, **Clean Pantry**. The old cream, forest and clay palette and the Playfair Display type are retired.

- Minimal premium: white space, ink-black type, and one warm accent (saffron).
- **The food is the colour.** Twelve clear cups of nuts and dried fruit carry the colour, so the interface stays quiet around them.
- **The logo stays as it is** (the forest "f" mark and the FAWHA wordmark). It is the one place the old forest green survives, held as a logo-only token.

**Pricing rule (2026-12-01):** the jar, box and packing are included in the price per 100g, so no packaging line appears anywhere in the UI.

**v4 refinement (2026-12-01): three colours, new mark.** Sabbir asked for no more than three colours, because more confuse the buyer and make the design feel odd. The whole system now uses three colour families. Every grey is a tint of ink, and every warm tone is a tint of saffron.

| Colour | Shades used | What it does |
|---|---|---|
| **Ink** `#141414` | 600 `#5a5853` (secondary text), 400 `#8c8880` (input borders), 200 `#e4e1da` (lines), 100 `#efede8` (sunken) | Text, primary buttons, selected states, the dark hero and the WhatsApp band |
| **White** `#ffffff` | warm `#f7f6f3` (builder background, cards) | Every surface |
| **Saffron** `#e3a21a` | 100 `#fbf4e2` (selected tile, guide line), 300 `#efc66a` (accent on dark), 800 `#7a5200` (accent text, warnings) | The one accent: the gold button, meters, step ticks, the mark's dot, the glass-jar lid, the mix bar |

**Removed:** leaf green (success), amber (warning), blue (info) and the logo forest green, plus the 12 per-ingredient colours in the mix bar. Success is now shown with ink and a tick, warnings with saffron 800, and the mix bar with saffron in steps of strength (100%, 62%, 38% and lower).

**Exception kept for later screens:** a red for form errors (checkout, OTP) only, never decoration. It does not appear on home.

**New mark** (`after/assets/fawha-mark.svg`): a fine ring with a lowercase f and a saffron dot. It keeps the "f." of the live mark and replaces the forest-green tile, which clashed with ink and saffron. It also works as the favicon. **This revises the earlier "logo stays" decision, and the client must approve it before launch.**

**v3 refinement (2026-12-01): minimal luxury.** These values override the block below; `after/01-home.html` is the reference implementation.

| Token | Was | Now |
|---|---|---|
| `--weight-display` | 800 | **600** |
| `--tracking-display` | -0.03em | **-0.035em** |
| `--tracking-eyebrow` | 0.08em | **0.22em** (11px small caps with a saffron rule) |
| `--radius-control` | 8px | **4px** |
| `--radius-card` | 12px | **6px** |
| `--radius-sheet` | 20px | **16px** |
| `--space-section` | 48px | **64px** |
| `--space-spacious` | 72px | **96px** |
| `--text-4xl` | 60px | **64px** |
| `--color-text-link` | saffron 800 | **ink 900, underlined** |
| Buttons | sentence case | **uppercase, 0.06em tracking, 14px** |
| Body | Inter 400 | Inter 400, with **300 for lead paragraphs** |

## The one rule

**Name by purpose, never by value.** `--color-action`, not `--color-black`. There are two layers:

- **Primitives** (`--palette-*`) hold the raw values. **Components never use them.**
- **Semantic tokens** point at primitives. Dark mode and the admin's density override semantic tokens only.

## Screen inventory the tokens serve

| Surface | Screens | Density |
|---|---|---|
| Storefront, 360px to 1440px | Home (hero and builder), Shop, Product, Bag, Checkout, Payment and its states, Confirmation, Save details (OTP), Sign in (OTP), Account, Tracking, Contact | Comfortable |
| Admin, 1440px | Dashboard, Orders, Order detail, Packing list, Inventory, Customers, Payments, Settings, Reviews, Staff | Compact |

## Why these values

| Decision | Reason |
|---|---|
| White and a warm off-white (`#F6F5F2`) as the only surfaces | Clear cups and glass jars photograph best on white, and white reads as clean and food-safe |
| Ink `#141414` for the primary button | 18.4:1 against white. Black buttons read as premium, and they never compete with the colour of the food |
| Saffron `#E3A21A` as the single accent, used as a **fill only** | It is the warm colour of dates, honey and apricots. At 2.2:1 on white it fails as text, so it only ever sits behind ink text (8.3:1): badges, the free-delivery meter, selected highlights |
| Saffron 800 `#7A5200` for accent text and links | 6.9:1 on white |
| Leaf `#2F6B4F` for success and trust | Free delivery unlocked, in stock, paid. 6.3:1 |
| Manrope 800 for headlines, Inter for everything else | Geometric, modern and clean at large sizes. Inter has tabular figures for prices and grams, and stays legible at 12px in admin tables. Both are free on Google Fonts |
| Radius 12px for cards, 8px for controls | Softer than sharp, tighter than the old 22px. It reads as precise, not bubbly |
| One shadow, used only for the mobile sheet | Minimal: flat surfaces divided by 1px lines |

## Tokens

```css
/* PRIMITIVES. Never referenced by components. */
:root {
  --palette-white:      #ffffff;
  --palette-canvas:     #f6f5f2;
  --palette-stone-100:  #edebe6;
  --palette-stone-200:  #e6e3dd;
  --palette-ink-900:    #141414;
  --palette-ink-600:    #5a5853;   /* 7.11:1 on white */
  --palette-ink-400:    #8c8880;   /* 3.53:1, borders only */
  --palette-saffron-100:#fcf3dc;
  --palette-saffron-500:#e3a21a;   /* fill only: 2.22:1 on white */
  --palette-saffron-800:#7a5200;   /* text: 6.92:1 */
  --palette-leaf-100:   #e6f0ea;
  --palette-leaf-700:   #2f6b4f;   /* 6.29:1 */
  --palette-red-700:    #b3261e;
  --palette-amber-800:  #8a5a00;
  --palette-blue-700:   #2f5d7c;
  --palette-logo-forest:#213d2a;   /* logo only */
}

/* COLOR. Semantic roles. Ratios against --color-background (white). */
:root {
  --color-background:        var(--palette-white);
  --color-surface:           var(--palette-canvas);     /* hero band, summary panel */
  --color-surface-sunken:    var(--palette-stone-100);  /* the box tray, image wells */
  --color-surface-highlight: var(--palette-saffron-100);/* selected jar, selected tile */
  --color-surface-success:   var(--palette-leaf-100);
  --color-surface-brand:     var(--palette-ink-900);    /* footer, WhatsApp band */

  --color-text-primary:   var(--palette-ink-900);       /* 18.42:1 */
  --color-text-secondary: var(--palette-ink-600);       /* 7.11:1 */
  --color-text-eyebrow:   var(--palette-ink-600);
  --color-text-accent:    var(--palette-saffron-800);   /* 6.92:1 */
  --color-text-link:      var(--palette-saffron-800);
  --color-text-on-brand:  var(--palette-white);
  --color-text-on-brand-accent: var(--palette-saffron-500); /* on ink: 8.3:1 */

  --color-action:         var(--palette-ink-900);       /* primary button */
  --color-action-hover:   #2b2b2a;
  --color-action-text:    var(--palette-white);
  --color-accent-fill:    var(--palette-saffron-500);   /* badges, meters, ticks */
  --color-accent-fill-text: var(--palette-ink-900);     /* 8.29:1 on saffron */

  --color-border-divider: var(--palette-stone-200);     /* decorative */
  --color-border-input:   var(--palette-ink-400);       /* 3.53:1, WCAG 1.4.11 */
  --color-border-selected:var(--palette-ink-900);
  --color-border-focus:   var(--palette-saffron-800);

  --color-error:   var(--palette-red-700);     /* 6.54:1 */
  --color-warning: var(--palette-amber-800);   /* 5.93:1 */
  --color-success: var(--palette-leaf-700);    /* 6.29:1 */
  --color-info:    var(--palette-blue-700);    /* 7.05:1 */
  --color-logo:    var(--palette-logo-forest);
}

/* TYPOGRAPHY. Manrope carries the brand at 24px and up; Inter does all the work. */
:root {
  --font-display: "Manrope", "Inter", Arial, sans-serif;
  --font-body:    "Inter", Arial, sans-serif;

  --text-xs:   0.75rem;   /* 12px: admin meta, legal */
  --text-sm:   0.875rem;  /* 14px: helper, eyebrow */
  --text-base: 1rem;      /* 16px: body, inputs */
  --text-lg:   1.125rem;  /* 18px: card price, panel titles */
  --text-xl:   1.5rem;    /* 24px: section heading */
  --text-2xl:  2rem;      /* 32px: page title mobile */
  --text-3xl:  2.5rem;    /* 40px: hero mobile */
  --text-4xl:  3.75rem;   /* 60px: hero desktop */

  --weight-regular: 400; --weight-medium: 500; --weight-semibold: 600; --weight-bold: 700; --weight-display: 800;
  --leading-tight: 1.05; --leading-normal: 1.5; --leading-relaxed: 1.65;
  --tracking-display: -0.03em;   /* Manrope at size wants tightening */
  --tracking-eyebrow: 0.08em;
}

/* SPACING. 4px base, unchanged: the rhythm was right, the brand was not. */
:root {
  --space-hairline: 0.25rem; --space-tight: 0.5rem; --space-snug: 0.75rem; --space-comfortable: 1rem;
  --space-roomy: 1.5rem; --space-section-sm: 2rem; --space-section: 3rem; --space-spacious: 4.5rem;
  --size-touch-min: 2.75rem; --size-sticky-bar: 4.5rem;
}

/* RADIUS. Tighter than before: precise, not bubbly. */
:root {
  --radius-control: 0.5rem;   /* 8px: input, button, chip-rect */
  --radius-card:    0.75rem;  /* 12px: cards, panels, cups */
  --radius-sheet:   1.25rem;  /* 20px: bottom sheet */
  --radius-full:    999px;    /* pill chips, badges */
}

/* ELEVATION. Flat by default; one shadow for the mobile sheet. */
:root {
  --shadow-sheet: 0 -6px 24px rgba(20, 20, 20, 0.10);
  --focus-ring:   0 0 0 3px var(--color-border-focus);
}

/* MOTION. Unchanged: 320ms is the ceiling a mid-range Android keeps up with. */
:root {
  --duration-fast: 120ms; --duration-default: 200ms; --duration-slow: 320ms;
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
}
@media (prefers-reduced-motion: reduce) {
  :root { --duration-fast: 0ms; --duration-default: 0ms; --duration-slow: 0ms; }
}

/* ADMIN DENSITY */
[data-surface="admin"] {
  --space-comfortable: 0.75rem; --space-roomy: 1rem; --space-section: 2rem;
  --text-base: 0.875rem; --size-touch-min: 2.25rem;
}

/* DARK MODE. Values only. Ratios against #121212. */
:root[data-theme="dark"] {
  --color-background: #121212; --color-surface: #1c1c1b; --color-surface-sunken: #262624;
  --color-surface-highlight: #3a2f12; --color-surface-success: #18291f; --color-surface-brand: #000000;
  --color-text-primary: #f3f1ec;    /* 16.6:1 */
  --color-text-secondary: #b5b2ab;  /* 8.85:1 */
  --color-text-eyebrow: #b5b2ab;
  --color-text-accent: #f0b429; --color-text-link: #f0b429;  /* 10.05:1 */
  --color-action: #f3f1ec; --color-action-hover: #ffffff; --color-action-text: #121212;
  --color-accent-fill: #f0b429; --color-accent-fill-text: #121212;
  --color-border-divider: #2c2c2a; --color-border-input: #6e6b65; --color-border-selected: #f3f1ec;
  --color-error: #f2a49b; --color-warning: #e8c06a; --color-success: #7cc39b; --color-info: #9cc3e0;
}
```

## Components the tokens must cover

| Group | Components | States |
|---|---|---|
| Actions | Button (primary ink, secondary outline, text), Icon button | default, hover, pressed, focus, disabled, loading |
| Inputs | Text field, Phone field (+880), Area select, OTP input (6 digits), Share stepper (−, 1× to 6×, +) | default, focus, filled, error, disabled |
| Commerce | Format card (photo), Product card with pack chips, Ingredient tile, Cup slot (empty, single, mix), 12-cup box, Glass jar with size chips, Contents editor with share bar, Delivery meter, Sticky total bar, Bag line item | selected, full, low stock, unavailable |
| Payment | Method tile (COD, bKash, Nagad, Rocket, Upay, card, bank), Prepay line, Payment state panel | selected, pending, success, failed |
| Trust | Contact row (phone and WhatsApp), Review card, Return note, Delivery date line | |
| Feedback | Inline notice (error, warning, success, info), Order-limit message, Empty state | |
| Navigation | Header, Mobile menu, Breadcrumb, Account tabs, Footer | |
| Admin | Sidebar, Data table row, Status pill, Filter bar, Stat tile, Packing list row, Settings group | |

## Proof it is wired

`after/01-home.html` uses only these semantic tokens. Figma variables are not created yet; that waits for Sabbir's go-ahead.
