"""Turn audit.json (real Coframe scan + my plan fields) into a ranked before/after test plan.

Usage: python3 cro_plan.py audit.json [--baseline 0.03] [--lift 0.5] > TEST-PLAN.md
Stdlib only. Baseline and lift are ASSUMPTIONS (Coframe reported "Traffic unavailable").
"""
import argparse
import json
import math
import sys
from statistics import NormalDist

REQUIRED = ("metric", "before", "after", "effort", "impact", "confidence")
EFFORT_COST = {"S": 1, "M": 2, "L": 3}


def sample_size_per_arm(baseline: float, rel_lift: float, alpha: float = 0.05, power: float = 0.8) -> int:
    """Two-sided two-proportion z-test, visitors needed per arm."""
    if not 0 < baseline < 1 or rel_lift <= 0:
        raise ValueError("baseline must be in (0,1) and lift > 0")
    p1, p2 = baseline, baseline * (1 + rel_lift)
    if p2 >= 1:
        raise ValueError("baseline * (1 + lift) must stay below 1")
    z = NormalDist().inv_cdf
    pbar = (p1 + p2) / 2
    num = (z(1 - alpha / 2) * math.sqrt(2 * pbar * (1 - pbar)) + z(power) * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(num / (p2 - p1) ** 2)


def rank(audit: dict) -> list[dict]:
    titles = {str(i["id"]): i["title"] for i in audit["ideas_from_coframe"]}
    rows = []
    for key, title in titles.items():
        plan = audit["plan"].get(key)
        if plan is None:
            raise ValueError(f"idea {key} has no plan entry: {title}")
        missing = [f for f in REQUIRED if f not in plan]
        if missing:
            raise ValueError(f"idea {key} missing {missing}")
        score = plan["impact"] * plan["confidence"] / EFFORT_COST[plan["effort"]]
        rows.append({"id": int(key), "title": title, "score": round(score, 2), **plan})
    return sorted(rows, key=lambda r: (-r["score"], r["id"]))


def render(audit: dict, baseline: float, lift: float) -> str:
    n = sample_size_per_arm(baseline, lift)
    out = [f"# CRO test plan for {audit['site']}", ""]
    out += ["## From Coframe (real scan, " + audit["scanned_on"] + ")", "",
            f"- Score: **{audit['score']}/{audit['score_max']}** ({audit['label']}), {audit['note']}"]
    out += [f"- {s['name']}: {s['score']}/{s['max']} ({s['label']})" for s in audit["subscores"]]
    out += [f"- Gate: {audit['report_gate']}", "",
            "## Added by me (not from Coframe)", "",
            f"Ideas ranked by impact x confidence / effort (my 1-3 ratings). Assumed baseline {baseline:.1%}, "
            f"detectable lift +{lift:.0%} relative: **{n:,} visitors per arm** at 95% confidence, 80% power. "
            "A personal site will not reach that on one test, so run the top idea alone, or pool micro-conversions.", ""]
    for r in rank(audit):
        out += [f"### {r['id']}. {r['title']} (score {r['score']})", "",
                f"- Metric: {r['metric']}", f"- Before: {r['before']}", f"- After: {r['after']}",
                f"- Effort: {r['effort']}", ""]
    return "\n".join(out)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("audit")
    ap.add_argument("--baseline", type=float, default=0.03)
    ap.add_argument("--lift", type=float, default=0.5)
    a = ap.parse_args(argv)
    with open(a.audit, encoding="utf-8") as f:
        print(render(json.load(f), a.baseline, a.lift))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
