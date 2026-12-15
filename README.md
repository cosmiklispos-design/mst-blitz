[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) [![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/cosmiklispos-design/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) [![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/cosmiklispos-design/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz: Fastest Solver Wins

An entry for [make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) — an exact minimum-spanning-tree solver in Python 3.13, standard library only.

## Task

Each test gives one undirected weighted graph: a first line `n m`, then `m` lines `u v w` with vertices numbered `0` to `n - 1` and `0 <= w < 2^62` (up to 50,000 vertices and 100,000 edges; loops and repeated edges allowed). The program reads the only file in `/input` (`<id>.in`) and writes one line to `/output/<id>.out`: the exact total weight of a minimum spanning tree, or `-1` when the graph is not connected. A single vertex answers `0`. Totals can pass `2^63` and are written in full.

## How it works

`main.py` runs Kruskal's algorithm with exact Python integers end to end — weights are never converted to float, so giant weights and totals stay exact:

- The header is parsed first, so a single vertex (`0`) and too few edges (`-1`) answer without parsing the body.
- The body is parsed with C-speed `split` / `map(int, ...)` and edges are built as `(w, u, v)` tuples with `zip`, then ordered by the built-in Timsort.
- On sparse graphs a C-speed vertex-presence check proves an isolated vertex (`-1`) before paying for the sort; dense graphs skip it.
- One scan over the sorted edges with a union-find (path halving, union by size) takes every edge joining two components and stops the moment `n - 1` edges are taken. Loops join a vertex to itself and are never taken; repeated edges are handled naturally. If the scan ends short of `n - 1` edges, the graph is disconnected and the answer is `-1`.

Input and output directories come from `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when set (local grading), falling back to `/input` and `/output`.

## Run locally

```sh
mkdir -p in out
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 4\n1 3 5\n' > in/ex.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/ex.out   # 6
```

## License

MIT — see [LICENSE](LICENSE).
