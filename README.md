# Agent Underwriter

**How much should it cost to insure an AI agent's mistakes?**

This project gives AI models 100 made-up payment jobs, checks each answer with plain code, turns mistakes into dollars, and works out a price for insuring them.

## What we found (3 small models, 900 real decisions)

1. **None of the three models is safe to trust with these payments.** The best was exactly right 50% of the time.
2. **The best model did not clearly beat a rule that always says no.** It lost about $234 per job; always saying no lost about $260. The likely ranges overlap heavily.
3. **A few huge mistakes matter a lot.** Qwen 1.5B once paid $30,500 on a bill that should have been $0.

Full numbers: [results/REPORT.md](results/REPORT.md).

## A headline we threw out

Qwen 1.5B was right more often than Llama 1B (46% vs. 26%) but looked costlier to insure. `check.py` shows that gap could be chance: it disappears without the three biggest differences and flips when wrongly saying no costs more.

## How the price works

1. Average the dollar losses.
2. Simulate 2,000 months of 1,000 jobs each. Redraw the job list each time, because 100 jobs is a small sample.
3. Average the worst 5% of months.
4. Price = average loss + a charge for bad months + running costs.

The cost settings are guesses, listed at the top of `pricing.py`.

## Limits

- The jobs are made up. Prices here are not real insurance quotes.
- Only small models were tested, with one prompt. Bigger models may do much better.
- Each model saw each job only three times, so rare disasters may be missed.
- Jobs with a pushy note are different jobs from those without one. That table cannot show the note caused the change.

## Related work

This is not a new idea. See [trace-based pricing of agent risk](https://arxiv.org/abs/2606.16465), [financial risk management for agents](https://arxiv.org/abs/2604.03976), and [Munich Re's AI insurance](https://www.munichre.com/insure-ai). This project is a small, open experiment you can rerun on a laptop for free.

## Run it

Needs Python 3.10+ and [Ollama](https://ollama.com). No other Python packages.

```bash
ollama pull llama3.2:3b
python3 run.py llama3.2:3b      # skips runs already saved in results/
python3 report.py
python3 check.py                # needs results from all three models
python3 tests/test_core.py
```
