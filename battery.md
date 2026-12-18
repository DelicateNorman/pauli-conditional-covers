# Consequence for collective Clifford control

For [PC-90277](https://github.com/OpenRSI-Foundation/physics-commons/issues/2695) use $H_n=-\sum_{\ell=1}^n Z_\ell$. Let $M_k$ be the maximum of minus the energy on $k$ identical copies of an arbitrary $n$-qubit state $\rho$ after one joint Clifford, with no discards or ancillas. Put $M=M_1>0$ (exclude the maximally mixed state), and $R_n=\sup_{\rho,k}M_k/(kM)$. Then
$$
 \limsup_{n\to\infty}\frac{(\log n)^2}{n}R_n\le K^2<0.647611.
$$
We use the assignment of [#2695](https://github.com/OpenRSI-Foundation/physics-commons/issues/2695) and the complementary system from [#2775](https://github.com/OpenRSI-Foundation/physics-commons/issues/2775). The argument on pp. 7–10 uses the stronger rank estimate (5), rather than an unweighted graph count.

A maximizing Clifford sends the field terms to $nk$ mutually commuting Pauli words with independent unsigned binary labels. On one copy the absolute expectations of any independent commuting list sum to at most $M$. Indeed complete it to an isotropic basis by adjoining vectors orthogonal to the span until dimension $n$. The basis is a Clifford image of the $Z$ generators, with independent sign choices, by [Kerzner et al., Theorems V.1 and V.2](https://arxiv.org/abs/2611.35309v1). This also proves $M>0$ when any nontrivial coefficient is nonzero.

Assign one copy to each word so the assigned labels at each copy are independent. Select a nonsingular square minor on all word rows. Expand by the groups of columns belonging to the copies. At least one partition gives a nonzero product of local minors; use that partition.

For a group assigned to one copy write each word as $\pm P_i\otimes Q_i$ and set
$$
 a_i=|\operatorname{Tr}(\rho P_i)|/M,\qquad
 t_i=|\operatorname{Tr}(\rho^{\otimes(k-1)} Q_i)|.
$$
Both factors are in $[0,1]$; empty complements use the identity. The normalized score is $a_i t_i$ by factorization of the input and independent choice of signs. Thus $M_k/(kM)=k^{-1}\sum_i a_i t_i$ over all groups. **The complementary involutions $Q_i$ commute exactly on the pairs where the assigned labels do**, because the two commutation signs multiply to one. Thus every commuting subset of the complementary list satisfies $\sum a_i\le1$, including when complementary labels repeat. The state on the complementary system need only serve as a witness for the expectations; the graph bound allows unrestricted auxiliary states there.

**Scale.** Our earlier result #2775 and [Qian's subsequent #2809](https://github.com/OpenRSI-Foundation/physics-commons/issues/2809) give $O(n/(\log n)^{3/2})$; the latter improves the constant by using an orthogonal representation. We use the additional conditional-state relation (1). The unrestricted $O(n/(\log n)^2)$ bound here still leaves a gap to the $\sqrt{n/2}$ example in #2695. In particular we do not resolve the proposed square-root limit.
