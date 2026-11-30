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
- **Order limits:** the client can set both a minimum and a maximum order. Both are admin settings, not fixed numbers in the design. The minimum protects the basket from delivery cost; the maximum protects stock and packing capacity. (Added 2026-12-01.)
- **Delivery outcomes:** 93% delivered, 2% refused at the door, 5% returned. **7% of orders fail.** At 257 a week, that is about 18 orders a week going out and coming back on COD. It makes an MFS advance or prepay incentive worth designing, not just a nice option. (Added 2026-12-01.)
- **Packaging has two formats.** A **box of 12 small jars** (the "cute" format), and **one big jar** sized by quantity. "257 box orders" is read as 257 orders a week. Packaging is a product choice the buyer makes, so Build Your Mix starts with the container. The live site shows only a "Mini jar" in the mix studio and never mentions the 12-jar box. (Added 2026-12-01.)

## 2. Open questions

1. **Goal ranking.** All four goals (more orders, bigger basket, repeat orders, investor-ready brand) were named as equal. They pull against each other at the bag and the product page, so one has to lead.
2. **Order mix:** "75% custom mix and 73% single product" adds up to 148%. Is it the share of orders that *contain* each?
3. ~~Delivery outcomes~~ Answered: 5% returned (see section 1).
4. **Container formats, answered 2026-12-01 (Sabbir, with reference photos in `after/assets/`):**
   - **Small jar:** a clear plastic cup with a hinged lid, **50g or less**. **6 of them make one box** (changed from 12 by Sabbir, 2026-12-01).
   - **Big jar:** a glass jar with a gold lid, in **fixed sizes of 250g, 500g and 1kg**. There is no free gram amount.
   - **Honey goes in glass jars only, never in a 50g cup** (decided 2026-12-01).
   - Still open: is the small jar always 50g, or is there a smaller option (for example 30g)? What do the box and each glass jar size cost to pack?
   **The 12-jar box:** ~~single ingredients or mixes?~~ Answered 2026-12-01: **both.** Each of the 12 jars can hold one ingredient or a mix, chosen jar by jar. Still open: is there a fixed box price, what does each jar hold (grams), and what weights does the big jar come in?
5. **Average basket value today**, in taka.
5a. **Minimum and maximum order amounts** the client will set at launch.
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
