# Build transcript - Shortest Path

Date: 2026-12-12 (Asia/Shanghai)
Bounty: Shortest Path Blitz: Fastest Solver Wins (https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
Submission title: Shortest Path

## Session summary

- Read the brief and rules: directed graph, N<=25000, M<=60000, Q<=50000, weights in [0, 1e12]; read the single `/input/<id>.in`, write exact answers (one per query, -1 if unreachable) to `/output/<id>.out`; stdin/stdout are not used; Python 3 standard library only; repo <= 1 MiB.
- Rejected an earlier draft that read stdin, treated the graph as undirected and printed all distances from one source.
- Design: parse all ints in bulk with `map(int, data.split())`; build directed adjacency lists; group queries by source (deduplicating targets, keeping original indices); answer s==t as 0 without searching; run one Dijkstra per distinct source and stop as soon as every target for that source has been settled; use a dict distance table when there are many sources (small/local searches) and a list when there are few (large searches).
- Self-check against the published example (4 nodes, queries 0->2, 0->3, 2->0, 2->3, 1->1): expected 3, 7, -1, -1, 0 by hand-tracing the grouped Dijkstra; zero-weight edges, parallel edges, self-loops, unreachable targets and M=0 are handled by the same code path.
- Created this standalone public repository with README (make.fun badge), MIT LICENSE, `main.py`, this transcript and `makefun-run.json`.
- Wallet signing and final submission are left to the account owner.
