# Counting only expensive exceptions

Fix a group at one assigned copy as on p. 6. Choose commuting sets as on p. 7 independently in the other copies, one choice per copy shared across all rows. Keep a row when every complementary factor survives. For $t_i>0$ the probability is at least
$$
 t_i^{12h}\exp[-q A (1/t_i-1)],                                \tag{9}
$$
since $\sum_j(1/p_j-1)\le1/(\prod_j p_j)-1$ on $0<p_j\le1$. Among survivors the complementary words commute locally everywhere, forcing the assigned labels to commute too. The sum of $a_i$ among survivors is thus at most one in every outcome.

Let $L=\log n$, take $h\ge2$ integral and
$$
 D=L-(36h+8)\log L>0,\qquad L>1 .
$$
Set aside singleton rows of the full frame: their total normalized contribution is at most one per copy, by local commutation and independence. Ignore nonsingleton rows with $a_i t_i<L^{-3}$, losing at most $nk L^{-3}$ in total before division by $k$. Any remaining row has $a_i,t_i\ge L^{-3}$, and $M\ge t_i$ since there is a nonidentity complementary factor. So $a_i M\ge L^{-6}$.

Within each group, among the remaining rows:

* Fewer than $n/L^4$ have $a_i>A/(MD)$. Otherwise let $a$ be the minimum of $a_i$ on those rows. Apply (7) to the assigned labels at threshold $z=Ma$. Their count $N$ satisfies $Na\le z^{-h}\exp(A/z)$ by the commuting budget. Thus $\log N<(3+6h)\log L+D<L-4\log L$, a contradiction.
* Fewer than $n/L^4$ have $t_i>qA/D$. Indeed on such rows (9) gives probability at least $L^{-36h}e^{-D}$. Their count $N$ satisfies $N L^{-3-36h}e^{-D}\le1$ by expected surviving weight. Again $\log N<L-4\log L$ for $N>0$.

Every exceptional score is at most one, and at most $nk$ unexceptional rows remain. Dividing by $k$ gives the following **finite** bound, including $k=1$:
$$
 \frac{M_k}{kM}\le
 1+\frac n{L^3}+\frac{2n}{L^4}+\frac{n q A^2}{M D^2}.             \tag{10}
$$
