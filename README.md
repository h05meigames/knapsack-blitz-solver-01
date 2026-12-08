# 0/1 Knapsack Blitz — Fastest Exact Solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/h05meigames/knapsack-blitz-solver-01/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/h05meigames/knapsack-blitz-solver-01/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in Python 3.13 (stdlib only), written for the
make.fun bounty [0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

## How it works

`main.py` reads the batch from `/input/<id>.in` and writes one maximum total
value per case to `/output/<id>.out` (file I/O, not stdin/stdout).

Every case meets at least one of four bounds, so each case picks the cheapest
exact method:

- all usable items fit — answer is the sum of their values;
- `n × W ≤ 2,000,000` — DP over capacity;
- `n × total value ≤ 2,000,000` — DP over value (minimum weight per value);
- `n ≤ 30` — meet in the middle with Pareto pruning.

Items heavier than the capacity are never usable; zero-value items never help.
DP inner loops use slice-assignment comprehensions so the per-cell work runs
at C speed. No sleeps, no busy-waiting, deterministic output.

Local check:

```sh
python3 main.py <input.in> <output.out>
```

## Referral

https://make.fun/r/0ene8b3q

## License

MIT — see [LICENSE](LICENSE).
