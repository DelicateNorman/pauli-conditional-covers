# Cross-check: a shorter route to the log power

The **unrestricted** estimate on p. 6, including the constant, also follows without the rank reduction and simultaneous cross-copy sampling on pp. 7–8. This route uses p. 3 directly on the complementary system of **all** other copies at once. It does not yield the dependence on $M$ in (11) or the saturation conditions. We adapt [Qian, #2809, §3](https://github.com/OpenRSI-Foundation/physics-commons/issues/2809).

Fix a number $\lambda>1$ and a normalized score threshold $0<x<1$. In a group on p. 6, count just rows with $a_i t_i>x$. Partition them by
$$
 \lambda^{-j-1}<a_i\le\lambda^{-j},\qquad
 0\le j< J=\left\lceil\frac{\log(1/x)}{\log\lambda}\right\rceil .
$$
These intervals cover the relevant rows since $a_i>x$. For the complementary Pauli list in a nonempty bin use
$$
 u=\lambda^{j+1},\qquad v=(x\lambda^j)^{-1},\qquad
 uv=\lambda/x .
$$
Indeed every commuting sublist satisfies $\sum a_i\le1$ and each $t_i>x\lambda^j$. These parameters qualify for the **cardinality** estimate (3) even if some complementary labels agree. By (6) the size of the bin is bounded by
$$
 \exp\left[(K+o(1))\sqrt{\lambda/x}\right],
$$
uniformly in the bin, the copy count and the state at fixed $\lambda$ as $x\downarrow0$. Each counted row scores at most one, while all other rows together score at most $nkx$. Thus
$$
 R_n\le nx + J\exp\left[(K+o(1))\sqrt{\lambda/x}\right].
$$
Take $x=(1+\delta)\lambda K^2/(\log n)^2$ for fixed $\delta>0$. The exponential is $n^{1/\sqrt{1+\delta}+o(1)}$ and $J=O_\lambda(\log\log n)$, so the second term is $o(n/(\log n)^2)$. Send $\delta\downarrow0$, then $\lambda\downarrow1$. This proves the same unrestricted bound.
