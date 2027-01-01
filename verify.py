"""Exact checks and edge-list generator for the F_61 strip construction.

Python 3.9+, standard library only. The tests also run under python -O.
"""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path


P = 61
A = (1, 9, 20, 34, 58)
B = (1, 13, 14, 47, 48, 60)
LABELS = (A, B)
SIZE = (305, 366)


def check(value, info):
    if not value:
        raise AssertionError(info)


# Each entry (n0, n1, ...) counts distances |h|, |h|+2, ...
# Rows run from h = -5 to +5. No distance is truncated.
EXPECTED = (
    [(366,), (289, 16), (162, 204), (30, 273, 2), (6, 270, 90),
     (1, 48, 256), (6, 276, 84), (30, 273, 2), (144, 222), (289, 16), (366,)],
    [(305,), (347, 19), (120, 185), (30, 333, 3), (5, 230, 70),
     (1, 50, 315), (5, 225, 75), (30, 333, 3), (135, 170), (347, 19), (305,)],
)


def strip_profile(side):
    """Propagate exact walk endpoints on integer layers. No wraparound."""
    root = (side, 1, 0)
    reached = {root}
    first = {root: 0}
    for n in range(1, 7):
        after = set()
        for i, x, t in reached:
            for h in (-1, 1):
                weight = {-1: 4, 1: 1}[h] if i % 2 == 0 else {-1: -1, 1: -4}[h]
                for y in LABELS[1 - i % 2]:
                    after.add((i + h, y, (t + weight * x * y) % P))
        reached = after
        for v in reached:
            first.setdefault(v, n)
    out = []
    for h in range(-5, 6):
        j = side + h
        counts = Counter(first[(j, x, t)] for x, t in product(LABELS[j % 2], range(P)))
        row = tuple(counts[d] for d in range(abs(h), max(counts) + 1, 2))
        check(sum(row) == SIZE[j % 2], (side, h, counts))
        out.append(row)
    check(out == EXPECTED[side], (side, out))
    return sum(2 * r * m for row in out for r, m in enumerate(row))


def project(v, k, twist):
    """Map strip coordinates to the chosen 2k layers of the quotient."""
    i, x, t = v
    q, j = divmod(i, 2 * k)
    s = pow(twist, -q, P)
    return j, x if j % 2 else s * x % P, s * t % P


def finite(k, twist, backward=4):
    """Build the undirected graph from even layers only, using integer IDs."""
    if k < 2 or twist not in A:
        raise ValueError("Require k >= 2 and twist in A.")
    ids = {(i, x, t): None for i in range(2 * k) for x in LABELS[i % 2] for t in range(P)}
    ids = {v: index for index, v in enumerate(ids)}
    g = [[] for _ in ids]
    for (i, a, t), u in ids.items():
        if i % 2 == 0:
            for b in B:
                w = ids[(i + 1, b, (t + a * b) % P)]
                v = ids[project((i - 1, b, t + backward * a * b), k, twist)]
                g[u].extend((v, w))
                g[v].append(u)
                g[w].append(u)
    check(len(g) == 671 * k and sum(map(len, g)) == 7320 * k, "counts")
    for (i, _, _), u in ids.items():
        check(len(g[u]) == len(set(g[u])) == (12, 10)[i % 2], (u, g[u]))
        check(all(u in g[v] and (v % 671 < 305) != (i % 2 == 0) for v in g[u]), u)
    return ids, g


def bfs(g, root):
    queue = [root]
    d = [-1] * len(g)
    d[root] = 0
    for u in queue:
        for v in g[u]:
            if d[v] == -1:
                d[v] = d[u] + 1
                queue.append(v)
    check(len(queue) == len(g), ("disconnected", root))
    return Counter(d)


def predicted(k, side):
    # Use offsets -k+1 through k, counting the antipodal layer once.
    c = Counter()
    for h in range(1 - k, k + 1):
        if abs(h) >= 5:
            c[abs(h)] += SIZE[(side + h) % 2]
        else:
            for r, n in enumerate(EXPECTED[side][h + 5]):
                c[abs(h) + 2 * r] += n
    return c


def transmission(hist):
    return sum(d * n for d, n in hist.items())


def by_formula(k):
    q = k * k // 2
    return (671 * q + 4932 + 366 * (k % 2),
            671 * q + 4992 + 305 * (k % 2))


def check_cycle(ids, g, k, twist):
    lifts = ((0, 1, 0), (-1, 1, 4), (-2, 1, 3), (-3, 1, 7),
             (-2, 34, 54), (-1, 47, 5))
    vs = [ids[project(v, k, twist)] for v in lifts]
    check(len(set(vs)) == 6 and all(vs[i] in g[vs[i - 1]] for i in range(6)), vs)


def quotient_check(k, twist, exhaustive):
    ids, g = finite(k, twist)
    check_cycle(ids, g, k, twist)
    profiles = [predicted(k, i) for i in (0, 1)]
    totals = tuple(map(transmission, profiles))
    check(totals == by_formula(k), (k, totals))
    check((abs(totals[1] - totals[0]) == 1) == (k % 2 == 1), (k, totals))
    tested = 0
    for (i, x, t), root in ids.items():
        if not exhaustive and (i not in (0, 1, 2 * k - 2, 2 * k - 1)
                               or (x, t) not in ((1, 0), (LABELS[i % 2][-1], 37))):
            continue
        hist = bfs(g, root)
        check(hist == profiles[i % 2] and max(hist) == max(6, k), (k, twist, root, hist))
        check(hist[2] == (108, 110)[i % 2], (root, hist))
        tested += 1
    print(f"k={k} twist={twist} vertices={len(g)} edges={3660*k} roots={tested} "
          f"T={totals} diameter={max(k,6)}")


def winding(k, twist):
    """Forward closed walks of length 2k starting on layer 0."""
    total = 0
    for a0 in A:
        dp = {(a0, 0): 1}
        for _ in range(k):
            after = defaultdict(int)
            for (a, u), count in dp.items():
                for b, aa in product(B, A):
                    after[aa, (u + b * (a - 4 * aa)) % P] += count
            dp = after
        for t in range(P):
            total += dp[(twist * a0 % P, (twist - 1) * t % P)]
    return total


def controls():
    # Change either the injectivity radius or the edge rule.
    for k, z, expected in ((3, 4, (7314, 7397)), (5, 2, (13318, 13329))):
        ids, g = finite(k, 1, z)
        actual = tuple(transmission(bfs(g, ids[i, 1, 0])) for i in (0, 1))
        check(actual == expected and abs(actual[0] - actual[1]) != 1, actual)
        print(f"control k={k} backward={z} twist=1 T={actual}")


def run(orders, all_roots):
    for xs, degree in zip(LABELS, (5, 6)):
        check(tuple(x for x in range(P) if pow(x, degree, P) == 1) == xs, xs)
        check(all({x * y % P for y in xs} == set(xs) for x in xs), xs)
    excess = tuple(strip_profile(i) for i in (0, 1))
    check(excess == (4932, 4992), excess)
    print("strip excess", excess)
    for k in orders:
        if k < 5:
            raise ValueError("The distance formulas require k >= 5.")
        for twist in (1, 9):
            quotient_check(k, twist, all_roots)
        x, y = (winding(k, twist) for twist in (1, 9))
        check(x % P == 0 and y == 30**k and x != y, (x, y))
        print(f"k={k} forward={x},{y} trace_difference={4*k*(y-x)}")
    controls()
    print("All checks passed.")


if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--k", nargs="+", type=int, default=[5, 6, 7, 9, 11])
    ap.add_argument("--all-roots", action="store_true", help="Run BFS from every vertex.")
    ap.add_argument("--edges", type=Path, help="Write a 0-based undirected edge list for one k.")
    ap.add_argument("--twist", type=int, default=1, help="Twist used with --edges.")
    args = ap.parse_args()
    if args.edges:
        if len(args.k) != 1:
            ap.error("Use --edges with a single --k.")
        _, graph = finite(args.k[0], args.twist)
        with args.edges.open("x", encoding="ascii") as f:
            for u, row in enumerate(graph):
                for v in row:
                    if u < v:
                        print(u, v, file=f)
    else:
        run(args.k, args.all_roots)
