"""Exhaustive check of complementary sampling on three copies of one qubit."""

from itertools import combinations, product
from math import prod
from fractions import Fraction as Q


def clash(a, b):
    return bool(a and b and a != b)


def check():
    rows = list(product(range(4), repeat=3))
    pairs = {
        (i, j): sum(clash(a, b) for a, b in zip(rows[i], rows[j]))
        for i in range(64)
        for j in range(64)
    }
    frames = assignments = repeated = miss = 0
    saved = set()
    for S in combinations(range(1, 64), 3):
        if S[0] ^ S[1] == S[2] or any(pairs[i, j] % 2 for i, j in combinations(S, 2)):
            continue
        frames += 1
        found = False
        for a in product(range(3), repeat=3):
            groups = [[i for i, j in zip(S, a) if j == k] for k in range(3)]
            if any(
                len(g) > 2 or len({rows[i][k] for i in g if rows[i][k]}) != len(g)
                for k, g in enumerate(groups)
            ):
                continue
            found = True
            assignments += 1
            for k, g in enumerate(groups):
                if len(g) != 2:
                    continue
                rem = [r for r in range(3) if r != k]
                other = [tuple(rows[i][r] for r in rem) for i in g]
                assert sum(clash(x, y) for x, y in zip(*other)) == 1
                saved.add(tuple(other))
                repeated += int(any(x == y and x for x, y in zip(*other)))
                miss += int(all(all(w) for w in other))
        assert found
    print(
        "frames, assignments, repeated complementary incidence, both words full",
        frames,
        assignments,
        repeated,
        miss,
    )
    tests = 0
    for t in [(2, 2, 1, 3), (2, 3, 6, 7), (0, 1, 0, 1)]:
        P = [Q(1)] + [Q(j, t[-1]) ** 2 for j in t[:3]]
        assert sum(P) == 2
        for other in saved:
            counts = [0, 0]
            for b in product(range(1, 4), repeat=2):
                kept = [all(x == 0 or x == j for x, j in zip(row, b)) for row in other]
                assert sum(kept) <= 1
                for j in range(2):
                    if kept[j]:
                        counts[j] += prod(P[x] for x in b)
            assert counts == [prod(P[x] for x in row) for row in other]
            tests += 1
    assert frames == 135 * 28 and repeated and miss
    print(
        "distinct pair-pattern/input tests",
        tests,
        "; rowwise instead of shared sampling can keep both in full-support cases",
    )


if __name__ == "__main__":
    check()
