"""Relabel the cyclic construction as the Petersen/partition construction."""

from collections import Counter, defaultdict
from itertools import combinations, permutations

from graph105 import proposed_solution


def pair(a, b):
    return tuple(sorted((a % 5, b % 5)))


def partition(j, kind):
    # Pair up the four residues other than j.
    pairs = (((1, 3), (2, 4)), ((1, 4), (2, 3)), ((1, 2), (3, 4)))[kind]
    return tuple(sorted(pair(j + x, j + y) for x, y in pairs))


def name(v):
    fiber, t = divmod(v, 15)
    if fiber < 3:
        return "point", (t + (fiber == 0)) % 3, (t + 4 * (fiber == 2)) % 5, fiber
    if fiber == 3:
        return "horizontal", t % 3, pair(t + 2, t + 3)
    if fiber == 6:
        return "horizontal", (t + 1) % 3, pair(t + 1, t + 3)
    # The three entries give the rows assigned to partition kinds 0,1,2.
    offsets = (1, 0, -1) if fiber == 4 else (1, -1, 0)
    return "vertical", t % 5, tuple((t + x) % 3 for x in offsets)


def geometry():
    for i in range(3):
        for j in range(5):
            for kind in range(3):
                x = ("point", i, j, kind)
                for p in partition(j, kind):
                    yield x, ("horizontal", i, p)
                for perm in permutations(range(3)):
                    if perm[kind] == i:
                        yield x, ("vertical", j, perm)


def eight_counts(edges):
    g = defaultdict(list)
    for x, y in edges:
        g[x].append(y)
        g[y].append(x)
    result = Counter()
    for root in g:
        ways = Counter()
        for a in g[root]:
            for b in g[a]:
                if b == root:
                    continue
                for c in g[b]:
                    if c != a:
                        for d in g[c]:
                            if d != b:
                                ways[d] += 1
        result[root[0], sum(w * (w - 1) // 2 for w in ways.values())] += 1
    return result


if __name__ == "__main__":
    d = proposed_solution()
    target = Counter(geometry())
    relabeled = Counter((name(x), name(y)) for x, y in d["edges"])
    if len(set(map(name, range(d["n"])))) != 105 or relabeled != target:
        raise ValueError("relabeling mismatch")
    counts = eight_counts(target)
    if counts != {("point", 20): 45, ("horizontal", 12): 30, ("vertical", 18): 30}:
        raise ValueError(counts)
    print("105 distinct names, 180 incidences coincide")
    print("8-cycles through each vertex", dict(counts))
