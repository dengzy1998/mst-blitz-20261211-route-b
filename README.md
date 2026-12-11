# Minimum Spanning Tree Blitz — Fastest Solver (Route B)

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dengzy1998/mst-blitz-20261211-route-b/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dengzy1998/mst-blitz-20261211-route-b/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz bounty](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa): an exact MST solver for large weighted graphs, timed on hidden tests. `main.py` (Python 3.13, standard library only) reads the graph from `/input/<id>.in` and writes the MST total weight — or `-1` when disconnected — to `/output/<id>.out`.

## Approach — Kruskal with packed-integer sort

1. Parse the whole input with `data.split()` + `map(int)`.
2. Pack each edge into one Python int key `(w << 34) | (u << 17) | v`. Vertices are < 50,000 < 2^17 and weights < 2^62, so the key fits in 96 bits and ordering by key is exactly ordering by `(w, u, v)`. Sorting the flat int list runs at C speed with single-int comparisons — no tuple-sort overhead.
3. Union-find, iterative with path compression and union by size; unpack with shifts/masks during the scan; early-exit once `n - 1` edges are taken.
4. The MST weight accumulates as a Python int, so answers past 2^63 are written in full. Loops are rejected by union-find; repeated edges and equal weights are handled by exact integer ordering.

## Local verification

- Public examples: **6/6 byte-identical** to the reference outputs.
- Practice test (17,600 vertices, 50,600 edges): **~0.12–0.15 s wall** per run (cap 1.5 s).
- Synthetic max-size graph (50,000 vertices, 100,000 edges): **~0.27–0.51 s wall** per run (hidden caps 1.05–1.28 s).
- Edge-case suite (23 cases: loops, repeated edges, equal weights, disconnected, n=1, m=0, weights near 2^62, answer > 2^63, random graphs): **23/23 pass** against an independent reference solver.
- Packed-int sort vs plain tuple sort on the practice test: packed is ~32% faster (0.147 s vs 0.194 s mean over 5 runs); on the max-size graph ~22% faster (0.381 s vs 0.466 s).
- Two runs on the same input write byte-identical output.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the bounty at https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa — try make.fun yourself: https://make.fun/?ref=01wh7qnm
