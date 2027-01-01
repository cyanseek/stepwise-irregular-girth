"""The order-99 mixed case via distances in the point graph. See ONE_PART.md."""

from itertools import combinations, combinations_with_replacement, permutations, product


def patterns():
    rows = [r for r in product(range(4), repeat=4) if sum(r) == 3]
    result = set()
    for m in combinations_with_replacement(rows, 4):
        if any(sum(c) != 3 for c in zip(*m)):
            continue
        result.add(
            min(
                tuple(sorted(tuple(r[j] for j in cols) for r in m))
                for cols in permutations(range(4))
            )
        )
    return sorted(result)


P = 11
roots = range(0, 4 * P, P)
vertical = [[i + x for i in roots] for x in range(P)]


def collinear(lines):
    """Build a union of cliques. Reject repeated edges and extra triangles."""
    g = [0] * (P * 4)
    for B in lines:
        for x, y in combinations(B, 2):
            if (g[x] >> y) & 1 or g[x] & g[y]:
                return None
        mask = sum(1 << x for x in B)
        for x in B:
            g[x] |= mask ^ (1 << x)
    return g


def squares(g):
    """Neighborhoods up to distance two, as bit masks at four representatives."""
    ans = []
    for i in roots:
        m = h = g[i]
        while m:
            bit = m & -m
            h |= g[bit.bit_length() - 1]
            m -= bit
        ans.append(h)
    return ans


def choices(column, first):
    # The first shift is zero. In the first column scale the second to one.
    r = [P * i for i, k in enumerate(column) for _ in range(k)]
    for x, y in permutations(range(1, P), 2):
        if first and x != 1:
            continue
        B = [[r[0] + t, r[1] + (t + x) % P, r[2] + (t + y) % P] for t in range(P)]
        H = collinear(B)
        if H:
            yield B, H, squares(H)


def lifts(m):
    options = [list(choices(c, j == 0)) for j, c in enumerate(zip(*m))]

    def work(j, g, L):
        sq = squares(g)
        for B, H, s in options[j]:
            # An edge in one collection must avoid every path of length one
            # or two in the other collection. Translation covers all roots.
            for i, r in enumerate(roots):
                if sq[i] & H[r] or g[r] & s[i]:
                    break
            else:
                if j == 3:
                    yield L + B
                else:
                    yield from work(j + 1, [a | b for a, b in zip(g, H)], L + B)

    yield from work(0, collinear(vertical), vertical)


def stepwise(L):
    g = [[] for _ in range(99)]
    for j, B in enumerate(L, 44):
        for i in B:
            g[i].append(j)
            g[j].append(i)
    values = []
    for v in range(0, 99, 11):
        d = [-1] * 99
        d[v] = 0
        q = [v]
        for a in q:
            for b in g[a]:
                if d[b] < 0:
                    d[b] = d[a] + 1
                    q.append(b)
        if len(q) != 99:
            raise ValueError("disconnected")
        values.append(sum(d))
    return all(
        abs(values[j // 11] - values[i // 11]) == 1
        for j in range(44, 99, 11)
        for i in g[j]
    )


if __name__ == "__main__":
    counts = []
    for m in patterns():
        k = 0
        for L in lifts(m):
            k += 1
            if stepwise(L):
                raise ValueError(L)
        counts.append(k)
        print(k, m, flush=True)
    if counts != [0] * 6 + [7568, 6808, 4080, 1560, 2032, 126]:
        raise ValueError(counts)
    print(sum(counts), "lifts, no stepwise graph")
