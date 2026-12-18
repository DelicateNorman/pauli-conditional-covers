# How many choices does one position need?

Let $K_t$ be the exact number of nonzero coefficients in the Pauli expansion of $D_t=U Z_t U^\dagger$. We claim
$$
    |\{G_{P,t}: P\text{ arbitrary}\}|=2K_t,\qquad
    m_t\le 2(K_t-1).                                              \tag{5}
$$
Conjugate all these generators by $U$ to get the family $P D_t P$. They lie in the span of the $K_t$ terms. Conversely, for each term $R$, average $P D_t P$ with the sign of commutation of $P$ with $R$. The result isolates exactly that term with its coefficient: two distinct labels have orthogonal sign patterns since a Pauli anticommuting with their product pairs opposite contributions by multiplication modulo phase. So the dimension is exactly $K_t$.

Up to sign, distinct members of the family are orthogonal in the trace inner product because the original $G_{P,t}$ are signed Paulis. Thus there are $K_t$ directions. Both signs of each occur: the unweighted average vanishes since $D_t$ is traceless, and cancellation must occur on each direction separately. The pair $\pm Z_t$ is present before conjugating by $U$ (use $P=I$ and sign balance). Both have zero translation, proving (5).

If every $K_t\le K$, then (4) gives
$$
 \Pr[P\text{ kept}]\ge(2K-2)^{-r_P}=p_P^{2\log_2(2K-2)} .
$$
This proves the pure polynomial estimate. The bound also holds for zero biases with inclusion zero. One may instead use the exact position costs (4), ordering inexpensive positions first. In fact scanning coordinates greedily for independent restrictions to $E_P$ gives $J(E_P)$: a new coordinate is independent of its predecessors exactly if it can be one with all predecessors zero. With nondecreasing costs $\log m_t$ on active positions the first $j$ pivots occur no later than the first $j$ members of any coordinate basis, minimizing the total cost simultaneously for every $P$.
