# 02. YouTube operators: what works and what fails across ecommerce models, 2025 to 2026

Research date: 2026-11-30. Research only. Nothing was bought, signed up for, logged into or contacted.

Builds on `research/fast-test-2026-11-21/02_youtube_sweep.md`. That file covers the "agentic AI dropshipping" creators (Austin Rabin, Mark Tilbury, Baxter Persse, Jordan Welch, AC Hampton, Nathan Nazareth, Davie Fogarty's AI store video, The Ecom King, Sergio C, Henrik Wold, Alex Robinson, Dara Denney, Mark Builds Brands, Sharif Mohsin, Lukas Juodkunaitis, Ant, Ben Heath and others). None of their videos are repeated here. Davie Fogarty appears once below, only as a quoted guest inside a Charlie Chang video.

## 0. How to read this file

**Labels**

- VERIFIED: I read it today on the primary source. For a video that means its auto captions or description, pulled through DataForSEO. For a creator statement, VERIFIED means "the creator said this", not "this is true".
- ESTIMATED: a real-world number from a third party. Here it is almost always a creator's own self-reported revenue, cost or profit, quoted with the video link and date. None were independently audited.
- ASSUMED: none used.
- UNKNOWN: not said, not found, or not checkable.

**Limits**

- I read captions, not the screen. "Dashboard shown" means the creator says one is on screen. Whether it is real is UNKNOWN.
- Auto captions drop decimals and mangle names. Ambiguous numbers are flagged.
- Views and dates are VERIFIED as of 2026-11-30 (YouTube data via DataForSEO `video_info`).
- I did no margin, CAC, ROAS or profit math. Every percentage below is the creator's own statement. Raw inputs for `scripts/economics.py` are in section 5.
- "Revenue" claims are not profit. Where a video gives only revenue, it says so.

**Method**

- 20 YouTube searches through `serp/youtube/organic/live/advanced` (US, English), aimed at named operators and at each model: Amazon FBA and private label, Amazon wholesale and online arbitrage, high-ticket dropshipping, Etsy and Shopify print on demand, TikTok Shop sellers and affiliates, DTC brand podcasts (My First Million, Operators, 2X eCommerce), multi-brand operators, and failure stories.
- Captions and descriptions pulled for 30 videos (`video_subtitles` and `video_info`). 22 are written up in section 2 and 7 in section 3. One was pulled and not analysed (the My First Million IM8 episode, see section 3).
- One web search to check a policy fact (US de minimis, section 4.4).
- DataForSEO prices reported by the API: $0.002 per search, $0.006 per subtitle or info call.

**Named operators I could not use**

- Kevin David: his newest videos in the top 20 results for "Kevin David amazon fba 2026" are 4 or more years old (VERIFIED from search results). No 2025 to 2026 material found. Not covered.
- Sebastian Ghiorghiu: no recent ecommerce operating video. His newest high-view video (Oct 23, 2025) is about leaving ecommerce content for a Shopify app. Covered in 2.17 for that reason.
- 2X eCommerce: only 2 to 6 year old episodes ranked. Not covered.
- Drop Ship Lifestyle (Anton Kraly) is covered, but only through a plan video, not a P&L.

---

## 1. Executive summary

1. **The operators who show full cost breakdowns describe thin, slow profit for beginners, and fat profit only for veterans with years of data.** A first-year Amazon private label seller lost money on both launches (2.1). A five-year Etsy seller makes her stated $400+ a day only after four years and two shops (2.6). A five-year POD seller lost money for two months on a new Shopify store before turning profitable in month 3 (2.8). All ESTIMATED, self-reported.
2. **Print on demand is the most transparent no-inventory model with real P&Ls.** Three creators give full or partial cost lines. The stated net margins run from "18%" in year one to "closer to 25%" later (Meg it Rain), with production taking "over 50%" of revenue. It works on Etsy search or on Meta ads with many designs. It is apparel and gifts, not a premium hero kit.
3. **Amazon is split.** Private label needs real capital ("at least $20,000 to be comfortable" per one Amazon coach, "at least £5,000" per another), takes 6 to 9 months, and punishes returns, bad reviews and price wars. Wholesale and arbitrage need less but are a reselling trade, not a brand. The one big Amazon profit claim (Travis Marziani, "over $400,000 in profit") lists no advertising cost line.
4. **High-ticket dropshipping from US suppliers is the closest no-inventory match to "premium, US stock, 2 to 3 day delivery".** Its teachers state $1,000+ order values, $300+ net per sale, "15 to 20%" net margins, and 20+ authorized brands per store. But the evidence is a course seller's plan and a store builder's estimates, not audited P&Ls. It resells other brands, so it builds no brand of our own.
5. **TikTok Shop splits into affiliates and brands.** Affiliates report big months but describe it as "a full-time job 7 days a week", with income that "fell off a cliff" mid-month. The #1 toothpaste brand on TikTok Shop says it made "a total of like $75,000 in profit" across three tax seasons and lost "at least $5M" to counterfeiters. Most viral products "fall off" within 90 days, per that founder.
6. **The cheap-China dropshipping model is described as dead by people who used to sell it.** Steve Chou names four causes: the end of the de minimis exemption, the end of cheap ePacket shipping, Temu and Shein, and chargebacks from slow delivery. The de minimis end on August 29, 2025 is VERIFIED from US government sources. Two former dropshipping stars now sell other things: TikTok affiliate coaching (Jordan Bown) and a Shopify app (Sebastian Ghiorghiu).
7. **Almost every creator sells something.** Of 22 core videos, 19 carry a course, coaching, agency, community, software or affiliate link. The three exceptions: Maria (no course, says so), Adam Griffin's day-in-life video (no links by choice) and Ann Eckhart (only her own shops and books). The most honest numbers came from the smallest channels.
8. **The repeated route from testing to owning a brand**: test many products cheaply, keep the one with low returns and real repeat buying, then move it to US stock, own packaging, an email list and subscription or bundles. Founders on the Operators podcast add: plan for a decade, guard cash, keep operating costs near 10% of revenue, and expect years before a big winner ("about six years", one founder says).

---

## 2. Core videos (22)

Format per video: model; claimed numbers; what works; what failed; sourcing and fulfillment; time to profit; incentives.

### Amazon

#### 2.1 Maria (The Compound Seller): "Can You Really Start Selling on Amazon FBA With $500? My Real Numbers Say No"

- Link: https://www.youtube.com/watch?v=vmB-yspbbrM. Nov 19, 2026. 61 views. (VERIFIED)
- Model: Amazon FBA private label, two launches in 2024, then a third product.
- Claimed numbers (ESTIMATED, self-reported): product 1 (Home and Kitchen bundle, April 2024) cost "about $10,100" for stock and shipping, sold "almost $18,000", and "about $7,500 came back" after Amazon fees, refunds and promotions, "before I paid a single dollar for advertising". Product 2 (trend-led fashion accessory, July 2024) cost "about $3,000" and sold "$855". Whole of 2024: "about $18,000 in sales", "for every dollar a customer spent I paid about $1.11", and stock for three products "cost me almost $19,000". She says she had spent almost 10 years managing Amazon accounts for others.
- What failed: returns above 10% on product 1, then bad reviews, then lower click and conversion rates, then rising ad bids, then a price war, then liquidation. Product 2 copied a trend that competitors could copy more cheaply.
- What worked: the third product, "same size bed as product one, but 11 times the sales" (details promised for a later video, UNKNOWN today).
- Sourcing: overseas manufacturing into FBA.
- Time to profit: no profit in year 1.
- Incentives: "no course, no exaggerated revenue screenshots" (VERIFIED). Links only to her own series. Lowest conflict of interest found in this sweep.

#### 2.2 Travis Marziani: "Is Amazon FBA Still Worth Starting In 2026? TRUTH Revealed!"

- Link: https://www.youtube.com/watch?v=L4R6W03feLE. Jan 9, 2026. 149,458 views. (VERIFIED)
- Model: Amazon FBA "niche branding" plus a "flywheel" (Amazon plus TikTok Shop plus own store).
- Claimed numbers (ESTIMATED, self-reported): one product "over $1.2 million in sales" last year, "$900,000" from Amazon. Cost lines read out: product cost "over $181,000", Amazon referral fees "over $130,000", FBA pick and pack "over $125,000", "about $24,000 in other fees" (storage, a virtual assistant). Result: "over $400,000 in profit" across his Amazon businesses, working "less than four hours a week".
- Gap: no advertising (PPC) line is read out. Whether ad spend is inside "other fees", elsewhere, or zero is UNKNOWN. His hero product is "Carnivore Electrolytes", a supplement (out of scope for us under CLAUDE.md section 2), which he says he may have sold.
- What works (his view): products from a niche you belong to, sold across several channels. Plain private label of "a crappy product from Alibaba" no longer works.
- Time to profit: not stated for this product. He says he has sold on Amazon "for over 10 years".
- Incentives: "FREE strategy call" funnel for his paid program (VERIFIED, description).

#### 2.3 DAVE (Amazon FBA): "I've Sold On Amazon for 5 Years, Heres What Actually Makes You Money"

- Link: https://www.youtube.com/watch?v=Ft8wdhqpDXo. Nov 10, 2026. 4,287 views. (VERIFIED)
- Model: Amazon wholesale and online arbitrage (reselling branded goods into FBA). No brand.
- Claimed numbers: no P&L. One worked example: sourced at "13.44", listed near "$31", then sellers piled in and the price fell to "$28", leaving "barely ... a 20% ROI" (ESTIMATED, his example).
- What works: "replens" (re-buying proven listings) over chasing new leads; watching offer counts; storing invoices and photos to defend against authenticity complaints; never buying branded stock from overseas.
- What fails: buying leads everyone else found, ungating with a single invoice, rising seller counts that collapse price.
- Incentives: paid strategy calls (fbaspark.com) and a SourceDock affiliate trial (VERIFIED, description).

#### 2.4 Andrei Kreicbergs: "Why I Don't Recommend Amazon Private Label In 2026"

- Link: https://www.youtube.com/watch?v=03N3VZdHn40. Aug 21, 2026. 683 views. (VERIFIED)
- Model: argues for Amazon wholesale and arbitrage over private label for beginners.
- Claims (ESTIMATED, opinion): private label "requires at least $20,000" for a "comfortable start". "One out of 10 people" succeed, "probably ... even 0.5 out of 10". He hears monthly from people who "just sent 300, 500 units" and cannot sell them. Arbitrage is "also saturated". Dropshipping on Amazon "is far gone".
- What failed (as told): bulk stock bought before demand is proven; price wars.
- Incentives: paid "Amazon Mastery" program, done-for-you service, a forex bot program, a paid deals channel (VERIFIED, description). Treat as a seller of the model he recommends.

#### 2.5 Darren (FBA Elite): "5 Reasons NOT To Start Amazon FBA In 2026"

- Link: https://www.youtube.com/watch?v=7TwhEUT4Tr0. Sep 18, 2026. 2,032 views. (VERIFIED)
- Model: UK Amazon FBA private label, "seven, eight years".
- Claims (ESTIMATED, opinion): "at least £5,000" to start; first orders of "3 to 500 units" even at about 100 sales a month; budget for a second batch before the first pays back; PPC launch "a couple of thousand at least"; "at least 6 to 9 months" before it can become passive; "Amazon do not care about sellers".
- Incentives: course with a discount code, 1:1 coaching, Helium 10 and Data Dive affiliate links (VERIFIED, description). He says his goal is "to scare off as many people as possible", which is unusual for a course seller.

### Print on demand

#### 2.6 Taylor Posada: "How I Make $400+ a Day in Profit on Etsy with Print on Demand (real numbers)"

- Link: https://www.youtube.com/watch?v=AgPzKaMEWMo. Nov 12, 2026. 19,718 views. (VERIFIED)
- Model: two Etsy POD shops via Printify. One broad shop, one niche shop (events).
- Claimed numbers (ESTIMATED, self-reported, Oct 1 to Nov 8, 2026, dashboard said to be on screen): shop 1 revenue "$45,995.73", profit "$13,395.24", "1,242 orders", average order value "$37.03", profit per day "$343.47". Shop 2 revenue "$28,234.77", average order value "$70.41", profit "around $7,711.13", "$197.72" per day. She says "about $540 in profit per day" combined this quarter. Q4 is the peak season for gifts.
- What works: one new listing every day for a long period; research what already sells on Etsy; raise order value with multi-packs (her example is can coolers); go deep on a few winners ("a mile wide and an inch deep" is the warning).
- Sourcing and fulfillment: Printify prints and ships. Her daily work is customer messages ("95% ... are about shipping") and submitting orders.
- Time to profit: started October 2022 while working a 9 to 5, "an extra 15 to 20 hours a week". Time to first profit not stated (UNKNOWN).
- Incentives: paid program "Plan Scale Profit" (VERIFIED, description and audio).

#### 2.7 Meg it Rain: "I Sold $155,000 My FIRST Year on Etsy (Real Profit & Niche Reveal)"

- Link: https://www.youtube.com/watch?v=KKNP-xxbH2Q. Dec 29, 2025. 72,353 views. (VERIFIED)
- Model: Etsy POD (bridal party niche), later Shopify.
- Claimed numbers (ESTIMATED, self-reported): first 90 days (Sep 19 to Dec 31, 2022) "only ... eight orders", including one placed by a family member. February 2023: "92 orders". First year: "over $155,000 of revenue". Etsy fees "about 11%", "$16,000". Production partner "$85,000, over 50% of my revenue". Refunds "less than 1%". An Etsy feature (captions suggest Etsy Ads) at "about 6% of my total revenue". Final profit "$27,000", "an 18% profit margin, which is actually pretty low for print on demand". Current year "closer to a 25% profit margin, mainly because I've scaled back on my Etsy ads". Later "over a quarter of a million dollars of revenue".
- What worked: a customer request revealed a gap (groomsmen versions of bridesmaid items). From February she took research "really, really seriously" using a paid research tool.
- What failed: three months of near-zero orders; she says a faster pivot would have helped.
- Incentives: Everbee, Printify, Printful and Shopify affiliate links (VERIFIED, description).

#### 2.8 C.U.Online (Kristina): "I Tried Shopify Print on Demand for 90 Days, This Is How Much I Made"

- Link: https://www.youtube.com/watch?v=cwSF5XjUYn0. May 12, 2026. 27,990 views. (VERIFIED)
- Model: new Shopify POD t-shirt store on Meta ads, Printify fulfillment. Built by a seller with 5 years of POD and an older brand that has done "just short of $2 million".
- Claimed numbers (ESTIMATED, self-reported, month by month in 2026):
  - January: revenue "$377" (some were her own sample orders), ads "$386", Printify "$157", other costs "around $500", conversion rate "about 0.58%", result "negative $600".
  - February (captions say "January" twice; context shows February): revenue "$4,000", ads "$3,000", Printify "about $2,251", result "negative $1,200".
  - March: revenue "$11,000", ads "3,400", Printify "about 5,600", profit "$2,300". She says this brought the store to about break even overall.
  - April: revenue "$28,000", ads "$6,500", conversion rate "3.49", profit "$10,000".
- What worked: 50 designs at launch, then 75; daily product page A/B tests copied from proven apparel stores; finding "winning designs" that cut cost per purchase.
- What failed: launching with too few designs; she now recommends 100 or more.
- Time to profit: month 3, with prior experience. She says this outright.
- Incentives: Printify-centred tutorial; links UNKNOWN beyond Printify (description truncated).

#### 2.9 Meg Heckman: "$0 to $2.3M With Print-on-Demand, My Exact Shopify Strategy"

- Link: https://www.youtube.com/watch?v=XPhbNLCsOIk. Jun 26, 2025. 6,488 views. (VERIFIED)
- Model: branded Shopify POD on Meta ads, Google for retargeting, email for repeat buyers.
- Claimed numbers (ESTIMATED, self-reported): "over $2.3 million in total sales", "$232,000 in just the last 30 days". Revenue only. No profit stated (UNKNOWN).
- What works: simple mockup ads sent to a collection page, a free shipping bar at "$75", and email to turn one-time buyers into repeat buyers "without needing to pay for ads".
- Incentives: a free POD store builder (buildmypod.ai), a free Skool community, a free course (VERIFIED, description). The funnel model is the same as the AI dropshipping creators in the earlier sweep.

### High-ticket dropshipping (US suppliers)

#### 2.10 Anton Kraly (Drop Ship Lifestyle): "If I Was Starting a Dropshipping Business in 2026, I'd Do This"

- Link: https://www.youtube.com/watch?v=QQQGU5sMYPQ. Mar 20, 2026. 1,850 views. (VERIFIED)
- Model: high-ticket dropshipping of other brands' products from US warehouses. "Not the AliExpress model."
- Claims (ESTIMATED, self-reported or teaching): building stores "since 2009", "over 15,000 students" since 2013. Products ship "within 24 hours", arrive "within 2 to three days", order value "$1,000 or more", "net profit per sale of $300 or more". Most members want "one or two sales a day" and "three [to] 600 bucks profit a day" from a store run "in maybe 30 minutes".
- What works: an evergreen, non-seasonal, low-competition niche; at least 20 potential brands so that 10 approve; research on Wayfair (which "primarily drop ships"); Shopify at "$1 a month for the first three months", a "$15" domain and the free Dawn theme.
- What fails: cheap AliExpress products with "no money left over".
- Proof: no P&L in this video. Student results are claims (UNKNOWN).
- Incentives: Drop Ship Lifestyle paid program; module references in audio (VERIFIED).

#### 2.11 Joe Verschoor: "How Much Money Can You Actually Make High Ticket Dropshipping? [2027]"

- Link: https://www.youtube.com/watch?v=5jY7d_1m1t0. Nov 5, 2026. 683 views. (VERIFIED)
- Model: same high-ticket model; he also builds stores for clients.
- Claims (ESTIMATED, self-reported): gross margins "from 20 to 50%", depending on MAP pricing and shipping; "realistic to aim for 15 to 20% net margins". He has seen stores at "300,000 a month in revenue with gross margins of 20%". His own peak ad spend "up to $40,000 in a single month". Niche demand target "10 to 40,000 monthly searches across the entire niche".
- What fails: wrong niche, too few suppliers, free shipping that wipes out margin.
- Incentives: paid course and done-for-you store builds (VERIFIED, description).

### TikTok Shop

#### 2.12 Operators Podcast with Calvin Klaski (NOBS): "$5M Lost to Fakes, Still TikTok Shop's #1 Toothpaste"

- Link: https://www.youtube.com/watch?v=u48xcFjA3bI. Nov 19, 2026. 6,832 views. (VERIFIED)
- Model: a TikTok-Shop-first consumable brand (toothpaste tablets), affiliates plus TikTok ads, spilling over to Amazon and later 900 Target stores (description).
- Claimed numbers (ESTIMATED, self-reported): TikTok Shop launched "September 9th 2022" and "we sucked for like six months". Before going viral the brand reached "300,000 a month". "In the four years ... three tax seasons we've been alive, we've made a total of like $75,000 in profit. Everything goes back into growth." Counterfeiters "drained at least $5M" before the trademark came through (description).
- What worked: paid about 40 cheap creator videos and ran them as reach ads on videos carrying the TikTok Shop link, so affiliates "would think that it's viral" and join. Commission rates set to attract affiliates. Reinvesting all profit into TikTok ads.
- What failed or hurts: counterfeits and copycats; audience fatigue with TikTok Shop ads; platform ad tools that count spend as success.
- Key quote: "most products go viral. Within 90 days, they fall off. So TikTok's advice is just keep launching new products."
- Incentives: podcast sponsors (an ERP, ad tools). The guest sells his brand, not a course.

#### 2.13 Kostify: "I Tried Selling on Tiktok Shop for 3 Days"

- Link: https://www.youtube.com/watch?v=BDDGzTdxxok. Feb 17, 2026. 49,065 views. (VERIFIED)
- Model: TikTok Shop dropshipping via AutoDS, with a paid creator and TikTok ads.
- Claimed numbers (ESTIMATED, self-reported): budget "$200", ads set to "$200 per day"; after "$64" no orders; challenge ended with "no sales and spent $250 on ads". A later update: "a couple sales", still "$250 negative". He also mentions taking a different product "from zero to over $300,000 in sales in just a year" (revenue only).
- What failed: a 3-day window and a small budget; no sale in the test period.
- Incentives: AutoDS "$1" trial affiliate link (VERIFIED, description).

#### 2.14 Abundance: "She Made $55,000 In One Month With TikTok Shop"

- Link: https://www.youtube.com/watch?v=YcpYCUNmyCU. Aug 19, 2026. 8,703 views. (VERIFIED)
- Model: TikTok Shop affiliate creator (a student of the channel's academy).
- Claimed numbers (ESTIMATED, self-reported): "$6,000 off of" one video; "$10,000 ... in 17 days" after going viral; "$52,000 last month"; "55K" a month; goal "100K ... between both accounts". It is not always clear in the captions whether a figure is commission or sales (GMV).
- What works: going viral repeatedly; asking brands for higher commission ("10%" raised to "15%", aiming at "20").
- Incentives: paid "Abundance Academy" by application (VERIFIED, description). The video is a student testimonial for that academy.

#### 2.15 Ann Eckhart: "The Reality of Being a TikTok Shop Affiliate"

- Link: https://www.youtube.com/watch?v=w9L-3QU4X7g. Apr 13, 2026. 9,222 views. (VERIFIED)
- Model: TikTok Shop affiliate, alongside books, eBay and YouTube.
- Claims: income passed her monthly Amazon book income by August of her first year (exact figure UNKNOWN). February "started off fantastic, and then halfway through the month fell off a cliff". In April "everybody's on the struggle bus. Like views are down". "It's a full-time job 7 days a week, all day, every day." A "small percentage" of affiliates make real money. Warning: people "bragging about their income" one month offer "one-on-one coaching" the next.
- Sourcing: free or refundable samples from brands.
- Incentives: affiliate links and her own shops and books (VERIFIED). No course.

#### 2.16 Jordan Bown: "Quit Dropshipping If You Want To Be Rich in 2025"

- Link: https://www.youtube.com/watch?v=GlL6KpyTOYY. Mar 9, 2025. 751,240 views. (VERIFIED)
- Model: former dropshipper (since 2016) now promoting TikTok Shop affiliate.
- Claims (ESTIMATED, self-reported): "$6,200 in my first 30 days" as an affiliate. Dropshipping margins "20 to 30%". Affiliates earn "a 20 to 30% commission" with no product, ads or customer service. He points to a creator with "almost $1.2 million" in sales, mostly from live streams (a third-party tool, revenue only).
- Incentives: paid "Commission Club" community (VERIFIED, description). He sells the model he recommends.

### The people who left the old model

#### 2.17 Sebastian Ghiorghiu: "I Locked Myself In a Room Until I Built a $350,000/mo Business"

- Link: https://www.youtube.com/watch?v=I78h9HrSndE. Oct 23, 2025. 1,720,035 views. (VERIFIED)
- Model: former dropshipping and affiliate YouTuber who built a Shopify app (Atlas, an AI store builder for dropshippers).
- Claims (ESTIMATED, self-reported): "$144,000 in profit in just 24 hours" at his peak in his early 20s (context not given). For eight years he was "monetizing attention", "not exactly building businesses". The $350,000 a month in the title is the software business (revenue or profit UNKNOWN).
- Lesson for us: one of the best-known dropshipping educators moved to selling tools to dropshippers. The description carries an Atlas affiliate link and job ads (VERIFIED).

#### 2.18 Steve Chou (MyWifeQuitHerJob): "Dropshipping Quietly Died, Here's What Replaced It In 2026"

- Link: https://www.youtube.com/watch?v=31CmzazW5EU. Apr 7, 2026. 80,326 views. (VERIFIED)
- Model: long-time own-brand seller (handkerchiefs and linens), runs the Seller Summit conference.
- Claims: the old model was "find a product on AliExpress for eight bucks, list it for $40, run some Facebook ads". It worked "until about 2022". Four causes of death: the end of the de minimis exemption, the end of cheap ePacket shipping, Temu and Shein, and slow delivery that brings chargebacks and returns. His worked example: a product that "landed for $7 now costs 10 or $11" (ESTIMATED, his illustration).
- What works now, in his words: use dropshipping as "low-risk product discovery". Run "a couple hundred orders" through a US-warehouse supplier with "3 to 5-day delivery". Treat each product as "a vote, not a business". Look for "a low return rate and real repeat purchase behavior". Then private label the winner with real packaging, photos, an email list and a good returns process.
- Case (ESTIMATED, second-hand): a 3-year dropshipper kept only the product with the highest repeat rate and lowest return rate, moved it to US inventory with real branding, and saw margins go "from around 15% to over 40%" in a year, with returns down "more than half".
- Incentives: free mini course leading to a paid course, and his conference (VERIFIED, description).

### Brand builders and their advisers

#### 2.19 Operators Podcast, "12 Lessons These Ecommerce Founders Wish They'd Learned Sooner"

- Link: https://www.youtube.com/watch?v=omsLzansYIQ. Sep 2, 2026. 8,902 views. (VERIFIED)
- Who: Matt Bertulli (Pela Case, Lomi), Jason Panzer (HexClad), Mike Beckham (Simple Modern).
- Lessons (VERIFIED as said): commit "for at least a decade". "Cash is king. Cash is oxygen. It's different than profit." "You could have really good margins and still run out of money." Inventory and its tax treatment drain cash as you grow. Set a minimum margin and refuse below it. Walk away from weak products. "The extent that the market wants a problem solved is the margin for error you have in the business." Hire slow, fire fast.
- Incentives: podcast sponsors (an ERP and an SMS tool). Guests run large brands; no course.

#### 2.20 Operators Podcast, "Is Meta Still How to Launch a New Brand in 2026? Operators Build (E8)"

- Link: https://www.youtube.com/watch?v=LmDtsIMFR1Q. Oct 12, 2026. 8,236 views. (VERIFIED)
- Who: Matt Bertulli, Cody Plofker (formerly Jones Road Beauty), Curtis Christopherson, building a new brand (Winks) in public.
- Claimed numbers (ESTIMATED, self-reported): "the $500,000 was ... the budget we're giving ourselves to find product market fit". Launch CPMs "probably like 300 bucks", up to "800", then about "$55" six weeks in after an account fix and a smaller budget. Spend about "600 a day" at week 6. Target "a $75 CAC". Website on "V7" after six weeks. Buyers came in "60/40 ... male versus female" against a plan aimed at moms.
- What worked: cutting budget, adding real creators within weeks, a creator community on a weekly call.
- What failed: launching with no creator or founder videos in the account.
- Lesson for us: even expert operators with a large budget faced weeks of very expensive tests on a new brand and account. The product appears to be a wellness or sleep product (out of scope for us); the launch lessons still apply.

#### 2.21 Ecomm Cowboy with Jon Blair (Free To Grow CFO): "The 10% OpEx Rule"

- Link: https://www.youtube.com/watch?v=RpI4SWO_O60. May 19, 2026. 700 views. (VERIFIED)
- Who: CFO for 7 to 9 figure DTC brands; formerly at Guardian Bikes.
- Claims (opinion from client work): three repeated killers: "OPEX of significantly more than 10% of revenue", "broken unit economics", and "all the cash in the business is tied up in excess inventory". Some new brands run at "6, 7% OpEx". Forecasts are always wrong; use them to run scenarios.
- Incentives: his CFO firm.

#### 2.22 Saamir Mithwani: "Why Most Ecommerce Brands Fail Right When They Start Working"

- Link: https://www.youtube.com/watch?v=q6UVXygbpqk. Feb 5, 2026. 9,915 views. (VERIFIED)
- Model: multi-brand "branded dropshipping" operator (hair care, supplements, cosmetics).
- Claims (ESTIMATED, self-reported): "over $30 million" in sales; "300k a month" in 2021. Revenue only.
- What fails: scaling budget on one winning ad until "ads die". "You don't have winning product, you have winning creatives." Then the fixes he lists: "branded package in stock, US inventory, subscriptions if your product supports it, progressive creative overload", creators making content constantly, and a creative strategist.
- Incentives: paid "Brandify" program, TrendTrack and Arcads affiliate links (VERIFIED, description).

---

## 3. Supporting videos (shorter notes)

| Video | Views, date (VERIFIED) | What it adds (VERIFIED as said; numbers ESTIMATED, self-reported) | Incentives (VERIFIED) |
|---|---|---|---|
| Charlie Chang, "Asking E-commerce Millionaires How to DOMINATE in 2026!" (`gBnaJoyYxlk`) | 34,194, Nov 22, 2025 | Founders of Forever Be More, The Oodie, Gleman and Drink Breeze. One founder, whose story matches Davie Fogarty's, "tried to sell iPhone cases ... headphones ... about six years until I got my first big winner", then "10 million in its first year". Most customers come from paid Meta. One founder buys "into an LTV of 3 months" instead of profit on the first order. AI writes "the majority of our scripts" from competitors' winning ads, then humans rewrite them. Speakers are hard to tell apart in the captions. | Airwallex and GoHighLevel affiliate links |
| Spencer Pawliw, "This ecom brand does $111k/day in sales (full story)" (`xaiIiylirVw`) | 255, Nov 30, 2026 | Agency client went from "2K per day" to "$111k/day" in sales in about 6 months after testing "over 50 products". Earlier tests were "sometime ... break even sometime ... not profitable at all". Founders flew to China to fix quality after a cheaper supplier hurt them. Revenue only; profit UNKNOWN. | Paid Skool community, agency (minimum "$250k/month in Revenue"), Triple Whale affiliate |
| Hammersley Brothers, "We Audited 100 Ecommerce Brands: 7 Reasons They Stopped Growing" (`xoE2U-jAUww`) | 42,816, Aug 5, 2026 | Stalled brands often have a conversion, order value, margin or repeat problem, not an ads problem; "more traffic just ... pours fuel" on it. Reward existing customers instead of paying Meta again. "Founder is the bottleneck." | Agency call booking |
| Max Sturtevant, "If I Started an Ecommerce Brand in 2026, This Is What I'd Do" (`1tTgBOFp_fQ`) | 34,667, Aug 25, 2026 | Make it "a subscription brand from day one"; consumables "have LTV naturally baked in". Test bundle and offer types (percent off, BOGO, dollar off, free gift). Track contribution margin by offer at month 6, 9 and 12. | Email agency, paid Skool course |
| Dante Timpano, "my ecom brand made $10,697,616 using these 2 creative testing steps" (`rRc6EVFdtZE`) | 6,660, Dec 30, 2024 (older than the 2025 window, kept for method) | Phase 1: copy proven competitor ad structures line by line, write a better version, launch many fast. Phase 2: iterate on your own winners to scale. Revenue only. | 1:1 consulting |
| Adam Griffin, "Realistic Day Running 4 Ecom Brands at 21" (`o6ugT32p3mU`) | 5,970, Mar 10, 2026 | Shows a new brand's bank account "already at 17k in profit" 12 days after the first Shopify deposit (ESTIMATED; balance is not proof of profit). Runs 2 brands actively, 2 "on autopilot", partners on 2 more. | "No coaching link in this vid"; Atlas store builder link |
| JLO, "I Failed 2 Brands Before One Finally Worked" (`bMebb6LurTo`) | 313, Nov 10, 2026 | Two failed brands before one worked, over "four years of sticking to one single thing". Keep a side income because "you're going to lose a lot of money". No numbers. | Free community funnel |

Also seen in search results but not pulled: My First Million with Danny Yeung, "A high school dropout reveals how he built a $200M brand" (`gHUMarocxy4`, Sep 7, 2026, 47,645 views). Its description says "$200M business in 18 months" and "Hitting $100M in 11 months" for IM8, a supplement co-founded with David Beckham. A celebrity-backed supplement is out of scope and not a model a two-person team can copy. Captions were pulled but not analysed.

---

## 4. Synthesis

### 4.1 Model by model: what the operators show

| Model | Best evidence in this sweep | Capital and time the operators state (ESTIMATED) | Builds our own brand? | Mostly sold as a course? |
|---|---|---|---|---|
| China-shipped dropshipping (general store, rotating viral products) | Steve Chou, Jordan Bown, Sebastian Ghiorghiu, Kostify | Cheap to start; former stars say it no longer pays | No | Yes. Most "proof" videos carry supplier-app and course links |
| US-warehouse dropshipping as a test lane | Steve Chou, Saamir Mithwani, Spencer Pawliw's client | "A couple hundred orders" per test; winners took 50+ tests in one case | Only after the winner is private labelled | Partly |
| High-ticket US dropshipping of other brands | Anton Kraly, Joe Verschoor | About $1,000 to start (Kraly's plan); "15 to 20%" net | No. Builds the supplier's brands | Yes. Both sell courses or builds |
| Print on demand (Etsy, Shopify) | Taylor Posada, Meg it Rain, C.U.Online, Meg Heckman | Low cash; months to years of daily listing; "18%" to "25%" net in one P&L | Partly (designs and store, not the product) | Mixed. Real P&Ls exist, plus heavy affiliate linking |
| Amazon private label | Maria, Darren, Kreicbergs, Travis Marziani | "£5,000" minimum to "$20,000" comfortable; 6 to 9 months; two batches of stock | Yes | Yes, except Maria |
| Amazon wholesale and arbitrage | DAVE, Kreicbergs | Lower; a trading skill with shrinking ROI | No | Yes |
| TikTok Shop affiliate | Ann Eckhart, Abundance, Jordan Bown | No product cost; full-time hours; volatile month to month | No | Yes, heavily |
| TikTok Shop brand | NOBS | Six bad months, then growth; "$75,000" total profit over three tax seasons | Yes | No |
| DTC own brand (Meta plus creators, subscription) | Operators guests, Charlie Chang guests, Max Sturtevant, Jon Blair | One expert team set "$500,000" to find fit; founders talk in decades | Yes | Advisers sell agency work, not courses |
| Holding company of test brands | Adam Griffin, Saamir Mithwani, Spencer Pawliw's client | Not stated | Yes, one at a time | Usually paired with a community or agency |

### 4.2 Which models produce durable profit for small teams

1. **Print on demand on a marketplace** has the most honest small-team P&Ls in this sweep. One person, no stock, profit visible in the numbers. It is slow (Meg it Rain had eight orders in her first 90 days) and capped by low order values. It does not fit Barkfare's premium hero kit, but it is a working no-inventory model.
2. **One product or kit that earns repeat orders, moved to US stock and own branding after testing.** Every brand founder and adviser points here. The test lane is cheap. The brand step needs cash for stock, which is where the Operators guests warn about cash.
3. **High-ticket US dropshipping** is plausible for one to three sales a day, per its teachers. But it is evidenced only by people who sell the course, and it builds other companies' brands. Under our CLAUDE.md it can only be an add-on lane, never the hero.
4. **Amazon private label** produces durable profit for some veterans, but the small sellers who show real numbers lost money in year 1. It needs more capital than the team has for a first test.
5. **TikTok Shop affiliate** pays creators who go viral often. It is a creator job with volatile income, not a business with an asset. The performance-creative half of the team could do it, but it does not build Barkfare.

### 4.3 Which models are mostly sold as courses

- Cheap dropshipping and "AI store" dropshipping (see the earlier sweep), TikTok Shop affiliate, Amazon arbitrage and wholesale, and high-ticket dropshipping. In each, the loudest channel's main product is the program, and the "proof" is revenue or a student testimonial.
- Two former stars of cheap dropshipping now sell a different program (Jordan Bown) or software to the people still trying (Sebastian Ghiorghiu).
- The least course-driven sources were the brand founders on Operators, one first-year Amazon seller (Maria), and one affiliate (Ann Eckhart).

### 4.4 The most common causes of failure (as described)

1. **Delivery and quality.** Slow China shipping brings returns and chargebacks (Chou). Returns above 10% started a chain of bad reviews, higher ad costs and liquidation (Maria). A cheaper second supplier hurt quality (Pawliw's client).
2. **Policy and cost shocks.** The US de minimis exemption for low-value parcels ended for all countries at 12:01 a.m. on August 29, 2025 (VERIFIED: CBP guidance and Executive Order 14324, see section 7). Operators say this broke the cheap-parcel model.
3. **Copyable products.** Trend products get undercut (Maria's product 2). Viral TikTok products "fall off" within 90 days (Klaski). Counterfeits cost NOBS "at least $5M".
4. **Scaling one ad until it dies** with no creative pipeline (Mithwani, Timpano).
5. **Cash, not profit.** Stock bought before demand is proven (Kreicbergs, Darren), cash tied up in excess inventory, and operating costs above about 10% of revenue (Blair, Operators guests).
6. **Quitting too early or testing too few.** Kostify's 3-day test with $250 of ads ended with no sales. The POD store needed three months and 50 to 75 designs. Pawliw's client tested 50+ products.
7. **Counting revenue as profit.** Meg Heckman, Saamir Mithwani, Spencer Pawliw and Kostify give revenue only. Travis Marziani's profit has no ad line.

### 4.5 How winners move from testing to owning a brand

The steps below come up again and again across Chou, Mithwani, Pawliw, the Operators guests and Max Sturtevant:

1. Test cheaply with stock you do not own (US-warehouse supplier, POD, marketplace).
2. Judge each product as "a vote", using return rate and repeat purchase, not only first-week ROAS.
3. Kill fast and expect many failures ("over 50 products"; "about six years until I got my first big winner").
4. Keep the one winner. Fix quality at the factory (one founder flew to China). Move stock to the US.
5. Add brand assets: packaging, real photos, email and SMS, subscription or bundles, and a returns process.
6. Build a creative machine: copy proven ad structures, then iterate on your own winners; paid creators and creator communities.
7. Guard cash and margin: minimum margin rules, lean operating costs, staged inventory buys.
8. Add channels (Amazon, TikTok Shop) once the product is proven, and protect the trademark early.

---

## 5. Raw inputs for the scripts (no math done here)

All ESTIMATED, self-reported, with the video and date. Use only as cross-checks, never as our costs.

### 5.1 C.U.Online, new Shopify POD store, 2026 (`cwSF5XjUYn0`, May 12, 2026)

| Month | Revenue | Ad spend | Printify cost | Other costs | Stated result |
|---|---|---|---|---|---|
| January | $377 | $386 | $157 | about $500 | negative $600 |
| February | $4,000 | $3,000 | about $2,251 | not stated | negative $1,200 |
| March | $11,000 | 3,400 | about 5,600 | not stated | profit $2,300 |
| April | $28,000 | $6,500 | not stated | "about the same" | profit $10,000 |

Conversion rate: about 0.58% in January, 3.49 in April (VERIFIED as said).

### 5.2 Meg it Rain, Etsy POD, first year (`KKNP-xxbH2Q`, Dec 29, 2025)

| Line | Stated value |
|---|---|
| Revenue | over $155,000 |
| Etsy fees | about 11%, $16,000 |
| Production (print, pack, ship) | $85,000, "over 50%" |
| Etsy ads (as read from captions) | about 6% of revenue |
| Refunds | less than $1,000, less than 1% |
| Profit | $27,000, "an 18% profit margin" |

### 5.3 Taylor Posada, Etsy POD, Oct 1 to Nov 8, 2026 (`AgPzKaMEWMo`)

| Shop | Revenue | Profit | Orders | Avg order value | Profit per day |
|---|---|---|---|---|---|
| 1 | $45,995.73 | $13,395.24 | 1,242 | $37.03 | $343.47 |
| 2 | $28,234.77 | $7,711.13 | about 400 (her estimate) | $70.41 | $197.72 |

### 5.4 Maria, Amazon private label, 2024 (`vmB-yspbbrM`, Nov 19, 2026)

| Product | Stock and shipping | Sales | Returned to her after Amazon fees, refunds, promos | Ads |
|---|---|---|---|---|
| 1 (Home and Kitchen bundle) | about $10,100 | almost $18,000 | about $7,500 | excluded from this line |
| 2 (trend fashion accessory) | about $3,000 | $855 | not stated | not stated |

Whole 2024: "about $18,000 in sales", paid Amazon "$2,015" net, stock "almost $19,000". Refund rate on product 1 "more than one in 10".

### 5.5 Travis Marziani, Amazon, last 12 months to Jan 2026 (`L4R6W03feLE`)

| Line | Stated value |
|---|---|
| Amazon revenue | over $900,000 |
| Product cost | over $181,000 |
| Referral fees | over $130,000 (about 15%) |
| FBA pick and pack | over $125,000 |
| Other (storage, VA) | about $24,000 |
| Advertising | not stated (UNKNOWN) |
| Profit, all his Amazon businesses | over $400,000 |

### 5.6 Benchmarks stated by creators

| Claim | Source |
|---|---|
| High-ticket net margin "15 to 20%"; gross "20 to 50%" | Joe Verschoor (`5jY7d_1m1t0`) |
| High-ticket order value "$1,000 or more", net "$300 or more" per sale | Anton Kraly (`QQQGU5sMYPQ`) |
| Dropshipping margin "20 to 30%"; affiliate commission "20 to 30%" | Jordan Bown (`GlL6KpyTOYY`) |
| TikTok affiliate commission "10%" raised to "15%" | Abundance (`YcpYCUNmyCU`) |
| New brand launch CPMs "300" to "800", then "$55"; target CAC "$75" | Operators E8 (`LmDtsIMFR1Q`) |
| Healthy DTC OpEx "10%" of revenue or less | Jon Blair (`RpI4SWO_O60`) |
| Amazon PL minimum "£5,000"; first order "3 to 500 units" | Darren (`7TwhEUT4Tr0`) |
| Amazon PL "at least $20,000" to be comfortable | Andrei Kreicbergs (`03N3VZdHn40`) |

---

## 6. Red flags and unknowns

- Revenue shown as success with no profit: Meg Heckman, Saamir Mithwani, Spencer Pawliw, Kostify's other product, Dante Timpano.
- Profit with a missing cost line: Travis Marziani (no ad spend).
- Testimonials inside a sales funnel: Abundance (academy student), Spencer Pawliw (community client).
- Old wins used to sell new things: Sebastian Ghiorghiu (software), Jordan Bown (affiliate community).
- No creator in this sweep shows an audited P&L. Every number is self-reported.
- UNKNOWN: refund and chargeback rates for high-ticket dropshipping; real approval rates for new stores with US brand suppliers; TikTok Shop affiliate net income after samples and time; what Maria's third product earned.
- Not covered: Dropship Breakthru and Dropship Unlocked (high-ticket channels seen in results, not pulled), and any Amazon influencer or blog affiliate model (no operator video with numbers found in these searches).

---

## 7. Sources checked outside YouTube

- US Customs and Border Protection, CSMS guidance on the de minimis suspension, effective 12:01 a.m. Aug 29, 2025: https://content.govdelivery.com/bulletins/gd/USDHSCBP-3f01456 (from search results, 2026-11-30)
- Federal Register, Sep 2, 2025, notice implementing Executive Order 14324: https://www.govinfo.gov/content/pkg/FR-2025-09-02/html/2025-16802.htm (from search results, 2026-11-30)
- White House fact sheet, Jul 30, 2025, suspending de minimis globally: https://www.whitehouse.gov/fact-sheets/2025/07/fact-sheet-president-donald-j-trump-is-protecting-the-united-states-national-security-and-economy-by-suspending-the-de-minimis-exemption-for-commercial-shipments-globally
- White & Case alert: https://www.whitecase.com/insight-alert/united-states-suspend-customs-de-minimis-entry-most-shipments-august-29-2025

Note: Steve Chou says de minimis ended for China and Hong Kong on May 2, 2025, and then for every country. The global date above is VERIFIED from those sources. His "roughly 54%" cost increase figure is his own (ESTIMATED).

---

## 8. Five lessons for a two-person team (software and funnels plus performance creative) with about $5,000

1. **Test without stock, but judge on returns and repeat orders, not on one good week.** Use a US-warehouse supplier or POD for the first orders. Keep a product only if returns stay low and people reorder (Chou, Maria).
2. **Budget for several failures and a slow start.** The transparent operators lost money for months 1 and 2 (C.U.Online), had eight orders in 90 days (Meg it Rain), or tested 50+ products (Pawliw's client). A 3-day, $250 test proves nothing (Kostify). This matches the house stop rule of two failed tests, then review.
3. **The creative half of the team is the main edge, so build a creative pipeline before scaling spend.** Operators say winning creatives, not products, carry growth, and ads die when one is scaled alone (Mithwani, Timpano). Real creators beat no-face accounts within weeks (Operators E8).
4. **Use the software half on margin and cash, not on more stores.** Track contribution margin by offer and by cohort (Sturtevant), keep operating costs lean (Blair), and never buy bulk stock before proof (Kreicbergs, Darren). The people who sell store builders are selling to the market, not winning in it.
5. **Pick a product with a moat and a reason to come back.** Trend copies get undercut and viral TikTok products fade in about 90 days (Maria, Klaski). Kits with refills, add-ons or subscription give repeat value, and an early trademark helps against copycats (NOBS lost "at least $5M" before theirs came through).
