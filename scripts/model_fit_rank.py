#!/usr/bin/env python3
"""Rank e-commerce business models for this team.

Reads research/ecom-models-2026-11-30/models.json (the catalog) and fit_inputs.json
(fit scores and weights, ASSUMED judgments from the owner interview). Writes model_fit.json
and model_fit.md in the same folder. Score = weighted average of 0-5 fit scores, out of 100.

Usage:
    python3 scripts/model_fit_rank.py research/ecom-models-2026-11-30
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    folder = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "research/ecom-models-2026-11-30")
    cat = json.loads((folder / "models.json").read_text())
    cat = cat if isinstance(cat, list) else cat.get("models", [])
    fit = json.loads((folder / "fit_inputs.json").read_text())
    order, crit = fit["order"], fit["criteria"]
    wsum = sum(crit[k]["weight"] for k in order)
    by_id = {m["id"]: m for m in cat}
    rows = []
    for mid, sc in fit["scores"].items():
        m = by_id.get(mid) or next((x for x in cat if x["id"].startswith(mid[:20])), None)
        if not m:
            print("missing in catalog:", mid)
            continue
        score = sum(s * crit[k]["weight"] for s, k in zip(sc, order)) / (5 * wsum) * 100
        rows.append({"id": m["id"], "name": m["name"], "difficulty": m["difficulty"], "score": round(score, 1),
                     "parts": dict(zip(order, sc)), "excluded": fit["excluded"].get(mid),
                     "cash_low": m.get("cash_to_start_usd_low"), "cash_high": m.get("cash_to_start_usd_high"),
                     "holds_inventory": m.get("holds_inventory"), "days_to_first_sale": m.get("days_to_first_sale"),
                     "fits_constraints": m.get("fits_constraints"), "team_edge": m.get("team_edge"),
                     "failure_modes": m.get("failure_modes")})
    rows.sort(key=lambda r: (r["excluded"] is not None, -r["score"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    (folder / "model_fit.json").write_text(json.dumps(rows, indent=1))
    md = ["# E-commerce models ranked for this team (scripts/model_fit_rank.py)", "",
          "Fit scores are ASSUMED judgments from the catalog and the owner interview; weights in fit_inputs.json. Excluded models break a house rule.", ""]
    for tier in ("beginner", "medium", "expert"):
        md += [f"## {tier.capitalize()}", "", "| Rank | Model | Score /100 | Cash to start | Holds stock | First sale | Note |", "|---|---|---|---|---|---|---|"]
        for r in rows:
            if r["difficulty"] != tier:
                continue
            cash = "UNKNOWN" if r["cash_low"] is None else f"${r['cash_low']:,} to ${r['cash_high']:,}"
            note = ("EXCLUDED: " + r["excluded"]) if r["excluded"] else str(r["fits_constraints"])[:110]
            md.append(f"| {r['rank']} | {r['name']} | {r['score']} | {cash} | {r['holds_inventory']} | {str(r['days_to_first_sale'])[:40]} | {note} |")
        md.append("")
    (folder / "model_fit.md").write_text("\n".join(md) + "\n")
    for r in rows:
        print(r["rank"], r["difficulty"][:3], r["score"], r["id"], "(excluded)" if r["excluded"] else "")


if __name__ == "__main__":
    main()
