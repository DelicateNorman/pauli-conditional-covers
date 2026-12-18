"""Small integer-scaled circuit checks. Use Python 3.12 and NumPy."""

from itertools import combinations, product
import numpy as np


def dot(u, v):
    return (u & v).bit_count() % 2


def sign(u, v):
    return 1 - 2 * dot(u, v)


def run(n, cs, ccz, swap=False, shear=False):
    N = 2**n
    H = np.array([[sign(i, j) for i in range(N)] for j in range(N)])
    D = np.array(
        [
            1j ** (sum((t & i) == t for t in cs) + 2 * sum((t & i) == t for t in ccz))
            for i in range(N)
        ]
    )
    U = D[:, None] * H
    # Optional additional real Hadamard on qubit zero on the input side.
    scale = N
    if swap:
        V = np.array(
            [
                [sign(i & 1, j & 1) if i // 2 == j // 2 else 0 for i in range(N)]
                for j in range(N)
            ]
        )
        U = U @ V
        scale *= 2
    if shear:
        # Input Clifford: invertible linear substitution.
        U = U[:, [x ^ (x >> 1) for x in range(N)]]
    assert np.array_equal(U.conj().T @ U, scale * np.eye(N))
    ps = {}
    for a, b in product(range(N), repeat=2):
        P = np.zeros((N, N), complex)
        for x in range(N):
            P[x ^ a, x] = 1j ** ((a & b).bit_count()) * sign(x, b)
        ps[a, b] = P
    lookup = {
        tuple((s * P).flat): (a, b, s) for (a, b), P in ps.items() for s in [-1, 1]
    }
    generators = [set() for _ in range(n)]
    m = [set() for _ in range(n)]
    labels = {}
    phases = 0
    for p, P in ps.items():
        C = U.conj().T @ P @ U
        G = []
        for t in range(n):
            g = C @ ps[0, 1 << t] @ C / (scale * scale)
            a, b, s = lookup[tuple(g.flat)]
            generators[t].add((a, b, s))
            if a:
                m[t].add((a, b, s))
            G.append((a, b, s))
        if not C[0, 0]:
            continue
        assert C[0, 0].imag == 0
        S = {int(i) for i in np.flatnonzero(C[:, 0])}
        r = len(S).bit_length() - 1
        assert len(S) == 1 << r and (1 << r) * C[0, 0] ** 2 == scale**2
        assert S == {x ^ a for x in S for a, _, _ in G}
        flags = {(x & -x).bit_length() - 1 for x in S if x}
        assert len(flags) == r and all(G[t][0] for t in flags)
        w = C[:, 0] / C[0, 0]
        bits = {}
        for x in S:
            assert w[x] in (1, 1j, -1, -1j)
            bits[x] = int(w[x].real + w[x].imag < 0)
            phases += int(w[x].imag != 0)
        labels[p] = (S, {t: G[t] for t in flags}, bits, w)
    d = []
    for t in range(n):
        A = U @ ps[0, 1 << t] @ U.conj().T
        count = sum(np.vdot(P, A) != 0 for P in ps.values())
        assert len(generators[t]) == 2 * count and len(m[t]) <= 2 * (count - 1)
        d.append(int(count))
    pairs = bad = keep = 0
    for p, q in combinations(labels, 2):
        S, g, h, u = labels[p]
        T, j, k, v = labels[q]
        F = S & T
        common = g.keys() & j.keys()
        anti = not np.array_equal(ps[p] @ ps[q], ps[q] @ ps[p])
        if all(g[t] == j[t] for t in common):
            keep += 1
            assert not anti and np.vdot(u, v) == len(F)
        if all(h[x] == k[x] for x in F):
            assert not anti and np.vdot(u, v).real >= 1
        pairs += anti
        bad += anti and all(g[t][:2] == j[t][:2] for t in common)
    # All Boolean quadratic masks, including linear coefficients, no constant.
    M = [i for i in range(1, N) if i.bit_count() <= 2]
    masks = np.array(
        [
            [
                sum(int(i & x == i) for t, i in enumerate(M) if c >> t & 1) % 2
                for x in range(N)
            ]
            for c in range(1 << len(M))
        ],
        bool,
    )
    onlylinear = np.array(
        [
            all(not (c >> t & 1) or i.bit_count() == 1 for t, i in enumerate(M))
            for c in range(len(masks))
        ]
    )
    nol = 0
    for S, g, h, u in labels.values():
        good = (masks[:, list(h)] == list(h.values())).all(axis=1)
        r = len(g)
        assert good.sum() * (1 << (r * (r + 1) // 2)) == len(masks)
        nol += not (good & onlylinear).any()
    print(
        n,
        cs,
        ccz,
        swap,
        shear,
        "K",
        d,
        "active",
        list(map(len, m)),
        "positive",
        len(labels),
        "imag",
        phases,
        "matched pairs",
        keep,
        "anti",
        pairs,
        "no signs",
        bad,
        "linear misses",
        nol,
    )
    return bad, nol, phases


if __name__ == "__main__":
    results = [
        run(1, [], []),
        run(2, [3], []),
        run(3, [], [7]),
        run(3, [3, 5], [7]),
        run(4, [3, 12], [7, 14]),
        run(4, [3, 12], [7, 14], True),
        run(4, [3, 6], [11], False, True),
        run(4, [9], [13], True, True),
    ]
    assert all(sum(x) > 0 for x in zip(*results))
