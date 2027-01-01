"""Rebuild the Lean distance certificate and check the finite graph independently."""

from collections import Counter, deque
from pathlib import Path
import json

from graph105 import proposed_solution


def require(ok, why):
    if not ok:
        raise ValueError(why)


def graph(data):
    n = data["n"]
    require(type(n) is int and n == 105, "order")
    g = [set() for _ in range(n)]
    for u, v in data["edges"]:
        require(type(u) is type(v) is int and 0 <= u < 45 <= v < n, "bad edge")
        require(v not in g[u], "duplicate edge")
        g[u].add(v)
        g[v].add(u)
    require(all(len(row) == (4 if i < 45 else 3) for i, row in enumerate(g)), "degrees")
    return g


def bfs(g, root):
    d = [-1] * len(g)
    paths = [0] * len(g)
    d[root] = 0
    paths[root] = 1
    todo = deque([root])
    while todo:
        u = todo.popleft()
        for v in g[u]:
            if d[v] == -1:
                d[v] = d[u] + 1
                todo.append(v)
            if d[v] == d[u] + 1:
                paths[v] += paths[u]
    require(-1 not in d, "disconnected")
    require(all(paths[v] == 1 for v, dv in enumerate(d) if dv <= 3), "short cycle")
    through = sum(p * (p - 1) // 2 for p, dv in zip(paths, d) if dv == 4)
    return d, through


def verify():
    data = proposed_solution()
    file_data = json.loads(Path(__file__).with_name("graph105.json").read_text(encoding="utf-8"))
    require(file_data == data, "JSON and generator differ")
    g = graph(data)
    cycle = (0, 60, 15, 98, 2, 77, 22, 90)
    require(len(set(cycle)) == 8 and all(cycle[i - 1] in g[v]
                                        for i, v in enumerate(cycle)), "8-cycle")
    dists, through = zip(*(bfs(g, r) for r in range(105)))
    transmissions = list(map(sum, dists))
    require(transmissions == [412] * 45 + [411] * 60, "transmissions")
    require(all(abs(transmissions[u] - transmissions[v]) == 1
                for u, v in data["edges"]), "adjacent transmissions")
    require(sum(through) == 225 * 8, "number of 8-cycles")
    for i in range(7):
        d = dists[15 * i]
        expected = (1, 4, 8, 24, 28, 32, 8) if i < 3 else (1, 3, 9, 18, 42, 24, 8)
        require(tuple(d.count(j) for j in range(7)) == expected, "distance counts")
        require(all(through[15 * i + t] == (20, 20, 20, 12, 18, 18, 12)[i]
                    for t in range(15)), "local 8-cycle counts")
        words = [sum(d[j * 15 + t] << (3 * t) for t in range(15)) for j in range(7)]
        print("  |", i, "=>", "[" + ", ".join(hex(w) for w in words) + "]")
    print(f"vertices={len(g)} edges={len(data['edges'])} girth=8 diameter={max(map(max,dists))}")
    print("transmissions", dict(Counter(transmissions)), "8-cycles", sum(through) // 8)


if __name__ == "__main__":
    verify()
