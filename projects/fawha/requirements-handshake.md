---
created: 2026-12-01
type: reference
status: draft
tags: [fawha, grill-me, requirements-handshake]
---

# Requirements Handshake: Fawha redesign

**Source:** the `/grill-me` session on 2026-12-01. It closed early because Sabbir asked to start the storefront, design system and case study first, and to answer the rest later. Everything not answered is in section 3, so nothing unconfirmed passes as fact. This file feeds `/design-brief`.

## 1. Confirmed constraints

- Product: fawha.com, a D2C pantry store in Dhaka with 12 SKUs sold by weight and a Build Your Mix jar builder.
- Prices on the site are real.
- Delivery costs ৳60 inside Dhaka and ৳120 outside. The site charges a flat ৳80.
- Volume: 257 orders a week. Most orders include a custom mix.
- Traffic: Facebook, Instagram, Google, and direct to the website.
- Phase 1 is responsive web, mobile-first with a 360px floor, plus 1440px desktop. The native app is phase 2.
- Payment: every BD method behind one gateway (COD, bKash, Nagad, Rocket, Upay, cards, internet banking), with no manual TrxID entry.
- Accounts: guest checkout stays. The account is saved with a phone OTP after the order, never forced before it.
- An admin panel is in scope, at 1440px desktop.
- Work order, set by Sabbir: **storefront → design system → case study first.** Payment detail, accounts and the admin panel follow.
- Before and after are kept apart: `before/` is frozen, and `after/` mirrors its screen names.
- The current brand (cream, forest green, terracotta, serif display) is the starting point. It gets evolved, not replaced.

## 2. Open questions

1. **Goal ranking.** All four goals (more orders, bigger basket, repeat orders, investor-ready brand) were named as equal. They pull against each other at the bag and the product page, so one has to lead.
2. **Order mix:** "75% custom mix and 73% single product" adds up to 148%. Is it the share of orders that *contain* each?
3. **Delivery outcomes:** 2% refused or returned plus 93% delivered is 95%. What happens to the other 5%?
4. **"257 box orders":** is one box one order, or one jar?
5. **Average basket value today**, in taka.
6. **Free-delivery threshold and minimum order:** will the client accept them, and at what amount?
7. **Revision rounds and the sign-off name** (`engagement.md` sections 3 and 4).
8. **The real phone and WhatsApp number** to show on the redesigned site.

## 3. Assumptions being carried forward

Each one is treated as true until the client corrects it. If one turns out wrong, the screens marked against it get revisited.

| # | Assumption | Screens it drives |
|---|---|---|
| A1 | Goal order: **1. bigger basket, 2. repeat orders, 3. more orders, 4. investor brand** (an outcome of the first three, not a design goal) | Bag, product, Build Your Mix, order confirmation |
| A2 | About 48% of orders hold both a custom mix and a single product | Cross-sell inside the bag |
| A3 | The typical buyer lands from Facebook or Instagram on a mid-range Android, in the in-app browser, on 4G | Every storefront screen: 360px floor, light pages |
| A4 | A free-delivery threshold exists, shown as progress in the bag. The amount is a placeholder until the client sets it | Bag, mix studio total bar |
| A5 | English UI. Bangla labels at checkout are a test, not a default | Checkout |
