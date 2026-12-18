# Bias and support at saturation

Continue the hypothetical sequence from p. 9. Suppose some nonidentity bias $\tau\ge\tau_0>0$ persists along a subsequence. Let its Pauli be $P$ signed positively. In each group consider assigned labels of bias at least $z=(S_*-\epsilon)/L$, where $0<\epsilon<S_*$ will be small and fixed. Split them by commutation with $P$.

* In the commuting part the commuting rank is at most $1+(M-\tau)/z$. Indeed an independent commuting sublist can have at most one entry removed to permit adjoining $P$ independently, by ordinary linear algebra. Then apply the one-copy depth bound.
* In the anticommuting part there is a state giving all these biases a factor $1/\sqrt{1-\tau^2}$ increase. For $\tau<1$ filter $\rho$ on both sides by $(I+\tau P)^{-1/2}$. The resulting state has trace one since $\operatorname{Tr}(\rho P)=\tau$; an anticommuting observable interchanges the two eigenspaces, giving the asserted factor. For $\tau=1$ this part is empty. Use the **original** commuting rank bound $M/z$.

Apply (5) with $h$ as on p. 9 and $b=M/(1+M)$. Put $d_h=-\log L_h(b)$, which converges to the positive number $\log(1+1/M_*)-1/(1+M_*)$. For either nonempty part, its log cover cost is at most
$$
 h\log(1/z)+d_h+
 \frac{b+M d_h-\min\{\tau d_h,b(1-\sqrt{1-\tau^2})\}}{z}.
$$
The minimum is bounded away from zero and $b+M d_h\to S_*$. Choosing $\epsilon$ small enough makes this bound at most $(1-\gamma)L$ for some fixed $\gamma>0$ eventually. A commuting subset of the assigned list has size at most $M/z$. Thus only $o(n)$ entries per group meet the threshold, uniformly, contradicting (12).

Let $\tau$ now denote the **maximum** nonidentity bias, so $\tau\to0$. If $t_i>0$ has $s\ge2$ nontrivial complementary factors of biases $p_j$, then
$$
 t_i\sum_j(1/p_j-1)\le s\tau^{s-1}\le2\tau
$$
eventually since $\tau\le1/2$. For rows obeying (12) with $\epsilon=S_*/2$, the product of the probabilities in (8) is therefore at least $\exp[-o(L)]$, uniformly, since $h\log L=o(L)$. Their $a_i$ are bounded below by a positive constant times $1/L$. The survivor budget on p. 8 permits only $O(L)e^{o(L)}=o(n)$ such rows with $s\ge2$ per group. Singletons have $t_i=1$ and cannot obey (12) eventually. This proves the support assertion.
