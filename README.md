# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/abbinaruto/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/abbinaruto/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in `main.py` (Python 3.13, standard library only, no network). It reads the test batch from `/input/<id>.in` and writes one maximum total value per case to `/output/<id>.out`. Each case picks the method its guaranteed bound makes fast: take-everything when all usable items fit, meet-in-the-middle for n ≤ 30, a dense DP over capacities (C-speed `map`/`max` inner step) when n·W is small, a dense DP over values when n·total-value is small, and a sparse Pareto-frontier DP as a defensive fallback. Verified: all three kit examples match their references, 300/300 random small cases match brute force, and the hidden-test shapes (N=150/W=8000, N=20000/W=60, N=500 with values 1–4, N=30 meet-in-the-middle) each solve in ≤0.14s on this machine.

## Run it

```sh
python3 main.py
# reads /input/<id>.in (or $MAKEFUN_INPUT_DIR), writes /output/<id>.out (or $MAKEFUN_OUTPUT_DIR)
```
