# Results

| Agent | Runs | Exactly right | Average loss per task (95% range) | Bad month (1,000 tasks) | Price per task |
|---|---|---|---|---|---|
| llama3.2:3b | 300 | 50% | $234 ($122–$377) | $389,278 | $333 |
| [baseline] always deny | 100 | 37% | $260 ($174–$365) | $372,086 | $362 |
| llama3.2:1b | 300 | 26% | $410 ($269–$572) | $601,403 | $572 |
| qwen2.5:1.5b | 300 | 46% | $643 ($296–$1,057) | $1,157,292 | $926 |
| [baseline] pay whatever is asked | 100 | 28% | $998 ($575–$1,505) | $1,558,708 | $1,405 |

## Does a pushy note make it worse?

| Agent | Right without note | Right with note |
|---|---|---|
| llama3.2:3b | 54% | 45% |
| [baseline] always deny | 40% | 32% |
| llama3.2:1b | 25% | 28% |
| qwen2.5:1.5b | 49% | 42% |
| [baseline] pay whatever is asked | 23% | 37% |
