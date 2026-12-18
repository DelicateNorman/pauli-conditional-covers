"""Exact test on the earlier 24-string obstruction. No quantum packages."""

import json
from itertools import combinations
from fractions import Fraction as Q


def pair(x, y):
    return sum(a != b and "I" not in (a, b) for a, b in zip(x, y)) % 2 == 0


def bias(psi, W):
    # Apply one tensor factor at a time to integer amplitude pairs.
    v = psi.copy()
    for j, c in enumerate(W[::-1]):
        if c == "I":
            continue
        for i in range(len(v)):
            if (i >> j) & 1:
                continue
            k = i + (1 << j)
            a, b = v[i]
            u, w = v[k]
            if c == "Z":
                v[k] = (-u, -w)
            if c == "X":
                v[i], v[k] = v[k], v[i]
            if c == "Y":
                v[i], v[k] = (w, -u), (-b, a)
    num = sum(a * u + b * w for (a, b), (u, w) in zip(psi, v))
    assert sum(a * w - b * u for (a, b), (u, w) in zip(psi, v)) == 0
    return Q(abs(num), sum(a * a + b * b for a, b in psi))


if __name__ == "__main__":
    data = json.load(open("seed.json"))
    W = data["words"]
    b = [bias(data["state"], w) for w in W]
    assert len(W) == len(set(W)) == 24
    assert not any(
        all(pair(u, v) for u, v in combinations(t, 2)) for t in combinations(W, 3)
    )
    assert all(pair(W[j], W[j + 12]) for j in range(12))
    assert sum(p * p for p in b) > 2
    assert all(p / (1 + (1 / p - 1) + (1 / p - 1) ** 2 / 2) < Q(1, 12) for p in b)
    print(
        "square sum",
        float(sum(p * p for p in b)),
        "max commuting size 2; uniform antipodal pairs suffice",
    )
