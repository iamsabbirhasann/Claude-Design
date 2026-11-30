---
created: 2026-12-01
type: analysis
status: draft
tags: [fawha, ecommerce, audit, baseline, case-study]
---

# Fawha: how the live site works today

**What this file is for:** the "before" of the case study. It records what fawha.com does today, where it loses people, and what has to be answered before any redesign starts.

**Method:** a walkthrough of the public site on 2026-12-01, at desktop width and at 375px. The flow went home → shop → product → Build Your Mix (Energy Mix quick start) → bag → checkout. It stopped at checkout and placed no order. No analytics, no admin access and no client interview went into it yet, so every finding here is from the outside, and some are hypotheses (they are marked).

---

## 1. What Fawha is

A small D2C pantry store in Dhaka. It sells **12 SKUs** of nuts, seeds, dates, dried fruit and honey, and prices everything **by weight, per 100g**.

The differentiator is **Build Your Mix**: pick ingredients, set grams in 1g steps, and watch a jar fill with a live weight and price. Five quick-start presets exist (Energy, Breakfast, Healthy Snack, Student, Protein). Jar and packing add ৳15.

| Area | Today |
|---|---|
| Stack | Custom PHP (`index.php`, `shop.php`, `product.php?id=`, `build_mix.php`, `cart.php`, `checkout.php`) |
| Language | English only (`lang="en"`) |
| Account | Optional sign-in. Guest checkout works |
| Payment | Cash on Delivery only. Checkout says "online payments can be connected later" |
| Delivery | "Across Bangladesh", flat ৳80, no zone split |
| Brand | Warm cream, forest green and terracotta, serif display headings, friendly copy. Already looks premium |

## 2. The journey as it exists

```
Home ──► Shop (12 items, search + category filter)
  │         └─► Product (grams stepper, 1g min) ──► Bag
  └──► Build Your Mix ─► pick ingredients ─► set grams ─► jar preview ─► Bag
                                                                      │
                                     Bag (subtotal + ৳80 delivery) ◄──┘
                                       └─► Checkout (name, phone, email?, address,
                                                     city free text, note, COD) ─► Place order
```

There is no post-order surface: no tracking page, no order history, and no reorder link that anyone can see.

## 3. What already works (keep it)

1. **The brand is coherent.** Type, palette and copy voice hold together across every page. This is not a site that needs a new look; it needs a better business behind the look.
2. **Build Your Mix is a real differentiator.** Live price, live stock ("11,977g available") and presets that answer "where do I start". No mainstream BD grocery app does this.
3. **Guest checkout with few fields.** Email is optional, which is right for this market.
4. **Price per 100g is shown everywhere**, so items are easy to compare.

## 4. Findings, ranked by what they cost the business

Severity: **S1** loses orders or trust now. **S2** adds friction. **S3** polish.

### S1: economics and trust

| # | Finding | Evidence | Why it matters |
|---|---|---|---|
| 1 | **Delivery costs more than the basket.** | Energy Mix jar is ৳69.20, delivery ৳80, total ৳149.20. Delivery is 54% of the order. | A first-time buyer sees the fee at the bag and leaves. There is no free-delivery threshold and no "add ৳X more" nudge, so nothing pushes the basket up. |
| 2 | **No minimum order, 1g steps.** | Product page: "Minimum 1g; increments of 1g." | A 1g almond order costs ৳0.73 plus ৳80 delivery. Free 1g control looks good in a demo and makes no commercial sense. |
| 3 | **Contact phone is a placeholder.** | Contact page shows `+880 1XXX-XXXXXX`. | In a COD market, a real phone or WhatsApp number is how people decide whether the shop exists. A placeholder reads as a fake shop. |
| 4 | **Admin panel is linked in the public footer.** | Footer link "Admin" goes to `/admin/index.php`. | This is a security exposure, not a design issue. It was not opened or tested. Tell the client to remove it now. |
| 5 | **No social proof anywhere.** | No reviews, ratings, order count, Facebook or Instagram link, or real-customer photos. | In BD food e-commerce, trust comes before polish. A good-looking site with no proof that people have bought from it reads as risky. |
| 6 | **COD only, no MFS.** | Checkout offers one option. | COD carries the risk of refused deliveries, and it gives no way to take a partial advance. bKash/Nagad is a different flow shape (app switch, PIN, OTP, TrxID, async verification, five or more error states), so adding it is **scope**, not a button. |

### S2: friction

| # | Finding | Evidence | Why it matters |
|---|---|---|---|
| 7 | **On mobile the jar and total sit above the ingredient list.** | At 375px the Mix Studio card renders first; the 12 ingredient rows render below it. | When you add grams you cannot see the total or the fill without scrolling back up. The core feature loses its feedback loop on the most likely device. |
| 8 | **The jar visual does not match the claim.** | Home promises "Real ingredient visuals". The jar renders one flat beige fill, and the bag thumbnail shows only almonds for a 4-ingredient mix. | The promise sets an expectation the screen does not meet. |
| 9 | **Delivery is flat and city is free text.** | One ৳80 fee; "City / District" is a text input. | Inside Dhaka and outside Dhaka normally cost different amounts. Free text also lets addresses through that cannot be delivered to, and the shop finds out after dispatch. |
| 10 | **Nothing happens after the order.** | No confirmation or tracking page was visible, and sign-in has no stated benefit. | Pantry staples are a repeat purchase. Without "reorder my mix" or saved mixes, every order starts from zero. |
| 11 | **Honey inside a jar mix is confusing.** | Honey copy says "Add to a mix as a separate product", yet the builder lets you add honey grams to the jar. | It is unclear whether honey goes in the same jar as dry nuts. |

### S3: polish

| # | Finding | Evidence |
|---|---|---|
| 12 | English only. | For BD parents and older buyers, Bangla labels at checkout raise completion. Flagged as a hypothesis to test. |
| 13 | Decorative glyphs (✦ ✧ ❋ ♧ ⌂) are read out as text by screen readers. | The page text dump lists them inline. |
| 14 | No pack-size shortcuts on product pages (250g, 500g, 1kg). | Shoppers think in packs; a raw grams field makes them do arithmetic. |
| 15 | On mobile the bag keeps its 3-column desktop table. | At 375px, "Weight / Details" wraps onto two lines and the mix recipe is squeezed into a narrow column (`screenshots/mobile-03-bag.jpg`). |
| 16 | On mobile the checkout total and the Place order button sit far below the fold. | At 375px the first screen shows only name, phone and email (`screenshots/mobile-04-checkout.jpg`). The buyer fills six fields before seeing what they will pay. |

## 5. Questions only the client can answer

The plan depends on these. A redesign without them is a guess.

1. **Are the prices real?** Pumpkin seed at ৳10/100g and honey at ৳30/100g look low for Dhaka retail. If these are test values, finding 1 changes size.
2. **What does delivery actually cost you**, inside and outside Dhaka, and which courier do you use (Pathao, Steadfast, RedX, own rider)?
3. **What share of COD orders get refused or returned?** This decides whether an MFS advance is a priority.
4. **Who buys today?** Office workers in Dhaka, gym-goers, parents, gift buyers? How many orders a week, and what share is custom mix versus single products?
5. **Where do orders come from?** If most traffic is Facebook or Instagram, the landing surface is a phone in an in-app browser, not desktop Chrome.
6. **Why a mobile app?** With 12 SKUs and low order volume, a native app is hard to justify (store fees, two codebases, convincing people to install). A mobile-first web app, installable as a PWA, with "reorder my mix" may do the same job. This needs a decision, not an assumption.
7. **What is the brief from the client's side?** More orders, bigger baskets, more repeat orders, or a brand to raise money on? Each one gives a different redesign.

## 6. Senior read: where the redesign should actually aim

The visual layer is the least broken part. A re-skin would make a good portfolio shot and would not change the business. The leverage is in three places:

1. **Basket economics:** a minimum order or minimum jar size, a free-delivery threshold with a progress nudge, pack-size shortcuts, and zone-based delivery.
2. **Trust for a COD market:** a real phone and WhatsApp number, reviews and photos, a visible return and refund rule, and an order confirmation and tracking page.
3. **The mix builder on a phone:** a sticky jar and total bar, ingredients that show up in the jar, saved mixes and one-tap reorder.

Payment (MFS) and the app question are scope decisions for the brief, not things to design by default.

## 7. Step plan (adapted to this project)

Each step writes one file into `projects/fawha/` and is committed when it is done.

| Step | Move | Skill | Output |
|---|---|---|---|
| 0 | Outside-in analysis | none | `site-analysis.md` (this file) |
| 1 | Users and market | none (answers from you and the client) | `context.md` |
| 2 | Stress-test the redesign goal | `/grill-me` | answers feed the brief |
| 3 | Single source of truth | `/design-brief` | `brief-interrogated.md`, `engagement.md` (scope: web, app or PWA, MFS) |
| 4 | Baseline audit with evidence | `/heuristic-evaluation` | `critique-notes.md` (the "before") |
| 5 | Journey and screens, web and mobile | `/information-architecture` | `ia-map.md`, `ia-map.html` |
| 6 | Design system (evolve the brand, do not replace it) | `/design-tokens` | `tokens.md` plus a component list |
| 7 | Time-boxed build tasks | `/brief-to-tasks` | `tasks.md` |
| 8 | Redesigned screens: mix builder (mobile), bag with delivery threshold, checkout with zones and payment, order confirmation and tracking | `/frontend-design` | `screen.html` and siblings |
| 9 | Critique the redesign | `/design-review`, `/persona-acid-test` | added to `critique-notes.md` |
| 10 | Case study | none | `case-study.md`, then `career-vault/02-portfolio-story.md` |

**Steps 1 to 3 need you.** They are decisions about the client's users and goals, and they stay yours. From step 4 on I can do most of the drafting, and you correct it.
