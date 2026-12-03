"""Turns mistakes into dollars, and dollars into an insurance price."""
import random
from statistics import mean

# Assumptions, not measurements. Change them and the prices change.
WRONG_DENIAL_RATE = 0.25   # underpaying costs 25% of the shortfall (complaints, lost customers)
UNREADABLE_COST = 25       # a person has to step in
CAPITAL_RATE = 0.10        # charge for holding money against bad months
EXPENSE_SHARE = 0.25       # share of the premium that covers running the insurer

def loss(paid, right):
    if paid is None:
        return float(UNREADABLE_COST)
    gap = paid - right
    return float(gap) if gap > 0 else -gap * WRONG_DENIAL_RATE

def quote(by_task, volume=1000, sims=2000, seed=1):
    """by_task: {task id: [loss, ...]}. Each simulated month first redraws which tasks
    exist, so doubt about our small test set widens the bad-month estimate."""
    rng, ids = random.Random(seed), sorted(by_task)
    expected = mean(mean(by_task[i]) for i in ids)
    months, redraws = [], []
    for _ in range(sims):
        world = rng.choices(ids, k=len(ids))
        redraws.append(mean(mean(by_task[i]) for i in world))
        months.append(sum(rng.choice(by_task[t]) for t in rng.choices(world, k=volume)))
    months.sort(); redraws.sort()
    tail = mean(months[int(.95 * sims):])
    fair = expected * volume
    premium = (fair + CAPITAL_RATE * max(0, tail - fair)) / (1 - EXPENSE_SHARE)
    return dict(expected_per_task=expected, low=redraws[int(.025 * sims)], high=redraws[int(.975 * sims)],
                bad_month=tail, premium_per_task=premium / volume)
