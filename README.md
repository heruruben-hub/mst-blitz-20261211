# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) [![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/heruruben-hub/mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) [![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/heruruben-hub/mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A speed-tuned Kruskal MST solver in pure Python 3 (standard library only).
It reads the graph from the only file in `/input/<id>.in`
(`n m`, then `m` lines of `u v w`, with `n <= 50,000`, `m <= 100,000`,
`0 <= w < 2^62`) and writes the minimum spanning tree's total weight —
or `-1` if the graph is disconnected — to `/output/<id>.out`.

## How it is fast

- **Whole-file parse:** `map(int, data.split())` tokenises and converts
  at C speed; `zip(it, it, it)` then streams `(u, v, w)` triples
  straight from the token iterator, with no intermediate lists.
- **Packed edges:** since `n < 2^16`, each non-loop edge becomes one
  int, `(w << 32) | (u << 16) | v`, so sorting is a plain
  list-of-ints sort — measurably faster than `(w, u, v)` tuples or a
  lazy heap in local benchmarks.
- **Inlined union-find:** path halving plus union by rank (rank kept
  in a `bytearray`), no per-edge function calls, and the scan stops
  the moment `n - 1` edges are taken.
- **Header shortcuts:** `n <= 1` answers `0` and `m < n - 1` answers
  `-1` without parsing the edge list at all.

## Verification

All 7 kit examples (6 brief examples + the practice test,
`n = 17,600`, `m = 50,600`) produce the reference answers; the
practice test runs in about 0.11 s including interpreter startup,
and a synthetic maximum-size connected graph (`n = 50,000`,
`m = 100,000`, weights up to `2^62`) in about 0.23 s — well inside
the 1.05–1.28 s per-test caps. 200 random small graphs (loops,
parallel edges, zero/equal/huge weights, disconnected cases) match a
brute-force reference.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=kh6903y0&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
