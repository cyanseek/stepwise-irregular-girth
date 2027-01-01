"""Local counts and shell constraints for the one-part theorem.

Run with Python 3.9 or later. All conditions are necessary. A surviving
profile still requires a structural check. See ONE_PART.md.
"""

from collections import Counter
from itertools import combinations_with_replacement, product


def profiles():
    # row gives all line sizes through a point, with repetitions.
    for d in range(3, 6):
        for row in combinations_with_replacement(range(3, 9), d):
            if row[0] == row[-1]:
                continue
            R = sum(row) - d
            min_points = max(k * (R + 2 - k) for k in row)
            min_lines = d + (d - 1) * R
            point_side = d * (R + 2 - row[0])
            line_side = max(1 + (k - 1) * (d + R - k + 1) for k in row)
            for a in range(min_points, 105 - min_lines):
                counts = Counter(row)
                if any(a * r % k for k, r in counts.items()):
                    continue
                b = sum(a * r // k for k, r in counts.items())
                if b < min_lines or (a + b) % 2 == 0 or a + b >= 105:
                    continue
                if 2 * max(point_side, line_side) > a + b + 1:
                    continue
                yield a, b, row, R


def split(r):
    """Unordered additive partitions of r."""
    if not r:
        yield []
    for t in range(1, r + 1):
        for w in split(r - t):
            if not w or w[0] >= t:
                yield [t] + w


def refinements(a, row):
    """Split each line size into possible orbits with integral sizes."""
    opts = []
    for k, r in Counter(row).items():
        opts.append(
            [[(k, j) for j in w] for w in split(r) if all(a * j % k == 0 for j in w)]
        )
    for p in product(*opts):
        yield sum(p, [])


def possible(a, b, row, R, types):
    """Test the shell equations for a specified refinement."""
    d = len(row)
    k, c = zip(*types)
    I = range(len(k))
    N = [a * c[i] // k[i] for i in I]
    W = [N[i] - c[i] * (R + 2 - k[i]) for i in I]
    F = [a - k[i] * (R + 2 - k[i]) for i in I]
    # No exclusion when radius-three balls on one side may be disjoint.
    if 2 * max(F) >= a or 2 * sum(W) >= b:
        return True
    delta = [b - a - 4 * d - 2 * d * R + 2 * w * (d + R + 2 - w) for w in k]
    for X in range(a - R):
        if a * X % 2:
            continue
        for u in product(*(range(w + 1) for w in W)):
            v = [a * u[i] // N[i] for i in I]
            if any(N[i] * v[i] != a * u[i] for i in I):
                continue
            if any(
                not 0 <= c[i] * X - k[i] * u[i] <= (k[i] - 1) * (W[i] - u[i]) for i in I
            ):
                continue
            if (d - 1) * X < sum(k[i] * u[i] for i in I):
                continue
            lo = [[(c[j] * v[i] + k[j] - 2) // (k[j] - 1) for j in I] for i in I]
            hi = [[c[j] * F[i] // k[j] for j in I] for i in I]
            # Row i sums to target[i] or target[i]+1.
            target = [X + sum(u) + delta[i] // 2 - v[i] for i in I]
            if any(target[i] + 1 < sum(lo[i]) or target[i] > sum(hi[i]) for i in I):
                continue
            M = [[0] * len(I) for i in I]

            def fill(i, j):
                """Fill above the diagonal, reflecting by weighted symmetry."""
                if i == len(I):
                    return True
                if j == len(I):
                    t0 = target[i] - sum(M[i][z] for z in I if z != i)
                    for t in (t0, t0 + 1):
                        if t < lo[i][i] or t > hi[i][i] or t * N[i] % 2:
                            continue
                        M[i][i] = t
                        if sum(k[h] * M[i][h] for h in I) > (d - 1) * F[i] + v[i]:
                            continue
                        if fill(i + 1, i + 2):
                            return True
                    return False
                for t in range(lo[i][j], hi[i][j] + 1):
                    h = t * N[i] // N[j]
                    if h * N[j] != t * N[i] or h < lo[j][i] or h > hi[j][i]:
                        continue
                    M[i][j] = t
                    M[j][i] = h
                    if fill(i, j + 1):
                        return True
                return False

            if fill(0, 1):
                return True
    return False


def run():
    survivors = []
    for a, b, row, R in profiles():
        types = list(refinements(a, row))
        candidates = sum(possible(a, b, row, R, t) for t in types)
        print(a, b, row, f"{candidates}/{len(types)} orbit refinements retained")
        if candidates:
            survivors.append((a, row))
    expected = [
        (36, (3, 3, 4)),
        (54, (3, 3, 6)),
        (42, (3, 4, 4)),
        (54, (3, 4, 4)),
        (50, (4, 4, 5)),
        (60, (4, 5, 5)),
        (44, (3, 3, 3, 4)),
        (42, (3, 3, 4, 4)),
    ]
    if survivors != expected:
        raise ValueError(survivors)


if __name__ == "__main__":
    run()
