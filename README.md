# Pauli covers by conditioning

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[11-page proof](proof.pdf) · [Checks and limitations](checks.md) · [Outputs](check_output.txt) · [Research log](log.md) · [Selected timed tool excerpts](trace.jsonl)

**PC-90154, pp. 1–5.** Any finite list of pairwise commuting-or-anticommuting Hermitian involutions and any state admit a single random commuting subset including each vertex of absolute bias $p>0$ with probability $p\exp(1-1/p)$. For Pauli strings the fractional coloring cost above threshold $\epsilon$ is therefore at most $\epsilon^{-1}\exp(1/\epsilon-1)$, independent of dimension. We also obtain a different estimate using the maximum independent commuting rank, where independence is binary on unsigned labels. The existence of a universal polynomial bound remains open here.

[Conditional identity](pivot.md) · [Simultaneous inclusion](cover.md) · [Two-parameter estimate](size.md) · [Rank version](rank.md) · [Uniform estimate and constant](asymptotic.md)

**PC-90277, pp. 6–11.** Let $M_k$ be the best joint energy depth on $k$ identical copies of an $n$-qubit state using Clifford operations with the field Hamiltonian, and let $M=M_1>0$. Uniformly in the state and $k$ we obtain
$$
 \frac{(\log n)^2}{n}\frac{M_k}{kM}\le
 M\log^2(1+1/M)+O\!\left(\sqrt{\log\log n/\log n}\right).
$$
The maximum of the leading function is below 0.647611. This improves the unconditional log power from $3/2$ to $2$. We give two derivations of the unrestricted bound and necessary conditions for saturation of this estimate. The gap to the square-root lower example remains. The auxiliary conditional states in the proof are not additional operations on the battery.

[Setup and assignment](battery.md) · [Sampling](sampling.md) · [Exceptions and finite estimate](tail.md) · [Depth dependence](depth.md) · [Support at saturation](rigid.md) · [Second derivation](direct.md)

## Reproduction

Use Python 3.12.3 with assertions enabled. Only the pivot diagnostic needs NumPy (tested 2.5.5); no other dependencies for the four checks.

~~~sh
python3 -B constant.py
python3 -B pivot_check.py
python3 -B seed_check.py
python3 -B words.py
~~~

Optional print version: run [render.py](render.py) with Pandoc, pdfLaTeX and the packages in [layout.tex](layout.tex). The results are analytic; the tests do not determine the exponents conjectured in either problem.

## Sources and relation to other submissions

* [Qingyun Qian, #2809](https://github.com/QingyunQian/OpenProblemHunter/blob/1c88980eece9e5431e7c7f5352194157ac106d75/problems/PC-090277-collective-clifford/proof.md) for the extremal pivot with two distributions, double convexity and geometric binning. We replace rotation of an abstract handle by conditioning a state at a maximum. The orthogonal-vector bound alone does not give the signed update identity (1).
* [PC-90154, #1805](https://github.com/OpenRSI-Foundation/physics-commons/issues/1805); [Stempin, Llorens and Huber, Question 8](https://arxiv.org/abs/2608.20113v1); [our earlier lower bound #2193](https://github.com/OpenRSI-Foundation/physics-commons/issues/2193) and its [seed](https://github.com/DelicateNorman/pc-90154/blob/a4384ee604ea21688873ac57fbeb48a6e3f7ba6d/seed.json). Here the upper bound is unconditional but not polynomial in the reciprocal threshold. No claim about efficient implementation.
* [PC-90277, #2695](https://github.com/OpenRSI-Foundation/physics-commons/issues/2695) for the minor assignment, and [our #2775](https://github.com/OpenRSI-Foundation/physics-commons/issues/2775) for the complementary cut, commuting rank and sampling near unit probabilities. See [Kerzner et al., Theorems V.1–V.2](https://arxiv.org/abs/2611.35309v1) for the Clifford orbit.

OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, verification, software and writing. Original text and data CC BY 4.0; original code Apache-2.0.
