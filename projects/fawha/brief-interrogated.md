---
created: 2026-12-01
type: brief
status: draft
tags: [fawha, design-brief, single-source-of-truth]
---

# Design brief: Fawha redesign

**What this file is for:** the single source of truth for the Fawha redesign. Every later step (IA, tokens, screens, critique, case study) cites it.

**Built from:** `requirements-handshake.md` (confirmed constraints and carried assumptions), `context.md`, `engagement.md`, and `before/site-analysis.md`. Lines that rest on an assumption carry its number (A1 to A5) from the handshake.

---

## 1. Project context

Fawha sells nuts, seeds, dates, dried fruit and honey by the gram out of Dhaka, about 257 orders a week, and most of those orders include a custom mix. The live site already looks premium. The business underneath it leaks in four places:

- **Delivery fee.** Shipping is a flat ৳80 against a real cost of ৳60 inside Dhaka and ৳120 outside, and on a small mix it is more than half the order.
- **Failed orders.** 7% of orders fail at the door or come back, all of them on COD.
- **Hidden product.** The jar box, the product's most giftable format, never appears on the site.
- **No repeat path.** Nothing helps a buyer reorder a mix they already built.

Why now: the client is adding every Bangladeshi payment method, buyer accounts and an admin panel. All three touch every screen, so the storefront gets rebuilt on one design system at the same time, rather than patched three times.

## 2. Target user

**Primary: Nusrat, an office worker in Dhaka** (composite, built from the client's buyer list and A3).

- She sees a Fawha reel on Instagram at lunch, taps through and lands in the in-app browser on a mid-range Android.
- She wants a 6-jar box: a couple of jars of plain almonds and cashews for her desk, a couple of mixed jars for her parents.
- She cares about knowing the full price, delivery included, before she commits, and about the shop being real (a phone number that rings, real photos, a delivery date).
- She pays cash at the door, because she has never bought from Fawha before.
- She does not care about the brand story, a newsletter, or creating an account before she has received anything.
- If the first box is good, she wants to reorder the same box next month in two taps.

**Secondary: the Fawha packer** (admin panel). On a desktop in the packing room, they need today's jars as a weigh-and-fill list (ingredient, grams, which jar of which box) and a way to mark an order packed. They do not need charts.

## 3. Emotional tone and design direction

- **At the builder: playful control.** Every gram she adds moves the jar, the price and the delivery bar at the same moment, so the choice feels like hers and never like a form.
- **At checkout and payment: calm certainty.** She knows the total, the delivery day and what happens if bKash fails, before she taps. No surprises after the bag.

**Reference:** Sweetgreen's custom-bowl builder. It prices every ingredient live as you add it, and it lets you save and reorder a bowl you built. That is the feeling of control and the repeat path Fawha's builder is missing.

**Direction (revised 2026-12-01 by Sabbir):** ~~evolve the existing brand~~ **New brand, "Clean Pantry."**
- White space and ink-black type, with saffron as the single accent and Manrope with Inter as the type pair.
- The food carries the colour.
- The old cream, forest and clay palette and Playfair Display are retired.
- **The logo stays as it is.**
- Real photography of the clear cups and the glass jar. No decorative glyphs. The full system is in `tokens.md`.

## 4. Functional requirements

**Storefront (responsive web, 360px floor, 1440px desktop)**

1. **Show** the 6-jar box and the big jar as the two ways to buy, on the home page and at the start of Build Your Mix.
2. **Let** the buyer fill each of the 6 jars with either one ingredient or a mix, jar by jar, with a running total for the box.
3. **Keep** the jar preview, total weight, price and delivery progress visible in a sticky bar while she adds grams on a phone.
4. **Offer** pack-size shortcuts (for example 100g, 250g, 500g) next to the gram stepper on product pages.
5. **Enforce** the client-set minimum and maximum order, and explain each limit at the moment it bites, with the amount still needed.
6. **Show** delivery by zone (Dhaka ৳60, outside Dhaka ৳120) and the free-delivery threshold as a progress bar from the first item onward, not first at checkout (A4).
7. **Let** the buyer pick her area from a list, so the zone and fee come from that choice, not from a typed city name.
8. **Show** a real phone and WhatsApp number, real customer photos or reviews, and the return rule on product, bag and checkout.
9. **Present** every payment method on one screen as logos: COD, bKash, Nagad, Rocket, Upay, card, internet banking.
10. **Hand** the payment to the gateway and bring the buyer back to Fawha with the bag intact on every outcome, and never ask for a transaction ID.
11. **Design** the payment states: pending, success, cancelled, timeout, insufficient balance, OTP expired, duplicate payment, gateway down. Each one has a single next step, and COD is offered as the fallback.
12. **Offer** a small, visible incentive to prepay over COD, to bring down the 7% failure rate. The amount is the client's call.
13. **Confirm** the order with the delivery date, the order number and a tracking link, then offer "save my details" with a phone OTP.
14. **Let** a returning buyer sign in by phone OTP and reorder a past box or mix in two taps, with her saved address and last payment method preselected.

**Admin panel (desktop 1440px)**

15. **List** today's orders, filtered by status, zone and payment method.
16. **Generate** a packing list per box, jar by jar, with ingredient and grams, ready to print.
17. **Track** stock in grams, with low-stock alerts.
18. **Set** zone fees, the free-delivery threshold, and the minimum and maximum order without a developer.
19. **Reconcile** gateway payments and COD cash collected by the courier.

## 5. Constraints

- **Platform:** responsive web first. Native app is phase 2, so components must translate to native without redesign.
- **Floor:** 360px wide, mid-range Android, in-app browsers (Facebook, Instagram), patchy 4G. Pages stay light; no autoplay video.
- **Brand:** the existing palette and type pair stay as the base.
- **Stack:** the live site is custom PHP. The redesign must not require a framework change to ship.
- **Payments:** one aggregator gateway (SSLCOMMERZ, aamarPay or ShurjoPay, the client's choice), and the redirect is hosted by that gateway.
- **Accessibility:** WCAG 2.2 AA. Text contrast at least 4.5:1, touch targets at least 44px, and decorative glyphs hidden from screen readers.
- **Language:** English UI. Bangla checkout labels are a later test (A5).
- **Ownership:** Fawha's developer ships it. The designer does not touch the live site or the admin.

## 6. Success criteria

The baselines come from the client. Where a number is missing, it is listed under open questions and measured in the first two weeks after launch.

| Signal | Today | Target, 3 months after launch |
|---|---|---|
| Delivery fee as a share of an average order | up to 54% on a small mix | under 20% |
| Average order value | unknown (open) | +25% |
| Orders that fail (refused or returned) | 7% | 4% or lower |
| Share of orders prepaid (MFS or card) | 0% | 30% |
| Repeat buyers within 60 days | unknown (open) | measured, then +X |

**Behavioural signal:** on a phone, a first-time buyer builds a 6-jar box and reaches payment **without scrolling back up to check the total**. This is checked in a hallway test with five people on a real Android.

---

## Decisions added 2026-12-01 (Sabbir)

- ~~The mix builder moves into the home hero.~~ **Revised the same day:** home opens with a normal, photo-led hero. The builder follows directly below it, one tap away from the hero CTA.
- **Containers:** the small jar is a 50g clear cup (6 make a box, changed from 12 on 2026-12-01); the big jar is glass in fixed 250g, 500g and 1kg sizes. Because both sizes are fixed, the builder fills to the size and the buyer sets each ingredient's share, so a jar can never be over or under its size.
- **The builder fits without a long list.** All 12 ingredients are visible and adjustable at once, as a compact grid with tap-to-add and pack chips, instead of 12 stacked rows. The jar and total stay in view.
- **The 6-jar box leads on home (it was 12 until 2026-12-01).** Its small jars hold single items, mixes, or both, chosen jar by jar.
- **The prepay incentive is one line in the bag.** There is no badge elsewhere.
- **Brief scope:** every page and section of fawha.com gets redesigned (see `before/site-analysis.md` section 6b for the full inventory). The finished work comes with a change report saying what changed and why it should bring in more customers.

## Three calls only Sabbir can make

1. ~~Box or big jar first on home~~ Decided: the jar box (now 6 jars).
2. ~~Prepay incentive visibility~~ Decided: one line in the bag.
3. **Does the admin panel use the same visual language as the storefront?** (still open)
   Suggestion: the same tokens, but a denser layout and no serif display type in tables. Staff need speed, not mood.
   Confidence: confident.

## Open questions

- Box price, grams per small jar, and the available big-jar sizes.
- Average order value today, and the repeat-buyer rate.
- The free-delivery threshold, minimum and maximum order amounts, and the prepay incentive amount.
- The real phone and WhatsApp numbers.
- The goal ranking (A1 is carried until the client answers).

## Decision added 2026-12-01: visual direction after the Dribbble review

**Light editorial with a dark hero** (Sabbir). Close to the "Premium Café" reference: clean editorial grid, products on plain backgrounds, generous white space. The dark section is used only for the hero, Why Fawha and the footer. The full dark cinematic look (the "Nut" shot) was rejected: it needs studio photography Fawha does not have yet, and dark backgrounds make 12 products, the builder and the prices harder to read.

**Principles taken from the references:**
- The product is the hero, shown in one staged photo with consistent light.
- A short, strong headline.
- The trust row sits directly under the hero.
- A hand holding the 50g cup, to show its size.
- Every product photo is shot in one consistent style.

**Not taken:** a brown or green palette (it would add a fourth colour), pouch packaging, and AI-looking imagery.
