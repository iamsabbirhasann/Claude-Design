---
created: 2026-12-01
type: reference
status: draft
tags: [fawha, engagement, scope, payments, accounts, admin]
---

# Engagement: Fawha

**Source:** client requirements relayed by Sabbir on 2026-12-01. Sections 3 and 4 are still open.

## 1. What is in scope?

**A. Storefront redesign, responsive web.** It is designed mobile-first with a 360px floor, then at 1440px desktop. Screens:

Home, Shop, Product, Build Your Mix, Bag, Checkout, Payment, Order confirmation, Order tracking, Contact, plus the account screens in C.

**B. Payment, using every Bangladeshi method, behind one gateway.**

- Methods: Cash on Delivery; mobile banking (bKash, Nagad, Rocket, Upay); cards (Visa, Mastercard, Amex); internet banking.
- One aggregator handles all of them (SSLCOMMERZ, aamarPay or ShurjoPay). Which one is the client's business decision, not a design decision.
- "No pain at payment" is designed as these rules:
  - The buyer picks a method from logos on one screen. Nothing is hidden behind a dropdown.
  - The gateway handles the redirect and confirmation, so the buyer never types a transaction ID by hand.
  - A signed-in buyer's last method is preselected.
  - bKash is one tap for returning buyers through a saved (tokenized) agreement, if the gateway supports it.
  - Every failure lands back on Fawha with the bag intact and one clear next step. COD stays available as the fallback.
- Error states to design: cancelled by the buyer, timeout, insufficient balance, OTP expired, duplicate payment, gateway down, paid but not yet verified.
- **This is scope, not a button.** Mobile money adds a redirect, a return, a pending state and seven error states. That is roughly 6 to 8 extra screens and states.

**C. Accounts and profile.** The client wants buyers to sign up so that repeat orders need no re-typing.

- Sign-up and sign-in use the phone number with an OTP. There is no password to forget.
- Profile, saved addresses (Home, Office) with the delivery zone stored, order history, saved mixes, one-tap reorder, and the preferred payment method.
- **Decided (2026-12-01):** guest checkout stays. After the order is placed, the confirmation screen offers "save my details for next time" with a phone OTP. That creates the account from the order's name, phone, address and zone, so nothing is typed twice. Sign-up is never forced before checkout. Sign-in stays available from the header for returning buyers.

**D. Admin panel, desktop 1440px, Chrome.**

- **Dashboard:** today's orders, revenue, average basket, repeat-buyer rate, low stock.
- **Orders:** list with filters (status, zone, payment method), order detail, status updates, and a printable packing slip that lists each mix's grams.
- **Mix production queue:** what to weigh and pack today, jar by jar.
- **Products and inventory:** stock in grams, low-stock thresholds, prices per 100g.
- **Customers:** profile, orders, saved mixes.
- **Payments:** gateway transactions, refunds, and COD cash reconciled against the courier.
- **Delivery and pricing settings:** zone fees (৳60 Dhaka, ৳120 outside Dhaka), free-delivery threshold, minimum order.
- **Reviews:** moderation.
- **Staff roles:** owner, packer, support.

**E. Design system** that covers both the storefront and the admin: tokens, components, and the states for each.

**F. Case study** with the before and after shown side by side.

## 2. What is explicitly out?

- Native mobile app. It is phase 2. The design system is built so the app can reuse it, but no app screens are designed in this cycle.
- Development, gateway integration, the merchant account and courier API work.
- Changes to the live site, including removing the public admin link. The client's developer owns that.
- Product photography, a Bangla translation of all copy, SEO and marketing campaigns.
- The current admin panel's "before" audit, unless the client sends screenshots. The live `/admin` will not be opened.

## 3. How many revision rounds, and what counts as one?

**Open.** Proposal: two rounds per deliverable (A to F). One round is one consolidated list of comments from the person who signs off. A new screen is new scope, not a revision.

## 4. Who signs off, by name?

**Open.** It needs one name on the client side.

## 5. What happens when they ask for something new?

New scope gets a written estimate before work on it starts, and it is logged at the bottom of this file.

## Scope log

| Date | Request | Status |
|---|---|---|
| 2026-12-01 | All BD payment methods, painless payment | In scope (B) |
| 2026-12-01 | Sign-up and profile so repeat orders need no re-typing | In scope (C). Account is saved after the order, not forced before it |
| 2026-12-01 | Admin panel design | In scope (D) |
| 2026-12-01 | Native app | Phase 2, out of this cycle |
