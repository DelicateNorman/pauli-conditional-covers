# A simultaneous cover, independent of dimension

For $p>0$ put
$$
 f(p)=p\exp(1-1/p),\qquad f(0)=0.
$$
It is increasing and convex ($f''(p)=e^{1-1/p}/p^3$); it has zero right derivative at zero. Crucially
$$
 \frac{p^2 f'(p)}{1+p}=f(p).
$$

For $F=F_f(S)>0$ as on p. 1, use the tangent inequality for the even extension at $p_j$, including when $q_{ij}<0$. By (1),
$$
 F_f(U_i)\ge \sum_{j\in U_i}d_j f(|q_{ij}|)
 \ge r_i F + T\frac{p_i(1-s_i)}{1+p_i}.
$$
Average with weights $\mu_i$. The second term sums to $F\sum_i w_i(1-s_i)$ by the differential identity. As commutation is symmetric, $\sum_i\mu_i r_i=\sum_i w_i s_i$. Hence for some $i$ even the middle expression, evaluated at $\rho_i$, is at least $F$. In particular a maximizer can be replaced, without decreasing the objective, by the conditional state making this pivot certain and all anticommuting expectations zero.

For every list, $F_f(S)$ is at most the maximum sum of costs on a commuting subset. Induct on the list size. The zero case is immediate. Otherwise remove $i$ from this $U_i$: this loses at most $d_i$ since $f(1)=1$. Any commuting subset left can be extended by $i$. Apply induction.

The convex hull of the indicators of commuting subsets is downward closed within the nonnegative orthant (delete vertices independently). The inequality for all nonnegative costs proves membership of $(f(|\operatorname{Tr}\rho P_j|))_j$ in this hull for **each** state: in a separating functional one may replace negative coefficients by zero, preserving the maximum over the hull. Thus a single distribution on commuting sets has precisely these inclusion probabilities. This is the simultaneous-inclusion principle of [our earlier #2193](https://github.com/OpenRSI-Foundation/physics-commons/issues/2193) applied to a new explicit function. For the Pauli problem [PC-90154](https://github.com/OpenRSI-Foundation/physics-commons/issues/1805), restrict this distribution to the retained labels, then multiply its masses by $1/f(\epsilon)$. This proves
$$
 \chi_f(B_\epsilon(\rho))\ \le\ \epsilon^{-1}\exp(1/\epsilon-1)
                                                                    \tag{2}
$$
for every number of qubits. Identity labels are included with certainty. There is no algorithmic efficiency assertion. The bound is exponential in $1/\epsilon$, not polynomial.

**Rigidity.** With strictly positive costs, equality in the weighted bound for a given state is possible only when each absolute expectation is zero or one. Indeed such a state is already a maximizer. If $0<p_i<1$, the tangent inequality for the term $j=i$ at that pivot is strict since $q_{ii}=1$ and $f$ is strictly convex there. This pivot has $\mu_i>0$, forcing a strict increase on average, impossible. Conversely commuting deterministic entries forming a maximum-cost commuting set attain equality (the bound itself forces the other positive-cost biases to vanish).
