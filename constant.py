"""Two rational checks of the constant and finite tests of the minimization."""

from fractions import Fraction as Q
from math import comb


def first(r):
    z = r / (2 + r)
    a = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(50))
    e = 2 * z**101 / (101 * (1 - z * z))
    return a, a + e


def second(r):
    # Integral of 1/x from 1 to 1+r by rational subintervals,
    # expanding about the left endpoint. Alternating remainders.
    h = r / 12
    s = t = 0
    for i in range(12):
        z = h / (1 + i * h)
        u = sum((-1) ** (j - 1) * z**j / j for j in range(1, 33))
        s += u
        t += u + z**33 / 33
    return s, t


if __name__ == "__main__":
    for r, sign in [(Q("3.92155363"), 1), (Q("3.92155364"), -1)]:
        a, b = first(r)
        c, d = second(r)
        assert max(a, c) <= min(b, d)
        y = 2 * r / (1 + r)
        assert all(sign * (y - x) > 0 for x in (a, b, c, d))
        K2 = 4 * r / (1 + r) ** 2
        assert Q("0.64761023") < K2 < Q("0.64761025")
        print("endpoint", r, "both signs", sign, "K^2 expression", K2)
    cases = 0
    for h in range(2, 18):
        for j in range(1, 21):
            b = Q(j, 20)
            L = b * ((h - b) / (h - 1)) ** (h - 1)
            ystar = h * (1 - b) / (b * (h - 1))
            for y in [ystar] + [Q(k, 5) for k in range(120)]:
                # Binomial expansion of the original unminimized expression.
                v = sum(comb(h, i) * (b * y / h) ** i for i in range(h + 1)) / (1 + y)
                assert v == L if y == ystar else v > L
                cases += 1
    print(cases, "exact comparisons")
