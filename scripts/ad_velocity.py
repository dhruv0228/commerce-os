#!/usr/bin/env python3
"""Ad velocity scan: score advertiser pages on the four "is this product scaling" checks.

The four checks come from the ad-spy method (reel checked Dec 3, 2026):
  1. Young: the page's first ad is under 5 months old.
  2. Fast: lots of new ads launched recently.
  3. Climbing: the page is running more ads than before.
  4. Not descaling: the page has not cut its active ads.

Input: research/<folder>/pages_*.json, written by scan agents from the Meta Ads connector
(ads_library_search). Each page holds total_all, total_active and sample_created (the
ad_creation_time of the newest ads returned, at most 50 per call).

Limits of the data (say so in every report):
  - The connector returns the newest 50 ads per call, so a big page's first ad date is not
    visible. Age is then UNKNOWN unless even the oldest ad we saw is past the limit.
  - Ad counts measure how hard a page is testing, not whether it makes money (CLAUDE.md
    section 3: long-running ads are a signal, never proof of profit).
  - Checks 3 and 4 are only measured properly by comparing weekly snapshots in
    data/ad_velocity_snapshots.csv. On a page's first scan they fall back to a proxy:
    launches in the last 7 days against the 7 days before.

A page that passes is only a lead. It still needs the CLAUDE.md section 2 exclusions,
a US-stock check (CJ US warehouse or similar), a patent and trademark check and
scripts/economics.py before Gate 1.

Usage:
    python3 scripts/ad_velocity.py research/ad-velocity-2026-12-03
    python3 scripts/ad_velocity.py research/ad-velocity-2026-12-03 --no-snapshot
"""
import csv
import datetime as dt
import glob
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAPSHOTS = ROOT / "data" / "ad_velocity_snapshots.csv"
SNAP_FIELDS = ["date", "page_id", "page_name", "niche", "total_all", "total_active", "new_7d",
               "label", "source"]

# House thresholds (adjustable by Dhruv).
MAX_AGE_DAYS = 150          # check 1: "under five months old"
FAST_NEW_7D = 10            # check 2: at least this many ads created in the last 7 days
BURST_WINDOW_S = 600        # ads created within 10 minutes of each other count as one bulk launch
BURST_SHARE = 0.8           # flag when one bulk launch is 80%+ of the last 7 days
DESCALE_DROP = 0.20         # check 4: active ads down 20%+ since the last snapshot
SLOWDOWN = 0.5              # check 4 proxy: launches in the last 7 days under half the 7 before
MIN_SNAPSHOT_GAP_DAYS = 5   # compare against a snapshot at least this old

DAY = 86400
PASS, FAIL, UNKNOWN = "PASS", "FAIL", "UNKNOWN"


def scan_time(scanned_at, samples):
    """End of the scan day in UTC, or the newest ad if later (clock skew)."""
    d = dt.date.fromisoformat(scanned_at)
    end = int(dt.datetime(d.year, d.month, d.day, 23, 59, 59, tzinfo=dt.timezone.utc).timestamp())
    return max([end] + list(samples))


def largest_burst(times, window=BURST_WINDOW_S):
    """Size of the biggest group of ads created within `window` seconds of the group's first ad."""
    ts = sorted(times)
    best, j = 0, 0
    for i in range(len(ts)):
        while ts[i] - ts[j] > window:
            j += 1
        best = max(best, i - j + 1)
    return best


def prior_snapshot(rows, page_id, scan_date):
    """Most recent snapshot of this page taken at least MIN_SNAPSHOT_GAP_DAYS before scan_date."""
    cutoff = scan_date - dt.timedelta(days=MIN_SNAPSHOT_GAP_DAYS)
    older = [r for r in rows if r["page_id"] == page_id and dt.date.fromisoformat(r["date"]) <= cutoff]
    return max(older, key=lambda r: r["date"]) if older else None


def to_int(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


def score_page(page, scanned_at, snapshots=()):
    samples = [int(t) for t in page.get("sample_created") or []]
    total_all = to_int(page.get("total_all"))
    total_active = to_int(page.get("total_active"))
    out = {k: page.get(k) for k in ("page_id", "page_name", "niche", "found_by", "product_hint",
                                    "scout_note", "example_snapshot_url")}
    out.update(total_all=total_all, total_active=total_active, sampled=len(samples))
    if not samples:
        out.update(checks={"young": UNKNOWN, "fast": UNKNOWN, "climbing": UNKNOWN, "not_descaling": UNKNOWN},
                   verdict="NO DATA", notes=["no ad timestamps recorded"], passes=0, new_7d=0)
        return out

    now = scan_time(scanned_at, samples)
    oldest = min(samples)
    complete = total_all is not None and len(samples) >= total_all
    seen_days = (now - oldest) / DAY
    notes = []

    # Check 1: young.
    if complete:
        age = seen_days
        young = PASS if age <= MAX_AGE_DAYS else FAIL
        out["first_ad_days"] = round(age, 1)
    elif seen_days > MAX_AGE_DAYS:
        young = FAIL
        out["first_ad_days"] = f">{round(seen_days)}"
    else:
        young = UNKNOWN
        out["first_ad_days"] = f">={round(seen_days, 1)}"
        notes.append("first ad date hidden behind the newest 50; check in the Ad Library or Foreplay")

    # Check 2: fast.
    last7 = [t for t in samples if t > now - 7 * DAY]
    new_7d = len(last7)
    saturated = not complete and oldest > now - 7 * DAY
    out["new_7d"] = f"{new_7d}+" if saturated else new_7d
    fast = PASS if new_7d >= FAST_NEW_7D else FAIL
    if new_7d:
        burst = largest_burst(last7)
        out["largest_burst"] = burst
        if burst / new_7d >= BURST_SHARE and new_7d >= FAST_NEW_7D:
            notes.append(f"{burst} of the last 7 days' ads went up in one 10-minute batch: "
                         "a bulk test, weaker than steady launches")

    # Checks 3 and 4: snapshot comparison first, 14-day proxy otherwise.
    prior = prior_snapshot(snapshots, str(page.get("page_id")), dt.date.fromisoformat(scanned_at))
    if prior and to_int(prior.get("total_active")) is not None and total_active is not None:
        before = to_int(prior["total_active"])
        climbing = PASS if total_active > before else FAIL
        not_descaling = FAIL if before and total_active < before * (1 - DESCALE_DROP) else PASS
        out["trend_basis"] = f"snapshot {prior['date']}: active {before} -> {total_active}"
    else:
        covers_14d = complete or oldest <= now - 14 * DAY
        if covers_14d:
            prev7 = len([t for t in samples if now - 14 * DAY < t <= now - 7 * DAY])
            climbing = PASS if new_7d and new_7d >= prev7 else FAIL
            not_descaling = FAIL if prev7 and new_7d < prev7 * SLOWDOWN else PASS
            out["trend_basis"] = f"proxy: launches last 7 days {new_7d} vs 7 before {prev7} (first scan)"
        else:
            climbing = not_descaling = UNKNOWN
            out["trend_basis"] = "first scan; newest 50 ads all in the last 14 days, so no proxy"
        notes.append("climbing and descaling become real once next week's snapshot exists")

    checks = {"young": young, "fast": fast, "climbing": climbing, "not_descaling": not_descaling}
    passes = sum(v == PASS for v in checks.values())
    if FAIL in checks.values():
        verdict = "DROP"
    elif young == PASS and fast == PASS and passes == 4:
        verdict = "SHORTLIST"
    else:
        verdict = "WATCH"
    if total_all and total_active is not None:
        out["active_share"] = round(total_active / total_all, 2)
    # The four checks only mean something for a page that sells one product. A general store's
    # ad count is spread over dozens of products; the scan agent records which kind it is.
    store_type = page.get("store_type", "single")
    if store_type == "general":
        verdict = "STORE"
    elif store_type == "out_of_scope":
        verdict = "OUT OF SCOPE"
    out.update(checks=checks, passes=passes, verdict=verdict, notes=notes, store_type=store_type)
    return out


def load_pages(folder):
    pages, meta = [], []
    for path in sorted(glob.glob(str(pathlib.Path(folder) / "pages_*.json"))):
        data = json.load(open(path))
        meta.append({"file": pathlib.Path(path).name, "niche": data.get("niche"),
                     "scanned_at": data.get("scanned_at"), "queries": data.get("queries", [])})
        for p in data.get("pages", []):
            p = dict(p, niche=data.get("niche"), scanned_at=data.get("scanned_at"))
            pages.append(p)
    return pages, meta


def read_snapshots():
    if not SNAPSHOTS.exists():
        return []
    return list(csv.DictReader(open(SNAPSHOTS, newline="")))


def write_snapshots(rows, scored):
    keep = {(r["date"], r["page_id"]): r for r in rows}
    for s in scored:
        n7 = s.get("new_7d")
        keep[(s["scanned_at"], str(s["page_id"]))] = {
            "date": s["scanned_at"], "page_id": str(s["page_id"]), "page_name": s.get("page_name"),
            "niche": s.get("niche"), "total_all": s.get("total_all"), "total_active": s.get("total_active"),
            "new_7d": n7, "label": "ESTIMATED",
            "source": "Meta Ad Library via Meta Ads connector ads_library_search (estimated_total_count)",
        }
    SNAPSHOTS.parent.mkdir(exist_ok=True)
    with open(SNAPSHOTS, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=SNAP_FIELDS)
        w.writeheader()
        for key in sorted(keep):
            w.writerow(keep[key])


def clean(text):
    """Advertiser text goes into a markdown table: no pipes, and dashes become commas."""
    return text.replace("|", "/").replace(" \u2013 ", ", ").replace(" \u2014 ", ", ").replace("\u2013", "-").replace("\u2014", ", ")


ORDER = {"SHORTLIST": 0, "WATCH": 1, "DROP": 2, "STORE": 3, "OUT OF SCOPE": 4, "NO DATA": 5}


def sort_key(s):
    n7 = s.get("new_7d")
    n7 = int(str(n7).rstrip("+")) if n7 not in (None, "") else 0
    return (ORDER[s["verdict"]], -s["passes"], -n7)


def report(scored, meta, folder):
    date = meta[0]["scanned_at"] if meta else dt.date.today().isoformat()
    sym = {PASS: "yes", FAIL: "no", UNKNOWN: "?"}
    lines = [
        f"# Ad velocity scan, {date}",
        "",
        f"Generated by `scripts/ad_velocity.py {folder}`. Do not edit by hand; rerun the script.",
        "",
        "The four checks: **young** (first ad under 5 months), **fast** (10+ new ads in 7 days), "
        "**climbing** (more ads than before), **not descaling** (active ads not cut). "
        "A SHORTLIST page is a lead, not a winner: ad counts show how hard a page tests, not whether it profits. "
        "Every lead still needs the CLAUDE.md section 2 exclusions, a US-stock check, a patent and trademark "
        "check and `scripts/economics.py` before Gate 1. STORE means a general store selling many unrelated products, "
        "where the ad count says nothing about any one product.",
        "",
        "Source: Meta Ad Library through the Meta Ads connector (`ads_library_search`), newest 50 ads per page. "
        "Counts are Meta's estimates (ESTIMATED).",
        "",
        "| Verdict | Niche | Page | Product (from ad titles) | Ads total / active | New in 7 days | Young | Fast | Climbing | Not descaling | Notes |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for s in sorted(scored, key=sort_key):
        c = s["checks"]
        page = s.get("page_name") or s.get("page_id")
        if s.get("example_snapshot_url"):
            page = f"[{page}]({s['example_snapshot_url']})"
        hint = clean(s.get("product_hint") or "")[:60]
        notes = "; ".join(([s["scout_note"]] if s.get("scout_note") else []) + s.get("notes", [])
                           + ([s["trend_basis"]] if s.get("trend_basis") else []))
        lines.append(
            f"| {s['verdict']} | {s.get('niche')} | {page} | {hint} | {s.get('total_all')} / {s.get('total_active')} | "
            f"{s.get('new_7d')} | {sym[c['young']]} ({s.get('first_ad_days', '?')} d) | {sym[c['fast']]} | "
            f"{sym[c['climbing']]} | {sym[c['not_descaling']]} | {clean(notes)} |")
    lines += ["", "## Searches run", ""]
    for m in meta:
        for q in m["queries"]:
            lines.append(f"- {m['niche']}: \"{q.get('terms')}\" {q.get('countries')} {q.get('status')}, "
                         f"about {q.get('estimated_total_count')} ads")
    return "\n".join(lines) + "\n"


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    folder = argv[1].rstrip("/")
    pages, meta = load_pages(folder)
    if not pages:
        print(f"no pages_*.json in {folder}")
        return 1
    snaps = read_snapshots()
    scored = []
    for p in pages:
        s = score_page(p, p["scanned_at"], snaps)
        s["scanned_at"] = p["scanned_at"]
        scored.append(s)
    json.dump(sorted(scored, key=sort_key), open(pathlib.Path(folder) / "scored.json", "w"), indent=2)
    date = meta[0]["scanned_at"]
    out = ROOT / "reports" / f"ad-velocity-{date}.md"
    out.write_text(report(scored, meta, folder))
    if "--no-snapshot" not in argv:
        write_snapshots(snaps, scored)
    counts = {v: sum(s["verdict"] == v for s in scored) for v in ORDER}
    print(f"{len(scored)} pages: {counts}. Report: {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
