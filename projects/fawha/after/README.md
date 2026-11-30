# After: the Fawha redesign

**What this folder is for:** the redesigned screens. Each file pairs with a frozen screenshot in `../before/screenshots/`, so before and after can be compared page by page.

**Sources:** `../brief-interrogated.md` (including the decisions added 2026-12-01) and `../tokens.md`. Every screen uses only the semantic tokens.

## The redesigned journey

```
Land (FB / IG / Google)
  └─► Home = the builder
        ├─ choose container: 6-Jar Box | Glass Jar
        ├─ fill it (all 12 ingredients visible at once, no long list)
        ├─ see price + delivery progress live ──► Add to bag
        └─ or start from a favourite (5 ready mixes)
  └─► Bag (zone fee, free-delivery bar, prepay line) ─► Checkout (area list, one screen)
        └─► Payment (all BD methods, one screen) ─► gateway ─► back to Fawha
              └─► Confirmation (date, order no., tracking) ─► "Save my details" (OTP)
  Returning buyer: Sign in (phone OTP) ─► Account ─► Reorder box (two taps)
```

## Page map: before → after

| # | After file | Pairs with (before) | What changes |
|---|---|---|---|
| 01 | `01-home.html` (built) | `desktop-01-home`, `mobile-01-home` | The hero **becomes the builder**. Box first, trust row, ready mixes, singles, WhatsApp opt-in |
| 02 | `02-shop.html` (next) | `desktop-02-shop` | Pack chips on cards, stock state, "add to my box" |
| 03 | `03-product.html` (next) | `desktop-03-product` | Description, origin, storage, reviews, pack chips, "goes well with" |
| 04 | merged into 01 | `desktop-04-build-mix`, `mobile-02-build-mix-ingredients` | The separate builder page goes away; `/build_mix.php` opens the home builder |
| 05 | `05-bag.html` (next) | `desktop-05-bag`, `mobile-03-bag` | Mobile card layout, real mix thumbnail, zone fee, threshold bar, prepay line |
| 06 | `06-checkout.html` (next) | `desktop-06-checkout`, `mobile-04-checkout` | Area list, total pinned on mobile, payment step |
| 07 | `07-contact.html` (next) | `desktop-07-contact` | Real phone and WhatsApp first, the form second |
| 08+ | payment states, confirmation, OTP, account, tracking, admin | no before | New screens |

`(next)` means not built yet. They follow once the direction set by `01-home.html` is approved.
