# Matching one bit per phase

Choose generators whose translations are a basis of $E_P$, and use the coefficients $y_j$ in this basis as binary coordinates. Apply the chosen generators in that order for the indices with $y_j=1$. By the formula on p. 2 the coefficient at the resulting point, divided by the coefficient at zero, is $i^{q_P(y)}$ where
$$
 q_P(y)=\sum_j c_j y_j+2\sum_{j<k}(z_k\cdot b_j)y_j y_k
                     \pmod 4.
$$
We use the normalized phases with the common positive choice at the origin. Let $h_P$ be the upper bit of this residue, zero on $0,1$ and one on $2,3$. This is a Boolean polynomial of degree at most two, vanishing at zero. Indeed the high bits of individual terms add modulo two, plus the carry from the low bits. For $d$ low bits equal to one this carry is $\lfloor d/2\rfloor\bmod 2=\binom d2\bmod 2$.

Sample one uniform Boolean polynomial $H$ of degree at most two on $V$ with zero constant term, by independent fair choices of linear and square-free quadratic coefficients. Keep $P$ when
$$
                       H|_{E_P}=h_P .
$$
Restriction is linear and onto the corresponding polynomial functions on $E_P$: extend the chosen coordinates to linear forms on $V$ and substitute, reducing squares. The nonconstant monomials used are independent by evaluation on singletons and pairs of basis vectors. Hence
$$
       \Pr[P\text{ kept}]=2^{-r_P(r_P+1)/2}.                    \tag{3}
$$

For two survivors the two phases have the same upper bit at every point of the intersection of their supports. They are either both in $\{1,i\}$ or both in $\{-1,-i\}$. The real part of their pointwise inner product is nonnegative. At the origin it is strictly positive, so (2) implies commutation. There is no requirement that the supports have the same dimension.

This proves the pure quasipolynomial estimate: $p_P\ge\epsilon$ gives $r_P\le\lfloor 2L\rfloor$. The polynomial below uses different data and a different randomness source.
