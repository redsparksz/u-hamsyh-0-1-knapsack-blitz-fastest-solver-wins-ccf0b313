# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/redsparksz/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/redsparksz/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in Python 3.13, standard library only, no network.
Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

## How it runs

`main.py` runs once per test. It reads the batch from `/input/<id>.in`
(the only file in `/input`) and writes one answer per case to
`/output/<id>.out`. Standard input is closed and standard output is not
read, so all I/O is through those files.

Input format: first line `T`, then per case a line `N W`, then `N` lines
of `weight value`. Output: `T` lines, one maximum total value per case.

## Method

Per case, after dropping items heavier than `W` and items of value 0:

1. If every usable item fits (`total weight <= W`), the answer is the
   total value.
2. Items sharing a weight are pruned to the best `floor(W / weight)` of
   them — no feasible solution can hold more of that weight.
3. A Pareto frontier (non-dominated weight/value pairs, built item by
   item) is tried first, capped at 2,000 pairs. It is exact and is the
   fastest path for most hidden profiles: small cases, the 20,000-item
   `W = 60` case (after pruning), the 250-item `W = 4,000` case, the
   500-item values-1-to-4 case, and the meet-in-the-middle cases.
   If the frontier grows past the cap, it aborts cheaply and falls back.
4. Fallback, cheapest first: DP over capacities (`n * W <= 2,000,000`),
   DP over values (`n * total value <= 2,000,000`), then meet-in-the-middle
   for `n <= 30`.

This picks the cheapest exact method per case, never a heuristic, so
every answer is the exact optimum, including `N = 0`, `W = 0`, zero
values, equal items, and exact fits.

## Files

- `main.py` — the solver (the only program file)
- `LICENSE` — MIT
