"""Finite incidence checks for ONE_PART.md. Python 3.9+, standard library.

Throughout, E lists the edges of an auxiliary graph H. Points of the
incidence graph are indices into E. A line is a list of point indices.
A group table has identity 0 and acts by left multiplication.
"""

from itertools import combinations, product


def triangle_free(v, E):
    """Return neighborhoods, or False if there is a triangle."""
    A = [set() for _ in range(v)]
    for i, j in E:
        A[i].add(j)
        A[j].add(i)
    if any(A[i] & A[j] for i, j in E):
        return False
    return A


def uniform(v, E):
    """Necessary edge invariants within a component of H."""
    A = triangle_free(v, E)
    if not A:
        return False
    first = None
    for i, j in E:
        d = {i: 0, j: 0}
        q = [i, j]
        for x in q:
            for y in A[x]:
                if y not in d:
                    q.append(y)
                    d[y] = d[x] + 1
        h = (
            tuple(sorted(d.values())),
            tuple(sorted((min(d[u], d[w]), max(d[u], d[w])) for u, w in E if u in d)),
            sum(len(A[u] & A[j]) - 1 for u in A[i] if u != j),
        )
        if first is not None and h != first:
            return False
        first = h
    return True


def induced_matchings(v, E, k):
    A = triangle_free(v, E)

    def gen(U, S, forbid):
        if len(S) == k:
            yield S
            return
        for i in range(U, len(E)):
            x, y = E[i]
            if x in forbid or y in forbid:
                continue
            yield from gen(i + 1, S + [i], forbid | A[x] | A[y])

    return list(gen(0, [], set()))


def parts(v, E, k, p):
    """Partitions into k-edge induced matchings invariant under a p-cycle action."""
    B = {}
    for S in induced_matchings(v, E, k):
        if S[0] % p or len({e // p for e in S}) < k:
            continue
        B.setdefault(S[0] // p, []).append(({e // p for e in S}, S))

    def dfs(ids, selection):
        if not ids:
            yield [
                [a // p * p + (a + j) % p for a in S]
                for S in selection
                for j in range(p)
            ]
            return
        for I, S in B.get(min(ids), []):
            if I <= ids:
                yield from dfs(ids - I, selection + [S])

    return dfs(set(range(len(E) // p)), [])


def groups(n):
    """Multiplication tables for n=9,25,27."""

    def table(elements, op):
        d = {x: i for i, x in enumerate(elements)}
        return [[d[op(x, y)] for y in elements] for x in elements]

    yield table(list(range(n)), lambda x, y: (x + y) % n)
    if n in [9, 25]:
        p = 3 if n == 9 else 5
        yield table(
            list(product(range(p), repeat=2)),
            lambda x, y: tuple((a + b) % p for a, b in zip(x, y)),
        )
    if n == 27:
        for q in [1, 4]:
            yield table(
                list(product(range(9), range(3))),
                lambda x, y: ((x[0] + y[0] * q ** x[1]) % 9, (x[1] + y[1]) % 3),
            )
        for q in [0, 1]:
            yield table(
                list(product(range(3), repeat=3)),
                lambda x, y: (
                    (x[0] + y[0]) % 3,
                    (x[1] + y[1]) % 3,
                    (x[2] + y[2] + q * x[0] * y[1]) % 3,
                ),
            )


def subgroups(G, p):
    """All subgroups of prime order p."""
    S = set()
    for g in range(1, len(G)):
        U = {0}
        x = g
        while x:
            U.add(x)
            x = G[g][x]
        if len(U) == p:
            S.add(tuple(sorted(U)))
    return sorted(S)


def cosets(G, U):
    return sorted({tuple(sorted(row[h] for h in U)) for row in G})


def projection(G, U):
    """Map a group element to the index of its left coset."""
    C = cosets(G, U)
    return [next(i for i, c in enumerate(C) if h in c) for h in range(len(G))]


def cubic(v, G):
    """Edge lists for a connected cubic component of order v."""
    n = len(G)
    R = range(n)
    Z = subgroups(G, 3)

    # A star orbit joins the regular orbit based at a to a coset orbit at b.
    def star(a, b, U):
        return [(a + i, b + j) for i, j in enumerate(projection(G, U))]

    # A ring lies inside a regular orbit. A join goes between two such orbits.
    def ring(a, s):
        return [(a + i, a + G[i][s]) for i in R]

    def join(s):
        return [(i, n + G[i][s]) for i in R]

    if v == 18:
        for K, L in combinations(Z, 2):
            p = projection(G, K)
            q = projection(G, L)
            yield [(i, 9 + j) for i, j in zip(p, q)]
    elif v in (12, 36):
        for K, s in product(Z, range(1, n)):
            yield star(0, n, K) + ring(0, s)
    else:
        for K, L, s in product(Z, Z, range(1, n)):
            a = star(0, 2 * n, K)
            yield a + star(n, 2 * n + n // 3, L) + join(0) + join(s)
            yield a + star(0, 2 * n + n // 3, L) + join(0) + ring(n, s)


def valid(v, E):
    if len({tuple(sorted(e)) for e in E}) != len(E):
        return False
    A = triangle_free(v, E)
    if not A:
        return False
    q = [0]
    for a in q:
        for x in A[a]:
            if x not in q:
                q.append(x)
    if len(q) != v:
        return False
    return uniform(v, E)


def stars(v, E):
    return [[i for i, e in enumerate(E) if a in e] for a in range(v)]


def totals(g, r):
    d = [-1] * len(g)
    d[r] = 0
    q = [r]
    for a in q:
        for b in g[a]:
            if d[b] < 0:
                d[b] = d[a] + 1
                q.append(b)
    if len(q) < len(g):
        return None
    return sum(d)


def check(n, L):
    """Reject an instance only by BFS after all lines are assembled."""
    g = [[] for _ in range(n + len(L))]
    for j, ell in enumerate(L, n):
        for x in ell:
            g[j].append(x)
            g[x].append(j)
    t = totals(g, 0)
    if t is None:
        return
    for j in range(1, n):
        if totals(g, j) != t:
            return
    if all(abs(totals(g, j) - t) == 1 for j in range(n, len(g))):
        raise ValueError((n, L))


def induced(E, S):
    a = {w for e in S for w in E[e]}
    return len(a) == 2 * len(S) and sum(x in a and y in a for x, y in E) == len(S)


def n21(p=7):
    """Three 7-cycles on V(H). Internal edge orbits use a shift up to sign."""
    for loops in product(range(3), repeat=3):
        if list(loops) != sorted(loops):
            continue
        C = [
            (i, (i + 1) % 3, 2 - loops[i] - loops[(i + 1) % 3] + loops[(i + 2) % 3])
            for i in range(3)
        ]
        if min(c for i, j, c in C) < 0 or sum(c > 0 for i, j, c in C) < 2:
            continue
        C.sort(key=lambda a: -a[2])
        choices = [list(combinations(range(1, (p + 1) // 2), w)) for w in loops] + [
            (
                list(combinations(range(p), c))
                if h == 2
                else [(0,) + u for u in combinations(range(1, p), c - 1)]
            )
            for h, (i, j, c) in enumerate(C)
        ]
        for s in product(*choices):
            E = [
                [(x * p + t, y * p + (t + z) % p) for t in range(p)]
                for (x, y, _), u in zip([(i, i, loops[i]) for i in range(3)] + C, s)
                for z in u
            ]
            yield E


def automorphisms(A):
    """All adjacency-preserving permutations, by extending partial maps."""
    n = len(A)
    order = [0]
    while len(order) < n:
        order.append(
            max(
                (x for x in range(n) if x not in order),
                key=lambda x: len(A[x].intersection(order)),
            )
        )

    def rec(k, P, R):
        if k == n:
            yield tuple(P[i] for i in range(n))
            return
        a = order[k]
        D = R.copy()
        for x, y in P.items():
            if x in A[a]:
                D &= A[y]
            else:
                D -= A[y]
        for y in D:
            P[a] = y
            yield from rec(k + 1, P, R - {y})
            del P[a]

    return rec(0, {}, set(range(n)))


def check21():
    n = [0, 0, 0]
    for g in n21():
        E = sum(g, [])
        n[0] += 1
        if not uniform(21, E):
            continue
        n[1] += 1
        H = list(automorphisms(triangle_free(21, E)))
        if len({frozenset((p[E[0][0]], p[E[0][1]])) for p in H}) != 42:
            continue
        n[2] += 1
        F = [
            p
            for p in H
            if all(p[p[p[i]]] == i for i in range(21))
            and any(p[i] != i for i in range(21))
        ]
        if len(H) != 84 or len(F) != 2:
            raise ValueError((len(H), len(F)))
        p = F[0]
        index = {frozenset(e): i for i, e in enumerate(E)}
        f = [index[frozenset((p[x], p[y]))] for x, y in E]
        B = [[i, f[i], f[f[i]]] for i in range(42) if i < min(f[i], f[f[i]])]
        if len(B) != 14:
            raise ValueError((E, B))
        if all(induced(E, T) for T in B):
            check(42, stars(21, E) + B)
    if n != [1584, 30, 12]:
        raise ValueError(n)
    print("quartic", 21, n, flush=True)


def check_four():
    for n, p in [(25, 5), (27, 3)]:
        R = range(n)
        number = [0, 0, 0]
        for G in groups(n):
            U = subgroups(G, p)
            for a, b in combinations(range(1, n), 2):
                if G[a][b] == 0 or G[a].index(0) < a or G[b].index(0) < b:
                    continue
                E = [(i, G[i][j]) for j in (a, b) for i in R]
                number[0] += 1
                if not valid(n, E):
                    continue
                number[1] += 1
                F = [K for K in U if induced(E, K)]
                J = [K for K in U if induced(E, [i + n for i in K])]
                L = stars(n, E)
                for K, M in product(F, J):
                    B = [list(t) for t in cosets(G, K)] + [
                        [n + i for i in t] for t in cosets(G, M)
                    ]
                    number[2] += 1
                    check(2 * n, L + B)
        if number != {25: [132, 65, 245], 27: [390, 72, 495]}[n]:
            raise ValueError(number)
        print("quartic", n, number, flush=True)


def n24():
    """Four fixed centers and their 5-cycles of neighbors."""
    for a in range(5):
        for b in range(a + 1):
            c = 4 - a - b
            if not 0 <= c <= b:
                continue
            K = [(0, 1, a), (0, 2, b), (0, 3, c), (1, 2, c), (1, 3, b), (2, 3, a)]
            # Normalize one shift to zero on each edge of a spanning forest.
            J = list(range(4))
            C = []
            for x, y, t in K:
                if t and J[x] != J[y]:
                    Q = J[y]
                    J = [J[x] if d == Q else d for d in J]
                    C.append([(0,) + h for h in combinations(range(1, 5), t - 1)])
                else:
                    C.append(list(combinations(range(5), t)))
            for w in product(*C):
                yield [[(i, 4 + 5 * i + t) for t in range(5)] for i in range(4)] + [
                    [(4 + 5 * i + t, 4 + 5 * j + (t + z) % 5) for t in range(5)]
                    for (i, j, _), l in zip(K, w)
                    for z in l
                ]


def check_five():
    number = [0, 0, 0]
    for g in n24():
        E = sum(g, [])
        number[0] += 1
        if not uniform(24, E):
            continue
        number[1] += 1
        L = stars(24, E)
        for C in parts(24, E, 4, 5):
            number[2] += 1
            check(60, L + C)
    if number != [1716, 32, 18672]:
        raise ValueError(number)
    print("quintic", 24, number, flush=True)


def align18(G, C):
    """A superset of the normalizer of the block action fixing block zero."""
    P = {tuple(C.index(tuple(sorted(r[x] for x in U))) for U in C) for r in G}
    for a, b in combinations(sorted(P), 2):
        q = [0]
        for i in q:
            for j in (a[i], b[i]):
                if j not in q:
                    q.append(j)
        if len(q) == 9:
            break
    else:
        raise ValueError("no generator pair")
    # A normalizing permutation sends the selected pair into P by conjugation.
    # Each choice of images forces at most one permutation fixing zero.
    for s, t in product(P, repeat=2):
        p = [-1] * 9
        p[0] = 0
        for i in q:
            for x, y in ((a[i], s[p[i]]), (b[i], t[p[i]])):
                if p[x] < 0:
                    p[x] = y
                if p[x] != y:
                    break
            else:
                continue
            break
        else:
            if len(set(p)) == 9:
                yield p


def try18(G, E):
    for U in subgroups(G, 3):
        if not induced(E, U):
            continue
        C = cosets(G, U)
        yield from ((C, p) for p in align18(G, C))


def check_cubic():
    for v in [12, 18, 24, 36]:
        n = 9 if v in (12, 24) else 27
        number = [0, 0, 0]
        for G in groups(n):
            for E in cubic(v, G):
                number[0] += 1
                if not valid(v, E):
                    continue
                number[1] += 1
                if v == 24:
                    L = stars(v, E)
                    for a, b, c in product(range(9), repeat=3):
                        S = [0, 9 + a, 18 + b, 27 + c]
                        if not induced(E, S):
                            continue
                        B = [
                            [9 * j + r[x] for j, x in enumerate((0, a, b, c))]
                            for r in G
                        ]
                        number[2] += 1
                        check(36, L + B)
                elif v == 18:
                    L = stars(v, E) + [[x + 27 for x in h] for h in stars(v, E)]
                    for C, p in try18(G, E):
                        B = [
                            list(h) + [x + 27 for x in C[p[i]]] for i, h in enumerate(C)
                        ]
                        number[2] += 1
                        check(54, L + B)
                else:
                    raise ValueError((v, E))
        if (
            number
            != {
                12: [40, 0, 0],
                18: [168, 54, 14256],
                24: [272, 48, 1488],
                36: [910, 0, 0],
            }[v]
        ):
            raise ValueError(number)
        print("cubic", v, number, flush=True)


if __name__ == "__main__":
    check21()
    check_four()
    check_five()
    check_cubic()
    print("No surviving incidence graph.")
