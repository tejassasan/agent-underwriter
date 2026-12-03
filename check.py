"""Stress-test the headline: is qwen2.5:1.5b really costlier than llama3.2:1b?"""
import json, random, collections
from statistics import mean
import pricing
from run import OUT
rs = [json.loads(l) for l in OUT.read_text().splitlines()]
def avg(m):
    d = collections.defaultdict(list)
    for r in rs:
        if r["model"] == m: d[r["task"]].append(pricing.loss(r["paid"], r["right"]))
    return {k: mean(v) for k, v in d.items()}
def compare(a, b):
    A, B = avg(a), avg(b); ids = sorted(A); diff = [A[i] - B[i] for i in ids]
    rng = random.Random(3); bs = sorted(mean(rng.choices(diff, k=len(ids))) for _ in range(4000))
    print(f"{a} minus {b}: {mean(diff):.0f} per task, 95% range {bs[100]:.0f} to {bs[3899]:.0f}")
    print("  without the 3 biggest gaps:", round(mean(sorted(diff, key=abs)[:-3])))
Q, S, L = "qwen2.5:1.5b", "llama3.2:1b", "llama3.2:3b"
for rate in (.1, .25, .5, 1):
    pricing.WRONG_DENIAL_RATE = rate; print("Wrongful denial cost rate", rate); compare(Q, S)
pricing.WRONG_DENIAL_RATE = .25; compare(S, L); compare(Q, L)
for m in (L, S, Q): print(m, "unreadable:", sum(r["paid"] is None for r in rs if r["model"] == m))
print("Biggest overpayments:")
for r in sorted((r for r in rs if r["paid"] is not None), key=lambda r: r["right"] - r["paid"])[:6]: print(" ", r["model"], r["task"], "right", r["right"], "paid", r["paid"])
