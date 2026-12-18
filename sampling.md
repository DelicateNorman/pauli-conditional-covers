# A cover with the depth in the exponent

For a fixed state write $p$ for the absolute bias of a nonidentity label. Set, for any integer $h\ge2$,
$$
 S(M)=M\log(1+1/M),\qquad
 A=S(M)+\frac{M}{2(h-1)(1+M)^2},\quad q=1+1/h.
$$
We have $0<S(M)\le1$ and $A\le(1+1/(2(h-1)))S(M)$ by $\log(1+x)\ge x/(1+x)$.

All labels with bias at least $z$, $0<z\le1$, have commuting rank at most $M/z$. Thus their fractional coloring cost by (5) on p. 4 is at most
$$
 z^{-h}\exp(A/z) .                                                \tag{7}
$$
Indeed take $u=M/z,\ v=1/z,\ b=M/(1+M)$ and apply the log estimate of p. 5 without its $\log u$ term. The empty nonidentity case needs no bound. Dividing the cover by its cost gives a random commuting subset with marginal probabilities at least $z^h\exp(-A/z)$.

## A single distribution for all thresholds

Put $z_j=2^{-1/2} q^{-j}$ for $j\ge0$. Use branch $j\ge1$ with probability $z_j^2-z_{j+1}^2$. Draw the cover above for $z_j$, retaining only sampled labels with $z_j<p\le z_{j-1}$. Add every label of bias strictly above $\sqrt{1-z_j^2}$. With the remaining probability take all labels of bias $>z_0$. Always include the identity.

These sets commute: anticommuting expectations have squared sum at most one, by squaring the linear combination weighted by those signed expectations and using nonnegative variance. A label with $p>z_0$ can be missed only on branches $z_j^2\le1-p^2$, of total probability at most $1-p^2$ by telescoping. This covers $p=1$ as well.

For $0<p\le z_0$ the unique relevant branch gives probability at least $(1-q^{-2}) z_j^{h+2}\exp(-A/z_j)$ with $z_j\ge p/q$. Thus **all** positive biases have inclusion probability at least
$$
 p^{12h}\exp[-q A(1/p-1)].                                       \tag{8}
$$
Indeed $(h+2)\log q\le2$, $qA\le9/4$, $-\log(1-q^{-2})\le\log(2h)\le h$, and $\log(1/p)\ge(\log2)/2>1/3$ on the low range. The high range uses $p^2$.
