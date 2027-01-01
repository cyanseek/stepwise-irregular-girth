"""Exhaustive check for an automorphism of order q in the 7q-vertex case.

Python 3.9+, standard library only. The companion proof explains the
reduction to the 3 by 4 incidence patterns and six shifts.
"""

from itertools import combinations_with_replacement, permutations, product


def patterns():
    rows = [r for r in product(range(4), repeat=4) if sum(r) == 4]
    result = set()
    for m in combinations_with_replacement(rows, 3):
        if any(sum(c) != 3 for c in zip(*m)):
            continue
        result.add(min(tuple(sorted(tuple(r[j] for j in cols) for r in m))
                       for cols in permutations(range(4))))
    return sorted(result)


def quotient(m):
    # Give tree edges variable 0 (constant zero). The other edges get
    # variables 1,...,6. Each edge is oriented from a point to a line.
    comp = list(range(7))
    edges = []
    var = 0
    for i in range(3):
        for j in range(4):
            for _ in range(m[i][j]):
                if comp[i] != comp[3 + j]:
                    x, y = comp[i], comp[3 + j]
                    comp = [x if t == y else t for t in comp]
                    edges.append((i, 3 + j, 0))
                else:
                    var += 1
                    edges.append((i, 3 + j, var))
    if len(set(comp)) != 1 or var != 6:
        raise ValueError("unexpected quotient")
    return edges


def restrictions(edges, q):
    """Return forbidden zero linear forms from short nonreversing walks."""
    by_last = [set() for _ in range(7)]
    g = [[] for _ in range(7)]
    for eid, (u, v, var) in enumerate(edges):
        g[u].append((eid, v, var, 1))
        g[v].append((eid, u, var, -1))
    coeff = [0] * 7

    def visit(start, here, first, previous, length):
        if length and start == here and previous != first:
            a = [0] + [c % q for c in coeff[1:]]
            k = max((i for i, c in enumerate(a) if c), default=0)
            if not k:
                by_last[0].add(())
            else:
                scale = -pow(a[k], -1, q)
                by_last[k].add(tuple(c * scale % q for c in a[1:k]))
        if length == 6:
            return
        for eid, v, var, sign in g[here]:
            if eid != previous:
                coeff[var] += sign
                visit(start, v, eid if length == 0 else first, eid, length + 1)
                coeff[var] -= sign

    for start in range(3):
        visit(start, start, None, None, 0)
    return by_last


def candidates(edges, q):
    bad = restrictions(edges, q)
    values = [0]

    def dfs(k):
        if k == 7:
            yield tuple(values)
            return
        # Normalize variable 1 by multiplying all shifts by a unit.
        domain = {1} if k == 1 else set(range(q))
        for a in bad[k]:
            domain.discard(sum(c * values[i] for i, c in enumerate(a, 1)) % q)
            if not domain:
                return
        for x in sorted(domain):
            values.append(x)
            yield from dfs(k + 1)
            values.pop()

    if not bad[0]:
        yield from dfs(1)


def transmission(g, root):
    d = [-1] * len(g)
    d[root] = 0
    queue = [root]
    for x in queue:
        for y in g[x]:
            if d[y] == -1:
                d[y] = d[x] + 1
                queue.append(y)
    if len(queue) != len(g):
        raise ValueError("unexpected disconnected prime lift")
    return sum(d)


def is_stepwise(edges, q, shifts):
    g = [[] for _ in range(7 * q)]
    for i, j, var in edges:
        for t in range(q):
            u, v = i * q + t, j * q + ((t + shifts[var]) % q)
            g[u].append(v)
            g[v].append(u)
    totals = {}
    for i, j, _ in edges:
        for k in (i, j):
            if k not in totals:
                totals[k] = transmission(g, q * k)
        if abs(totals[i] - totals[j]) != 1:
            return False
    return True


def run():
    matrices = patterns()
    if len(matrices) != 9:
        raise ValueError("quotient count")
    for q in (11, 13):
        total = 0
        for i, m in enumerate(matrices):
            edges = quotient(m)
            n = 0
            for shifts in candidates(edges, q):
                n += 1
                if is_stepwise(edges, q, shifts):
                    raise ValueError(("stepwise witness", q, m, shifts))
            total += n
            print(f"q={q} pattern={i} assignments={n} matrix={m}")
        print(f"q={q} survivors={total} stepwise=0")


if __name__ == "__main__":
    run()
