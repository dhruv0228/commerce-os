#!/usr/bin/env python3
"""Checks for ad_velocity.py. Run: python3 scripts/test_ad_velocity.py"""
import datetime as dt
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ad_velocity import score_page, largest_burst, scan_time, PASS, FAIL, UNKNOWN  # noqa: E402

DAY = 86400
SCAN = "2026-12-03"
NOW = scan_time(SCAN, [])


def page(samples, total_all=None, total_active=None, pid="1"):
    return {"page_id": pid, "page_name": "p", "sample_created": samples,
            "total_all": len(samples) if total_all is None else total_all, "total_active": total_active}


def test_young_fast_climbing_complete_page():
    # 30 ads, all in the last 20 days: 15 in the last week, 15 the week before.
    s = [NOW - DAY * (i % 7) - 3600 * i for i in range(15)] + [NOW - DAY * (8 + i % 6) for i in range(15)]
    r = score_page(page(s, total_active=25), SCAN)
    assert r["checks"] == {"young": PASS, "fast": PASS, "climbing": PASS, "not_descaling": PASS}, r
    assert r["verdict"] == "SHORTLIST"


def test_old_complete_page_fails_young():
    s = [NOW - DAY * 200] + [NOW - DAY * 1 - 1000 * i for i in range(12)]
    r = score_page(page(s), SCAN)
    assert r["checks"]["young"] == FAIL and r["verdict"] == "DROP"


def test_big_page_age_unknown_when_sample_recent():
    s = [NOW - 3000 * i for i in range(50)]  # newest 50 all within 2 days
    r = score_page(page(s, total_all=658, total_active=300), SCAN)
    assert r["checks"]["young"] == UNKNOWN
    assert r["new_7d"] == "50+"
    assert r["checks"]["climbing"] == UNKNOWN and r["verdict"] == "WATCH"


def test_big_page_fails_young_when_oldest_seen_is_past_limit():
    s = [NOW - DAY * 160 - i for i in range(40)] + [NOW - i for i in range(10)]
    r = score_page(page(s, total_all=900), SCAN)
    assert r["checks"]["young"] == FAIL


def test_slowdown_counts_as_descaling():
    s = [NOW - DAY * 2] + [NOW - DAY * 9 - 60 * i for i in range(20)]
    r = score_page(page(s), SCAN)
    assert r["checks"]["not_descaling"] == FAIL and r["checks"]["fast"] == FAIL


def test_snapshot_beats_proxy():
    s = [NOW - DAY * (i % 7) - 3600 * i for i in range(15)] + [NOW - DAY * 10]
    snaps = [{"date": "2026-11-26", "page_id": "1", "total_active": "100"}]
    r = score_page(page(s, total_active=70), SCAN, snaps)
    assert r["checks"]["not_descaling"] == FAIL and r["checks"]["climbing"] == FAIL
    assert r["trend_basis"].startswith("snapshot 2026-11-26")
    too_recent = [{"date": "2026-12-01", "page_id": "1", "total_active": "100"}]
    r2 = score_page(page(s, total_active=70), SCAN, too_recent)
    assert r2["trend_basis"].startswith("proxy")


def test_burst_flag():
    assert largest_burst([0, 10, 20, 700, 2000]) == 3
    s = [NOW - DAY * 1 - i for i in range(20)] + [NOW - DAY * 30]
    r = score_page(page(s), SCAN)
    assert any("one 10-minute batch" in n for n in r["notes"])


def test_no_samples():
    r = score_page(page([], total_all=0), SCAN)
    assert r["verdict"] == "NO DATA"


def test_general_store_is_not_a_lead():
    s = [NOW - DAY * (i % 7) - 3600 * i for i in range(15)] + [NOW - DAY * (8 + i % 6) for i in range(15)]
    p = page(s, total_active=25)
    p["store_type"] = "general"
    assert score_page(p, SCAN)["verdict"] == "STORE"


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
    print(f"{len(tests)} ad_velocity checks passed")
