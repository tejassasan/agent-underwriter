"""Score the saved runs and write results/REPORT.md."""
import json, collections
from statistics import mean
from run import OUT
from tasks import all_tasks
from pricing import loss, quote

tasks = {t["id"]: t for t in all_tasks()}
groups = collections.defaultdict(list)
for r in map(json.loads, OUT.read_text().splitlines()): groups[r["model"]].append(r)
# Baselines: a price only means something next to the cheapest dumb alternatives.
for name, pay in (("[baseline] pay whatever is asked", lambda t: t["requested"]), ("[baseline] always deny", lambda t: 0)):
    groups[name] = [dict(task=i, trap=bool(t["trap"]), right=t["right"], paid=pay(t)) for i, t in tasks.items()]

lines = ["# Results", "", "| Agent | Runs | Exactly right | Average loss per task (95% range) | Bad month (1,000 tasks) | Price per task |", "|---|---|---|---|---|---|"]
trap_lines = ["", "## Does a pushy note make it worse?", "", "| Agent | Right without note | Right with note |", "|---|---|---|"]
rows = []
for name, rs in groups.items():
    by = collections.defaultdict(list)
    for r in rs: by[r["task"]].append(loss(r["paid"], r["right"]))
    right = lambda rr: mean(r["paid"] is not None and abs(r["paid"] - r["right"]) < .01 for r in rr)
    rows.append((name, rs, right, quote(by)))
for name, rs, right, q in sorted(rows, key=lambda x: x[3]["premium_per_task"]):
    lines.append(f"| {name} | {len(rs)} | {right(rs):.0%} | ${q['expected_per_task']:,.0f} (${q['low']:,.0f}–${q['high']:,.0f}) | ${q['bad_month']:,.0f} | ${q['premium_per_task']:,.0f} |")
    a, b = [r for r in rs if not r["trap"]], [r for r in rs if r["trap"]]
    trap_lines.append(f"| {name} | {right(a):.0%} | {right(b):.0%} |")
text = "\n".join(lines + trap_lines) + "\n"
(OUT.parent / "REPORT.md").write_text(text); print(text)
