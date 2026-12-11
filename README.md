# minimum-spanning-tree-blitz-fastest-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/vivekanope123/minimum-spanning-tree-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/vivekanope123/minimum-spanning-tree-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

The fastest exact minimum spanning tree solver we could build in pure Python 3.13 stdlib: Kruskal with union-find, tuned so the parse, the sort and the union-find loop all stay in C wherever possible. It reads one graph from `/input/<id>.in` and writes the MST total weight (or `-1` when disconnected) to `/output/<id>.out`.

## How it works

- **One C-speed parse** — the whole input goes through `map(int, data.split())`; no per-line Python overhead.
- **Index sort, not tuple sort** — edges are ordered by weight with `sorted(range(m), key=ws.__getitem__)`, so key extraction and every comparison run in C on plain ints. This beats sorting `(weight, u, v)` tuples or packed big ints, most visibly on the many-equal-weights tests, where the keys are tiny ints.
- **Union-find with iterative path halving and union by size**, stopping as soon as `n - 1` edges are taken. Loops are never taken; repeated edges fall out of the sort.
- **Exact Python integers throughout** — weights go up to 2^62 - 1 and the answer can pass 2^63, so no floats anywhere.
- **Early exits** — one vertex answers `0`; fewer than `n - 1` edges answers `-1` before sorting.

## Local check

All 7 kit examples pass with score 100 via `grade-local`, and the solver was verified exact against an independent Prim oracle on 300 random graphs (loops, repeated edges, zero weights, weights up to 2^62 - 1, disconnected graphs, single vertex) plus 6 large generated cases shaped like the hidden tests (dense, many repeated weights, long chain, star, disconnected, zeros-and-giants). Practice test runs in ~0.11 s wall (Python 3.13 start included) on this machine.

## Run it

```sh
python3.13 main.py
```

Input format: first line `n m`, then `m` lines of `u v w` (0-based vertices, `0 <= w < 2^62`). Output: one line, the MST total weight, or `-1` when the graph is not connected.

---

<sub>Entered on [make.fun](https://make.fun/?ref=9mfqd80q&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
