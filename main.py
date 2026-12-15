"""Minimum Spanning Tree Blitz: exact fastest solver.

Reads the only graph file in the input directory and writes the exact
total weight of a minimum spanning tree (or -1 when the graph is not
connected) to the matching file in the output directory.

Algorithm: Kruskal's algorithm over exact Python integers.  Edges are
parsed with C-speed split/map/zip, sorted by weight with the built-in
Timsort, and scanned once with a union-find (path halving, union by
size).  The scan stops as soon as n - 1 edges are taken.  Cheap exact
early exits handle a single vertex, too few edges, and (on sparse
graphs, where the check is cheaper than sorting) an isolated vertex.
Weights are never converted to float, so totals past 2**63 stay exact.
"""

import os


def solve(n, m, body):
    """Return the MST total weight, or -1 if the graph is disconnected.

    body is the flat list of edge integers: u0, v0, w0, u1, v1, w1, ...
    """
    if m < 6 * n:
        # Sparse graph: a C-speed vertex-presence check can prove the
        # graph disconnected (an isolated vertex) before paying for
        # the sort.  A vertex touched only by loops passes this check
        # and is still caught by Kruskal below.
        seen = set(body[0::3])
        seen.update(body[1::3])
        if len(seen) < n:
            return -1

    edges = list(zip(body[2::3], body[0::3], body[1::3]))
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    par = parent  # local aliases keep the hot scan off attribute lookups
    sz = size
    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        if u == v:
            continue  # a loop can never join two components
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
            total += w
            taken += 1
            if taken == need:
                break

    return total if taken == need else -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]

    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()

    nl = data.find(b"\n")
    if nl < 0:
        head = data.split()
        rest = b""
    else:
        head = data[:nl].split()
        rest = data[nl + 1:]
    n = int(head[0])
    m = int(head[1])

    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        answer = solve(n, m, list(map(int, rest.split())))

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    try:
        out = open(out_dir + "/" + out_name, "wb")
    except FileNotFoundError:
        os.makedirs(out_dir, exist_ok=True)
        out = open(out_dir + "/" + out_name, "wb")
    with out:
        out.write(str(answer).encode() + b"\n")


if __name__ == "__main__":
    main()
