# 03. No-inventory sourcing: every practical supply route, and the sourcing playbook

Research date: 2026-11-30. Research only. Nothing was signed up for, logged into, contacted, ordered or paid.

Goal from `00_interview.md`: solve sourcing and fulfillment once, so selling becomes a marketing problem. Constraints: US store, no inventory until a product is proven, 2 to 8 business days to a US customer, brandable if possible, Dhruv automates with code, about $5,000 over 6 months. Note: CLAUDE.md section 0 still says the budget is $1,800 with no second tranche. The $5,000 figure comes from the Nov 30 interview. Dhruv should update CLAUDE.md if it replaces the $1,800.

Labels (CLAUDE.md section 5):

- **VERIFIED**: read today on the vendor's or platform's own page. For a vendor describing itself this means "the vendor says this today", not "independently tested". Those cells also say "vendor claim".
- **ESTIMATED**: third-party figure, with source and date. Bias flagged where known.
- **UNKNOWN**: not found, or behind a login we did not use.

No margins, CAC or ROAS are computed here. Fees are quoted as published. Any per-product math must run in `scripts/economics.py`.

Already covered elsewhere and not redone here (read those files for detail): Zendrop, CJ basics, Spocket, AutoDS, Syncee, DSers, Doba, TopDawg, Trendsi, DropCommerce, USAdrop, AppScenic and TikTok Shop rules (`research/fast-test-2026-11-21/03_fulfillment_and_money.md`); TeemDrop, HyperSKU, EPROLO, BuckyDrop, Sup and research tools (`research/platform-winners-2026-11-15/platforms.json`); creator deals (`research/launch-plan-2026-11-22/01_creator_economics.md`); generic twins pricing at a third to half of brand prices (`research/launch-plan-2026-11-22/04_skeptic_products.md`); express freight math for a micro-batch (`research/sourcing-2026-11-15/plan.json`); factories found behind dog-travel brands (`research/sourcing-2026-11-17/README.md`).

---

## 0. The twelve findings that matter

1. **There is no route that is zero inventory, own brand, US-fast and cheap at the same time.** Each route gives up one of the four. Dropship from US stock gives up the brand. Print-on-demand gives up product range. Own-brand gives up "zero inventory". The workable answer is a two-stage line: test unbranded from US stock, then move the proven product into a small branded batch in a pay-per-order US warehouse.
2. **CJ's US warehouse is the cheapest published pay-per-order warehouse found.** CJ's own fee page today: inbound free, inspection free per SKU, storage free for the first 60 days, then $0.63 per cubic meter per day; order processing $0.50 per order up to 1 kg, $0.85 for 1 to 3 kg, $0.93 for 3 to 5 kg; $0.30 per extra piece; kit assembly $1.00 per set. Minimum to stock overseas warehouses: 10 pieces per variant and 100 in total (VERIFIED, cjdropshipping.com/service-fee). Postage is extra and was not on that page (UNKNOWN).
3. **Amazon Multi-Channel Fulfillment (MCF) is the other no-minimum US warehouse, and it ships unbranded.** Amazon's help text says MCF orders ship "in unbranded packaging, at no additional cost" (ESTIMATED, quoted by search summary of sellercentral help page 200332450; the page itself did not render for us). 2026 fees for a 1-unit order, standard 3-day, non-peak: $7.34 (small standard, 4 oz or less) up to $11.75 (large standard, 2 to 3 lb), and postage is included. Storage $0.78 per cubic foot per month Jan to Sep, $2.40 Oct to Dec (ESTIMATED, amzprep.com, page modified Nov 30, 2026; its own peak table has errors).
4. **Big 3PLs do not want a brand at 10 to 100 orders a month.** ShipBob does not publish prices (VERIFIED, shipbob.com/pricing: "All quotes are customized"). Third parties report a $275 monthly fulfillment minimum and about $975 onboarding (ESTIMATED, fitsmallbusiness.com and others). Flexport set a $5,000 monthly minimum from Jan 1, 2026 (ESTIMATED, efulfillmentservice.com, a competitor). ShipMonk $250 minimum, Simpl $750 minimum (ESTIMATED, fulfill.com and Simpl's own blog).
5. **Printful no longer stores your products.** Since Mar 1, 2026 Printful stores only branding materials (pack-ins, custom packaging), not products. Sign-ups for its warehousing closed Aug 1, 2025 (ESTIMATED, search summary of Printful help articles). Printful is now print-on-demand only.
6. **Print-on-demand is the only truly zero-inventory branded route, and it is the best automated.** Printful: 2 to 5 business days production plus 3 to 4 business days US flat-rate shipping, or 1 to 3 express; t-shirt shipping $4.95 first item, $2.20 each extra (VERIFIED, printful.com/shipping). Printify Express targets 2 to 3 business days production plus delivery, US only (ESTIMATED, search summary of Printify help). Both have full public order APIs with webhooks (VERIFIED). The limit: it only fits products where the print or design is the value.
7. **US brand programs mostly cannot be our hero.** Faire does not allow dropshipping to retailers' customers (ESTIMATED, search summary of Faire retailer terms and the Faire Shopify app listing). Shopify Collective requires active Shopify Payments payouts and a trust and fraud check (VERIFIED, Shopify help). Carro quotes custom and is reported to want $5,000 a month in revenue (ESTIMATED). These resell other brands, which CLAUDE.md allows only for add-ons.
8. **No-MOQ branding is real only for the box, not the product, at dropship volumes.** CJ says custom packaging can start "as low as ONE unit" but the packaging must sit in the same warehouse as the product (VERIFIED vendor claim, CJ custom packaging page; ESTIMATED for the same-warehouse rule, CJ guide via search). Zendrop's custom packaging and private label sit behind an invite-only Private Agent Program with an MOQ and upfront payment (ESTIMATED, search summary of support.zendrop.com). Logo on the product itself is "selected products" only at CJ, about $1.50 per item (ESTIMATED, third-party review).
9. **Sourcing agents charge 5 to 10% of order value, more on small orders.** Benchmarks: about 8 to 12% under $10,000, 3 to 4% above $100,000; some charge a $500 to $3,000 monthly retainer (ESTIMATED, agency blogs, biased). Third-party inspection costs about $200 to $350 per man-day in China; Bureau Veritas online booking from $245 (ESTIMATED). Dropshipping agents (HyperSKU, NicheDropshipping, CJ itself) usually take no fee and earn on the product price.
10. **Pre-sale is legal but has hard edges.** Shopify Payments authorizations last 7 days (VERIFIED, Shopify help "Capturing payments"), so a "charge when it ships" pre-order longer than a week needs a vaulted mandate app or a full charge at order. The FTC rule needs a stated ship time or 30 days, a delay notice with a cancel option, and refunds within 7 working days (VERIFIED, ftc.gov business guide). PreProduct, a pre-order app, lists a 5% commission on its Starter plan (ESTIMATED, Shopify listing summary and digismoothie, Sep 25, 2026).
11. **Finding a competitor's exact supplier works, but the free databases block agents.** ImportYeti returned a Cloudflare bot check in Playwright and 403 in WebFetch today. Its data is US ocean bills of lading only; air shipments are not included and importers can request confidentiality (ESTIMATED, Bellingcat toolkit and scraper docs). Image search on 1688 and Alibaba works through browser extensions (AiPrice) or paid Apify actors (ESTIMATED). This step needs Dhruv's logged-in browser or a paid scraper.
12. **The automation picture is strong where it matters.** Full order APIs: Printful (120 calls a minute), Printify (600 a minute), CJ (REST plus an official MCP server with create_order, no pay tool). Zendrop, AutoDS and DSers have MCP servers. Amazon MCF has an API (ESTIMATED, general knowledge of Amazon's SP-API; not re-read today). Doba and TopDawg have APIs only on top plans. Spocket, Syncee and DropCommerce: none found.

---

## 1. The map: eight ways to supply a US store without stock

| # | Route | Inventory | US speed | Own brand | Best use |
|---|---|---|---|---|---|
| A | US-warehouse dropship marketplaces (CJ US, Zendrop US, Spocket, Syncee, AutoDS, DSers + AliExpress US, Doba, TopDawg, Inventory Source, Wholesale2B, Modalyst) | None | 4 to 10 business days stated | No, or very limited | Testing demand fast, unbranded |
| B | US brand resale (Shopify Collective, DropCommerce, Carro; Faire is wholesale only) | None (Faire: yes) | Brand-set, often 2 to 7 days | No, it is their brand | Add-ons for our customer |
| C | Print-on-demand and made-to-order (Printful, Printify, Gelato, Apliiq, Spreadconnect, Gooten) | None | 5 to 9 business days typical; express 2 to 4 | Yes: design, labels, pack-ins | Products where design is the value |
| D | Virtual private label (CJ custom packaging and logo, Zendrop Private Agent, HyperSKU, NicheDropshipping) | Packaging only, or none | China-shipped unless stocked in US | Box yes; product sometimes | After proof, before a full batch |
| E | Sourcing agent plus small branded batch | 10 to 100 units | Depends on where it is stored | Yes | The proven product |
| F | Pay-per-order US storage (CJ US warehouse, Amazon MCF, small 3PLs, Dhruv's home) | Small batch | 2 to 5 days after stock lands | Yes (MCF ships unbranded) | Holding the branded batch |
| G | Pre-order and pre-sale | None until orders exist | Stated date, then 2 to 5 days | Yes | Validating price before buying a batch |
| H | Supplier discovery (competitor's factory) | n/a | n/a | n/a | Cheaper, better source for D and E |

---

## 2. Route A: US-warehouse dropship platforms (new rows only)

The Nov 21 table covers the big ones. New and updated facts today:

| Source | Cost | US delivery stated | Branding | Returns and defects | API / automation | Label |
|---|---|---|---|---|---|---|
| **CJdropshipping, US warehouse fees** (update) | Dropship use free. Stocking your own goods: see section 6 fee table. MOQ to stock overseas: 10 per variant, 100 total. | "As fast as 2 to 7 days" (Nov 21, vendor claim). | Custom packaging and inserts if stocked in the same warehouse; logo on "selected products" (section 5). | Product complaints within 30 days of delivery; lost-parcel claims after 60 days; return postage is the seller's (Nov 21, ESTIMATED). | REST API and official MCP server (Nov 21, VERIFIED). | Fees VERIFIED, cjdropshipping.com/service-fee, today |
| **Inventory Source** | Free directory plan (browse suppliers, preview feeds). Inventory sync only: Starter $199/mo, Power Seller $499/mo. Full automation (orders and tracking): Starter $299/mo with 500 orders then $0.30 each; Power Seller $599/mo with 1,000 orders then $0.20 each. $50/mo per extra integration. "We do not sit as the middleman", no commission. | Supplier-set; "top-tier suppliers in the United States" (vendor claim). | Supplier-set. | Supplier-set. | Shopify, WooCommerce, BigCommerce. Order routing and tracking on Full Automation. | VERIFIED, inventorysource.com/pricing-plans |
| **Wholesale2B** | Conflicting: $29.99/mo Shopify plan plus $2 per order (reviews around Mar 2026) or from $49.99/mo ($37.49 annual) for Store Integration (xpay.sh snapshot, May 2026). Its pricing URL served an unrelated template today. | UNKNOWN | UNKNOWN | UNKNOWN | Listed "API access" without detail. | ESTIMATED; official page unusable |
| **Modalyst** | Free Hobby (25 products), Start Up $35/mo (250), Pro $90/mo (unlimited; about $67 annual). | Supplier-set. | Some brand-name suppliers; resale. | Supplier-set. | Shopify, Wix. API not found. | ESTIMATED, several review sites; official page not read |

Known complaints (from Nov 21, still valid): Zendrop stock-outs after the order is placed ("Around 85% of our orders were affected by stock availability issues", one US merchant, Nov 10, 2026); Spocket billing complaints; "ships from US" labels on AliExpress sometimes wrong, so check the first tracking scan.

Product price versus AliExpress: still UNKNOWN for every platform except one data point. Our own Nov 17 check found a US-stock dog seat extender on AliExpress at $76.99 against $47.50 for a China-shipped listing (repo, `research/sourcing-2026-11-17/README.md`). Treat "US stock costs a lot more" as likely, not measured.

---

## 3. Route B: US brand resale programs

| Program | How it works | Cost to us | Eligibility | Fit | Label |
|---|---|---|---|---|---|
| **Shopify Collective** | We list another US Shopify brand's products; they ship to our customer; tracking syncs and our branded notifications fire. We buy at their cost price. | Free app. | Active plan; supported country and currency; "Shopify Payments account must have active payouts"; payout currency matches store; trust, safety and fraud requirements; may need ID check; Network Intelligence on. A $50,000 past-sales threshold is claimed by one blog and denied by another. | Add-ons only (CLAUDE.md). A brand-new store may fail the payouts and trust checks until it has sales. | Requirements VERIFIED, help.shopify.com; threshold ESTIMATED, conflicting |
| **Faire** | Wholesale marketplace. Brands ship to the retailer. | Opening-order free returns; Net 60 under "Open with Faire" for stores under 12 months ($2,500 to $20,000 limit). | Online-only stores accepted with proof of a live site and an active social account. | **Not a no-inventory route.** "Faire does not offer drop shipping to customers of Retailers" (EU terms) and the Shopify listing says Faire "does not support dropshipping". Useful only to buy a few units of a US brand to test as an add-on. | ESTIMATED, search summary of faire.com support and terms; faire.com returned 403 to WebFetch |
| **Carro** | Brand-to-brand resale and "modern dropship". | Custom quote; "No upfront inventory cost". | Reported $5,000 per month revenue minimum. | Not for a pre-revenue store. | Pricing VERIFIED (custom only), getcarro.com/pricing; minimum ESTIMATED |
| **DropCommerce** | US and Canadian brands. | $29 to $95/mo; free tier has no fulfillment. | Open. | Add-ons. | Nov 21, VERIFIED |

---

## 4. Route C: print-on-demand and made-to-order

| Provider | Plans | Production + US delivery stated | Branding | Defect terms | API | Shopify rating today | Known complaints | Label |
|---|---|---|---|---|---|---|---|---|
| **Printful** | Free $0. Growth $24.99/mo (free after $12K yearly sales): up to 33% off products, 9% off branding, 25% off samples. Free plan 20% off samples, 1 sample order a month up to 3 items. | Production 2 to 5 business days. US flat rate 3 to 4 business days after fulfillment; express 1 to 3. T-shirt shipping $4.95 first, +$2.20 each extra. | Inside label $0.99, outside label $2.49. Custom packaging $0.50 picking fee per mailer; pack-ins $0.50 each; $25/mo minimum storage for branding items only; poly, bubble or paper mailers only. | "Free reprint or refund if a manufacturing error occurs." Full return policy page did not render. | Full: orders (draft then confirm; "only charged for orders that have been confirmed"), catalog, shipping rates, webhooks (shipped, returned, failed, stock). 120 calls/min. Private token per store. | 4.8 from 4,099 | Thin margin on basic blanks once shipping is added (latest critical review). | Plans, times, API VERIFIED (printful.com, developers.printful.com, apps.shopify.com). Packaging fees ESTIMATED (search summary of Printful pages) |
| **Printify** | Free (5 stores). Premium $39/mo or $24.99/mo yearly: up to 20% off most products. Enterprise custom. | Provider-dependent. Standard production 2 to 7 business days (ESTIMATED). Express: US only, target 2 to 3 business days production plus delivery, must be chosen at checkout, not a guarantee (ESTIMATED, search summary of Printify help). | Own designs; neck labels discounted on Premium. "Printify Choice" routes to an undisclosed provider. | Merchant Protection: free reprint or refund within 30 days for manufacturing errors; report non-delivery within a week after 30 days (US). | Full: products, orders, shipping profiles, webhooks. 600 calls/min; personal token valid one year. | 4.7 from 4,399 | Single-provider products that ship slowly; integration failures; "no REFUNDS" (two recent reviews). Quality varies by provider. | Plans and API VERIFIED; times and terms ESTIMATED |
| **Gelato** | Free; Gelato+ $29.99/mo or $239.88/yr (Shopify billing). | "140+ local production hubs in 32 countries"; no US times on the listing. A rival's comparison says 3 to 6 business days US (ESTIMATED, printify.com, biased). | Discounts on Gelato+. | UNKNOWN (gelato.com returned 403). | API exists (general knowledge, not checked today). | 4.8 from 1,059 | None visible on the listing. | Plans VERIFIED, apps.shopify.com; rest ESTIMATED |
| **Apliiq** | No subscription; flat dropship prices. | "Most on-demand apparel orders are produced in about a week" (vendor); branded orders 7 to 10+ business days (ESTIMATED, review). | The strongest apparel branding: woven labels, neck prints, patches, cut and sew. First 10 private labels and 10 neck prints free per service, then $2.50 each; $11 embroidery digitizing. | UNKNOWN | Shopify app. API not found. | not read | Cannot upload own artwork for cut and sew (one review). | ESTIMATED, help.apliiq.com via search |
| **Spreadconnect** (spod.com now redirects here) | "Zero costs or fees"; pay product plus shipping. | "We produce and ship your orders within 48 hours", "less than 48 hours for 95 percent of orders" (vendor claim). US location not stated on the page. | Not described. | Not described. | "Highly customizable API" (no docs read). | not read | none found | VERIFIED vendor claim, spreadshop.com/spreadconnect |
| **Gooten** | No setup fees; enterprise pricing from about 400 orders a month. | Claims 1.56 days average production in holiday season (vendor). | Not checked. | Not checked. | Not checked. | 3.4 from 146 (ESTIMATED, search) | Orders stuck in production, weak support; Trustpilot about 2.8. | ESTIMATED |

Fit for us: POD covers apparel, mugs, posters, blankets, bags, phone cases and some pet items (bandanas, beds, blankets on Printify; not checked item by item). It does not cover a hard-bottom dog seat extender, a massager or a gadget. Use it for branded add-ons and merch, or for a brand where the design is the product. Generic POD prices have the same "twin" problem as `04_skeptic_products.md`: the brand and creative must justify the price.

---

## 5. Route D: virtual private label and no-MOQ branding

"Virtual private label" means the product is a stock item, but the customer sees our brand: box, insert, sticker, sometimes a logo on the product.

| Option | What is branded | Minimum | Cost | Where it ships from | Label |
|---|---|---|---|---|---|
| **CJ custom packaging** | Box, mailer, insert card, sticker; "logo printing, embroidery, foil stamping and tailored sizes". | "As low as ONE unit" (vendor claim). The packaging must be stocked in the same warehouse as the product. | Not published on the page. | China or a CJ US warehouse, if both product and packaging are stocked there. | Claim VERIFIED vendor claim (cjdropshipping.com/customPackaging); warehouse rule ESTIMATED (CJ guide via search) |
| **CJ logo on product (POD)** | Logo or engraving on "selected products". | No MOQ claimed for standard orders. | About $1.50 per item for basic logo printing. | Mostly China. | ESTIMATED, third-party review summary |
| **Zendrop Private Agent Program** | Custom packaging, private label. | Invite-only, "high-volume sellers", bulk order and upfront payment, MOQ. US-supplier products cannot be branded. | Not published. | China, with warehousing offered. | ESTIMATED, search summary of support.zendrop.com |
| **HyperSKU / NicheDropshipping** (dropship agents) | Private labels, sewn labels, branded packaging. | "Low MOQs" (HyperSKU); custom work may need an MOQ (NicheDropshipping). | No subscription; paid inside the product price. Capterra lists HyperSKU at "$350 flat rate per month", which conflicts. | China; HyperSKU's App Store listing showed China only on Nov 21. | ESTIMATED |
| **Printful pack-ins and packaging** | Pack-ins, custom mailers, labels on POD goods. | n/a | $0.50 per pack-in or custom mailer; $25/mo storage minimum. | Printful US facilities. | ESTIMATED (section 4) |
| **Own packaging, self-shipped** | Everything: mailer box, tissue, card. | Packlane FAQ says a test order of 1 to 10 custom boxes is possible (FAQ dated 2022). | One undated review quotes $68.65 for a single 4 x 4 x 2 inch box; per-box price falls fast with volume. | Dhruv's home. | ESTIMATED |

Bottom line: at dropship volumes we can brand the outside of the parcel and the insert. We cannot brand the product itself without a batch. That matches the plan in CLAUDE.md: a small batch only after proof.

---

## 6. Routes E and F: sourcing agents, small batches and where to keep them

### 6a. Sourcing agents: how they work

1. You send a product photo, spec and target price. The agent searches 1688, Alibaba and its factory contacts.
2. The agent returns quotes, often from 2 to 3 factories, and orders samples.
3. Fee models: commission of about 5 to 10% of order value (8 to 12% under $10,000); or a monthly retainer of $500 to $3,000; or "free" with the agent's margin built into the unit price (dropship agents). Red flag: a fee far below the norm can mean a hidden kickback from the factory, which raises your unit price (ESTIMATED, epicsourcing, maplesourcing, statrys; all sell sourcing services).
4. QC: some agents include photo checks. A third-party inspection is about $200 to $350 per man-day in China; Bureau Veritas online booking from $245 per man-day (ESTIMATED, several sources). QIMA does not publish a day rate.
5. Payment protection: Alibaba Trade Assurance refunds for delay or quality problems that break the contract, claim within 30 days of delivery (60 for enterprise buyers), refund in about 7 business days once approved. It is a review, not a guarantee (ESTIMATED, Alibaba guide and fulfillbot.com).

### 6b. Where a small branded batch can live

| Option | Minimum | Inbound | Storage | Per order | Branding | API | Label |
|---|---|---|---|---|---|---|---|
| **CJ US warehouse** (CA, NJ, TX, IN) | 10 per variant, 100 total | Free (carton); $50 per pallet unload | Free days 0 to 60; $0.63/CBM/day to day 120; $1.26 to day 180; peak Oct 1 to Dec 31 +$0.21/CBM/day | $0.50 up to 1 kg; $0.85 to 3 kg; $0.93 to 5 kg; $1.39 to 8 kg; +$0.30 per extra piece. Plus postage (UNKNOWN). Kit assembly $1.00 per set (up to 3 SKUs). SKU label $0.20. | Our packaging, if stocked there | REST and MCP | VERIFIED, cjdropshipping.com/service-fee |
| **Amazon MCF** | None found | Ship to an Amazon warehouse (FBA inbound rules) | $0.78 per cu ft per month Jan to Sep; $2.40 Oct to Dec | 1 unit, 3-day: $7.34 (small, 4 oz or less) to $11.75 (2 to 3 lb); 2-day: $10.70 to $14.14. Postage included. Holiday peak Oct 15, 2026 to Jan 14, 2027. | Unbranded box (no Amazon logo), no custom box | Amazon SP-API (not re-read) | ESTIMATED, amzprep.com (Nov 30, 2026) and search summary of Amazon help. Seller account cost: not re-checked today (UNKNOWN) |
| **ShipBob** | About $275/mo fulfillment minimum (grace period reported) | $25 to $35 per hour reported | $5 per bin, $10 per shelf, $40 per pallet per month reported | First 4 picks free, then $0.20 to $0.30 | Custom boxes possible | Yes | ESTIMATED, conflicting third-party figures; ShipBob publishes none |
| **ShipMonk / Simpl / eFulfillment Service / Fulfyld** | ShipMonk $250/mo; Simpl $750/mo at $7 per order; eFulfillment Service and Fulfyld report no minimum | varies | varies | Industry benchmark about $2 to $3 per order pick and pack (fulfill.com 2026) | Varies | Varies | ESTIMATED; eFulfillment's pricing page is password-protected |
| **Dhruv's home** (current plan) | None | Express freight, about 3 to 5 business days door to door (Nov 15 plan) | Free | Postage plus Dhruv's time | Full | Shopify labels | Nov 15 plan, ESTIMATED |

---

## 7. Route G: pre-order and pre-sale

| Rule or tool | What it says | Label |
|---|---|---|
| Shopify Payments authorization | "Shopify Payments provides an authorization period of 7 days for credit card payments." After that "you might be unable to collect any money". | VERIFIED, help.shopify.com, Capturing payments |
| Pre-order selling plans | Need Shopify Payments or PayPal Express; local payment methods not supported. Apps use vaulted cards to charge later. | ESTIMATED, search summary of shopify.dev |
| FTC Mail, Internet or Telephone Order Rule | Ship within the stated time, or 30 days if none stated. A delay notice must give a new date or say none is known, offer cancel for a full refund, and silence counts as consent only for delays of 30 days or less. Refunds within 7 working days. No store credit in place of a required refund. "Dry testing" a product not yet available is allowed only if the seller does not suggest it will ship and discloses it is planned. | VERIFIED, ftc.gov business guide |
| PreProduct (Shopify app) | Starter: no monthly fee, 5% commission on paid pre-order revenue; Scale $59.99/mo, 0% on the first $5,000 a month then 0.5%. Deposits, pay later, full pay. | ESTIMATED, digismoothie Sep 25, 2026 and Shopify listing summary; conflicting tiers |
| Kickstarter | 5% of funds if funded; Stripe processing about 3 to 5%; all-or-nothing, backers charged only if funded. | ESTIMATED, search summary of Kickstarter help |

How a pre-sale fits our model: show the real ship-by date on the product page and at checkout, charge in full at order (simplest with a 7-day authorization), order the express micro-batch once enough orders exist, and send automatic delay notices if the batch slips. It validates the price before money goes into stock. It costs conversion: people buy less when they wait. That drop is UNKNOWN for us and must be measured, not assumed. Meta's customer experience survey asks buyers about "shipping delays" (Nov 21 file), so a long pre-order window carries an ad-account risk too.

---

## 8. Route H: how sellers find the exact supplier a competitor uses

| Method | How | Agent can do it? | Limits | Label |
|---|---|---|---|---|
| US customs bills of lading (ImportYeti free; Panjiva, ImportGenius, importinfo paid or partial) | Search the brand or importer name; read the shipper (factory or trading company), dates and HS codes. | No. ImportYeti showed a Cloudflare bot check in Playwright and 403 in WebFetch today (also blocked Nov 17). Dhruv's browser works. Paid Apify scrapers and ImportYeti's paid API exist. | Ocean freight only; air and parcels missing. Importers can request confidentiality. A trading company may hide the real factory. | Blocking VERIFIED today; coverage ESTIMATED (Bellingcat toolkit, scraper docs) |
| Reverse image search on 1688, Alibaba, AliExpress | Upload the competitor's product photo. | Partly. Alibaba's picture-search URL returned "page unavailable" in Playwright today. Works via Chrome extensions (AiPrice) in Dhruv's browser, or Apify image actors (paid, up to 20 images a run). | Finds look-alikes, not proof of the same factory. | ESTIMATED; page failure VERIFIED today |
| Packaging and label clues | Manufacturer name on Amazon "Product information", importer address on the box, FCC ID on electronics, UPC prefix, instruction-manual company, patent numbers. | Yes for public pages (Amazon listings via DataForSEO, FCC ID databases, USPTO). Box photos come from reviews and unboxing videos. | Many listings say "Generic". | Method, general practice |
| Registry check of the factory | Compare the supplier's registered address, invoice and 1688 profile. | Partly (public pages). | "Registration data does not prove that the company currently owns machinery" (ddpchain guide). | ESTIMATED |
| Ask the US-stock seller | A US dropship listing is often the same factory item. Ask for the factory or buy one and read the box. | Draft only; Dhruv sends (CLAUDE.md section 8). | Sellers rarely disclose. | Method |

We already used this on Nov 17: Ningbo Inbest Homeware behind 4Knines, Zhejiang Treasureland Auto behind Ruff Liners (ESTIMATED, customs aggregators, `research/sourcing-2026-11-17/README.md`).

---

## 9. The three best no-inventory supply routes for a brand that wants quality and speed

Ranked for our goal: a brand with a testing engine that graduates winners (`00_interview.md`).

### 1. Test from US stock, then graduate to a branded batch in CJ's US warehouse

- **Test stage:** list the product from CJ US-warehouse stock (or AliExpress "ships from US" through DSers) with an honest 4 to 8 business day window. No subscription needed at CJ. The brand lives in the store and the emails. A branded box is not possible yet.
- **Graduate stage:** after 10 happy customers (CLAUDE.md milestone 1), buy 100 units (10 per variant minimum) plus branded boxes and inserts, through CJ sourcing or our own factory, and stock them in a CJ US warehouse. Published costs: inbound free, 60 days free storage, $0.50 per order up to 1 kg plus postage, $1.00 kit assembly.
- **Why first:** cheapest published warehouse costs, one supplier for test and scale, a full API and an MCP server for Dhruv's automation, four US warehouses.
- **Risks:** CJ's US catalog is small and generic; stock can run out; CJ's dispute terms are slow (60 days for lost parcels); postage rates UNKNOWN; CJ's site blocks agents with human verification (Nov 21). Quality must be checked on our own sample.

### 2. Print-on-demand for design-led products and branded add-ons (Printful first, Printify Express second)

- Truly zero inventory, US production, our own labels and pack-ins, reprint for defects, the best APIs found.
- Costs: Printful free plan or $24.99/mo; Printify free or $39/mo. Labels $0.99 to $2.49; pack-ins $0.50.
- Speed: Printful about 5 to 9 business days standard (2 to 5 production plus 3 to 4 shipping), faster with express. Printify Express targets 2 to 3 business days.
- Limits: only printable products; margins on basic blanks are thin; buyer-remorse returns are on us.

### 3. Pre-sale plus express micro-batch shipped from home, then Amazon MCF when volume grows

- This is the current Barkfare plan, made legal and repeatable: state a real ship date, charge at order, buy a 10 to 50 unit express batch, ship by USPS from Florida. Full branding from day one, real product quality control because every unit passes through Dhruv's hands.
- When Dhruv's time becomes the limit, send the batch to Amazon MCF: no minimum found, 3-day delivery, about $7.34 to $11.75 per order including postage for items up to 3 lb, but an unbranded box. Or to CJ US (route 1) for branded boxes.
- Limits: cash goes into stock before most sales; pre-order conversion loss UNKNOWN; Q4 storage at Amazon costs about 3 times more.

Not recommended as the hero route: Faire (no dropship), Collective and Carro (their brand, eligibility gates), big 3PLs (minimums), Zendrop branding (invite-only), China-shipped agents (outside 2 to 8 days and against CLAUDE.md section 2).

---

## 10. The sourcing playbook: idea to vetted, US-fast, brandable supply line

Each step names who can do it. "Agent" means Claude in a cloud session with web, DataForSEO and Playwright. "Human" means Dhruv, logged in, or anything that contacts or pays someone (CLAUDE.md section 10).

| Step | What happens | Output | Who | Why |
|---|---|---|---|---|
| 1. Spec | Write the product spec: dimensions, weight, materials, variants, kit contents, compliance flags (FCC, UL, CPSC, patents via USPTO and Google Patents). | `research/<date>/spec_<product>.md` | Agent | Public data |
| 2. Price ladder | Find the same item at four price levels: China factory (Alibaba, Made-in-China, 1688), China retail (AliExpress), US stock (AliExpress US filter, CJ US, Amazon generic twins), brand price. | Rows in `data/suppliers.csv` with labels | Agent for public search cards and DataForSEO Amazon data. Human for CJ, Zendrop, Spocket, Syncee, Doba, TopDawg catalogs (login) and AliExpress item pages (captcha) | Logins and captchas |
| 3. Trace the factory | Competitor's supplier: ImportYeti, Panjiva or importinfo by brand; reverse image search on 1688 and Alibaba; packaging clues; FCC ID. | Up to 10 factories or trading companies | Human for ImportYeti (Cloudflare) and image search (extension). Agent for the rest, or with a paid Apify actor if Dhruv approves the spend | Bot walls |
| 4. US-stock check | CJ API query with ship-from US and per-warehouse inventory; freight calculator to Dhruv's ZIP; AutoDS or DSers for AliExpress US. | Stock depth per variant, stated days, postage | Agent via CJ API or MCP once Dhruv creates the account and token. Human to create accounts | Account creation is a sign-up |
| 5. Score | Run supplier scoring and `scripts/economics.py` on low, base, high costs, including US-stock price and batch price. | Ranked shortlist; G2 or G5 result | Agent (scripts) | Pure math |
| 6. Draft outreach | Inquiry to 3 factories and 1 US-stock source: price at 10, 50, 100 units, sample cost, custom box MOQ, logo MOQ, defect terms, blind shipping, US warehouse option. | Drafts in `suppliers/` | Agent drafts. Human sends (G4) | CLAUDE.md section 8 |
| 7. Two samples | One test order from US stock to Dhruv's address (measures real days and packaging) and one factory sample by express. | Photos, measured delivery days, defects | Human orders and pays. Agent logs results and compares photos | Purchases |
| 8. Test lane | Sell from US stock, unbranded, with the real delivery window; or pre-sell with a ship date. Automate: Shopify order webhook, CJ create_order, payment, tracking back to Shopify, delay emails at day X. | Live test, 10 customers | Agent writes the code. Human approves store changes (G6), pays CJ orders until a pay step is automated | Store writes and payments |
| 9. Graduate | After 10 happy customers: order 100 branded units plus boxes and inserts; book an inspection if the batch is over a size Dhruv sets ($200 to $350 per man-day); stock in CJ US or ship to home or MCF. | Branded supply line | Human approves (inventory commitment). Agent compares the three storage options with real quotes | Inventory commitment |
| 10. Backup | Keep the second factory and a second US-stock source on file before scaling. | Backup row in `data/suppliers.csv` | Agent research; human contact | CLAUDE.md section 2 |
| 11. Monitor | Weekly: stock levels via API, delivery days from tracking, defect and refund rate per supplier, price changes. | Supplier scorecard | Agent (API and data files) | Automatable |

What can be built once and reused for every product (Dhruv's code): the price-ladder sheet and scoring script; a CJ API client (stock, freight, create order, tracking); a Printful or Printify client for POD lines; the Shopify webhook router that sends each order to the right supplier; the FTC delay-notice job; the supplier scorecard. After that, steps 1, 2, 4, 5 and 11 are mostly agent work, and the human steps shrink to logins, sending messages, paying and approving.

---

## 11. Risks and unknowns

- Real postage from CJ US warehouses: UNKNOWN (not on the fee page). Needed before any landed-cost model.
- US-stock price premium versus China: one data point only.
- Whether a new Shopify store passes Collective's payout and trust checks: UNKNOWN until we have sales.
- Amazon seller account cost and MCF inbound rules: not re-checked today.
- Every delivery time here is a vendor claim. Only a test order to Florida makes one VERIFIED.
- CJ, ImportYeti, AliExpress item pages, Faire and Gelato block or limit automated reading. The playbook routes those steps to Dhruv's browser.
- Most fee figures for agents, 3PLs and inspections come from companies that sell those services.

## 12. Confidence

Medium-high on platform fees read on primary pages today (CJ, Printful, Printify, Inventory Source, Shopify, FTC). Medium on Amazon MCF numbers (one third-party table). Low on 3PL minimums, agent fees and Wholesale2B (conflicting third-party sources).

## 13. Sources (checked 2026-11-30)

- CJ service fees: https://cjdropshipping.com/service-fee ; custom packaging: https://cjdropshipping.com/customPackaging ; fulfillment service: https://cjdropshipping.com/fulfillmentservice
- Printful: https://www.printful.com/pricing ; https://www.printful.com/shipping ; https://developers.printful.com/docs/ ; https://apps.shopify.com/printful ; warehousing end: https://help.printful.com/hc/en-us/articles/360014067539 (via search) ; packaging: https://www.printful.com/print-on-demand-with-custom-packaging (via search)
- Printify: https://www.printify.com/pricing/ ; https://developers.printify.com/ ; https://apps.shopify.com/printify ; Express: https://help.printify.com/hc/en-us/articles/7435676870545 (via search) ; https://printify.com/merchant-protection/ (via search)
- Gelato: https://apps.shopify.com/gelato-print-on-demand ; https://www.gelato.com/en-US/subscription-plans (via search)
- Spreadconnect: https://www.spreadshop.com/spreadconnect/
- Apliiq: https://help.apliiq.com/portal/en/kb/articles/understanding-apliiq-dropship-product-pricing (via search)
- Gooten: https://apps.shopify.com/gooten ; https://g2.com/products/gooten-gooten/reviews (via search)
- Inventory Source: https://www.inventorysource.com/pricing-plans/
- Wholesale2B: https://www.xpay.sh/saas-pricing/wholesale2b/ ; https://ecommerceparadise.com/wholesale2b-review-2026-is-it-worth-it-for-multi-channel-dropshipping-automation/ (via search)
- Modalyst: https://www.capterra.com/p/197471/Modalyst/ (via search)
- Carro: https://getcarro.com/pricing
- Shopify Collective: https://help.shopify.com/en/manual/online-sales-channels/shopify-collective/retailers/requirements-and-considerations
- Faire: https://www.faire.com/support/articles/18524831904667 ; https://apps.shopify.com/faire-buy-wholesale (via search)
- Zendrop Private Agent: https://support.zendrop.com/en/articles/13403653 (via search)
- HyperSKU, NicheDropshipping: https://apps.shopify.com/hypersku ; https://nichedropshipping.com/best-dropshipping-agent/ (via search)
- Amazon MCF: https://amzprep.com/amazon-mcf-fees/ ; https://sellercentral.amazon.com/gp/help/external/200332450 (did not render)
- ShipBob: https://www.shipbob.com/pricing/ ; https://fitsmallbusiness.com/shipbob-review/ (via search)
- 3PL benchmarks: https://fulfill.com/3pl-pricing ; https://www.simplfulfillment.com/blog/best-3pl-for-small-business-2026 (via search)
- Sourcing agent fees: https://www.epicsourcing.co/post/sourcing-agent-fees-usa-2026 ; https://www.maplesourcing.com/china-sourcing-agent-fees-complete-cost-breakdown.html (via search)
- Inspection: https://qualityinspection.org/inspection-china-cost/ ; https://www.cps.bureauveritas.com/innovations/inspec-bv (via search)
- Trade Assurance: https://activities.alibaba.com/alibaba/tradeassurance/guide.php (via search)
- Packlane: https://packlane.com/faq (via search)
- Shopify authorization: https://help.shopify.com/en/manual/fulfillment/managing-orders/payments/capturing-payments
- FTC rule: https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule
- PreProduct: https://apps.shopify.com/preproduct ; https://www.digismoothie.com/app/preproduct (via search)
- Kickstarter: https://help.kickstarter.com/en-us/articles/16236674-what-are-the-fees (via search)
- ImportYeti coverage: https://bellingcat.gitbook.io/toolkit/more/all-tools/importyeti (via search); live page blocked (Cloudflare) in Playwright today
- Image search: https://apify.com/devcake/scraper-by-image ; https://ddpchain.com/how-to-find-chinese-manufacturers/ (via search)
