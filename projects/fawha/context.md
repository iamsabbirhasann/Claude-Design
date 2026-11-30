---
created: 2026-12-01
type: reference
status: draft
tags: [fawha, context, client, ecommerce, bangladesh]
---

# Context: Fawha

**What this file is for:** who Fawha's users actually are. It overrides the defaults under `Who I am` in `principles/claude-contract.md` wherever the two disagree.

**Source:** client answers relayed by Sabbir on 2026-12-01, plus the outside-in walkthrough in `site-analysis.md`. Lines marked **(guess)** are not from the client yet.

## Client facts

| Topic | Answer | Note |
|---|---|---|
| Prices | Real, as on the site (almond ৳73, pumpkin seed ৳10, honey ৳30 per 100g) | |
| Delivery cost | ৳60 inside Dhaka, ৳120 outside Dhaka | The site charges a flat ৳80. Dhaka buyers overpay ৳20, and the shop loses ৳40 on every order outside Dhaka |
| COD | 2% refused or returned, 93% delivered and confirmed | **5% is unaccounted for.** Cancelled before dispatch? Unreachable by phone? Needs an answer |
| Volume | 257 box orders a week | Check whether "box" means one jar or one order |
| Order mix | 75% custom mix, 73% single product | **Adds up to 148%.** Most likely this is the share of orders that *contain* each, so about 48% hold both. Needs confirming |
| Buyers | Office workers, gym-goers, parents, students, general shoppers | Too broad to design for. See the context block |
| Traffic | Facebook, Instagram, Google, direct to the website | No split by source yet |
| App | Native app is a future plan. Right now the mobile web has to be good | Read as: phase 1 is responsive web, phase 2 is an app. Confirm |
| Goal (next 3 months) | More orders, bigger baskets, more repeat orders, investor-ready brand: all four | **Not a goal yet.** Four equal goals give no way to choose between screens. Rank them in `/grill-me` |
| Contact | A real phone and WhatsApp number exist | The live contact page still shows `+880 1XXX-XXXXXX` |
| Admin link | Client knows about it | Still public in the footer as of 2026-12-01 |

## Context block (Claude draft from the answers, Sabbir to correct)

- The buyer is a Dhaka adult buying a healthy habit for themselves or their family, and 3 in 4 orders hold a custom mix, so the mix builder is the main product, not a side feature.
- Most arrive from a Facebook or Instagram post on a mid-range Android, inside the in-app browser, on 4G. The floor is 360px wide, and the jar and the total must stay visible while they add grams. **(guess on device)**
- They pay cash at the door and trust has to be earned before checkout: a real phone and WhatsApp number, real photos, a delivery date. A polished screen with no proof reads as risky.
- Delivery is the price shock. On a small basket the fee is close to the value of the food, so the fee and the free-delivery threshold have to show up before the bag, not at it.
- Inside and outside Dhaka are two different prices, and the buyer should pick their zone from a list, not type it in.
- A pantry staple is a repeat buy. Someone who built a mix once expects to reorder it in one tap, not rebuild it.
- English UI works for this audience today. Bangla labels at checkout are a test, not a default. **(guess)**
