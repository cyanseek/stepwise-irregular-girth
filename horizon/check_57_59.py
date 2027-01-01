"""Local incidence checks used in ORDERS_57_59.md. Python 3.10+."""

from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement as multisets, product


@cache
def far_limits(f):
    """The small-order incidence bound, now allowing degree five."""
    bound = 0
    for cols in multisets(range(6), f):
        e = sum(cols)
        k = e // 3
        if e + 2 * sum(i * (i - 1) for i in cols) > k * f:
            continue
        z = sum(i >= 3 for i in cols)
        bound = max(bound, k + z + (k if f >= 15 else 0))
    return bound


def coarse(p, q):
    """One root, neighbor types and possible transmissions on its edges."""
    A = (p + q) // 2
    # A vertex of degree five can only have cubic neighbors.
    types = [(3, k, l) for k in range(4) for l in range(4 - k)]
    types += [(4, k, 0) for k in range(5)] + [(5, 0, 0)]
    for root in types:
        d, k, l = root
        choices = [
            multisets(
                [
                    v
                    for v in types
                    if v[0] == r and (v[0] - v[1] - v[2], v[1], v[2])[d - 3] > 0
                ],
                count,
            )
            for r, count in ((3, d - k - l), (4, k), (5, l))
        ]
        for n3, n4, n5 in product(*choices):
            neighbors = n3 + n4 + n5
            sizes = [1 + 3 * r + i + 2 * j - d for r, i, j in neighbors]
            B = sum(sizes)
            if B - min(sizes) > A:
                continue
            w = sum(r - 1 for r, i, j in neighbors)
            F = q - B + w
            if w >= p or F < 0:
                continue
            base = 4 * (p - 1) + 5 * q - 2 * (B + d)
            for E in range(far_limits(F) + 1):
                T = base + 2 * E
                options = []
                for v, c in zip(neighbors, sizes):
                    options.append(
                        {
                            ((root, T), (v, t))
                            for t in (T - 1, T + 1)
                            if B - c + (T > t) <= A
                        }
                    )
                yield root, T, neighbors, options


def compatible(a, b):
    parts = [list(coarse(a, b)), list(coarse(b, a))]
    while True:
        edges = [
            {edge for *_, options in side for group in options for edge in group}
            for side in parts
        ]
        new = [
            [
                s
                for s in side
                if all(any((v, u) in edges[1 - j] for u, v in group) for group in s[-1])
            ]
            for j, side in enumerate(parts)
        ]
        if all(len(old) == len(fresh) for old, fresh in zip(parts, new)):
            break
        parts = new
    if any(root[0] == 5 for side in parts for root, *_ in side):
        raise ValueError((a, b, "degree five"))
    # The new labels are (degree, high neighbors, high at distance two, T).
    index = [defaultdict(set), defaultdict(set)]
    converted = [[], []]
    for j, side in enumerate(parts):
        for (d, k, l), T, N, groups in side:
            m = sum(v[1] for v in N) - d * (d == 4)
            x = (d, k, m, T)
            converted[j].append((x, groups))
            for group in groups:
                for u, v in group:
                    index[j][v, u].add(x)
    result = [set(), set()]
    for j, side in enumerate(converted):
        for x, groups in side:
            opts = [
                set().union(*(index[1 - j][edge] for edge in group)) for group in groups
            ]
            for N in product(*opts):
                result[j].add((x, tuple(sorted(N))))
    return result


@cache
def incidence(F, R, E):
    """Relaxed far incidence counts when there is no eighth layer."""
    out = set()
    for cols in multisets(range(5), F):
        n3, n4 = cols.count(3), cols.count(4)
        if n4 > R or (F <= 10 and n3 + n4 > 1):
            continue
        e = sum(cols)
        cost = e + 2 * sum(i * (i - 1) for i in cols)
        for K in range((e + 3) // 4, e // 3 + 1):
            W = e - 3 * K
            z = E - K
            if K * F < cost or (n3 + n4 and K < min(7, 1 + 2 * (n3 + n4))):
                continue
            if not n4 <= z <= n4 + n3 or 3 * z + n4 > e - K:
                continue
            # Every column of size four is high and closed.
            # Of size three, z-n4 are low and closed, the others high.
            high_single = n3 + n4 - z
            other = R - n4 - high_single
            for h2 in range(cols.count(2) + 1):
                for h1 in range(cols.count(1) + 1):
                    if not 0 <= other - h2 - h1 <= cols.count(0):
                        continue
                    single = high_single + cols.count(2) - h2
                    sigma = 4 * n4 + 3 * high_single + 2 * h2 + h1
                    out.add((K, W, z, n4, single, high_single, sigma))
    return tuple(sorted(out))


def third(x, N):
    return sum(v[2] for v in N) - (x[0] - 1) * x[1]


def correction(p, q, x):
    d, k, m, T = x
    return (T - 4 * (p - 1) - 5 * q) // 2 + 8 * d + 3 * k + m


@cache
def feasible(p, q, h, g, x, Y, lower, opposite_limit):
    d, k, m, T = x
    w = 2 * d + k
    s = 4 * d + 2 * k + m
    B = d + w + s
    F = q - d - s
    R = g - k - Y
    S = h - (d == 4) - m
    rest = p - 1 - w
    if not 0 <= R <= F or not 0 <= S <= rest or Y < 0 or Y > s:
        return set()
    E = correction(p, q, x)
    D = d * ((p + q) // 2) + lower - B - 2 * s - Y
    if D > d * (F + E):
        return set()
    if F >= 15:
        # No further pruning needed when the eighth layer is possible.
        return {(-1, -1, -1, -1)}
    good = set()
    for K, W, z, H, single, high_single, sigma in incidence(F, R, E):
        h4 = S - W
        low4 = rest - K - h4
        if min(h4, low4) < 0 or D < F + K:
            continue
        if D > d * (F + K) - (d - 2) * single + min(single, h4):
            continue
        if D > 2 * (3 * F + R - 3 * K - W) + h4 + d * (K + z):
            continue
        if D > 2 * low4 + 4 * h4 + d * (K + z):
            continue
        if z > H and T + 7 < 4 * (q - 1) + 5 * p - 2 * (24 + 3 * W + R) + 2 * (d + 1):
            continue
        if opposite_limit is not None:
            if (
                2 * (max(0, sigma - K + W) + max(0, 4 * R - sigma - low4))
                > R * opposite_limit
            ):
                continue
            if D > d * (F + K) - (d - 2) * single + min(single - high_single, h4):
                continue
        good.add((K, W, z, H))
    return good


def trim(parts):
    while True:
        edges = [{(v, x) for x, N in side for v in N} for side in parts]
        new = [
            {
                (x, N): choices
                for (x, N), choices in side.items()
                if all((x, v) in edges[1 - j] for v in N)
            }
            for j, side in enumerate(parts)
        ]
        if all(len(new[j]) == len(parts[j]) for j in range(2)):
            return new
        parts = new


def select(parts, sizes, limits=(None, None)):
    out = [{}, {}]
    for j, side in enumerate(parts):
        for x, N in side:
            choices = feasible(
                *sizes[j], x, third(x, N), sum(v[3] < x[3] for v in N), limits[1 - j]
            )
            if choices:
                out[j][x, N] = choices
    return trim(out)


def counts(parts, sizes):
    for j, (p, q, h, g) in enumerate(sizes):
        lo = hi = 0
        for d, count in ((3, p - h), (4, h)):
            if not count:
                continue
            cells = {x for x, N in parts[j] if x[0] == d}
            if not cells:
                return False
            lo += count * min(x[1] for x in cells)
            hi += count * max(x[1] for x in cells)
            capacity = sum(
                c
                for r, c in ((3, q - g), (4, g))
                if any(x[0] == r and x[1] for x, N in parts[1 - j])
            )
            if d == 4 and h * max(x[2] for x in cells) < 2 * (4 * h - capacity):
                return False
        if not lo <= 4 * g <= hi:
            return False
    return True


def check_pair(p, q, h, g, x, N, choice, other):
    """Apply a seventh-layer test at a vertex of degree four."""
    K, W, z, H = choice
    if z <= 0:
        return True
    if any(correction(q, p, v) < z for v in N):
        return False
    d, k, m, T = x
    R = g - k - third(x, N)
    if H:
        return True
    # A cubic vertex at distance seven has all neighbors in K.
    for v, M in other:
        if v[0] != 3 or v[1] > W or v[2] > R:
            continue
        if correction(q, p, v) < 5 or abs(T - v[3]) > 7:
            continue
        return True
    return False


def refine(parts, sizes):
    old = parts
    while True:
        new = [{}, {}]
        for j, side in enumerate(old):
            for (x, N), choices in side.items():
                good = {
                    choice
                    for choice in choices
                    if x[0] == 3 or check_pair(*sizes[j], x, N, choice, old[1 - j])
                }
                if good:
                    new[j][x, N] = good
        new = trim(new)
        if new == old:
            return new
        old = new


def verify(test, why):
    if not test:
        raise ValueError(why)


def signature(side, m_filter=None):
    return {
        (x[2], third(x, N), K, W, z, H)
        for (x, N), choices in side.items()
        if x[0] == 4 and (m_filter is None or x[2] == m_filter)
        for K, W, z, H in choices
    }


def run():
    residual = []
    for n in (57, 59):
        scanned = 0
        cases = 0
        for a in range((3 * n + 7) // 8, n // 2 + 1):
            b = n - a
            profiles = compatible(a, b)
            scanned += 1
            for v in range(a - 3 * (b - a) + 1):
                u = v + 3 * (b - a)
                sizes = (a, b, u, v), (b, a, v, u)
                parts = select(profiles, sizes)
                cases += 1
                if not counts(parts, sizes):
                    continue
                verify(
                    all(x[1] == 0 for side in parts for x, N in side if x[0] == 4),
                    "adjacent high vertices",
                )
                maxima = tuple(
                    max((x[2] for x, N in side if x[0] == 4), default=0)
                    for side in parts
                )
                residual.append(((a, b, u, v), maxima))
                print("remaining", (a, b, u, v), "max m", maxima)
                if (a, b) == (28, 31):
                    sig = signature(parts[0], 2)
                    verify(sig == {(2, 0, 5, 0, 0, 0)}, sig)
                    print("  left high m=2", sorted(sig))
                if (a, b) == (29, 30) and v <= 3:
                    parts = refine(select(parts, sizes, maxima), sizes)
                    passed = counts(parts, sizes)
                    verify(passed == (v != 1), "second check")
                    if not passed:
                        print("  eliminated by refined checks")
                        continue
                    sig = signature(parts[1])
                    verify(sig and sig <= {(0, t, 4, 0, 1, 1) for t in (4, 5)}, sig)
                    print("  right high", sorted(sig))
                    if v == 3:
                        extra = signature(parts[0], 1)
                        verify(all(y <= 1 for m, y, *_ in extra), extra)
                        print("  left high m=1", sorted(extra))
        print(
            "order",
            n,
            "part splits checked for degree five",
            scanned,
            "degree-three/four cases",
            cases,
        )
    verify(
        residual
        == [
            ((28, 31, 9, 0), (2, 0)),
            ((29, 30, 4, 1), (0, 0)),
            ((29, 30, 5, 2), (0, 0)),
            ((29, 30, 6, 3), (1, 0)),
            ((29, 30, 7, 4), (1, 0)),
        ],
        residual,
    )
    print("All finite checks passed. See ORDERS_57_59.md for the residual proofs.")


if __name__ == "__main__":
    run()
