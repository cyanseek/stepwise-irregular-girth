"""Integer verification for the small-order bound in SMALL_ORDERS.md.

Python 3.10+ and the standard library suffice.  Each local state records
the root degree and count of degree-four neighbors, transmission, and
the corresponding types of the neighbors.  It is a necessary condition,
so failing to eliminate a case here would not construct a graph.
"""

from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement, product


@cache
def far_limits(f):
    """Upper bounds on K and on the transmission correction E."""
    max_k = max_e = 0
    for columns in combinations_with_replacement(range(5), f):
        edges = sum(columns)
        k = edges // 3
        paths = 2 * sum(c * (c - 1) for c in columns)
        if edges + paths > k * f:
            continue
        z = sum(c >= 3 for c in columns)
        max_k = max(max_k, k)
        max_e = max(max_e, k + z + (k if f >= 15 else 0))
    return max_k, max_e


def stars(p, q):
    """Stars for a root on the side of size p. Each branch has 3 levels."""
    half = (p + q) // 2
    for d in (3, 4):
        for k in range(d + 1):

            def neighbors(r):
                # The list of a neighbor has to have room for this root.
                return [(r, i) for i in range(r + 1) if (i > 0 if d == 4 else i < r)]

            for low, high in product(
                combinations_with_replacement(neighbors(3), d - k),
                combinations_with_replacement(neighbors(4), k),
            ):
                adj = low + high
                sizes = tuple(1 + 3 * r + i - d for r, i in adj)
                total = sum(sizes)
                if total - min(sizes) > half:
                    continue
                second = sum(r - 1 for r, _ in adj)
                third = total - d - second
                far = q - d - third
                if far < 0 or second >= p:
                    continue
                high2 = sum(i for _, i in adj) - d * (d == 4)
                yield (d, k), adj, sizes, total, second, third, far, high2


@cache
def star_list(p, q):
    return tuple(stars(p, q))


def candidates(p, q, h, g):
    """Possible rooted stars with edge options, before support pruning."""
    half = (p + q) // 2
    for root, adj, sizes, total, second, third, far, high2 in star_list(p, q):
        d, k = root
        if not 0 <= h - (d == 4) - high2 <= p - 1 - second:
            continue
        if not 0 <= g - k <= q - d:
            continue
        k_bound, e_bound = far_limits(far)
        base = 4 * (p - 1) + 5 * q - 2 * (total + d)
        for e in range(e_bound + 1):
            t = base + 2 * e
            far_same = min(e, k_bound)
            # Count shortest-path first edges over the whole graph.
            if d * half > total + 2 * third + (g - k) + d * (far + far_same):
                continue
            options = []
            for neighbor, size in zip(adj, sizes):
                edge_options = set()
                for other in (t - 1, t + 1):
                    if total - size + (t > other) <= half:
                        edge_options.add(((root, t), (neighbor, other)))
                options.append(edge_options)
            yield ((d, k, high2), t, options)


def supported(parts):
    """Discard stars with any neighbor position unsupported opposite."""
    while True:
        edges = [
            {edge for _, _, options in part for group in options for edge in group}
            for part in parts
        ]
        common = edges[0] & {(y, x) for x, y in edges[1]}
        updated = []
        for j, part in enumerate(parts):
            allowed = common if j == 0 else {(y, x) for x, y in common}
            updated.append(
                [
                    (state, t, [group & allowed for group in options])
                    for state, t, options in part
                    if all(group & allowed for group in options)
                ]
            )
        if all(len(old) == len(new) for old, new in zip(parts, updated)):
            return updated
        parts = updated


def components(parts):
    """Every connected graph must be supported in one component."""
    graph = defaultdict(set)
    labels = defaultdict(set)
    for j, part in enumerate(parts):
        for state, t, options in part:
            x = j, state[:2], t
            labels[x].add(state)
            for group in options:
                for _, (neighbor, other) in group:
                    graph[x].add((1 - j, neighbor, other))
    unseen = set(graph)
    while unseen:
        stack = [unseen.pop()]
        component = [set(), set()]
        while stack:
            x = stack.pop()
            component[x[0]].update(labels[x])
            new = graph[x] & unseen
            stack.extend(new)
            unseen.difference_update(new)
        yield component


def counts_ok(part, p, q, h, g):
    """Check the totals of high neighbors and high pairs at distance two."""
    lo = hi = 0
    for d, count in ((3, p - h), (4, h)):
        if not count:
            continue
        cells = [(k, high2) for r, k, high2 in part if r == d]
        if not cells:
            return False
        lo += count * min(k for k, _ in cells)
        hi += count * max(k for k, _ in cells)
        if d == 4 and h * max(high2 for _, high2 in cells) < 2 * (4 * h - q):
            return False
    return lo <= 4 * g <= hi


def run():
    for n in range(43, 56, 2):
        cases = groups = 0
        surviving = []
        for a in range(1, n // 2 + 1):
            b = n - a
            for v in range(b + 1):
                u = v + 3 * (b - a)
                if u > a:
                    continue
                cases += 1
                parts = [list(candidates(a, b, u, v)), list(candidates(b, a, v, u))]
                for left, right in components(supported(parts)):
                    groups += 1
                    if counts_ok(left, a, b, u, v) and counts_ok(right, b, a, v, u):
                        surviving.append((a, b, u, v))
        print(f"n={n} cases={cases} components={groups} surviving={len(surviving)}")
        if surviving:
            raise ValueError(surviving)


if __name__ == "__main__":
    run()
