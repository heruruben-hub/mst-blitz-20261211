"""Minimum Spanning Tree solver, tuned for speed (Kruskal).

Reads the graph from the only file in /input/<id>.in and writes the
MST total weight (or -1 if disconnected) to /output/<id>.out.

Speed notes (n <= 50,000 < 2**16, m <= 100,000, w < 2**62):
- Whole-file bytes parse via map(int, data.split()) (C-speed tokenising).
- Each non-loop edge is packed into one int, (w << 32) | (u << 16) | v,
  so sorting is a single list-of-ints sort with no tuple comparisons;
  this beat (w, u, v) tuples and a heap in local benchmarks.
- Union-find is inlined with path halving and union by rank
  (rank in a bytearray), and the scan stops as soon as n-1 edges
  are taken.
- Header shortcuts: n <= 1 answers 0, and m < n-1 cannot connect
  the graph, so both skip parsing the edge list entirely.
"""
from os import listdir, makedirs


def main() -> None:
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    nl = data.find(b"\n")
    header = (data if nl < 0 else data[:nl]).split()
    n = int(header[0])
    m = int(header[1]) if len(header) > 1 else 0

    if n <= 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        it = map(int, data.split())
        next(it)  # n, already known
        next(it)  # m, already known
        # zip(it, it, it) yields (u, v, w) triples straight from the
        # token stream; loops (u == v) can never join a spanning tree.
        edges = [
            (w << 32) | (u << 16) | v
            for u, v, w in zip(it, it, it)
            if u != v
        ]
        edges.sort()

        parent = list(range(n))
        rank = bytearray(n)
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            u = (e >> 16) & 65535
            v = e & 65535
            ru = u
            pu = parent[ru]
            while pu != ru:  # find with path halving
                parent[ru] = parent[pu]
                ru = pu
                pu = parent[ru]
            rv = v
            pv = parent[rv]
            while pv != rv:
                parent[rv] = parent[pv]
                rv = pv
                pv = parent[rv]
            if ru != rv:
                if rank[ru] < rank[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                if rank[ru] == rank[rv]:
                    rank[ru] += 1
                total += e >> 32
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    try:
        with open("/output/" + out_name, "wb") as f:
            f.write(b"%d\n" % answer)
    except FileNotFoundError:
        makedirs("/output", exist_ok=True)
        with open("/output/" + out_name, "wb") as f:
            f.write(b"%d\n" % answer)


if __name__ == "__main__":
    main()
