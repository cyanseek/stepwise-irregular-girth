"""Verify the cut criterion and block recovery on five explicit inputs."""

from collections import Counter
from itertools import combinations, permutations, product


def require(ok, why):
    if not ok:
        raise ValueError(why)


def bfs(g, root):
    d = {root: 0}
    todo = [root]
    for u in todo:
        for v in g[u]:
            if v not in d:
                d[v] = d[u] + 1
                todo.append(v)
    require(len(d) == len(g), "disconnected")
    return d


def base(n, a):
    g = {i: [] for i in range(2 * n)}
    edges = []
    for x, (color, step) in product(range(n), enumerate((0, 1, a))):
        y = n + (x + step) % n
        g[x].append(y)
        g[y].append(x)
        edges.append((x, y, color))
    for v, row in g.items():
        require(len(set(row)) == 3, "base degree")
        for u in range(v):
            require(len(set(row) & set(g[u])) <= 1, "base four-cycle")
    return g, edges


def base_stats(g, edges):
    d = {v: bfs(g, v) for v in g}
    trans = {sum(a.values()) for a in d.values()}
    require(len(trans) == 1, "base transmission")
    cuts = set()
    for u, v, _ in edges:
        side = {w for w in g if d[u][w] < d[v][w]}
        cuts.add(sum((x in side) != (y in side) for x, y, _ in edges))
    require(len(cuts) == 1, "cut values")
    return trans.pop(), cuts.pop(), max(max(a.values()) for a in d.values())


def stabilizer_bound(g):
    # A root and its three neighbors are distinguished in a fixed order.
    mark = [0] + g[0]
    ds = [bfs(g, r) for r in mark]
    colors = {v: tuple(a[v] for a in ds) for v in g}
    sizes = [len(set(colors.values()))]
    for _ in range(2):
        table = {}
        colors = {v: table.setdefault(
            (colors[v], tuple(sorted(colors[w] for w in g[v]))), len(table)) for v in g}
        sizes.append(len(table))
    require(sizes[-1] == len(g), "pointwise stabilizer")
    return sizes


def build(edges, twist):
    g = {}
    perms = list(permutations(range(3)))
    for i, (u, v, c) in enumerate(edges):
        p = perms[(i * i + i // 3 + 1) % 6] if twist else perms[0]
        for j in range(3):
            w = ("M", i, j)
            for h, t in ((u, j), (v, p[j])):
                for side in (0, 1):
                    x = (h, side, (t + c * side) % 3)
                    g.setdefault(x, []).append(w)
                    g.setdefault(w, []).append(x)
    return g


def check_short_paths(g, root):
    # No two nonbacktracking walks of length at most 3 end at the same vertex.
    seen = {root}
    front = [(None, root)]
    for _ in range(3):
        nxt = []
        for u, v in front:
            for w in g[v]:
                if w != u:
                    require(w not in seen, "short cycle")
                    seen.add(w)
                    nxt.append((v, w))
        front = nxt


def through_pair(g, m, a, b):
    # Complete a-m-b by a simple path of length 6 avoiding m.
    def count(x, left, seen):
        if left == 0:
            return int(x == b)
        if x == b:
            return 0
        return sum(count(y, left - 1, seen | {y}) for y in g[x] if y not in seen)
    return count(a, 6, {a, m})


def verify(n, step, twist, cut):
    h, edges = base(n, step)
    t, m, diameter = base_stats(h, edges)
    require(m == cut, "cut certificate")
    if cut == 15 and not twist:
        bound = (6**n + 12 * n - 1) // (12 * n)
        print(f"n={n} refinement={stabilizer_bound(h)} lower_bound={bound}")
    g = build(edges, twist)
    a, b = 21 * t + 86, 21 * t + 3 * m + 42
    require(len(g) == 21 * n, "order")
    require(sum(map(len, g.values())) == 72 * n, "edge count")
    diam = 0
    cycles = Counter()
    for root, row in g.items():
        require(len(set(row)) == (4 if root[0] == "M" else 3), "degree")
        check_short_paths(g, root)
        d = bfs(g, root)
        diam = max(diam, max(d.values()))
        require(sum(d.values()) == (b if root[0] == "M" else a), "transmission")
        if root[0] == "M":
            for u, v in combinations(row, 2):
                value = through_pair(g, root, u, v)
                require(value == (8 if u[0] == v[0] else 2), "recovered pair")
                cycles[value] += 1
    require(diam == 2 * diameter, "diameter")
    require(cycles == {8: 18 * n, 2: 36 * n}, "local cycle counts")
    require((abs(a - b) == 1) == (m == 15), "stepwise criterion")
    print(f"order={21*n} twist={twist} base_T={t} cut={m} T={a},{b} "
          f"diameter={diam} eight_cycles={54*n}")


if __name__ == "__main__":
    for n, step in ((19, 12), (31, 6)):
        for twist in (False, True):
            verify(n, step, twist, 15)
    verify(13, 4, True, 9)
