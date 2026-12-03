# Ad velocity scan, first run (Dec 3, 2026)

Why: Dhruv asked whether the ad-spy product-testing method in an Instagram reel (creator apk.ecom; claims unverified) could be used in Commerce OS. Decision A on Dec 3: build the lens and run it once. Scored table: `reports/ad-velocity-2026-12-03.md`. Snapshots for next week's trend: `data/ad_velocity_snapshots.csv`.

## Executive summary

- **No product passes yet.** Of 15 pages scored, 0 SHORTLIST, 3 WATCH, 3 DROP, 8 general stores, 1 out of scope.
- **The 3 WATCH pages:**
  - Greatgreats: a handheld turbo blower or duster.
  - Plateful Kitchen: vacuum storage bags, plus cookware.
  - Tremendousup7: an RFID passport holder.

  All three are launching 50+ ads in under two weeks. They are blocked on two unknowns:
  - their first ad date, which the connector can't show for big pages;
  - the trend, which needs the second weekly snapshot.
- **Keyword search is a weak way in.** Most hits were general dropship stores, advertorials, short-drama and novel ads, and search arbitrage. Searches like "phone stand" returned almost nothing relevant. Future runs should start from pages already known in `data/competitors.csv` and from Foreplay, not only from keywords.
- **The tool works for US ads**, which corrects CLAUDE.md. It returns the page, link title, creation time and snapshot link, newest 50 per call. It has no spend, reach or stop dates.

## Evidence and labels

- All counts are Meta's `estimated_total_count` (ESTIMATED). Timestamps are `ad_creation_time` (VERIFIED platform data).
- For Plateful Kitchen and The Backyard Weekenders, the active count equals the total count, so the ACTIVE filter may have been ignored. Treat those active figures with caution.
- The scan agents read the store type (one product vs general store) from link titles only. That is a judgment call.
- Epic Design Pads' ads did not come back newest first.

## Risks

- A high ad count shows testing effort, not profit. Bulk launches (dozens of ads in minutes) are common.
- Most pages found this way likely ship from China. CLAUDE.md section 2 rules that out, so every lead needs a US-stock check (CJ US warehouse) first.

## Confidence

Medium on the tool and the data, low on any single lead.

## Next action

- Rerun next week (same files, new date folder) so climbing and descaling are measured from snapshots.
- Check the first ad date for the 3 WATCH pages in the Ad Library or Foreplay once credits reset.
- Only then: CJ US-stock check, then economics.
