"""Check (1) on nontrivial stationary examples by two different calculations."""

from fractions import Fraction as Q
import numpy as np


def pauli(label, n):
    # Realification with real part first; each column is a signed basis vector.
    d = 2**n
    x = label % d
    z = label // d
    M = np.zeros((2 * d, 2 * d), dtype=object)
    for i in range(2 * d):
        j = i % d
        s = ((x & z).bit_count() + 2 * (z & j).bit_count() + i // d) % 4
        M[(j ^ x) + d * (s % 2), i] = (-1) ** (s // 2)
    return M


def test(n, rank, seed):
    d = 2**n
    J = np.kron(np.array([[0, -1], [1, 0]], dtype=object), np.eye(d, dtype=object))
    eye = np.eye(2 * d, dtype=object)
    D = np.diag(np.array(([1] * rank + [0] * (d - rank)) * 2, dtype=object))
    rng = np.random.default_rng(seed)
    y = rng.integers(-4, 5, 2 * d).astype(object)
    H = (y @ y) * eye - 2 * (np.outer(y, y) + np.outer(J @ y, J @ y))
    R = H @ D @ H
    assert np.array_equal(R @ R, (y @ y) ** 2 * R) and np.array_equal(J @ R, R @ J)
    tr = R.trace()
    ps = []
    A = 0 * eye
    for label in range(1, d * d):
        P = pauli(label, n)
        assert np.array_equal(P, P.T) and np.array_equal(P @ P, eye)
        v = (P @ R).trace()
        if v < 0:
            P = -P
        ps.append((label, P, Q(abs(v), tr)))
        A += abs(v) * P
    T = sum(p * p for _, _, p in ps)
    assert np.array_equal(A @ R, int(T * tr) * R)
    F = sum(p**3 / (1 + p) for _, _, p in ps)
    assert F > 0
    avg = neg = wrong = hits = 0
    for i, P, t in ps:
        if t == 0:
            continue
        R1 = (eye + P) @ R @ (eye + P)
        U = s = delta = 0
        for j, B, p in ps:
            commute = (
                ((i % d) & (j // d)).bit_count() + ((i // d) & (j % d)).bit_count()
            ) % 2 == 0
            measured = Q((R1 @ B).trace(), R1.trace())
            if not commute:
                assert measured == 0
                continue
            cov = Q((R @ P @ B).trace(), tr)
            assert measured == (p + cov) / (1 + t)
            s += p**2
            U += p**3 / (1 + p)
            delta += p * (measured - p)
            neg += int(measured < 0)
            hits += 1
        assert delta == (T - s) * t / (1 + t)
        wrong += int(delta != (T - s) * t)
        avg += t * t * (U + delta)
    assert avg == T * F
    return hits, neg, wrong


if __name__ == "__main__":
    q = [
        test(n, r, seed)
        for n, r in [(1, 1), (2, 1), (2, 2), (3, 1), (3, 3), (3, 5)]
        for seed in range(3, 7)
    ]
    counts = [sum(x) for x in zip(*q)]
    print(
        len(q),
        "states; commuting terms, negative signed updates, failures without divisor",
        counts,
    )
    assert all(counts)
