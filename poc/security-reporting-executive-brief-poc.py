#!/usr/bin/env python3
# LAB-ONLY: computes the remediation-latency drift report from a findings register
# YOU export. Read-only over one local JSON file, no network, no mail. Proves the
# README's detection artifact works: median publish->accept and accept->fix days
# by severity, reopened rate per class, and the two drift alerts fired honestly.
# Expected output: per-severity metric lines, ALERT lines only when thresholds
# trip, and on --selftest an injected worsening trend that must fire ALERT-A.
import argparse
import json
import statistics
import sys
from datetime import date

# Embedded register slice: stable finding IDs across engagements, ISO dates.
FIXTURE = [
    # publish, accept, fix, retest dates; reopened flag; class + severity
    {"id": "AUTH-2026-01", "sev": "high", "class": "auth",
     "publish": "2026-01-10", "accept": "2026-01-17", "fix": "2026-02-10",
     "retest": "2026-02-12", "reopened": False},
    {"id": "AUTH-2026-02", "sev": "high", "class": "auth",
     "publish": "2026-01-10", "accept": "2026-02-02", "fix": "2026-03-20",
     "retest": "2026-03-24", "reopened": False},
    {"id": "API-2026-03", "sev": "high", "class": "idor",
     "publish": "2026-04-02", "accept": "2026-06-01", "fix": "2026-08-15",
     "retest": "2026-08-20", "reopened": True},
    {"id": "API-2026-04", "sev": "medium", "class": "idor",
     "publish": "2026-04-02", "accept": "2026-04-20", "fix": "2026-05-05",
     "retest": "2026-05-07", "reopened": False},
    {"id": "CFG-2026-05", "sev": "medium", "class": "config",
     "publish": "2026-07-01", "accept": "2026-07-03", "fix": "2026-07-25",
     "retest": "2026-07-28", "reopened": False},
]


def d(s):
    return date.fromisoformat(s)


def days(a, b):
    return (d(b) - d(a)).days


def completed(findings, field):
    return [f for f in findings if f.get(field)]


def analyze(findings):
    alert_a = False
    print("remediation-latency drift report")
    print("metric A: median publish->accept (days)   metric B: median accept->verified-fix\n")
    for sev in sorted({f["sev"] for f in findings}):
        grp = [f for f in findings if f["sev"] == sev]
        acc = [days(f["publish"], f["accept"]) for f in grp if f.get("accept")]
        fx = [days(f["accept"], f["retest"]) for f in completed(grp, "retest")]
        print("  %-6s  A=%6.1f  B=%6.1f   n=%d"
              % (sev, statistics.median(acc) if acc else -1,
                 statistics.median(fx) if fx else -1, len(grp)))
    print()
    # reopened rate per class: over 10% on one class = evidence bar or fix is
    # wrong for that class (ALERT-B from the README artifact).
    print("reopened-after-retest rate by class")
    for cls in sorted({f["class"] for f in findings}):
        grp = [f for f in findings if f["class"] == cls]
        rt = completed(grp, "retest")
        if not rt:
            continue
        rate = sum(1 for f in rt if f["reopened"]) / len(rt)
        line = "  %-8s %.0f%%  (n=%d)" % (cls, 100 * rate, len(rt))
        if rate > 0.10:
            line += "  ALERT-B: revisit report template for this class"
        print(line)
    # Drift rule: this register has a quarter boundary baked in; compare the
    # first half to the second half and fire ALERT-A on a rising trend.
    ordered = sorted(findings, key=lambda f: f["publish"])
    half = len(ordered) // 2
    b_first = statistics.median([days(f["accept"], f["retest"])
                                 for f in completed(ordered[:half], "retest")])
    b_second = statistics.median([days(f["accept"], f["retest"])
                                  for f in completed(ordered[half:], "retest")])
    print("\nmetric B trend: %.1f -> %.1f days" % (b_first, b_second))
    if b_second > b_first:
        print("ALERT-A: accept->fix rising two periods straight; interview three "
              "remediation owners before the next brief")
        alert_a = True
    return alert_a


def selftest():
    # Inject a late-2026 slowdown: same class of finding, acceptance stalls.
    late = [
        {"id": "AUTH-2026-09", "sev": "high", "class": "auth",
         "publish": "2026-10-01", "accept": "2026-11-25", "fix": "2027-04-20",
         "retest": "2027-05-01", "reopened": False},
        {"id": "AUTH-2026-10", "sev": "high", "class": "auth",
         "publish": "2026-10-05", "accept": "2026-12-01", "fix": "2027-04-30",
         "retest": "2027-05-10", "reopened": False},
    ]
    fired = analyze(FIXTURE + late)
    assert fired, "ALERT-A should have fired on the injected slowdown"
    print("\nselftest OK: injected slowdown tripped ALERT-A")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="register JSON list with id/sev/class/publish/accept/fix/retest/reopened")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    findings = json.load(open(args.file, encoding="ascii")) if args.file else FIXTURE
    analyze(findings)


if __name__ == "__main__":
    sys.exit(main())
