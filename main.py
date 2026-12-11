# Minimum Spanning Tree Blitz — route B: Kruskal with packed-integer sort.
#
# Reads the graph from /input/<id>.in (the only file in /input) and writes
# the MST total weight (or -1 when disconnected) to /output/<id>.out.
# Python 3.13, standard library only, no network.
#
# Speed idea: pack each edge into a single int key = (w << 34) | (u << 17) | v.
# Vertices are < 50000 < 2**17 and weights < 2**62, so the key fits in 96 bits
# and ordering by key is exactly ordering by (w, u, v). Sorting a flat list
# of ints runs at C speed with single-int comparisons, avoiding tuple-sort
# overhead. Union-find is iterative with path compression + union by size,
# and the scan stops as soon as n - 1 edges are taken.

import os


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    # Parse and pack in one pass: the map iterator yields ints lazily, so
    # zip(it, it, it) groups consecutive triples (u, v, w) straight into
    # packed keys without ever materialising the ~3m-element int list.
    # Measured ~10% faster than list(map(...)) + a second packing pass on
    # max-size inputs, and it halves peak memory.
    it = map(int, data.split())
    n = next(it)
    m = next(it)

    if n == 1:
        out = "0"
    else:
        keys = [(w << 34) | (u << 17) | v for u, v, w in zip(it, it, it)]
        keys.sort()

        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1
        for k in keys:
            u = (k >> 17) & 131071
            v = k & 131071
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += k >> 34
                taken += 1
                if taken == need:
                    break
        out = str(total) if taken == need else "-1"

    cid = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + cid + ".out", "wb") as f:
        f.write(out.encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
