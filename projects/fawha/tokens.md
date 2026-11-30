---
created: 2026-12-01
type: reference
status: draft
tags: [fawha, design-tokens, design-system]
---

# Tokens: Fawha

**What this file is for:** the named values every Fawha screen is made of, storefront and admin. Figma variables and the CSS both come from this file, and when the two disagree, this file wins.

**Starting point:** the live site already has a token set (`:root` on fawha.com, read on 2026-12-01). It is **documented here, then evolved, not replaced.** Every change is listed under "What changed from the live site", with the reason.

## The one rule

**Name by purpose, never by value.** `--color-action`, not `--color-forest`. There are two layers:

- **Primitives** (`--palette-*`) hold the raw brand values. **Components never use them.**
- **Semantic tokens** (`--color-*`, `--space-*`, and the rest) point at primitives. Components use only these. Dark mode and the admin's density override semantic tokens only.

## Screen inventory the tokens serve

These are from `brief-interrogated.md`. The full journey and hierarchy come in `/information-architecture`.

| Surface | Screens | Density |
|---|---|---|
| Storefront, 360px to 1440px | Home, Shop, Product, Build Your Mix (container choice, 12-jar box, big jar), Bag, Checkout, Payment, Payment states, Order confirmation, Save details (OTP), Sign in (OTP), Account (orders, saved mixes, addresses), Tracking, Contact | Comfortable |
| Admin, 1440px | Dashboard, Orders, Order detail, Packing list, Inventory, Customers, Payments, Settings (zones, limits, threshold), Reviews, Staff | Compact |

## What changed from the live site

| Live value | Problem | New token |
|---|---|---|
| `--moss #6f815d` used for small eyebrow labels | 4.15:1 on paper and 3.84:1 on cream. Fails AA for small text | `--palette-moss-700 #56684a` for text (5.95:1). Plain moss is kept for decoration only |
| `--clay #c7774c` used for italic headline words and links | 3.35:1 on paper. Passes only for text 24px and larger | `--palette-clay-700 #a95a32` for links and small text (4.92:1). Clay stays for display text 24px and up |
| `--muted #74766b` for secondary text | 4.54:1 on paper, but 4.21:1 on cream. Fails on cream cards | `--palette-ink-500 #5f6157` (6.2:1 paper, 5.73:1 cream) |
| `--gold #d8a653` | 2.17:1 on paper. Unusable as text on light backgrounds | Kept only on forest backgrounds (5.38:1), for example the top bar and badges |
| `--line #e5e0d5` for input borders | 1.29:1. A field border must reach 3:1 (WCAG 1.4.11) | `--color-border-input #8f8a7d` (3.39:1). `--line` stays for dividers only |
| Body text 15px | Small for in-app browsers on a mid-range Android | Base raised to 16px |
| One `--radius: 22px` for everything | Inputs, cards and sheets all get the same radius | A four-step radius scale |
| No feedback colours | Payment errors and stock warnings have no colour to use | Error, warning, success and info, each at least 5.8:1 on paper |

## Tokens

```css
/* PRIMITIVES. The live brand palette plus AA-safe shades.
   Never referenced by components; only semantic tokens point here. */
:root {
  --palette-paper:      #fffdf8;
  --palette-cream:      #f7f4ed;
  --palette-sand:       #eae2d4;
  --palette-line:       #e5e0d5;
  --palette-soft-green: #eaf0e5;
  --palette-ink-900:    #1f2a20;
  --palette-ink-500:    #5f6157;
  --palette-ink-400:    #8f8a7d;
  --palette-forest-900: #213d2a;
  --palette-forest-700: #2d5038;
  --palette-moss-500:   #6f815d;   /* decoration only: 4.15:1 */
  --palette-moss-700:   #56684a;   /* text: 5.95:1 */
  --palette-clay-500:   #c7774c;   /* display text 24px+ only: 3.35:1 */
  --palette-clay-700:   #a95a32;   /* links and small text: 4.92:1 */
  --palette-gold-500:   #d8a653;   /* on forest only: 5.38:1 */
  --palette-red-700:    #b3261e;
  --palette-green-700:  #2e6b3c;
  --palette-amber-800:  #8a5a00;
  --palette-blue-700:   #2f5d7c;
}

/* COLOR. Semantic roles. Ratios are against --color-background.
   Dark mode and the admin override this layer only. */
:root {
  /* surfaces */
  --color-background:        var(--palette-paper);
  --color-surface:           var(--palette-cream);       /* cards, the summary panel */
  --color-surface-sunken:    var(--palette-sand);        /* product image wells */
  --color-surface-brand:     var(--palette-forest-900);  /* top bar, footer */
  --color-surface-highlight: var(--palette-soft-green);  /* selected jar, threshold reached */

  /* text */
  --color-text-primary:   var(--palette-ink-900);     /* 14.65:1 */
  --color-text-secondary: var(--palette-ink-500);     /* 6.2:1 */
  --color-text-eyebrow:   var(--palette-moss-700);    /* 5.95:1 */
  --color-text-accent:    var(--palette-clay-500);    /* display 24px+ only */
  --color-text-link:      var(--palette-clay-700);    /* 4.92:1 */
  --color-text-on-brand:  var(--palette-paper);       /* 11.7:1 on forest */
  --color-text-on-brand-accent: var(--palette-gold-500);

  /* action */
  --color-action:         var(--palette-forest-900);  /* primary button fill */
  --color-action-hover:   var(--palette-forest-700);
  --color-action-text:    var(--palette-paper);
  --color-action-secondary-border: var(--palette-forest-900);

  /* borders */
  --color-border-divider: var(--palette-line);        /* decorative only */
  --color-border-input:   var(--palette-ink-400);     /* 3.39:1, WCAG 1.4.11 */
  --color-border-focus:   var(--palette-clay-700);

  /* feedback: payment states, stock, order limits */
  --color-error:   var(--palette-red-700);     /* 6.43:1 */
  --color-warning: var(--palette-amber-800);   /* 5.83:1 */
  --color-success: var(--palette-green-700);   /* 6.29:1 */
  --color-info:    var(--palette-blue-700);    /* 6.94:1 */
  --color-destructive: var(--palette-red-700);
}

/* TYPOGRAPHY. Playfair Display carries the brand at display sizes; DM Sans
   does all the work. Serif never goes below 24px, and never in admin tables. */
:root {
  --font-display: "Playfair Display", Georgia, serif;
  --font-body:    "DM Sans", Arial, sans-serif;
  --font-numeric: "DM Sans", Arial, sans-serif;  /* with tabular-nums, for prices and grams */

  --text-xs:   0.75rem;   /* 12px: legal, admin table meta */
  --text-sm:   0.875rem;  /* 14px: eyebrow, helper text */
  --text-base: 1rem;      /* 16px: body, inputs */
  --text-lg:   1.125rem;  /* 18px: price on a card */
  --text-xl:   1.5rem;    /* 24px: section heading, the smallest serif */
  --text-2xl:  2rem;      /* 32px: page title on mobile */
  --text-3xl:  2.75rem;   /* 44px: hero on mobile */
  --text-4xl:  4rem;      /* 64px: hero on desktop */

  --weight-regular:  400;
  --weight-medium:   500;
  --weight-semibold: 600;
  --weight-bold:     700;

  --leading-tight:   1.1;   /* display */
  --leading-normal:  1.5;   /* body */
  --leading-relaxed: 1.65;  /* long reading: story, policy */

  --tracking-eyebrow: 0.12em;
}

/* SPACING. 4px base. Names say how a gap feels, so the admin can tighten
   "comfortable" without renaming anything. */
:root {
  --space-hairline:    0.25rem;  /* 4px:  icon to label */
  --space-tight:       0.5rem;   /* 8px:  stepper parts, chip gap */
  --space-snug:        0.75rem;  /* 12px: label to field */
  --space-comfortable: 1rem;     /* 16px: card padding on mobile, page gutter */
  --space-roomy:       1.5rem;   /* 24px: between fields, card padding on desktop */
  --space-section-sm:  2rem;     /* 32px: between blocks on mobile */
  --space-section:     3rem;     /* 48px: between page sections */
  --space-spacious:    4rem;     /* 64px: hero and section breaks on desktop */

  --size-touch-min: 2.75rem;     /* 44px: every tap target */
  --size-sticky-bar: 4.5rem;     /* 72px: mix studio total bar on mobile */
}

/* RADIUS. Four steps. The live 22px survives as the card radius. */
:root {
  --radius-control: 0.625rem;  /* 10px: input, button, stepper */
  --radius-card:    1.375rem;  /* 22px: product card, summary panel */
  --radius-sheet:   1.75rem;   /* 28px: bottom sheet, modal */
  --radius-full:    999px;     /* chip, badge, jar count */
}

/* ELEVATION. One shadow from the live site, one for sheets. No stacked shadows. */
:root {
  --shadow-card:  0 20px 60px rgba(41, 51, 36, 0.08);
  --shadow-sheet: 0 -8px 32px rgba(41, 51, 36, 0.14);
  --focus-ring:   0 0 0 3px var(--color-border-focus);
}

/* MOTION. The slow end is 320ms because the jar fill has to keep up on a
   mid-range Android in an in-app browser: transform and opacity only, never
   height or layout. Anything slower reads as lag on that device, not polish. */
:root {
  --duration-fast:    120ms;  /* button press, checkbox */
  --duration-default: 200ms;  /* stepper value, chip select */
  --duration-slow:    320ms;  /* jar fill, sheet in, delivery bar */
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
}
@media (prefers-reduced-motion: reduce) {
  :root { --duration-fast: 0ms; --duration-default: 0ms; --duration-slow: 0ms; }
}

/* ADMIN DENSITY. Same tokens, tighter values. Scoped to the admin shell. */
[data-surface="admin"] {
  --space-comfortable: 0.75rem;
  --space-roomy:       1rem;
  --space-section:     2rem;
  --radius-card:       0.75rem;
  --text-base:         0.875rem;
  --size-touch-min:    2.25rem;   /* mouse-first desktop */
}

/* DARK MODE. Values only, no component changes. Ratios are against the new background. */
:root[data-theme="dark"] {
  --color-background:        #141a15;
  --color-surface:           #1c241d;
  --color-surface-sunken:    #232d24;
  --color-surface-brand:     #0e130f;
  --color-surface-highlight: #24331f;
  --color-text-primary:      #f3efe4;   /* 15.38:1 */
  --color-text-secondary:    #b8bcad;   /* 9.12:1 */
  --color-text-eyebrow:      #94a882;   /* 6.89:1 */
  --color-text-accent:       #e09a72;
  --color-text-link:         #e09a72;   /* 7.6:1 */
  --color-action:            #a8c79a;
  --color-action-hover:      #bcd6af;
  --color-action-text:       #141a15;   /* 9.51:1 on action */
  --color-border-divider:    #2c372d;
  --color-border-input:      #6f7a6c;
  --color-error:             #f2a49b;
  --color-warning:           #e8c06a;
  --color-success:           #8fcf9c;
  --color-info:              #9cc3e0;
}
```

## Components the tokens must cover

This is the list the Figma build makes. Every component uses semantic tokens only.

| Group | Components | States |
|---|---|---|
| Actions | Button (primary, secondary, text), Icon button | default, hover, pressed, focus, disabled, loading |
| Inputs | Text field, Phone field (+880), Area select, OTP input (6 digits), Gram stepper with pack chips | default, focus, filled, error, disabled |
| Commerce | Product card, Price (per 100g and total), Jar slot (empty, single, mix), 12-jar box grid, Big-jar size picker, Delivery progress bar, Sticky mix bar, Bag line item | in stock, low stock, out of stock, selected |
| Payment | Method tile (COD, bKash, Nagad, Rocket, Upay, card, bank), Prepay incentive line, Payment state panel | selected, unavailable, pending, success, failed |
| Trust | Phone/WhatsApp contact row, Review card, Return rule note, Delivery date line | |
| Feedback | Inline alert (error, warning, success, info), Order limit message, Empty state | |
| Navigation | Top bar, Header, Mobile menu, Breadcrumb, Account tabs, Footer | |
| Admin | Sidebar, Data table row, Status pill, Filter bar, Stat tile, Packing list row, Settings field group | |

## Proof it is wired

Nothing is wired yet. This section gets filled when the Figma variables exist (each token bound to at least one component) and when `after/` screens import this `:root` block. **A token nothing is bound to is a note, not a token.**
