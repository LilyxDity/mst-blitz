[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/LilyxDity/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/LilyxDity/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — exact solver

A Python (standard library only) exact minimum spanning tree solver for
make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty. It
reads one graph from `/input/<id>.in` — a first line `n m`, then `m` lines
of `u v w` with 0-based endpoints and weights below 2^62 — and writes the
exact MST total weight to `/output/<id>.out`, or `-1` when the graph is
not connected. Entries that pass every hidden test are ranked by CPU time.

## Algorithm

Kruskal's algorithm over packed-integer edges:

- **Fast parse** — the whole input is split and converted with
  `map(int, ...)` in C; the guaranteed plain-decimal, single-space, LF
  format makes this the cheapest correct parse.
- **Packed edges** — each non-loop edge becomes one integer
  `(w << 32) | (u << 16) | v` (endpoints fit in 16 bits because
  `n ≤ 50,000`), so sorting compares plain ints and the weight is
  recovered with a single shift. Loops are dropped while packing, and
  fewer than `n − 1` surviving edges short-circuits to `-1`.
- **Union-find** — path halving plus union by size, with an early exit
  the moment `n − 1` edges are taken, so dense graphs stop scanning the
  sorted edge list long before its end.

Weights and the answer use Python's arbitrary-precision integers, so
totals past 2^63 (the brief's answers reach about 9.1×10^22) print in
full. The solver is deterministic: identical input bytes always produce
identical output bytes.

## Verification

- 300 randomized graphs (loops, parallel edges, weights up to 2^62−1,
  disconnected shapes) checked against an independent reference
  implementation — 0 mismatches.
- 100 deliberately disconnected graphs all answer `-1`.
- All six public examples and the practice case reproduce the kit's
  reference outputs exactly.
- Local timings: ~82 ms on the practice case (17,600 vertices,
  50,600 edges), ~183 ms at the contest maximum (50,000 vertices,
  100,000 edges), ~116 ms on a dense 450-vertex / 100,000-edge graph.
