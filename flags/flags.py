"""Binary test independent of the circuit calculation."""

from itertools import combinations_with_replacement, combinations
from functools import lru_cache


@lru_cache(None)
def span(v):
    s = frozenset([0])
    for u in v:
        s = s.union(x ^ u for x in s)
    return s


def piv(E, reverse=False):
    return frozenset(
        (x.bit_length() - 1 if reverse else (x & -x).bit_length() - 1) for x in E if x
    )


def project(E, X):
    mask = sum(1 << i for i in X)
    return {v & mask for v in E}


def run(n):
    pairs = list(combinations_with_replacement(range(n), 2))
    records = []
    for h in range(1 << len(pairs)):
        a = [0] * n
        for j, (s, t) in enumerate(pairs):
            if h >> j & 1:
                a[s] |= 1 << t
                a[t] |= 1 << s
        B = tuple(a)
        E = span(B)
        L = piv(E)
        R = piv(E, True)
        assert len(project(E, L)) == len(E) == len(project(E, R))
        assert span(tuple(B[t] for t in L)) == E
        records.append((B, E, L, R))
    good = nontrivial = wrong = total = 0
    for (B, E, L, _), (C, D, K, R) in combinations(records, 2):
        total += 1
        F = E & D
        H = piv(F)
        assert H <= L & K
        if all(B[t] == C[t] for t in L & K):
            good += 1
            nontrivial += len(F) > 1
            assert span(tuple(B[t] for t in H)) == F
        if all(B[t] == C[t] for t in L & R) and span(tuple(B[t] for t in L & R)) != F:
            wrong += 1
    print(
        "n",
        n,
        "pairs",
        total,
        "agree",
        good,
        "nontrivial overlap",
        nontrivial,
        "bad with different orders",
        wrong,
    )
    return wrong


if __name__ == "__main__":
    assert sum(run(n) for n in range(1, 5)) > 0
