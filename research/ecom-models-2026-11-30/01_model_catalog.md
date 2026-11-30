# Ecommerce model catalog for a two-person team (2026-11-30)

Research date: 2026-11-30 unless a source says otherwise. Labels follow CLAUDE.md section 5: VERIFIED (primary page read today or in an earlier repo pass), ESTIMATED (third party, vendor or course seller, with link), ASSUMED (our placeholder), UNKNOWN (not found). No math is done in this file. Totals and per-order profit belong to `scripts/economics.py`, `scripts/channels.py` and `scripts/money_math.py`.

Companion file: `models.json` in this folder (one object per model, same facts).

Short codes used below: R14 = `research/business-models-2026-11-14.json`; R03 = `research/fast-test-2026-11-21/03_fulfillment_and_money.md`; R04 = `research/fast-test-2026-11-21/04_reality_and_benchmarks.md`; RHT = `research/high-ticket-2026-11-19/system_and_mechanics.md`; RSYN = `reports/full-synopsis-2026-11-19.md`; RCE = `research/launch-plan-2026-11-22/01_creator_economics.md`; RSK = `research/launch-plan-2026-11-22/04_skeptic_products.md`; RMO = `research/models-2026-11-19/outputs.json`; RCP = `data/channel_params.json`.

## 0. Who this is for

- **Team.** Dhruv (software: stores, funnels, automations, money-math scripts; 10 to 20 hours a week) and Brian (performance creative strategist: ad creative, landing pages, email, organic; co-founder, 10+ hours a week).
- **Constraints from the owner interview (Nov 30).** Up to about $5,000 over 6 months including ads. Cash first, then a durable brand. Dropship-type models preferred; buy stock only after a product is proven (10+ happy customers). Some risk, managed with caps on ad and payment accounts. Niches open. Channels: own Shopify plus Meta and organic first; open to TikTok Shop with creators and to Amazon once the financial and logistical models are clear (section 3 and 4).
- **Existing work this builds on (not redone).** `research/business-models-2026-11-14.json` (9 models scored), `research/models-2026-11-19/outputs.json` (per-order math), `research/high-ticket-2026-11-19/system_and_mechanics.md`, `research/fast-test-2026-11-21/03_fulfillment_and_money.md` and `04_reality_and_benchmarks.md`, `research/launch-plan-2026-11-22/01_creator_economics.md` and `04_skeptic_products.md`, `reports/full-synopsis-2026-11-19.md`.

## 1. Short answer

1. 28 models are catalogued in section 5. Eight fit the constraints at least partly and use the team's edge; the rest either need inventory before proof, build someone else's brand, or do not use creative and store speed.
2. **Top 5 for this team (judgment, ranked):**
   1. **One-product branded store on a US-stock dropship source** (models 2 and 3). No stock, 2 to 8 day delivery, fastest test, and every lever (offer, page, creative volume) is a team skill. Weakness: thin margin after Meta CAC; the repo's $149 kit shows +$13.24 first-order profit and +$1.69 in the tough case on dropship cost (`model_compare.py`).
   2. **Pre-order validation on the own store, then a small owned batch** (models 26 and 7). Sells before buying stock, which is exactly "stock only after proof". Weakness: FTC shipping-time duties and Shopify reserve triggers for pre-orders.
   3. **TikTok Shop seller with owned stock and creator affiliates** (model 14), as step two once a product has sold. Highest virality fit; acquisition is a commission per sale. Weakness: 31-day payouts for new sellers, 2-day dispatch rule, stock required.
   4. **Brand-partner growth deals** (model 18). Fastest cash with zero inventory; it is Brian's job plus Dhruv's builds. Weakness: builds no asset of our own unless equity is negotiated; the only sourced term sheet is one agency (20% of net retail revenue).
   5. **Virtual private label via an agent** (model 8) as the bridge from dropship to own brand: branded packaging from one unit (CJ claim), US warehouse after a 100-unit pre-stock. Weakness: fees unpublished; China-stock delivery fails the 2 to 8 day rule.
3. **Amazon FBA** is the best per-order economics in repo math once stock exists (+$43.21 first order on the kit) but needs stock before the first sale and 8 to 14 weeks; the Barkfare hero's bulk batch in repo math ($6,976 for 150 kits) is larger than the whole $5,000 budget. It is a scale lane after proof, not a start.
4. **Two repo inputs look stale or wrong** and change results: TikTok referral fee (scripts use 8%; TikTok's own page shows 6%), and Meta CPA medians (scripts use the Aug 2025 to Jul 2026 snippets; Triple Whale's Nov 2025 to Oct 2026 page is newer). Details in section 2.

## 2. Repo inputs checked for staleness (data/channel_params.json and scripts/channels.py)

| Input | In repo | Found today | Action suggested (not changed here) |
|---|---|---|---|
| TikTok Shop referral fee | `channels.py` line 182 uses `referral_fee_pct_reported_since_aug_4_2026` = 8% (ESTIMATED, delzonic.com, no primary source) | TikTok Seller University fee page, "Updated at 10/08/2026": 6% for Pet Supplies, Home Supplies, Automotive and Motorcycle, Phones and Electronics, Computers and Office Equipment; base = customer payment + platform discount - tax, shipping included. No 2026 change mentioned (VERIFIED, fetched 2026-11-30). | Run both 6% and 8%; confirm in Seller Center after signup. Treat 6% as the primary figure. |
| TikTok new-seller 3% promo | `new_seller_promo_rate` 3% (FastMoss) | Not on TikTok's fee page (UNKNOWN) | Keep out of base case. |
| Amazon referral fee | `amazon_fba.referral_fee_pct` is null; `channels.py` falls back to 15% | sell.amazon.com/pricing: Pet Supplies 15% (22% veterinary diets), Home and Kitchen 15%, Automotive and Powersports 12%, Consumer Electronics 8%, Sports and Outdoors 15%, Toys 15%, Everything Else 15%, Clothing tiered 5/10/17%; minimum $0.30 (VERIFIED, 2026-11-30) | Fill the null with these values. |
| Amazon new-seller incentives | "10% back on first $50k ..., $200 Vine credit, $400 inbound credit" (ESTIMATED) | Pricing page today: Professional sign-up includes "10% back on the first $50,000 in branded sales"; new-to-Amazon brands can get "over $50,000 in automatic referral-fee waivers for their first year"; "over $50,000 in credits, bonuses, and benefits"; no end dates (VERIFIED) | Eligibility terms not read; check before modeling. |
| Amazon payout timing | "every 14 days; DD+7 reserve" (ESTIMATED, not re-verified) | Amazon staff forum posts: standard reserve is 7 days after delivery date; a post quotes an update "on March 12, 2026" moving accounts to DD+7 (ESTIMATED, forum) | Consistent; keep. |
| Amazon FBA fees, storage, inbound | Goat Consulting and NovaData tables (ESTIMATED) | Not re-checked against Seller Central (login). Peak fees Oct 15, 2026 to Jan 14, 2027 not in the table (repo note). | Keep; add peak fees if selling in Q4. |
| Amazon FBA capacity | not in repo | Forum: new professional accounts active in FBA under 39 weeks get no capacity limit; a Mar 2026 vendor post says new sellers face stricter caps (ESTIMATED, conflicting) | Check in Seller Central at signup. |
| Meta CPA medians | pets $38.51, home $47.93, electronics $51.86 (Aug 2025 to Jul 2026, snippets) | `04_reality_and_benchmarks.md` read Triple Whale's Nov 2025 to Oct 2026 page: pets $39.23, home and garden $48.61, electronics $51.06 (VERIFIED, Nov 21) | Update the params to the newer page. |
| FBT fee | $2.86 to $4.28 per unit (FastMoss, Jun 2026) | Third party: a new FBT fee schedule took effect Nov 1, 2026; returns moved to per-unit fees Jun 1, 2026; 60 days free storage is most cited, one source says 30 (ESTIMATED) | Mark stale; read the Seller Center rate card. |
| Walmart approval note | "Application with US business (EIN), W-9 ..." (ESTIMATED) | Walmart's own page (updated Sep 2, 2026) also requires "A history of Marketplace or eCommerce success", GTIN/UPC with a GS1 prefix, and "A B2C U.S. warehouse with returns capability" or WFS; SSN not accepted (VERIFIED) | Update; this blocks Walmart for a store with no history. |
| Etsy eligibility | "general knowledge, verify" | Etsy help (search summary): a production partner may only make the seller's own designs; selling items the seller did not design and buyers did not personalize violates policy (ESTIMATED) | Keep the note; now sourced. |

## 3. Amazon in depth (FBA private label and FBM)

### 3a. Every fee, with source

| Fee | Amount | Label and source |
|---|---|---|
| Selling plan | Professional $39.99/month; Individual $0.99 per item sold | VERIFIED, sell.amazon.com/pricing, 2026-11-30 |
| Referral fee | Pet 15%; Home and Kitchen 15%; Automotive 12%; Consumer Electronics 8%; Sports 15%; Toys 15%; Everything Else 15%; minimum $0.30 | VERIFIED, same |
| FBA fulfillment fee | By size and weight. Small standard 2026: $3.32 (2 oz) to $3.96 (16 oz). Large standard: $3.73 (4 oz) to $6.67 (3 lb); 3 to 20 lb: $6.97 base + $0.08 per 4 oz above 3 lb. Over-$50 price band adds about $0.26. 2027 rates rise (e.g. large standard 3 lb $6.85) | ESTIMATED, Goat Consulting (updated Nov 9, 2026) and MyAmazonGuy, in `data/channel_params.json` |
| Fuel and logistics surcharge | 3.5% on FBA fulfillment fees | ESTIMATED, NovaData (rates checked Sep 16, 2026) |
| Holiday peak fulfillment fee | Oct 15, 2026 to Jan 14, 2027; amounts not in our sources | ESTIMATED (period), UNKNOWN (amount) |
| Monthly storage | Standard size $0.78 per cu ft Jan to Sep, $2.40 Oct to Dec; oversize $0.56 and $1.40 | ESTIMATED, NovaData |
| Aged inventory surcharge | From 181 days: $1.28 per cu ft (181 to 210 days) rising to $6.68 (331 to 365 days) | ESTIMATED, Goat Consulting |
| Inbound placement fee | Minimal split: $0.27 (small standard up to 12 oz), $0.40 (large standard up to 20 lb), $1.28 (large bulky 21 to 50 lb) per unit; $0 with Amazon-optimized splits | ESTIMATED, NovaData |
| Low-inventory-level fee (2027) | e.g. $0.89 small standard, $0.97 large standard up to 3 lb, when cover is under 14 days | ESTIMATED, Goat Consulting |
| Returns processing fee | 2026: apparel, shoes, watches, jewelry, handbags only. From Feb 1, 2027: non-apparel above category return thresholds (e.g. $2.30 large standard up to 4 oz) | ESTIMATED |
| Inbound freight to Amazon | Route-dependent | UNKNOWN; needs a forwarder quote |
| Vine reviews | $0 for 1 to 2 units, $75 for 3 to 10, $200 for 11 to 30; plus the units given away | ESTIMATED, SellerSprite and NovaData |
| PPC cost per purchase | Pets $13.10; home and garden $17.76; electronics $25.02; all $13.98 (established brands). Platform average ACoS 29.6% | ESTIMATED, Triple Whale and Ad Badger. New-ASIN launch PPC budget: UNKNOWN |
| Brand Registry | Needs a USPTO trademark application (pending accepted). USPTO fee page returned 403 today | Rule ESTIMATED; fee UNKNOWN |

### 3b. Cash tied up and for how long

- **Before the first sale:** product deposit and balance, freight, duty, prep and labels, inbound fees, photos, Vine units. All paid before Amazon sells a unit. Supplier deposit terms: UNKNOWN until quotes.
- **Lead time:** 8 to 14 weeks from order to first sale (repo, ESTIMATED).
- **After the sale:** Amazon disburses about every 14 days, with each order's funds held until 7 days after delivery (DD+7; ESTIMATED from Amazon staff forum posts).
- **Repo money math for the Barkfare kit:** 150 kits by sea to a warehouse is about $6,976 up front (`money_math.py`, bulk_sea); per order at FBA, +$43.21 first-order profit (+$36.66 tough) using the $13.10 pets PPC median (`model_compare.py`). ESTIMATED inputs.

### 3c. How stock physically gets there

1. Factory (China) makes the batch. Sample first.
2. A freight forwarder moves it by air or sea, ideally DDP (duty paid). Duty about 23 to 41% on China goods in 2026 (repo, ESTIMATED).
3. Units need FNSKU labels and Amazon prep. Either the factory labels them, or a US prep center does.
4. Inbound to Amazon warehouses chosen by Amazon (placement fees above), or via the partnered carrier.
5. Check-in, then the listing goes live with Prime.
- **FBM alternative:** stock sits at Dhruv's home or a 3PL; he ships by USPS within Amazon's handling time; no Prime badge; Amazon prepaid return labels required (ESTIMATED). Agencies report 20 to 40% lower conversion without Prime (ESTIMATED, vendor).
- **Dropship on Amazon:** allowed only if we are the seller of record and nothing in the box names another seller; buying from another retailer to ship to the customer is prohibited (ESTIMATED, Amazon staff forum post quoting policy).

### 3d. Minimum viable order and time to first sale

- **Repo view:** 200 to 500 units "to rank and avoid stock-outs" (ESTIMATED, R14). Jungle Scout survey: 25% of sellers started under $1,000, 64% under $5,000; 48% launched within 3 months; 22% profitable within 3 months, 13% not yet profitable (VERIFIED vendor survey, survivor bias).
- **FBA capacity:** new accounts under 39 weeks may have no limit (forum, ESTIMATED); conflicting vendor report.
- **Time to first sale:** FBA 8 to 14 weeks; FBM 5 to 8 weeks (repo, ESTIMATED).

### 3e. What a $5,000 start would look like (steps, inputs only; totals by script)

1. Prove the product off Amazon first (own store or pre-orders) to 10+ happy customers. Cost: the store test lane.
2. File a trademark application (fee UNKNOWN, USPTO page blocked) so Brand Registry and the 10% back on the first $50,000 apply.
3. Professional plan $39.99/month (VERIFIED).
4. Order the smallest batch the factory and the per-unit freight allow. For the current hero this is the open problem: the repo's 150-kit sea batch is about $6,976, above the budget. A lighter or cheaper hero, or FBM from the existing home batch, is the only way in under $5,000 (judgment).
5. Freight and inbound: forwarder quote (UNKNOWN), inbound placement $0 to $0.40 per unit for large standard (ESTIMATED).
6. Reviews: Vine $200 for 11 to 30 units, possibly offset by a $200 Vine credit (ESTIMATED).
7. Launch PPC: benchmark CPA $13.10 pets for established brands; new-listing CPA and budget UNKNOWN.
8. Cash returns in 14-day cycles after DD+7.
- **Run in scripts:** `channels.py amazon_fba` with the VERIFIED referral rates above, the FBA fee row for the real weight, and the batch size that fits.

## 4. TikTok Shop in depth (seller with owned stock, and affiliate creators)

### 4a. Every fee, with source

| Fee | Amount | Label and source |
|---|---|---|
| Monthly fee | $0 | ESTIMATED, FastMoss (repo) |
| Referral fee | 6% (pet, home, automotive, electronics, computers); base = customer payment + platform discount - tax, includes shipping paid by the customer | VERIFIED, TikTok Seller University, updated 10/08/2026 |
| Referral fee, third-party report | 8% "since Aug 4, 2026" | ESTIMATED, delzonic.com; conflicts with TikTok's page |
| Payment processing | Bundled in referral fee | ESTIMATED, FastMoss |
| Affiliate commission | US average about 13%; pet standard 12 to 15%, competitive 15 to 18%; home standard 10 to 12%; targeted home 15 to 22%; pet average listed 13.1% | ESTIMATED, Hamster Garage, Short Form Nation, Hubfluence |
| Commission vs volume | Across 298 products, median orders about 350 at both 10% and 20% commission | ESTIMATED, FastMoss |
| Shop Ads commission | At least one third of the standard affiliate rate | ESTIMATED, Short Form Nation |
| Smart promotion fee | About 3.5% of GMV (+1% in campaigns), required for Flash Sales | ESTIMATED, FastMoss |
| Refund admin fee | 20% of the original referral fee, capped at $5 per SKU | ESTIMATED, FastMoss |
| Return shipping share | Seller pays 20% (score 4+) or 50% (under 4) | ESTIMATED, FastMoss |
| Return rates | Home 10 to 15%; electronics 10 to 18% | ESTIMATED, Short Form Nation |
| Free samples | Seller pays unit plus shipping; creator must have TikTok Shop sales in the last 120 days and post within 14 days; seller approves | VERIFIED rule (Seller University, updated 11/20/2026); cost ESTIMATED $15 to $75 per sample |
| Samples with no video | 60 to 80% | ESTIMATED, GRIN via Short Form Nation |
| FBT fulfillment | $2.86 to $4.28 per unit (Jun 2026); a new schedule reported from Nov 1, 2026; 60 days free storage (one source says 30) | ESTIMATED, FastMoss and amzprep; possibly stale |
| GMV Max ads | About $50/day minimum to exit learning; TikTok suggests $100 to $200/day; ROAS benchmark UNKNOWN | ESTIMATED, FastMoss |
| TikTok ads CPA | Median $17.07 all; $19.33 home and garden | ESTIMATED, Triple Whale and Sovran |

### 4b. Cash tied up and for how long

- **Stock and samples are paid before any sale.** TikTok requires the seller to "maintain ownership of the inventory" (VERIFIED).
- **Payout clock starts at delivery.** New or probation sellers: 31 days after delivery; then 8, 5 or 1 day by score; a reserve portion can be held 30 days from delivery (VERIFIED, Seller University, in R03). Repo example: an order placed Nov 30 settles about Jan 8 (script output in R03).
- **Probation caps:** Beginner tier up to 50 orders a day and 100 products; caps can be cut to 5 during checks (VERIFIED, R03).
- **Shop Performance Score** needs at least 30 orders in 90 days to exist (VERIFIED).

### 4c. How stock physically gets there

1. **From a factory:** batch to Dhruv's home (air, DDP) or to a US 3PL, or to an FBT warehouse.
2. **From a US supplier:** allowed only if we own the inventory. Whether per-order purchases from a US dropship app count as owning it is UNKNOWN; TikTok lists CJ, Supliful and Trendsi as dropship integrations yet keeps the ownership rule (R03). Needs a written answer before use.
3. **Dispatch:** in transit within 2 business days, delivered within 6 (Standard), 3 (Express); 95% on time to keep a shipping option; Late Dispatch Rate over 10% brings enforcement (VERIFIED, R03). Home shipping works if Dhruv scans parcels every 1 to 2 days.
4. **No China-direct:** US sellers cannot use international third-party suppliers or consolidation services (VERIFIED).

### 4d. Minimum viable order and time to first sale

- **Repo plan:** 30 to 50 units plus 20 to 30 creator samples (ESTIMATED, R14). Brands at $0 to $12.5k/month GMV send about 30 samples a month (single blog, ESTIMATED).
- **Time:** approval 1 to 3 business days (ESTIMATED); first sale from own videos or ads in week 1 is possible; affiliate sales need sample transit plus up to 14 days to post (VERIFIED rule).
- **Benchmarks:** median selling video 2,039 views, 9 units, $330 GMV; 3.64 units per 1,000 views; 86.8% of selling videos were paid-boosted; zero-sale videos excluded (ESTIMATED, Hubfluence, Oct 2026 sample). Pet GMV per unit $36.94, far below a $149 kit, so pet data is a weak guide (RCE).
- **Concentration:** top 1% of sellers about 60% of GMV; bottom half about 0.1% (VERIFIED, Marketplace Pulse, Jun 2026).

### 4e. What a $5,000 start would look like (steps, inputs only; totals by script)

1. Prove the product on the own store first (10+ happy customers), then buy the first owned batch that covers own-store orders plus creator samples.
2. Register the shop (LLC or sole proprietor; bank name must match exactly, VERIFIED).
3. Post Dhruv's AI-twin or voiceover demos from the shop account (disclosed; no "I used it" claims, CLAUDE.md) and Brian's hooks; these can sell in week 1.
4. Open collaboration at the category's standard commission; send free samples only to creators with recent Shop sales (VERIFIED rule); log each sample and video in a tracker Dhruv builds.
5. Boost videos that sell with GMV Max at the minimum daily budget (about $50/day, ESTIMATED) under the CLAUDE.md kill rules.
6. Plan cash for the 31-day settlement plus the reserve: two batches can be paid for before the first payout lands (judgment).
- **Run in scripts:** `channels.py tiktok_aff` with referral 6% and 8%, commission per category, samples per order, and return share.

### 4f. TikTok Shop affiliate creator (no inventory)

- Eligibility: US, 18+, 1,000 or 5,000 followers (sources conflict); under 5,000 enter a 30-day Creator Pilot (ESTIMATED). Seller-bound accounts have no follower minimum but promote only their own shop (ESTIMATED, repo).
- Income: commission only; earnings highly skewed; mid-tier median $680/month (ESTIMATED, weak).
- Fit: cheap research lane for Brian's hooks, not a brand.

## 5. The catalog (28 models)

### 1. General dropshipping, China-shipped (AliExpress, CJ China stock, DSers)

- **Difficulty:** beginner. Fast to set up, but profit is rare; easy to start, hard to keep.
- **Cash to start:** no sourced figure. Store trial plus app plus ad test. Repo fast-test lane sized the whole test at $500 to $1,000 (R03). No sourced total.
- **Inventory:** no. Never; supplier ships each order.
- **Gross margin or cost share:** 20% to 50%.
- **Acquisition cost and channel economics:** Meta cost per purchase medians for established brands: $39.23 pets, $48.61 home and garden, $51.06 electronics (Triple Whale, Nov 2025 to Oct 2026, VERIFIED in R04). New stores run in Meta's learning phase, which Meta says 'usually' has a higher CPA.
- **Time to first sale:** Hours to about a day once ads run (creator tests, ESTIMATED, R04). Shopify median for stores that ever sell: about 3 weeks (VERIFIED, R04).
- **US delivery:** 10 to 15 business days transit after processing (Zendrop China, vendor claim); 15 to 30 days AliExpress (ESTIMATED). R03.
- **Main fees:** Shopify Basic about $39/month; Shopify Payments 2.9% + $0.30; app $0 to $79/month (Zendrop, DSers etc., VERIFIED in R03); duty on every parcel since de minimis ended (repo, R14).
- **What the team's edge adds:** Creative and fast store builds raise click and conversion rates, but cannot fix 2 to 4 week delivery.
- **How it fails:** Slow delivery drives refunds and chargebacks; Meta customer experience score falls; Shopify reserves; ad spend before any profit; copycat stores.
- **Platform and legal risks:** FTC Mail Order Rule on shipping times; Meta restrictions that can follow Dhruv's profile to client accounts (R03); Shopify reserves (e.g. 10% for 120 days, VERIFIED); TikTok Shop US bans international third-party suppliers (VERIFIED, R03); out of scope under CLAUDE.md section 2.
- **Sellable asset:** Weak. Flippa ecommerce average 1.55x profit (H1 2026); a store with no brand, no stock control and no repeat buyers sits at the bottom of that range (judgment).
- **Fits our constraints:** no: no inventory fits, but China-direct parcels break the premium rules in CLAUDE.md section 2 and burn ad accounts the team needs.
- **Labels:** margin: VERIFIED (Shopify blog quote, in R04); cac: VERIFIED benchmark for established brands; new-store CAC UNKNOWN; delivery: VERIFIED vendor claim; asset: ESTIMATED
- **Sources:** repo: research/fast-test-2026-11-21/03_fulfillment_and_money.md (checked 2026-11-21) | repo: research/fast-test-2026-11-21/04_reality_and_benchmarks.md (checked 2026-11-21) | repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | ESTIMATED (marketplace data): https://flippa.com/blog/ecommerce-valuation-multiples-h1-2026-data/ (updated Oct 2, 2026; fetched 2026-11-30)

### 2. US-warehouse dropshipping (Zendrop US, CJ US, Spocket, TopDawg, AliExpress US-stock)

- **Difficulty:** beginner. Same setup as general dropshipping; harder part is finding US stock with margin.
- **Cash to start:** $600 to $1,000. Repo estimate for a store plus test orders plus UGC plus $400 Meta test (R14). Float: each order is paid to the supplier before Shopify pays out.
- **Inventory:** no. Never at test stage. Move to own stock after proof.
- **Gross margin or cost share:** 20% to 50%.
- **Acquisition cost and channel economics:** Same Meta benchmarks as above. Repo extender example: US-stock unit $76.99 against $47.50 China-shipped, so speed costs margin (R04). Repo dropship row for the $149 kit: pre-ad $51.75, Meta $38.51, first-order profit $13.24, tough case $1.69 (RMO).
- **Time to first sale:** Days once ads run (ESTIMATED). Store build plus supplier test order first.
- **US delivery:** 4 to 8 business days Zendrop US (up to 10 in Q4); CJ US 2 to 7 days; TopDawg 2 to 5 days (all vendor claims, R03).
- **Main fees:** Shopify plan and 2.9% + $0.30; app $29 to $99/month (Zendrop, Spocket, Syncee, VERIFIED R03); TopDawg $0.75 to $1.50 per order (VERIFIED R03).
- **What the team's edge adds:** Strong: Brian's creative lifts CTR and conversion, Dhruv builds the store, kit builder and order forwarding fast. Short delivery keeps the ad account healthy.
- **How it fails:** Stock-outs at US suppliers (Zendrop one-star: '85% of our orders were affected by stock availability issues', R03); no custom branding on Zendrop US products; returns go to the seller; thin margin after Meta CAC.
- **Platform and legal risks:** Meta restrictions; Shopify reserves; FTC Mail Order Rule; catalog items also on Amazon at lower prices (R04, RSK); IP if the item copies a patented design.
- **Sellable asset:** Weak to medium. Only the brand, email list and pixel data transfer; supplier relationships are not exclusive.
- **Fits our constraints:** yes: no inventory, US delivery, test-before-stock; matches the repo fast-test lane. Margin is thin and must pass economics.py.
- **Labels:** cash: ESTIMATED (repo planning figure); margin: VERIFIED (Shopify) as a general range; delivery: VERIFIED vendor claims; cac: VERIFIED benchmark, new-store UNKNOWN
- **Sources:** repo: research/fast-test-2026-11-21/03_fulfillment_and_money.md (checked 2026-11-21) | repo: research/fast-test-2026-11-21/04_reality_and_benchmarks.md (checked 2026-11-21) | repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | repo: research/models-2026-11-19/outputs.json (model_compare.py) | repo: research/launch-plan-2026-11-22/04_skeptic_products.md (checked 2026-11-22)

### 3. One-product branded store (hero product, own name, dropship or small batch behind it)

- **Difficulty:** medium. Needs a real hero product, offer design and creative volume; the team has both skills.
- **Cash to start:** $600 to $1,400. Low end is the US dropship path, high end is a 10 to 50 unit air batch shipped from home (R14 models 1 and 2).
- **Inventory:** no. Optional small batch for samples and the first 30 to 100 orders; bulk only after proof (CLAUDE.md).
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** Meta benchmarks above. Shopify: 41% of stores launch with a single product (VERIFIED, R04). Motion: about 4% of creatives from small advertisers become winners (VERIFIED, R04).
- **Time to first sale:** 3 to 6 weeks with supplier vetting and a sample (R14); days if a US dropship source is used.
- **US delivery:** 2 to 8 business days required by CLAUDE.md; met by US stock or own batch.
- **Main fees:** Shopify Basic about $39/month ($1/month first 3 months, CLAUDE.md); 2.9% + $0.30; supplier or 3PL fees.
- **What the team's edge adds:** Highest of all store models: offer stack, 3 page versions, weekly ad volume and a profit tracker are exactly the Davie Fogarty levers the repo adopted (RSYN section 13).
- **How it fails:** Hero not proven at the target price (RSK: 'proven' prices belonged to branded sellers; generic versions sell for a third to a half); CAC above break-even; supplier quality.
- **Platform and legal risks:** Patents near some heroes (4Knines, K9 Sport Sack, RSK); Meta account health; FTC claims and shipping rules.
- **Sellable asset:** Medium. A brand with reviews, email list and repeat buyers can sell at the ecommerce multiples above (Flippa top quartile 2.75x profit).
- **Fits our constraints:** yes: this is the repo's chosen model (Barkfare) and fits $5,000 with dropship or small-batch testing.
- **Labels:** cash: ESTIMATED (repo); margin: UNKNOWN until supplier quotes (product-specific); cac: VERIFIED benchmark
- **Sources:** repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | repo: research/fast-test-2026-11-21/04_reality_and_benchmarks.md (checked 2026-11-21) | repo: research/launch-plan-2026-11-22/04_skeptic_products.md (checked 2026-11-22) | repo: reports/full-synopsis-2026-11-19.md | ESTIMATED (marketplace data): https://flippa.com/blog/ecommerce-valuation-multiples-h1-2026-data/ (updated Oct 2, 2026; fetched 2026-11-30)

### 4. Niche store (many products for one customer, e.g. dog car travel, desk setup)

- **Difficulty:** medium. More SKUs to source and keep in stock; creative must sell a store, not one hero.
- **Cash to start:** no sourced figure. No sourced figure. Same tools as dropship; more supplier test orders.
- **Inventory:** no. Dropship add-ons until one sells (CLAUDE.md rule for add-ons).
- **Gross margin or cost share:** 20% to 50%.
- **Acquisition cost and channel economics:** Same Meta benchmarks. Higher AOV from bundles is the lever; repo's lesson is that cheap bundles do not earn a premium price (CLAUDE.md, sales check Nov 13).
- **Time to first sale:** Similar to dropship (days to weeks).
- **US delivery:** Depends on each supplier; mixed carts can split into several parcels (judgment).
- **Main fees:** As dropship.
- **What the team's edge adds:** Good for SEO, email and organic content (Brian) and a kit builder or quiz (Dhruv). Weaker for cold paid ads than a single hero.
- **How it fails:** Spread too thin; no single product strong enough to carry ads; RuffRover pivoted from a general store to one hero (repo example, R14 sources).
- **Platform and legal risks:** As dropship.
- **Sellable asset:** Medium if it has organic traffic and email; low otherwise.
- **Fits our constraints:** partly: fits as Barkfare's add-on layer after a hero works, not as the first test.
- **Labels:** cash: UNKNOWN; margin: VERIFIED general range (Shopify)
- **Sources:** repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | CLAUDE.md section 0 and 1

### 5. Print-on-demand (Printify, Printful; Shopify, Etsy, TikTok)

- **Difficulty:** beginner. No stock and simple tools; the design is the whole difference, so winning is hard.
- **Cash to start:** $100 to $400. Repo estimate (R14).
- **Inventory:** no. Never; printed per order.
- **Gross margin or cost share:** 5% to 10%. Printify says new sellers often start at margins of 5 to 10% (VERIFIED in R04). Repo also cites 17 to 29% after a small ad spend on Printify's own examples (R14).
- **Acquisition cost and channel economics:** Etsy offsite ads take 15% (12% above $10k/year) of attributed sales (ESTIMATED). Printify: sellers average 165 days to their first $1,000 and about 67 listings (VERIFIED vendor data, R04).
- **Time to first sale:** 1 to 4 weeks (R14); 165 days to first $1,000 on average (Printify, R04).
- **US delivery:** Production about 2 to 5 business days at US providers plus transit (Printify blog, ESTIMATED); Express aims at 2-day US delivery.
- **Main fees:** Printify Premium $39/month from Feb 17, 2026 (ESTIMATED, search summary of Printify help); Etsy fees below; Shopify fees.
- **What the team's edge adds:** Medium: Brian's design and hooks matter most here; Dhruv can automate design variants. AI design is easy for everyone, so the edge is small.
- **How it fails:** Commodity designs; low AOV; trademark complaints; holiday production cutoffs.
- **Platform and legal risks:** IP and trademark takedowns (Etsy, Shopify); quality control is remote.
- **Sellable asset:** Low unless a recognised design brand forms.
- **Fits our constraints:** partly: no stock and US-made fit, but margins are thin and the 3-second wow is rare (R14).
- **Labels:** cash: ESTIMATED; margin: VERIFIED vendor statement; delivery: ESTIMATED
- **Sources:** repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | repo: research/fast-test-2026-11-21/04_reality_and_benchmarks.md (checked 2026-11-21) | ESTIMATED (search summary of Printify help and blog): https://help.printify.com/hc/en-us/articles/42641734110225 and https://printify.com/blog/order-processing-and-fulfillment/ (2026-11-30) | ESTIMATED (etsy.com/legal/fees returned 403; values from https://checkoutpage.com/blog/etsy-fees and https://blog.marmalead.com/etsy-fees-explained/, search 2026-11-30)

### 6. Made-to-order and personalized (custom pet portraits, engraved goods; POD or a US maker)

- **Difficulty:** medium. Order-by-order production and proofs; personalization raises refund and support load.
- **Cash to start:** no sourced figure. Similar to POD. No sourced figure.
- **Inventory:** no. Never; made per order.
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** Repo skeptic check: Crown & Paw-style custom pet portraits sell high only under a brand with reviews; generic versions are much cheaper (RSK).
- **Time to first sale:** UNKNOWN.
- **US delivery:** Production plus transit; UNKNOWN per maker. Shopify lists 'custom orders' among reserve risk factors (VERIFIED, R03).
- **Main fees:** POD or maker fees; Shopify or Etsy fees. Etsy allows production partners for the seller's own designs or buyer-personalized items (ESTIMATED, Etsy help).
- **What the team's edge adds:** Good: personalization flows, previews and gifting pages are software Dhruv can build; emotional gift creative suits Brian.
- **How it fails:** Proof errors, remakes, long lead times at holidays, no-return policy disputes.
- **Platform and legal risks:** Shopify reserves for custom-order businesses (VERIFIED, R03); copyright if customers upload others' images.
- **Sellable asset:** Medium if a brand forms (Crown & Paw example, RSK).
- **Fits our constraints:** partly: no inventory, but delivery and refund risk are higher; pet portrait is a possible Barkfare gift add-on.
- **Labels:** cash: UNKNOWN; margin: UNKNOWN; delivery: UNKNOWN
- **Sources:** repo: research/launch-plan-2026-11-22/04_skeptic_products.md (checked 2026-11-22) | repo: research/fast-test-2026-11-21/03_fulfillment_and_money.md (checked 2026-11-21) | ESTIMATED (search summary of Etsy's own help article; etsy.com returned 403): https://help.etsy.com/hc/en-us/articles/23948763872151 (2026-11-30)

### 7. Private label with inventory, own store (factory batch to home, then 3PL)

- **Difficulty:** medium. Needs factory sourcing, freight, duty and stock planning; best unit margin.
- **Cash to start:** $900 to $1,400. Repo estimate for a 10 to 50 unit air batch plus samples, store and $400 ads (R14). Bulk: 150 kits about $6,976 (RMO, money_math.py), which exceeds a $5,000 budget.
- **Inventory:** yes. Small air batch first (the 5-kit trial, about $404, RSYN); bulk by sea after 10+ happy customers.
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** Repo $149 kit: ship-from-home trial first-order profit -$5.64 (tough -$17.19); 3PL bulk +$34.25 (tough +$22.70) at Meta $38.51 (RMO).
- **Time to first sale:** 4 to 7 weeks (factory sample, production, air, store; R14).
- **US delivery:** USPS from home or 3PL: 2 to 8 business days target (CLAUDE.md).
- **Main fees:** Duties about 23 to 41% on China goods in 2026 (repo, R14); 3PL $4.50 to $7.40 per order excluding shipping (R14); USPS Ground Advantage $8 to $12 for 1 to 2 lb zones 4 to 6 (R14).
- **What the team's edge adds:** High: real samples give genuine creative (CLAUDE.md requires real photos); Dhruv's profit dashboard and order tools.
- **How it fails:** Cash tied in stock; tariff changes; slow sell-through; quality defects found too late.
- **Platform and legal risks:** Tariffs (Section 301 changes in 2026, R14); product liability; patent conflicts.
- **Sellable asset:** Strong relative to other models: owned brand, product spec, supplier, reviews.
- **Fits our constraints:** partly: matches 'stock only after proof', but bulk stock for the current hero exceeds $5,000 in repo math.
- **Labels:** cash: ESTIMATED (repo); margin: computed in repo scripts (RMO); fees: ESTIMATED
- **Sources:** repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | repo: research/models-2026-11-19/outputs.json (model_compare.py) | repo: reports/full-synopsis-2026-11-19.md

### 8. White label or 'virtual private label' via an agent (CJ custom packaging, inserts, logo; no or low MOQ)

- **Difficulty:** medium. Agent coordination and pre-stocking packaging; claims of 'no MOQ' need checking.
- **Cash to start:** no sourced figure. CJ says custom packaging can start at 'as low as ONE unit' but publishes no fee list (VERIFIED vendor claim). Moving own stock to a CJ US warehouse needs at least 10 pieces per variant and 100 total (ESTIMATED, R03).
- **Inventory:** yes. Packaging must be in CJ's warehouse before orders ship (VERIFIED, CJ page). Product stock optional (China) or pre-stocked (US).
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** Same Meta benchmarks. Zendrop states custom branding is not available for US-supplier products; branded packaging needs its China fulfillment plus Private Agent (VERIFIED, R03).
- **Time to first sale:** UNKNOWN; packaging lead time not published.
- **US delivery:** China stock: CJPacket 62% in 4 to 9 days, 93% within 12 (CJ data via easync.io, ESTIMATED, R03). US stock: 2 to 8 days (vendor claim).
- **Main fees:** CJ core service free; membership $0 to $59.99/month (ESTIMATED, R03); branding fees UNKNOWN ('often with a small fee or certain order volume', CJ blog, ESTIMATED).
- **What the team's edge adds:** Good bridge: branded unboxing and inserts support Brian's brand story while keeping stock small; Dhruv can automate order flow through CJ's MCP and API (VERIFIED, R03).
- **How it fails:** China-stock delivery too slow for CLAUDE.md; US warehouse needs pre-stock; agent quality varies.
- **Platform and legal risks:** Same delivery rules; TikTok Shop forbids international third-party suppliers (VERIFIED).
- **Sellable asset:** Medium: own brand and packaging, but supply is not exclusive.
- **Fits our constraints:** partly: good as the step between dropship and own batch if US pre-stock of about 100 units fits the budget after proof.
- **Labels:** moq: VERIFIED vendor claim (1 unit packaging); ESTIMATED (US warehouse 10/variant, 100 total); fees: UNKNOWN
- **Sources:** VERIFIED vendor claim: https://cjdropshipping.com/customPackaging (fetched 2026-11-30) | repo: research/fast-test-2026-11-21/03_fulfillment_and_money.md (checked 2026-11-21)

### 9. Amazon FBA private label

- **Difficulty:** expert. Stock, freight, prep, launch PPC and reviews must all work at once; cash tied for months.
- **Cash to start:** $3,000 to $10,000. Repo estimate: inventory 200 to 500 units to rank, freight, Vine, PPC, trademark, photos (R14). Jungle Scout survey: 25% of sellers started under $1,000 and 64% under $5,000 (VERIFIED vendor survey, survivor bias, R04).
- **Inventory:** yes. Before the first sale: stock must be at an Amazon warehouse.
- **Gross margin or cost share:** no general figure. Referral 15% pet, home, sports, toys; 12% automotive; 8% consumer electronics; min $0.30 (VERIFIED). FBA fee, storage and inbound fees in data/channel_params.json (ESTIMATED). Repo $149 kit at bulk cost: +$43.21 first order, tough +$36.66 (RMO).
- **Acquisition cost and channel economics:** Amazon PPC cost per purchase medians: $13.10 pets, $17.76 home and garden, $25.02 electronics, $13.98 all (ESTIMATED, Triple Whale, established brands, RCP). Launch PPC budget for a new ASIN: UNKNOWN.
- **Time to first sale:** 8 to 14 weeks (production, freight, check-in, listing; R14). Jungle Scout: 48% launched within 3 months (R04).
- **US delivery:** Prime speed from Amazon (1 to 2 days typical; not re-verified).
- **Main fees:** Professional $39.99/month (VERIFIED); referral as above; FBA fee by size tier; storage $0.78/cu ft Jan to Sep, $2.40 Oct to Dec; inbound placement $0.27 to $1.28/unit or $0 with Amazon-optimized split; 3.5% fuel surcharge; low-inventory fee; returns fee from Feb 1, 2027 (all ESTIMATED, RCP).
- **What the team's edge adds:** Medium: listing images and A+ content benefit from Brian; Dhruv can build PPC and inventory tools. Amazon rewards rank and reviews more than a 3-second hook (R14).
- **How it fails:** Stock-outs kill rank; copycats and price wars; review cold start; cash locked in slow stock; aged storage fees.
- **Platform and legal risks:** Account suspensions; IP complaints; 2027 fee increases; dropship policy requires seller of record (ESTIMATED).
- **Sellable asset:** Strong historically; aggregator era is over (Thrasio Chapter 11, Feb 2024). FBA businesses are a large share of Empire Flippers listings (ESTIMATED).
- **Fits our constraints:** partly: a later lane after proof. With $5,000 total it is a micro-launch at best, and the Barkfare hero's 150-kit batch alone exceeds the budget in repo math.
- **Labels:** referral: VERIFIED; fba_fees: ESTIMATED (secondary tables); ppc: ESTIMATED; cash: ESTIMATED (repo)
- **Sources:** VERIFIED: https://sell.amazon.com/pricing (fetched 2026-11-30) | repo: data/channel_params.json (checked 2026-11-14 to 2026-11-19) | repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | repo: research/fast-test-2026-11-21/04_reality_and_benchmarks.md (checked 2026-11-21) | repo: research/models-2026-11-19/outputs.json (model_compare.py) | VERIFIED (news): https://www.cnbc.com/2024/02/28/top-amazon-aggregator-thrasio-files-for-bankruptcy.html | ESTIMATED: https://empireflippers.com/switching-to-annual-multiples/ (search summary 2026-11-30)

### 10. Amazon FBM (merchant-fulfilled, ship from home or a 3PL)

- **Difficulty:** medium. Small stock and own shipping are simple; ranking a new listing without Prime is hard.
- **Cash to start:** $700 to $1,200. Repo estimate: small batch plus $39.99/month plus PPC (R14).
- **Inventory:** yes. Before listing (own stock at home or 3PL).
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** Same PPC medians as FBA; agencies report 20 to 40% lower conversion without Prime (ESTIMATED, vendor, RCP).
- **Time to first sale:** 5 to 8 weeks (R14).
- **US delivery:** Own USPS; must meet late-shipment under 4% and cancellation under 2.5% (ESTIMATED, RCP).
- **Main fees:** Professional $39.99/month or Individual $0.99/item (VERIFIED); referral as FBA; own postage; Amazon prepaid return labels required (ESTIMATED, RCP).
- **What the team's edge adds:** Low to medium: same as FBA, without Prime.
- **How it fails:** No Prime badge, no reviews, no rank.
- **Platform and legal risks:** Seller-fulfilled metrics; dropship rules (must be seller of record; no other retailer's packing slips, ESTIMATED).
- **Sellable asset:** Weak.
- **Fits our constraints:** partly: cheap Amazon demand test with the home batch, but weak conversion evidence.
- **Labels:** fees: VERIFIED (plan, referral); conversion: ESTIMATED
- **Sources:** VERIFIED: https://sell.amazon.com/pricing (fetched 2026-11-30) | repo: data/channel_params.json (checked 2026-11-14 to 2026-11-19) | repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | ESTIMATED (Amazon staff forum post quoting policy, search summary): https://sellercentral.amazon.com/forums/t/drop-shipping-policy-reminder/839620 (2026-11-30)

### 11. Amazon wholesale (buy branded stock from distributors, resell on existing listings)

- **Difficulty:** medium. Spreadsheet sourcing and brand approval; no creative edge needed.
- **Cash to start:** $3,000 to $5,000. 'Wholesale typical $3k to $5k' (vendor blogs, ESTIMATED, R14).
- **Inventory:** yes. Before the sale (purchase orders).
- **Gross margin or cost share:** 15% to 25%. Net, per vendor blogs (ESTIMATED, R14).
- **Acquisition cost and channel economics:** Little ad spend; competes for the Buy Box on existing listings.
- **Time to first sale:** 2 to 6 weeks (R14).
- **US delivery:** FBA Prime speed.
- **Main fees:** As FBA.
- **What the team's edge adds:** Low: Dhruv could build sourcing tools; Brian's skill is unused.
- **How it fails:** Brand gating, Buy Box rotation, price drops, slow-moving stock.
- **Platform and legal risks:** Ungating needs distributor invoices, retail receipts generally rejected (ESTIMATED); IP complaints.
- **Sellable asset:** Weak to medium (accounts and supplier lists).
- **Fits our constraints:** no: holds inventory from day one and builds no brand; uses neither team skill.
- **Labels:** margin: ESTIMATED; cash: ESTIMATED
- **Sources:** repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | ESTIMATED (seller forums and vendor guides, search summary 2026-11-30): https://sellercentral.amazon.com/seller-forums/discussions/t/e37c08ec-12a0-4184-b110-16846abba6a2

### 12. Amazon online arbitrage (buy discounted items online, resell on Amazon)

- **Difficulty:** beginner. Easy to start with scanning tools; margins and account risk make it hard to keep.
- **Cash to start:** $1,000 to $5,000. Range shared with wholesale in R14 (ESTIMATED).
- **Inventory:** yes. Before the sale.
- **Gross margin or cost share:** 10% to 20%. Net, vendor blogs (ESTIMATED, R14).
- **Acquisition cost and channel economics:** No ads; competes on existing listings.
- **Time to first sale:** 2 to 6 weeks (R14).
- **US delivery:** FBA Prime speed.
- **Main fees:** As FBA.
- **What the team's edge adds:** None beyond scripts.
- **How it fails:** Gated brands; IP complaints; price tanks.
- **Platform and legal risks:** Retail receipts usually rejected for ungating (ESTIMATED); buying from another retailer and having it ship to the customer is prohibited on Amazon and Walmart (ESTIMATED).
- **Sellable asset:** None to weak.
- **Fits our constraints:** no: no brand, inventory first, no use of the team's edge.
- **Labels:** margin: ESTIMATED; policy: ESTIMATED
- **Sources:** repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | ESTIMATED (seller forums and vendor guides, search summary 2026-11-30): https://sellercentral.amazon.com/seller-forums/discussions/t/e37c08ec-12a0-4184-b110-16846abba6a2 | ESTIMATED (Amazon staff forum post quoting policy, search summary): https://sellercentral.amazon.com/forums/t/drop-shipping-policy-reminder/839620 (2026-11-30) | ESTIMATED (forum quote of Walmart policy, search summary): https://www.geekseller.com/blog/dropshipping-on-walmart-marketplace/ (2026-11-30)

### 13. Retail arbitrage (buy clearance in stores, resell on Amazon, eBay, Walmart)

- **Difficulty:** beginner. Physical sourcing is simple; scale is limited by hours.
- **Cash to start:** no sourced figure. No sourced figure found this session.
- **Inventory:** yes. Before the sale.
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** No ads.
- **Time to first sale:** UNKNOWN.
- **US delivery:** FBA or own shipping.
- **Main fees:** Marketplace fees (Amazon referral 15% default, VERIFIED).
- **What the team's edge adds:** None.
- **How it fails:** Time-bound; ungating; receipts not accepted as invoices.
- **Platform and legal risks:** Brand IP complaints; account health.
- **Sellable asset:** None.
- **Fits our constraints:** no: time-heavy, inventory first, no brand.
- **Labels:** all: UNKNOWN or ESTIMATED
- **Sources:** ESTIMATED (seller forums and vendor guides, search summary 2026-11-30): https://sellercentral.amazon.com/seller-forums/discussions/t/e37c08ec-12a0-4184-b110-16846abba6a2 | VERIFIED: https://sell.amazon.com/pricing (fetched 2026-11-30)

### 14. TikTok Shop seller with owned stock and creator affiliates

- **Difficulty:** medium. Shop setup is quick; 2-day dispatch, probation caps, creator ops and slow payouts need discipline.
- **Cash to start:** $700 to $1,300. Repo estimate: 30 to 50 units, 20 to 30 creator samples at $15 to $75 each, own videos, no monthly fee (R14). Cash float is long: new sellers are paid 31 days after delivery.
- **Inventory:** yes. Before listing: TikTok requires the seller to 'maintain ownership of the inventory' and bans international third-party suppliers (VERIFIED, R03).
- **Gross margin or cost share:** no general figure. Take rate: referral 6% (TikTok page) or 8% (third-party report) plus affiliate commission 10 to 18% plus shipping plus returns; combined about 25 to 30% of price (FastMoss, ESTIMATED, R14).
- **Acquisition cost and channel economics:** Acquisition is a commission per sale: pet average listed commission 13.1% (Hubfluence, ESTIMATED). Median selling video 3.64 units per 1,000 views, but 86.8% of selling videos were also paid-boosted (ESTIMATED, RCE). TikTok ads CPA median $17.07 (ESTIMATED, RCP).
- **Time to first sale:** 3 to 6 weeks (R14); shop approval 1 to 3 business days (ESTIMATED); affiliate sales need sample delivery plus up to 14 days to post (VERIFIED).
- **US delivery:** Must be in transit within 2 business days and delivered within 6 (VERIFIED, R03).
- **Main fees:** Referral 6% for pet, home, automotive, electronics, computers, base includes shipping (VERIFIED, page updated 10/08/2026); repo uses 8% from delzonic.com (ESTIMATED, conflicting); affiliate 10 to 18%; refund admin fee 20% of referral capped at $5; smart promotion fee about 3.5% if used; FBT $2.86 to $4.28/unit (ESTIMATED); no monthly fee.
- **What the team's edge adds:** Very high: in-app checkout turns Brian's hooks into sales without click-out; Dhruv can build creator CRM, sample tracking and order tools. Faces rule: Dhruv's AI twin can post from the shop account with disclosure but never claim personal use (CLAUDE.md).
- **How it fails:** Seller concentration (top 1% about 60% of GMV, bottom half about 0.1%, VERIFIED, R04); 60 to 80% of samples yield no video (ESTIMATED); late dispatch; returns 10 to 18% in home and electronics (ESTIMATED).
- **Platform and legal risks:** Policy churn (shipping mandate on then paused; fee reports conflict); probation order caps; Late Dispatch Rate over 10% brings enforcement (VERIFIED); US regulatory risk to TikTok.
- **Sellable asset:** Medium: shop rating and creator network go with the brand; platform dependency lowers value (judgment).
- **Fits our constraints:** partly: needs owned stock (allowed after proof) and 31-day payouts lock cash; owner wants to see the model first (see deep section).
- **Labels:** referral: VERIFIED 6% on TikTok page; 8% ESTIMATED third-party; payout: VERIFIED; commission: ESTIMATED; cash: ESTIMATED (repo)
- **Sources:** VERIFIED: https://seller-us.tiktok.com/university/essay?knowledge_id=5988482086864682 (page updated 10/08/2026, fetched 2026-11-30) | repo: research/fast-test-2026-11-21/03_fulfillment_and_money.md (checked 2026-11-21) | repo: research/launch-plan-2026-11-22/01_creator_economics.md (checked 2026-11-22) | repo: data/channel_params.json (checked 2026-11-14 to 2026-11-19) | repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | repo: research/fast-test-2026-11-21/04_reality_and_benchmarks.md (checked 2026-11-21) | ESTIMATED (third-party, search summary): https://amzprep.com/tiktok-shop-fulfillment-fees/ (2026-11-30)

### 15. TikTok Shop affiliate creator (promote other sellers' products for commission)

- **Difficulty:** medium. No cash needed, but needs a follower base and daily on-brand video.
- **Cash to start:** $0 to $200. Repo estimate (R14).
- **Inventory:** no. Never; free or refundable samples from sellers.
- **Gross margin or cost share:** no general figure. Commission is the margin: US average about 13% (ESTIMATED); pet 13.1% (ESTIMATED).
- **Acquisition cost and channel economics:** No CAC; content time. Mid-tier creators median earnings $680/month (ESTIMATED, weak, R04).
- **Time to first sale:** 2 to 8 weeks (R14).
- **US delivery:** Seller ships.
- **Main fees:** None to the creator.
- **What the team's edge adds:** High for Brian (content), and a zero-cost lab for hooks and products; AI-person 'I tried it' content is barred by CLAUDE.md.
- **How it fails:** Follower gate: sources conflict on 1,000 or 5,000 followers, under 5,000 enter a 30-day pilot (ESTIMATED); highly skewed earnings; GMV Max AI videos crowd out affiliates (ESTIMATED, R14).
- **Platform and legal risks:** AI disclosure rules; brand bans on AI content; FTC endorsement disclosure.
- **Sellable asset:** Weak (an account with followers; not a brand).
- **Fits our constraints:** partly: zero inventory and cash, but slow and builds no brand; best as a research lane.
- **Labels:** commission: ESTIMATED; eligibility: ESTIMATED, conflicting
- **Sources:** repo: research/business-models-2026-11-14.json (sources checked 2026-11-14) | repo: research/fast-test-2026-11-21/04_reality_and_benchmarks.md (checked 2026-11-21) | ESTIMATED (third-party, conflicting, search summary): https://creatorsagency.co/blog/tiktok-shop-affiliate-requirements-2026 (2026-11-30) | repo: data/channel_params.json (checked 2026-11-14 to 2026-11-19)

### 16. Affiliate and content sites (reviews, buying guides; Amazon Associates and brand programs)

- **Difficulty:** medium. Cheap to build, but traffic takes months and search clicks are shrinking.
- **Cash to start:** no sourced figure. Domain, hosting and content time; no sourced figure.
- **Inventory:** no. Never.
- **Gross margin or cost share:** no general figure. Amazon Associates US: pet 3.00%, home 3.00%, automotive 4.50%, apparel 4.00%, all other 4.00%, luxury beauty 10.00% (VERIFIED).
- **Acquisition cost and channel economics:** Repo: affiliate with paid ads loses money per customer (-$35.56 first order, RMO); affiliates live on free traffic.
- **Time to first sale:** UNKNOWN; SEO typically months (no sourced figure).
- **US delivery:** Merchant ships.
- **Main fees:** None.
- **What the team's edge adds:** Medium: Dhruv builds sites and tools fast; Brian writes. AI makes content cheap for everyone.
- **How it fails:** Google AI summaries cut clicks: 8% click rate with an AI summary against 15% without (Pew, March 2025 data); commission cuts; one-platform dependence.
- **Platform and legal risks:** FTC endorsement disclosure; search algorithm updates.
- **Sellable asset:** Medium: Flippa content sites averaged 2.32x profit, top quartile 4.68x (H1 2026).
- **Fits our constraints:** no: not fast cash; low commissions; no brand of our own.
- **Labels:** commission: VERIFIED; traffic: VERIFIED study; asset: ESTIMATED
- **Sources:** VERIFIED: https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ (fetched 2026-11-30; page undated) | VERIFIED (search summary of primary study): https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/ | ESTIMATED (marketplace data): https://flippa.com/blog/ecommerce-valuation-multiples-h1-2026-data/ (updated Oct 2, 2026; fetched 2026-11-30) | repo: research/models-2026-11-19/outputs.json (model_compare.py)

### 17. High-ticket dealer dropshipping (authorized online dealer for US brands, $500 to $5,000+ items)

- **Difficulty:** expert. Supplier approval, Google Shopping skills, phone sales and freight returns.
- **Cash to start:** $3,000 to $10,000. Fenner: '$3,000 to $10,000 to launch properly' [course seller, ESTIMATED] (RHT).
- **Inventory:** no. Never; supplier ships, often LTL freight. Each order is paid to the supplier by card at order time.
- **Gross margin or cost share:** 15% to 35%. Net after ads 7 to 20% (course seller, ESTIMATED, RHT).
- **Acquisition cost and channel economics:** Google Shopping and Search; CPCs $4.28 to $9.71 on sauna, golf and cold plunge terms (DataForSEO, ESTIMATED, RHT); conversion 0.3 to 1.5% (ESTIMATED).
- **Time to first sale:** Months 1 to 6 (practitioners); setup 0 to 3 months (RHT).
- **US delivery:** Brand-set; LTL freight for large items.
- **Main fees:** Dropship fee $0 to $25 per order (ESTIMATED); restocking 15 to 50% (retailer pages); return freight $750 to $1,800 for saunas (RHT).
- **What the team's edge adds:** Medium: Dhruv builds professional stores that pass dealer review; Brian's paid social skills matter less than Google Shopping.
- **How it fails:** 10 to 20% supplier approval (self-reported); payout holds on large orders; freight damage about 1.24%; revenue without profit (standing desk example).
- **Platform and legal risks:** Shopify and Stripe reserves (VERIFIED examples); chargebacks on $3,000 orders; MAP rules.
- **Sellable asset:** Medium (dealer accounts may not transfer).
- **Fits our constraints:** no: course sellers' own ad budgets ($2,000 to $5,000) and card float per order exceed the plan; reselling other brands as the hero breaks CLAUDE.md section 1 (RHT).
- **Labels:** all: ESTIMATED, mostly course sellers
- **Sources:** repo: research/high-ticket-2026-11-19/system_and_mechanics.md (checked 2026-11-19) | repo: reports/full-synopsis-2026-11-19.md

### 18. Brand-partner growth deals (run an existing brand's marketing for revenue share or equity)

- **Difficulty:** medium. Needs a sales pitch, clean attribution and contracts; the work is the team's core skill.
- **Cash to start:** no sourced figure. Mostly time; the brand pays ad spend in most structures (judgment; no sourced figure).
- **Inventory:** no. Never.
- **Gross margin or cost share:** no general figure. One listed deal: 20% of net retail revenue and 10% of net wholesale, net after ad spend and commissions, with a 90-day probation (GrowMore, ESTIMATED). Hybrid example: $5K base plus 8% (agency blog, ESTIMATED).
- **Acquisition cost and channel economics:** Brand's CAC; the partner's pay depends on the revenue definition. 'Revenue growth and profitable growth are not the same thing' (agency blog, ESTIMATED).
- **Time to first sale:** UNKNOWN; depends on closing a partner.
- **US delivery:** Brand's own fulfillment.
- **Main fees:** Contract terms only.
- **What the team's edge adds:** Very high: exactly Brian's job plus Dhruv's store, funnel and dashboard builds; cash without inventory or product risk.
- **How it fails:** Brand cannot fulfill demand; disputes over attribution; revenue share on thin margins leaves the brand no profit; the brand walks after probation.
- **Platform and legal risks:** Contract and payment risk; no equity data found; ad accounts belong to the brand.
- **Sellable asset:** Weak unless equity is part of the deal (equity norms UNKNOWN).
- **Fits our constraints:** partly: fastest cash with no inventory and the best use of both skills, but builds no brand of our own unless equity is negotiated.
- **Labels:** terms: ESTIMATED (single examples); equity: UNKNOWN
- **Sources:** ESTIMATED (one agency listing, search summary): https://clutch.co/profile/growmore-1 (2026-11-30) | ESTIMATED (agency-side blog): https://ecommercefastlane.com/revenue-share-pricing-ecommerce-brands/ (search 2026-11-30)

### 19. Wholesale reselling of other brands on own store (Faire and direct wholesale)

- **Difficulty:** beginner. Buy from brands with low minimums; but prices are set by the brand and the customer is theirs.
- **Cash to start:** no sourced figure. Brand minimums vary by brand (Faire terms, ESTIMATED). Repo K-beauty example: first order $100 to $200 (ESTIMATED, RMO).
- **Inventory:** yes. Before the sale (small wholesale orders).
- **Gross margin or cost share:** no general figure. Repo: resellers keep 35 to 55% (Closo guide, ESTIMATED, RMO). Repo $25 K-beauty resale: first order -$34.84 with Meta CAC (RMO).
- **Acquisition cost and channel economics:** Low AOV cannot carry Meta CAC (RMO).
- **Time to first sale:** UNKNOWN.
- **US delivery:** Own shipping from stock.
- **Main fees:** Faire Net 60 terms need approval; 'Open with Faire' offers new stores $2,500 to $20,000 of 60-day terms; free returns on the first order with a brand (ESTIMATED).
- **What the team's edge adds:** Low: builds their brands, not ours.
- **How it fails:** Thin margin, MAP, counterfeit risk in some categories (RSYN).
- **Platform and legal risks:** Counterfeits; Korean sunscreens are drugs in the US (RSYN).
- **Sellable asset:** Weak.
- **Fits our constraints:** no for the hero (CLAUDE.md section 1); yes only for add-ons.
- **Labels:** terms: ESTIMATED; margin: ESTIMATED
- **Sources:** ESTIMATED (faire.com returned 403; search summary of https://www.faire.com/support/articles/18524831904667 and Faire help, 2026-11-30) | repo: research/models-2026-11-19/outputs.json (model_compare.py) | repo: reports/full-synopsis-2026-11-19.md

### 20. Subscription box (curated monthly box)

- **Difficulty:** expert. Curation, inventory per cycle, churn and cancellation law.
- **Cash to start:** no sourced figure. No sourced figure; inventory per box cycle is bought before shipping.
- **Inventory:** yes. Each cycle, before shipping.
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** Churn: about 61% of voluntary churn happens at cycles 2 and 3; first-renewal churn pets 27.8% (Recharge, ESTIMATED). Consumer goods monthly churn 6.5% to 7.1% (2024 benchmarks via secondary source, ESTIMATED).
- **Time to first sale:** UNKNOWN.
- **US delivery:** Own or 3PL.
- **Main fees:** Subscription app fees (not researched); Amazon ended its subscription box program on Oct 11, 2024 (ESTIMATED).
- **What the team's edge adds:** Medium: Dhruv can build subscription logic; Brian's retention email. Pet box category is crowded (judgment).
- **How it fails:** Front-loaded churn; CAC paid before LTV arrives (repo LTV note in reel-check-2026-11-22).
- **Platform and legal risks:** FTC click-to-cancel rule vacated July 8, 2025, but ROSCA and more than half of states' auto-renewal laws still apply (ESTIMATED, law firm alerts).
- **Sellable asset:** Medium if retention is good (recurring revenue).
- **Fits our constraints:** no: inventory per cycle and cash-hungry before LTV; better as a refill add-on to a proven hero.
- **Labels:** churn: ESTIMATED; law: ESTIMATED
- **Sources:** ESTIMATED (vendor, search summary): https://getrecharge.com/?p=27190 (Aug 2026) | ESTIMATED (law firm alert): https://www.fenwick.com/insights/publications/eighth-circuit-vacates-ftcs-click-to-cancel-rule (search 2026-11-30) | ESTIMATED (search summary): Amazon ended Subscription Boxes effective Oct 11, 2024 (Seller Forums post, https://sellercentral.amazon.com/seller-forums/discussions/t/9c9ed00b-caf8-4c4a-b4ee-994e2b5c69b2) | repo: research/reel-check-2026-11-22/03_ltv_cac_and_subscriptions.md

### 21. Digital products (guides, templates, presets, courses; Gumroad, Etsy, Shopify)

- **Difficulty:** beginner. No shipping or stock; selling needs an audience.
- **Cash to start:** no sourced figure. Near zero; no sourced figure.
- **Inventory:** no. Never.
- **Gross margin or cost share:** no general figure. Gumroad: 10% + $0.50 per direct sale; 30% on Discover sales; Gumroad is merchant of record and handles sales tax from Jan 1, 2025 (VERIFIED).
- **Acquisition cost and channel economics:** Low price points cannot carry Meta CAC (RMO logic); audience-led.
- **Time to first sale:** UNKNOWN.
- **US delivery:** Instant.
- **Main fees:** Gumroad as above; Etsy fees as below.
- **What the team's edge adds:** Medium: Dhruv can sell tools or templates to the tech-worker niche he knows; Brian can sell creative playbooks. Works as a free bonus in a physical offer stack (Davie Fogarty pattern, RSYN).
- **How it fails:** No audience; copying; refunds.
- **Platform and legal risks:** FTC rules on earnings claims (FTC cases on ecommerce coaching, R04).
- **Sellable asset:** Weak to medium.
- **Fits our constraints:** partly: fast and cheap, but not the 'durable physical brand' goal; best as offer-stack bonuses.
- **Labels:** fees: VERIFIED
- **Sources:** VERIFIED: https://gumroad.com/pricing (fetched 2026-11-30) | repo: reports/full-synopsis-2026-11-19.md | repo: research/fast-test-2026-11-21/04_reality_and_benchmarks.md (checked 2026-11-21)

### 22. Etsy seller (own designs, POD with production partner, personalized)

- **Difficulty:** beginner. Marketplace traffic and simple fees; eligibility rules limit what can be sold.
- **Cash to start:** no sourced figure. $0.20 per listing; no sourced total.
- **Inventory:** no. Never with POD or made-to-order.
- **Gross margin or cost share:** no general figure. Fees about 10 to 11% of order total without offsite ads, up to about 25% with them (ESTIMATED).
- **Acquisition cost and channel economics:** Offsite ads 15% of attributed sales under $10k/year (opt-out allowed), 12% above (ESTIMATED).
- **Time to first sale:** UNKNOWN.
- **US delivery:** Production partner or own shipping.
- **Main fees:** Listing $0.20; transaction 6.5% on item plus shipping; processing 3% + $0.25 (US); offsite ads 15% or 12%; Etsy Plus $10/month optional (all ESTIMATED; etsy.com blocked).
- **What the team's edge adds:** Low to medium: listing SEO and design; no use for paid-social creative.
- **How it fails:** Reselling items the seller did not design or that buyers did not personalize violates Etsy policy (ESTIMATED, Etsy help); copycats.
- **Platform and legal risks:** Shop suspensions for policy; IP takedowns.
- **Sellable asset:** Weak (Etsy shops are hard to transfer; judgment).
- **Fits our constraints:** no for Barkfare hardgoods (generic sourced kits are not allowed); partly for POD or personalized add-ons.
- **Labels:** fees: ESTIMATED; policy: ESTIMATED
- **Sources:** ESTIMATED (etsy.com/legal/fees returned 403; values from https://checkoutpage.com/blog/etsy-fees and https://blog.marmalead.com/etsy-fees-explained/, search 2026-11-30) | ESTIMATED (search summary of Etsy's own help article; etsy.com returned 403): https://help.etsy.com/hc/en-us/articles/23948763872151 (2026-11-30) | repo: data/channel_params.json (checked 2026-11-14 to 2026-11-19)

### 23. Walmart Marketplace (seller-fulfilled or WFS)

- **Difficulty:** medium. Application asks for ecommerce history and GTINs; then similar to Amazon.
- **Cash to start:** no sourced figure. No monthly or setup fee (VERIFIED). Stock needed for WFS or a US warehouse.
- **Inventory:** yes. Walmart requires 'A B2C U.S. warehouse with returns capability' or WFS (VERIFIED).
- **Gross margin or cost share:** no general figure. Referral: pet 15%, home 15%, automotive 12%, consumer electronics 8%, everything else 15% (VERIFIED).
- **Acquisition cost and channel economics:** Walmart ads benchmarks not researched (UNKNOWN).
- **Time to first sale:** Approval about 2 to 4 weeks (ESTIMATED, blogs).
- **US delivery:** WFS or own; Seller Performance Standards apply (VERIFIED).
- **Main fees:** Referral as above; WFS $3.45/unit up to 1 lb and more by weight; storage $0.75/cu ft (ESTIMATED from Walmart page May 2026, RCP).
- **What the team's edge adds:** Low: marketplace search, not creative.
- **How it fails:** Rejection without 'a history of Marketplace or eCommerce success' (VERIFIED requirement); low traffic per listing (judgment).
- **Platform and legal risks:** Retail arbitrage prohibited (ESTIMATED); seller of record for all dropship orders (ESTIMATED).
- **Sellable asset:** Weak alone; adds value to a brand.
- **Fits our constraints:** no now: requires ecommerce history; a later channel for a proven brand.
- **Labels:** referral: VERIFIED; requirements: VERIFIED; wfs: ESTIMATED
- **Sources:** VERIFIED: https://marketplace.walmart.com/referral-fees/ (fetched 2026-11-30) | VERIFIED: https://marketplacelearn.walmart.com/guides/Getting%20started/Onboarding/Before-you-start-selling-on-Walmart-Marketplace (last updated Sep 2, 2026; fetched 2026-11-30) | repo: data/channel_params.json (checked 2026-11-14 to 2026-11-19) | ESTIMATED (forum quote of Walmart policy, search summary): https://www.geekseller.com/blog/dropshipping-on-walmart-marketplace/ (2026-11-30)

### 24. Shopify Collective and US-brand dropship programs (sell other Shopify brands without stock)

- **Difficulty:** beginner. Free app and automatic order forwarding; eligibility for a new store is uncertain.
- **Cash to start:** no sourced figure. Free app; no upfront inventory (VERIFIED).
- **Inventory:** no. Never.
- **Gross margin or cost share:** 20% to 50%. 'Typically can range from 20% to 50%' (VERIFIED, Shopify help).
- **Acquisition cost and channel economics:** Same Meta benchmarks; their brand, our ad spend.
- **Time to first sale:** UNKNOWN; depends on supplier approval.
- **US delivery:** Supplier-set; domestic.
- **Main fees:** Free app; needs Shopify Payments 'with active payouts' and 'trust and fraud criteria' (VERIFIED, R03); Network Intelligence enabled (VERIFIED).
- **What the team's edge adds:** Medium: fast catalog of real US brands for Barkfare add-ons.
- **How it fails:** New store may not pass eligibility (UNKNOWN); thin margin on their price.
- **Platform and legal risks:** Builds their brand; supplier stock outages.
- **Sellable asset:** Weak.
- **Fits our constraints:** partly: allowed for add-ons only (CLAUDE.md section 1).
- **Labels:** margin: VERIFIED; eligibility: UNKNOWN for a new store
- **Sources:** VERIFIED: https://help.shopify.com/en/manual/online-sales-channels/shopify-collective/retailers (fetched 2026-11-30) | repo: research/fast-test-2026-11-21/03_fulfillment_and_money.md (checked 2026-11-21)

### 25. Crowdfunding pre-sales (Kickstarter, Indiegogo)

- **Difficulty:** expert. Needs a novel product, prototype, pre-launch list and months of fulfillment work.
- **Cash to start:** no sourced figure. Prototype, video and pre-launch ads; no sourced figure.
- **Inventory:** no. Produced after funding; backers wait.
- **Gross margin or cost share:** no general figure. Kickstarter fee 5%; Stripe processing 'roughly 3-5%'; no fees if the goal is not reached (VERIFIED). Third parties plan 3% + $0.20 per pledge (ESTIMATED).
- **Acquisition cost and channel economics:** Not researched; 2025 Kickstarter review gives no overall success rate (Open Calls 'close to 80%', VERIFIED).
- **Time to first sale:** Campaign plus production; months (judgment).
- **US delivery:** Months after the campaign.
- **Main fees:** As above.
- **What the team's edge adds:** Medium: campaign pages and pre-launch funnels are the team's skills, but Kickstarter favors novel designs, not generic kits.
- **How it fails:** Late or failed delivery; generic products rejected by backers.
- **Platform and legal risks:** FTC actions against failed crowdfunding delivery exist (not re-checked this session).
- **Sellable asset:** Medium if a novel product brand forms.
- **Fits our constraints:** no: slow cash and needs a novel product; the repo has none.
- **Labels:** fees: VERIFIED; success_rate: UNKNOWN
- **Sources:** VERIFIED: https://help.kickstarter.com/en-us/articles/16236674-what-are-the-fees (fetched 2026-11-30) | ESTIMATED (third-party): https://www.pledgebox.com/post/how-much-does-kickstarter-take (search 2026-11-30) | VERIFIED: https://updates.kickstarter.com/a-year-in-review-2025-kickstarter-highlights/ (Dec 23, 2025)

### 26. Pre-order validation on own store (sell before stock, ship when the batch lands)

- **Difficulty:** medium. Easy to set up; hard to keep honest dates and avoid payment holds.
- **Cash to start:** no sourced figure. Store plus ads; customer money arrives before stock is bought (subject to reserves).
- **Inventory:** no. Bought after pre-orders prove demand.
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** Same Meta benchmarks; pre-order conversion lift or penalty UNKNOWN.
- **Time to first sale:** Days once ads run (judgment).
- **US delivery:** Batch lead time; must be stated and met.
- **Main fees:** Pre-order app required; Shopify Payments authorizations last 7 days, apps take deposits and capture later (VERIFIED, search summary of Shopify help).
- **What the team's edge adds:** High: funnels, landing pages and creative tests are the team's core; Dhruv can build delay-notice automation.
- **How it fails:** Supplier delay forces FTC delay notices and refunds; Shopify lists pre-orders among reserve risk factors (VERIFIED, R03).
- **Platform and legal risks:** FTC Mail Order Rule: ship in the stated time or within 30 days, offer cancellation on delays (CLAUDE.md section 9; R03); reserves.
- **Sellable asset:** Same as the brand it validates.
- **Fits our constraints:** yes: tests demand before any inventory, which the owner wants; pairs with the private-label batch.
- **Labels:** payments: VERIFIED; law: VERIFIED in repo
- **Sources:** VERIFIED (search summary of Shopify help): https://help.shopify.com/en/manual/products/purchase-options/pre-orders/setup and https://help.shopify.com/en/manual/payments/payment-authorization (2026-11-30) | repo: research/fast-test-2026-11-21/03_fulfillment_and_money.md (checked 2026-11-21) | CLAUDE.md section 9

### 27. Holding company of test brands (one LLC, many small brand tests, keep winners)

- **Difficulty:** expert. Running several brands at once splits attention, ad accounts and cash.
- **Cash to start:** no sourced figure. Sum of each test's cash; no sourced figure.
- **Inventory:** no. Per brand, after proof.
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** Per brand. Motion: about 4% of creatives become winners for small advertisers (VERIFIED, R04), so many tests are needed per winner.
- **Time to first sale:** Per brand.
- **US delivery:** Per brand.
- **Main fees:** One Shopify plan per store; one ad account per new portfolio until spend history (Meta allows 1, then up to 3, VERIFIED, R03).
- **What the team's edge adds:** High at maturity: Dhruv's reusable store templates and Brian's creative system lower the cost of each new test (Davie Group runs several brands including The Oodie, ESTIMATED).
- **How it fails:** Stop rule in CLAUDE.md (two failed tests, then review); Thrasio-style overextension (Chapter 11 in Feb 2024).
- **Platform and legal risks:** Meta restrictions follow linked accounts (ESTIMATED, R03); legal liability across brands under one LLC (CLAUDE.md suggests a separate LLC once profitable).
- **Sellable asset:** Strong if winners are spun out as separate brands.
- **Fits our constraints:** partly: the right long-term structure, but $5,000 funds one or two tests, not a portfolio.
- **Labels:** evidence: ESTIMATED
- **Sources:** repo: research/fast-test-2026-11-21/04_reality_and_benchmarks.md (checked 2026-11-21) | repo: research/fast-test-2026-11-21/03_fulfillment_and_money.md (checked 2026-11-21) | ESTIMATED: https://en.wikipedia.org/wiki/Davie_Fogarty (search summary 2026-11-30) | VERIFIED (news): https://www.cnbc.com/2024/02/28/top-amazon-aggregator-thrasio-files-for-bankruptcy.html | CLAUDE.md section 0 and 3

### 28. Multichannel hybrid (TikTok Shop discovery, own store for bundles and repeat, Amazon later)

- **Difficulty:** expert. Several channels, shared inventory and different payout clocks.
- **Cash to start:** $1,000 to $1,600. Repo estimate within the old $1,800 budget (R14).
- **Inventory:** yes. Small batch first, then 3PL or FBT, then FBA.
- **Gross margin or cost share:** no general figure.
- **Acquisition cost and channel economics:** Mix of commission (TikTok), Meta (store) and PPC (Amazon).
- **Time to first sale:** 3 to 6 weeks (R14).
- **US delivery:** Per channel rules above.
- **Main fees:** Per channel.
- **What the team's edge adds:** High, if sequenced one channel at a time.
- **How it fails:** Spread too thin (R14).
- **Platform and legal risks:** Each channel's risks.
- **Sellable asset:** Strongest: diversified brand.
- **Fits our constraints:** partly: the end state, not the start; repo ranked it first on Nov 14 under the old budget.
- **Labels:** all: ESTIMATED (repo)
- **Sources:** repo: research/business-models-2026-11-14.json (sources checked 2026-11-14)
## 6. Cross-model facts that apply everywhere

- **Selling a business later.** Flippa H1 2026 sold-deal averages: ecommerce 1.55x profit (top quartile 2.75x); content sites 2.32x (4.68x); YouTube 1.57x; service 1.43x; SaaS 2.47x (ESTIMATED, marketplace data, updated Oct 2, 2026). Empire Flippers switched to annual multiples on Sep 8, 2026; its 2026 report puts business tiers within 1x to 5x annual SDE or EBITDA (ESTIMATED, search summary). Aggregator-era multiples ended with Thrasio's Chapter 11 filing in Feb 2024 (VERIFIED news).
- **Fake reviews.** The FTC Consumer Reviews and Testimonials Rule took effect Oct 21, 2024. It bans buying, selling or writing fake reviews, paying for reviews that must express a sentiment, undisclosed insider reviews, review suppression by threats, and fake social influence indicators; courts can impose civil penalties for knowing violations. It has "no blanket prohibition on the use of AI-generated avatars", but AI testimonials can be covered if the testimonial is fake (VERIFIED, FTC Q&A, 2026-11-30).
- **Shipping times.** The FTC Mail, Internet or Telephone Order Rule applies to every model where we take the order, including dropship and pre-orders (CLAUDE.md section 9; R03).
- **Payment holds.** Shopify reserves can be a fixed amount or a percentage (examples: $1,000 or 10% for 120 days); risk factors include extended delivery timelines, custom orders, pre-orders and volume surges (VERIFIED, R03).
- **Ad accounts.** New Meta portfolios get one ad account, up to 3 after a campaign delivers and a payment is made; restrictions are reported to follow linked accounts, which puts Dhruv's client work at risk if a store gets flagged (VERIFIED and ESTIMATED, R03).
- **Base rates.** Nobody publishes a dropshipping success rate (VERIFIED, Shopify). RAND: 48.5% of US Shopify merchants above about $1,000 a year report a profit; median revenue $13,880 (VERIFIED, R04).

## 7. Models found that were not on the brief (not researched in depth)

- **Live shopping marketplaces (Whatnot, TikTok LIVE).** Not researched this session. UNKNOWN fees and fit.
- **eBay.** Not researched this session.
- **Selling our own brand wholesale to retailers (Faire brand side).** Brand-side commission not read (faire.com returned 403). UNKNOWN.
- **Temu or Shein seller programs.** Not researched; likely poor fit for a premium brand (judgment).
- **Amazon Handmade.** Not researched.

## 8. What I could not find or verify

- Etsy fee page, Etsy creativity standards, Faire terms, Printful help, USPTO fee page: all returned HTTP 403. Values come from search summaries and third parties (ESTIMATED).
- Amazon FBA fees, storage and inbound fees were not read on Seller Central (login required); repo values come from secondary tables.
- TikTok FBT rate card after Nov 1, 2026: not found on a TikTok page.
- TikTok affiliate creator follower minimum: sources conflict (1,000 or 5,000).
- Whether TikTok counts per-order purchases from a US dropship app as "owned inventory": UNKNOWN.
- Brand-partner deals: only one public term sheet (GrowMore); equity norms UNKNOWN.
- Kickstarter overall success rate for 2025 and category data: not published on the page read.
- Subscription box churn: only secondary summaries of Recharge and Recurly; no 2026 primary figure.
- Cash-to-start for retail arbitrage, niche stores, made-to-order, digital products, Etsy, subscription boxes, crowdfunding, pre-orders and holding companies: no sourced figure (null in models.json).
- New-store Meta CPA, new-ASIN Amazon launch CPA, TikTok GMV Max ROAS: UNKNOWN; benchmarks are for established brands.
- CJ custom packaging and branding fees and lead times: not published.

## 9. Sources read this session (2026-11-30)

- sell.amazon.com/pricing (VERIFIED)
- seller-us.tiktok.com/university/essay?knowledge_id=5988482086864682 (VERIFIED, updated 10/08/2026)
- marketplace.walmart.com/referral-fees/ (VERIFIED)
- marketplacelearn.walmart.com/guides/Getting%20started/Onboarding/Before-you-start-selling-on-Walmart-Marketplace (VERIFIED, updated Sep 2, 2026)
- help.kickstarter.com/en-us/articles/16236674-what-are-the-fees (VERIFIED)
- updates.kickstarter.com/a-year-in-review-2025-kickstarter-highlights/ (VERIFIED, Dec 23, 2025)
- affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ (VERIFIED)
- gumroad.com/pricing (VERIFIED)
- help.shopify.com/en/manual/online-sales-channels/shopify-collective/retailers (VERIFIED)
- cjdropshipping.com/customPackaging (VERIFIED vendor claim)
- ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers (VERIFIED)
- flippa.com/blog/ecommerce-valuation-multiples-h1-2026-data/ (ESTIMATED, updated Oct 2, 2026)
- Search summaries (ESTIMATED): Etsy fees (checkoutpage.com, marmalead.com), Etsy help article 23948763872151, Kickstarter processing (pledgebox.com), Faire retailer terms, Walmart dropship and retail arbitrage (geekseller.com), Amazon dropship policy and DD+7 and ungating (Seller Forums), FBA capacity (Seller Forums, webgility.com), FBT fees (amzprep.com), TikTok affiliate eligibility (creatorsagency.co), Printify Premium and production times, Shopify pre-orders and payment authorization, FTC click-to-cancel vacatur (fenwick.com), Recharge churn (getrecharge.com), Pew AI summaries study, GrowMore rev share (clutch.co), revenue-share pricing (ecommercefastlane.com), Thrasio (cnbc.com), Davie Group (wikipedia.org), Empire Flippers annual multiples.
- Repo files listed in section 0, plus `data/channel_params.json`, `scripts/channels.py` and `research/reel-check-2026-11-22/03_ltv_cac_and_subscriptions.md`.
