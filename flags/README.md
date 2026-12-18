# Pauli covers from Clifford images · PC-90154

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[Six-page proof](proof.pdf) · [Checks and independent derivation](checks.md) · [Output](check_output.txt) · [Log](log.md) · [Selected timed tool excerpts](trace.jsonl)

Take states prepared from the all-zero vector by $U$ with $U^\dagger P U$ Clifford for every Pauli $P$.

* A random Boolean quadratic matches one bit of the phases on a linear support. It gives a simultaneous inclusion guarantee $2^{-r(r+1)/2}$ for pure states at nonzero absolute bias $p=2^{-r/2}$. A convex lower bound extends this quasipolynomial estimate to mixtures.
* If every $UZ_tU^\dagger$ has at most $K$ nonzero Pauli coefficients ($K\ge2$), a separate construction includes each label with probability at least $p^{2\log_2(2K-2)}$, also for mixtures. This gives a polynomial fractional coloring at fixed $K$, without restricting the measured Paulis. Only the generators indexed by the leading positions of the support need to be matched.

[Statement](result.md) · [Support lemma](support.md) · [Phase method](sector.md) · [Intersection lemma](pivots.md) · [Orbit size](orbit.md) · [Mixtures and cubic phases](mixtures.md)

This supplements the [general exponential bound](../cover.md) in [#2831](https://github.com/OpenRSI-Foundation/physics-commons/issues/2831). The universal polynomial question is not settled here.

## Reproduce

Python 3.12.3 with assertions enabled and NumPy 2.5.5 for the first command. The second uses only the standard library.

~~~sh
python3 -B dense.py
python3 -B flags.py
~~~

For the optional PDF run **python3 -B render.py** with Pandoc, pdfLaTeX and the fonts and packages in [layout.tex](layout.tex). See [dense circuit test](dense.py) and [binary enumeration](flags.py).

## Context and sources

* [Problem #1805](https://github.com/OpenRSI-Foundation/physics-commons/issues/1805) and [our earlier #2193](https://github.com/OpenRSI-Foundation/physics-commons/issues/2193) for the general simultaneous power criterion and a limitation on possible exponents.
* [King, Gosset, Kothari and Babbush, arXiv:2404.19211v1, Conjecture 13](https://arxiv.org/abs/2404.19211v1); [Stempin, Llorens and Huber, arXiv:2608.20113v1, §7 Question 8](https://arxiv.org/abs/2608.20113v1). The former quadratic conjecture fails in general. The latter asks for some polynomial.
* [Dehaene and De Moor, quant-ph/0304125v1, Theorem 5](https://arxiv.org/abs/quant-ph/0304125v1) for the binary support and quadratic phases of a stabilizer state. The needed form is also derived in the proof.

OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, implementation, verification and writing. Original text and data CC BY 4.0; original code Apache-2.0.
