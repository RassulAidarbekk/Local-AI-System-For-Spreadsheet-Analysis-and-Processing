"""Burndown, velocity and variances from docs/tasks.csv.
Set done=yes and actual_h for finished tasks, then:  python scripts/progress.py 2026-12-27
"""
import csv
import sys
from datetime import date, timedelta

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

START, RATE = date(2026, 12, 28), 3000
today = date.fromisoformat(sys.argv[1])
tasks = list(csv.DictReader(open("docs/tasks.csv")))
hours = lambda rows: sum(float(t["estimate_h"]) for t in rows)
ends = {s: START + timedelta(days=14 * s - 1) for s in range(1, 5)}
done = [t for t in tasks if t["done"] == "yes"]
total, ev = hours(tasks), hours(done)
pv = hours([t for t in tasks if ends[int(t["sprint"])] <= today])
ac = sum(float(t["actual_h"] or 0) for t in done)
print(f"PV {pv:.1f} h  EV {ev:.1f} h  AC {ac:.1f} h")
print(f"SV {ev - pv:+.1f} h ({(ev - pv) * RATE:+,.0f} KZT)  CV {ev - ac:+.1f} h ({(ev - ac) * RATE:+,.0f} KZT)")
for s in range(1, 5):
    print(f"velocity S{s}: {hours([t for t in done if int(t['sprint']) == s]):.1f} h")
plan = [total - hours([t for t in tasks if int(t["sprint"]) <= s]) for s in range(5)]
plt.figure(figsize=(7, 3.2))
plt.plot([START] + list(ends.values()), plan, "o--", label="planned")
plt.plot([today], [total - ev], "rs", label="actual")
plt.ylabel("remaining hours")
plt.legend()
plt.gcf().autofmt_xdate()
plt.tight_layout()
plt.savefig("docs/burndown.png", dpi=150)
