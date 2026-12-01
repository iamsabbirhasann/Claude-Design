---
created: 2026-12-01
type: report
status: draft
tags: [fawha, change-report, before-after, case-study]
---

# Change report: what changed from fawha.com, and why it should sell more

**Status:** page 01 (Home, with the builder) is designed and tested at 360px and 1440px. Pages 02 to 07 and the new screens follow once this direction is approved; their planned changes are listed below so the client can see the whole picture now.

**How to read the "why":** each reason ties to a finding in `../before/site-analysis.md` (F1, F2 and so on). None of it is a promise. Each change has a number in the brief's success criteria, and whether it worked shows up there after launch.

---

## Page 01: Home (built: `01-home.html`)

Compare `../before/screenshots/desktop-01-home.jpg` with `screenshots/desktop-01-home-hero.jpg` and `desktop-01-home-builder.jpg`. Compare `mobile-01-home` with `mobile-01-home-hero`, `-glass-jar` and `-contents`.

**Note:** rows 1, 4 and 5 below describe v1. v2 (further down) moves the builder out of the hero, directly beneath it, and replaces the gram steppers with fill to size.

| # | Before | After | Why it should bring more orders |
|---|---|---|---|
| 1 | The hero is a slogan ("Make room for goodness") with two buttons. The builder sits on another page, two clicks away (F17) | **The hero is the builder.** The first screen asks you to pick a container and start filling | The thing that makes Fawha different is the first thing people touch. A Facebook visitor who would leave after one screen now leaves having already started a box |
| 2 | The 12-jar box is never mentioned anywhere | **The 12-jar box leads**, shown as a real 4 × 3 box. The big jar is one tap away | The box is the giftable, photographable format, and it is a bigger basket by design (12 jars, not one). That attacks F1 (delivery fee larger than the basket) |
| 3 | Each jar holds one mix; there is no way to do singles and mixes in one order | **Every small jar can hold one item or a mix** (tap one ingredient for a single, two to four for a mix). Copy to next jar and Fill empty jars like this make 12 jars fast | It matches how people actually buy: almonds for the desk, a mix for the parents, in one box and one delivery fee |
| 4 | 12 ingredient rows in a long list, about 1,200px tall, with the jar left behind as you scroll (F18) | **All 12 ingredients on one compact grid** (4 × 3 on desktop, 3 × 4 on mobile). Nothing to scroll past | On desktop the whole builder, box, ingredients and total, fits in the first screen. On a phone the box and the full ingredient grid take about two screens instead of five |
| 5 | Big jar: a 12-row stepper list. Over capacity, the button greys out with "reduce amounts" and no number (F19) | Tap to add 50g, then an editor with 44px −/+ buttons and 50g, 100g and 250g chips. The jar shows Mini, Midi or Full and says **"about 229g over the Full jar"**, with **Scale it down to fit** | The buyer is never stuck at a dead button. They know by how much they are over and can fix it in one tap |
| 6 | The total and delivery appear only in the bag; delivery is a flat ৳80 (F1, F9) | **The total includes delivery from the first jar.** The zone is a choice (Dhaka ৳60, Outside ৳120), and a free-delivery bar shows "Add ৳414 more for free delivery" | The fee shock moves from the bag (where people leave) to the builder (where they can add one more thing). That is the core lever for a bigger basket |
| 7 | On mobile the total is above the list, out of sight (F7) | **A sticky bottom bar** shows the total, the progress to free delivery, and Add to bag. It also explains a disabled button: "4 jars left", "Minimum order ৳300, add ৳163 more", "229g over the Full jar" | The buyer always knows the price and what is stopping them, without scrolling back up |
| 8 | No minimum or maximum order (F2) | Minimum and maximum are enforced and explained at the moment they apply. Both are client settings | No more ৳0.73 almond orders carrying a ৳80 delivery. Very large orders go to WhatsApp instead of failing silently |
| 9 | The contact phone is a placeholder, and there are no reviews (F3, F5) | **A trust row** right under the builder: phone and WhatsApp with hours, packed the same day, every payment method, a replacement promise. A reviews section is laid out, with **slots for real reviews only** | A first-time COD buyer decides whether the shop is real before paying. These four lines answer that question at the moment of doubt |
| 10 | 5 quick starts are hidden inside the builder | **"Start from a favourite"** cards, and the same presets as chips under the builder. Each one loads into the jar you selected, or into the big jar | Undecided visitors get a one-tap start, then make it theirs |
| 11 | "The Pantry Edit" shows 6 products with a + that adds 100g | **Singles by the pack:** 100g, 250g and 500g chips with the price on each (F14) | Shoppers think in packs, not grams. The price per pack removes the arithmetic |
| 12 | Newsletter by email (F24) | **WhatsApp opt-in** for new picks and restock alerts | It reaches people where they already are. This is a hypothesis; measure the opt-in rate |
| 13 | Delivery and payment terms appear nowhere on home | **A plain FAQ:** fees, the free threshold, every payment method, the prepay saving, jar size, "Do I need an account? No" | It answers the four questions people otherwise send by message before ordering |
| 14 | Decorative glyphs (✦ ✧ ❋) read out by screen readers (F13); moss and clay text below AA contrast | Glyphs removed. Every text colour now meets AA (`../tokens.md`). Tap targets are at least 44px | Easier to read in daylight on a cheap screen, which is most of the audience |
| 15 | "Admin" link in the public footer (F4) | Removed | Security |

### v2 (2026-12-01): normal hero, and the builder re-thought

Sabbir reviewed v1 (`screenshots/desktop-01-home-v1-review.png`) and confirmed the containers: the small jar is a 50g clear cup, 12 to a box, and the big jar is glass in fixed 250g, 500g and 1kg sizes.

**Hero.** Home now opens with a normal, photo-led hero: one headline, one line of copy, two CTAs (Build your 12-jar box, Fill a glass jar), a trust line, and the two formats as photo cards. The builder sits directly below it, and every CTA lands there in the right mode.

**What was weak in the v1 builder, and the fix:**

| v1 problem | Why it mattered | v2 fix |
|---|---|---|
| The big jar was set in free grams, with an "over capacity" error | The glass jar comes in fixed sizes, so free grams was the wrong model and the error state only existed because of it | **Fill to size.** Pick 250g, 500g or 1kg; the jar is always exactly that full. The buyer sets each ingredient's **share** (1× to 6×), and grams and percentages update live. The over/under error is gone |
| A mix in a small jar was always an even split | No way to say "mostly almonds, a little raisin" | The same share control works for each 50g jar, plus an **Even split** reset |
| The 12 slots all read "Mix · 4" | You could not tell jars apart without opening each one | Each slot shows the **mix name** (Energy, Protein), the single item's name, or "Almond + Cashew +1", and **its price** |
| No signal when a jar was full | Tapping a fifth ingredient did nothing, silently | The tray says "Jar is at 4 ingredients" and greys out the rest |
| Moving between jars meant hunting for the next empty slot | Slow over 12 jars | **Next empty jar →** button; Copy to next and Fill empty jars like this stay |
| The preset chips scrolled sideways, hiding three of the five (visible in the v1 screenshot) | Hidden choices go unused | The chips wrap, so all five are visible |
| Honey could go into a 50g dry cup (F11) | Liquid honey in a cup of dry nuts makes a sticky mess, and the live copy already says honey is separate | Honey is **glass jar only**. Decided by Sabbir, 2026-12-01 |
| The slot drawing was a generic jar | It did not match the real product | Slots are drawn as clear cups with a lid line, and the glass jar has a gold lid, matching the reference photos |

### New brand: Clean Pantry (2026-12-01)

Sabbir chose to retire the old visual brand and start fresh. The top bar is gone, so the page opens straight on the header and the hero.

| Before (live site) | After | Why |
|---|---|---|
| Cream and paper backgrounds, forest green buttons, clay accents | White and warm off-white surfaces, **ink-black** primary buttons, **saffron** as the only accent (badges, meters, the headline highlight, the selected state) | Twelve clear cups of nuts and fruit are already colourful. A quiet interface lets the food be the colour, and white reads as clean and food-safe |
| Playfair Display serif with DM Sans | **Manrope 800** headlines with **Inter** body | Modern, minimal and premium at large sizes. Inter's tabular figures keep prices and grams aligned |
| 22px rounded cards everywhere | 12px cards, 8px controls | Precise rather than bubbly |
| Shadows on cards | Flat surfaces with 1px lines; one shadow, for the mobile sheet only | Less visual noise on a small screen |
| Moss and clay text below AA contrast | Every text colour at least 5.9:1; saffron is never used as text | Readable in daylight on a cheap phone |
| Logo: forest "f" mark and FAWHA wordmark | **Unchanged**, by decision | The logo is the client's; it is the one place the forest green stays |

**Kept on purpose:** the logo, the product photography of each ingredient, and the friendly tone of voice.

### v3 (2026-12-01): everything the redesign had missed, plus minimal luxury and responsive fixes

Sabbir pointed out that the live shop holds more than v2 showed. A second read of the live data (the builder's product feed, `mix-builder.js` and the shop cards) found **12 things v2 had dropped or got wrong**. All are fixed in v3:

| # | Missed in v2 | Fixed in v3 |
|---|---|---|
| 1 | The home shop section showed 6 of the 12 products | **Shop all twelve**, with category filters (Nuts, Seeds, Dates, Dried Fruits, Honey) |
| 2 | Product descriptions were dropped | Every card carries the live description |
| 3 | Names were shortened ("Apricot", "Sunflower") | The live names are used ("Dried Apricot", "Sunflower Seed") |
| 4 | Categories were missing from the builder | Category filter chips above the ingredient grid |
| 5 | **A "low stock" label on Pistachio was invented** (4,974g in stock) | Removed. Low stock now comes from the real stock figure below a threshold (1,000g, a placeholder), and no product is under it today |
| 6 | The live piece estimate ("≈ 208 pieces") was dropped | Back in the contents list: "20g · 40% · about 17 pieces", from each product's real piece weight |
| 7 | The jars were drawn with the whole-pile product photos | They now use the live site's **single-piece sprites** (`/assets/sprites/*-piece.png`), so a jar looks like loose nuts in a cup |
| 8 | The preset descriptions were dropped | Kept as hints on each preset |
| 9 | The Our Story content had gone from home | A short story band: "Goodness, by the handful." |
| 10 | Product cards did not link to a product page | Image and name link to the product page (page 03, next) |
| 11 | The "checked again before confirming" reassurance was dropped | Back under the summary |
| 12 | Tablet widths were broken. At about 960px the box went one column wide and each cup became huge (Sabbir's screenshot) | Fixed. See the layout below |

**6 jars per row.** The box is now 6 × 2 at every width, so it stays compact: about 250px tall at 1024px, 224px at 768px, and 114px at 360px. On phones under 560px, the label under each jar is hidden and the selected jar's contents appear in the panel below.

**Responsive layout, tested at 360, 768, 1024 and 1440px with no horizontal scroll:**

| Width | Builder | Ingredients | Shop |
|---|---|---|---|
| Under 760px | One column; sticky total bar | 3 per row | 2 per row |
| 760 to 1079px | One column; sticky total bar | 4 per row | 3 per row |
| 1080px and up | Box and ingredients on the left, sticky summary on the right | 6 per row (matching the 6 jars) | 4 per row |

**Minimal luxury finish:**
- **Type.** Manrope drops from 800 to 600 with tighter tracking, and the body copy is lighter. Small-caps eyebrows (22% tracking) open each section with a fine saffron rule.
- **Buttons.** Uppercase, letter-spaced, with near-square corners (4px). Cards are 6px.
- **Accent.** The saffron highlight bar on the headline is gone. Saffron now appears only as hairlines, dots and meters.
- **Surfaces.** Thin 1px borders, generous section spacing (64 to 96px), and no card shadows.
- **Trust.** Trust points sit in a ruled band, and reviews are set as large quotes.
- **Footer.** It moves from a heavy dark block to a light, ruled one.

---

## Planned for the other pages (not built yet)

| Page | Main changes | Why |
|---|---|---|
| 02 Shop | Pack chips and the price per pack on every card; stock state; "Add to my box" | One-tap add, and people discover items to put in the box |
| 03 Product | Description, origin, storage, nutrition, real reviews, pack chips, "goes well with" (F23) | Gives the buyer something to judge quality by, and raises the basket |
| 04 Build Your Mix | Merged into Home; the old URL opens the home builder | One builder, not two |
| 05 Bag | Card layout on mobile (F15), a real mix thumbnail (F8), zone fee, free-delivery bar, **one prepay line: "Pay with bKash or Nagad and save ৳20"** | Fewer exits at the bag; more prepaid orders, attacking the 7% failure rate |
| 06 Checkout | Area picked from a list (F9), total pinned on mobile (F16), then the payment step | Fewer addresses that cannot be delivered to, and no surprise totals |
| 07 Contact | Real phone and WhatsApp first, the form second | People in this market call or message; very few fill in forms |
| New | Payment (all BD methods, 8 states), Confirmation with "save my details" (OTP), Sign in by phone OTP, Account with one-tap reorder, Order tracking, Admin panel | Repeat orders, prepay, and an admin team that packs faster |

## Placeholders the client must replace before launch

Each is marked with a dashed outline in `01-home.html`:

- grams per small jar (50g)
- box packing price (৳100)
- free-delivery threshold (৳1,000)
- minimum (৳300) and maximum (৳15,000) order
- prepay saving (৳20)
- replacement window (48 hours)
- the phone and WhatsApp number
- the reviews

## How we will know it worked

From `../brief-interrogated.md`, measured over the 3 months after launch:

- delivery fee under 20% of the average order
- average order value up 25%
- failed orders down from 7% to 4%
- 30% of orders prepaid
- a first-time buyer on a phone builds a box and reaches payment without scrolling back to check the total (hallway test with five people)

### v3.1 (2026-12-01): the box holds 6 jars

Sabbir clarified that "6 ta kore" means **a box of 6 jars**, not 6 per row. The box is now 6 × 50g (300g), shown as one row of six cups at every width. Earlier rows in this report that say "12-jar box" describe v1 to v3 and are kept as history.

- The jars now fill with 16 piece sprites each, so a full 50g cup reads as full.
- One effect to watch: a box of six 50g jars of the cheapest items (peanut, seeds) costs about ৳130 with packing, below the ৳300 minimum (placeholder). The builder explains this and suggests a glass jar. **The client should set the minimum with the 6-jar box in mind.**

### v4 (2026-12-01): a builder a first-time buyer understands on a laptop, and a posh hero

**The problem Sabbir saw (1366 × 768 laptop):** a new visitor landed on the builder and could not tell what to do. The reasons:

- The instructions were spread across three panels.
- The ingredients sat below the fold, under the box.
- The order summary took a whole column.
- Nothing said "start here".

**What changed in the builder:**

| v3 | v4 | Why it is easier |
|---|---|---|
| No visible sequence | **Three numbered steps**, always on screen: 1 Pick a jar, 2 Tap what goes in, 3 Add to bag. The current step is outlined, and finished steps turn saffron with a tick | The buyer always knows where they are and what is next |
| A big box panel, then the ingredients below it | **A slim strip of 6 jars** on top (a jar icon, "Jar 1", and its contents), then **the ingredients and the selected jar side by side** | At 1366 × 768 the jars, all 12 ingredients, the selected jar and the total fit in one screen (measured: content ends at 567px, the order bar starts at 691px) |
| The tray title said "Jar 3 · 50g" | The tray asks **"What goes in jar 3?"**, and a guide line under it changes with the state: "Tap an ingredient to add it to jar 3", then "Added. Tap more to make a mix", then "Jar 3 has 4 ingredients, the most it holds" | The page explains itself, one sentence at a time |
| Tiles with a hidden tick | Every tile shows **+**, which turns into **✓** when added. On first visit the tiles **pulse** gently twice | Tapping is obviously the action |
| "Next empty jar" was a small chip in a tools row | A **"Next: jar 4 →"** primary button in the selected-jar panel, plus "Same in all empty jars" | Moving on is one obvious tap |
| Presets filled only the selected jar | On an empty box, **"Fill all six with a favourite"** fills the whole box in one tap | The fastest path for undecided buyers: one tap, then Add to bag |
| Grams and a parts multiplier (2×) | Grams, about how many pieces, and the **percentage** of the jar, with − and + | Percent is easier to read than "2×" |
| A summary column on desktop and a sticky bar on mobile | **One order bar at every width:** the total, the progress to free delivery, the delivery zone, payment methods and the Add button | One place for the total and the button, on every device |

**Hero:**
- It went from two photo cards on cream to a **dark, single-image hero**: ink background, a warm saffron glow, and the clear-cup photo in an arched frame with a fine gold ring.
- Two small glass badges sit on the image ("6 × 50g", "12 ingredients").
- The headline is set in light and semibold Manrope ("The good stuff, **weighed by hand** for you."), with a gold primary button.
- The header sits on the dark hero.
- On phones the photo moves above the headline, so the first screen still shows the product.

**Known limit:** the hero photo is Sabbir's 415px reference shot. It is sharp at the displayed size on a normal screen but soft on retina screens. **Fawha needs one high-resolution product photo (at least 1200px wide) before launch.**

Tested at 1366 × 768, 768 × 1024 and 360 × 780: no horizontal scroll and no JavaScript errors. The full flow was run end to end: fill jar 1, Next, fill jar 2, Same in all empty jars, and the step 3 Add button shows ৳425.

### v4.1 (2026-12-01): three colours and a new mark

- **Colours cut from about 45 values to three families: ink, white and saffron** (see `../tokens.md`). Green, amber, blue, the forest logo green and the 12 per-ingredient bar colours are gone. Why: one accent means saffron always means "this matters" (the CTA, progress, what you selected), so the buyer is never asked to decode colour.
- **New mark:** a fine ring with a lowercase f and a saffron dot, ink on light and white on the dark hero. It is also the favicon. It keeps the "f." from the live site, but it drops the forest-green tile that clashed with the new palette. **The client must approve the mark change.**

### v4.2 (2026-12-01): no hidden charge in the total

**Bug Sabbir caught:** a 1kg pistachio glass jar showed ৳850 for the ingredients but ৳970 in total. Delivery explains ৳60 of the gap. The other ৳60 was the **glass jar and packing charge** (a placeholder: ৳30 for 250g, ৳40 for 500g, ৳60 for 1kg, and ৳100 for the 6-jar box). v4 had dropped the summary column that listed it, so the charge was in the total but **nowhere on screen**. A charge the buyer cannot see is the fastest way to lose trust at checkout.

**Fix:** every part of the total is now on screen.
- **Order bar:** "Items ৳850 + jar ৳60 + delivery ৳60", where the total used to be shown as one sum. It wraps on a phone, so nothing is cut off.
- **Jar panel:** "1000g · ৳850 + ৳60 jar · single".
- **Size cards:** "৳910 with jar", and before anything is added, "Jar ৳60".

Checked: 1kg honey gives items ৳300 + jar ৳60 + delivery ৳60 = ৳420 (৳480 outside Dhaka). 1kg pistachio gives ৳850 + ৳60 + ৳120 = ৳1,030 outside Dhaka.

**Client to decide:** charge for the jar separately like this, or build it into the price per 100g? The live site charges a flat ৳15 "Jar & packing" for any size.

### v5 (2026-12-01): one landing page, one theme, one bag

**Decision (Sabbir):** the jar, box and packing are **included in the price per 100g**. There is no separate charge, and the FAQ says so. **The client should check whether the per-100g prices need to rise to cover the jar.**

**Why the page felt like several websites stitched together:**
- Each section had its own heading style, its own card style and its own background.
- Trust appeared twice, as a band and in the story.
- The WhatsApp block floated alone.
- The shop cards had three price buttons that did not say what they did.

**One theme, applied everywhere:**
- **One rhythm of surfaces.** Dark at the top, the middle and the bottom (hero, Why Fawha, footer), with light sections between them. The dark sections bookend the page; the light ones carry the work.
- **One section header.** Every section opens the same way: an eyebrow with a saffron rule, a title, and one line saying why the section is there.
- **One card.** A 1px line, a 6px radius and white. The builder, the products and the reviews all use it.
- **Three colours:** ink, white and saffron.

**The page, in the order a buyer needs it, and why each section is there:**

| # | Section | Surface | What it is for | Why it sits here |
|---|---|---|---|---|
| 1 | Hero | Dark | The promise ("weighed by hand"), the two ways to buy, three facts (packed today, COD, a phone number) | A Facebook visitor decides in seconds whether to stay. One message, one photo, one obvious button |
| 2 | Build your own | Warm | The main way to buy: a 6-jar box or a glass jar, in three steps | 75% of orders include a custom mix. It is the product, so it comes first |
| 3 | Shop by the pack | White | The second way to buy: one ingredient in 100g, 250g or 500g | For the buyer who just wants almonds, and for topping up to the minimum or to free delivery |
| 4 | Why Fawha | Dark | The story, plus four promises (packed today, pay how you like, a person answers, replacement) | Trust comes after the buyer has seen the product and the prices, at the moment they are deciding |
| 5 | Reviews | White | Proof from real buyers (slots only, no invented quotes) | Social proof right after the promises backs them up |
| 6 | Delivery and payment | Warm | The five questions people ask before a first order, with "Is the jar included?" added | The last doubts before paying, answered without a message |
| 7 | Footer | Dark | The WhatsApp opt-in, then navigation and contact | The WhatsApp block folded into the footer, so it stops floating alone |

The separate trust band was cut, because the hero facts and the Why Fawha promises already cover it.

**How the shop section works now** ("Just one thing? Pick a pack."):
1. A three-step line under the header says what to do: choose a pack size, see the price, add to bag.
2. Each card has a **pack selector** (100g, 250g, 500g; 250g is selected by default). The big price updates with it, and the price per 100g stays under it for comparison.
3. **Add** puts that pack in the bag. The card shows a saffron "In bag · 1" tag, and the bar updates.

**One bag for everything, and one bar with two modes:**
- **While the builder is on screen,** the bar is about **this box or jar**: "This 6-jar box ৳184 · jar included · delivery ৳60", and its button **adds the box to the bag**. When the box is done, it says "Added to your bag. Build another, or shop by the pack below."
- **Anywhere else,** the bar is about **the bag**: "1 item · delivery ৳60 · minimum order ৳300", and its button is **View bag** (or **View bag · checkout** once the minimum is met).
- The free-delivery meter and the minimum order are always worked out on the whole bag plus the box being built. A ৳184 box can go into the bag, and the buyer is told how much more reaches the ৳300 minimum, "here or from the shop".

Tested at 1366 × 768, 768 × 1024 and 360 × 780 with no horizontal scroll and no JavaScript errors. Flow checked:
- An Energy box (৳184) goes into the bag.
- A 500g almond pack (৳365) is added to it.
- The bag shows 2 items for ৳609 including delivery.
- A 1kg honey glass jar shows ৳300 with no jar charge.

### v5.1 (2026-12-01): buttons fixed

- **Hero:** "Shop by the pack" was squeezed into a narrow, four-line box at tablet width. Button labels no longer wrap; the button row wraps instead. Both hero buttons now measure 52px tall.
- **Shop card:** the solid black size tabs and the black square ADD button looked heavy and unfinished, and repeated across 12 cards they made a wall of black. Now:
  - The card is borderless, on a warm image well.
  - Name and price per 100g sit on one line.
  - The sizes are quiet pills, and the selected size gets a thin ink outline.
  - **One full-width outline button says exactly what it adds, and for how much:** "Add 250g ৳183". It fills ink on hover, and once the product is in the bag.
  - The "1, 2, 3" helper line was cut, because the button now says it.

### v6 (2026-12-01): checked against "58 rules for beautiful UI design" (Bakusevych, uxdesign.cc), and a real design system

**What the redesign already did:**
- **Empathy (1–4):** context.md, and a Dhaka buyer on a phone.
- **Focal point and hierarchy (7, 9):** one hero and one button.
- **Essentialism (11–16):** 3 steps, smart defaults (250g, Dhaka), and progressive FAQ.
- **Guidance (18–22):** guide line, steps, the bar's next action.
- **Colour (29, 30, 34):** contrast checked, one palette, the accent marks the action.
- **Imagery (36, 40):** real product shots.
- **Progress (56):** steps and the free-delivery meter.

**What was missing, and the fix:**

| Rule | Gap in v5 | Fix in v6 |
|---|---|---|
| 47 One design system, a single source of truth | Tokens existed only as text in `tokens.md`; each page had its own CSS | **`after/fawha-ds.css`**: primitives, semantic tokens, base, layout and components. `build-ds.py` syncs it into every page, and `design-system.html` is the visual reference |
| 8 Grid system | Every section had its own column ratio (1.15:1, 1:1.1, 1:1.6, 1fr + 22rem) | **A 12-column grid.** Splits are 7 + 5, 8 + 4 and 5 + 7 only, with one gap token |
| 23, 27 Type hierarchy, limit styles | About 12 ad-hoc sizes (1.75, 2.25, 3.25, 3.5rem…) and 5 letter-spacing values | **Eight type roles** (`.t-display` to `.t-overline`), four weights, five tracking values. Measured: display 68px desktop / 36px mobile, section titles 36 / 28px |
| 5, 28 Spacing rhythm | Off-scale gaps (1, 2, 6px) and 40 / 72px sections | **A 4px, nine-step scale** (4 to 96). Sections are 64 / 96px |
| 48, 49 Limit patterns, predictable behaviour | Seven button-like styles (.btn, .gold, .line, .sm, .addbtn, .link, .chip) and three different "pick one" controls | **Button: 3 kinds × 3 sizes**, plus a block and a split (label + price) layout. Selection is exactly three controls: chip, segmented and tile. Measured: every large button 52px, medium 44px, small 36px |
| Touch target (rule 2 context: phone users) | Category and zone chips were 32px | Chips are 36px, and **44px on touch screens** |
| 22, 38 Feedback, micro-interactions | Adding to the bag gave no global signal | Buttons press to 0.98; **the bag count bumps** when something is added |
| 31 60-30-10 | Not stated | Documented: 60 white, 30 ink, 10 saffron |
| 33 Semantic colour | No error colour (removed with the 3-colour rule) | **One functional error red, for forms only**; success is ink + ✓ |
| 52 Content guidelines | None | Content rules in `tokens.md` and the DS page: money, weight, button verbs, message tone |

**Deliberately not applied:**
- **Gamification and variable rewards (53, 57)** do not fit a premium pantry brand.
- **Video (39)** is too heavy for buyers on 4G.
- **Personalisation (54)** comes with accounts: saved mixes and reorder (later screens).
- **Social sharing (58)** waits for real reviews.
