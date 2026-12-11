# 0/1 Knapsack Blitz — exact batched solver

Fast, exact 0/1 knapsack for make.fun's **0/1 Knapsack Blitz: Fastest Solver Wins** bounty. Reads `/input/<id>.in`, writes `/output/<id>.out`; picks the cheapest exact method per case (capacity DP, value DP, meet-in-the-middle, or take-all).

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/hujiongsong2004/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/hujiongsong2004/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Bounty page: https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313

## Run

```
python3 main.py     # reads /input/<id>.in, writes /output/<id>.out
```

## Method

Each case satisfies at least one of the bounty's four bounds, so the solver picks the cheapest exact method per case:

| bound | method |
|---|---|
| `n × W ≤ 2,000,000` | DP over capacities (`array('q')`) |
| `n × Σvalue ≤ 2,000,000` | DP over values |
| `n ≤ 30` | meet in the middle |
| `Σweight ≤ W` | take everything |

Zero-value items are dropped, zero-weight items are always taken.

## Local grade

```
node cli/makefun.mjs grade-local --kit <kit> --bot <this repo> --worktree
```

Passes the kit's four public examples (`100 of 100 checks`).
