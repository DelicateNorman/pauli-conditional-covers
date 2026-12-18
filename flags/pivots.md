# Matching only pivot generators

Fix a **common** ordering of the coordinates. For a binary subspace $E$ let $J(E)$ be the set of first nonzero positions of nonzero vectors in $E$. It has size $\dim E$ by row echelon form. Projection onto those coordinates is injective on $E$ since any nonzero difference has its first one there. Also $F\subseteq E$ implies $J(F)\subseteq J(E)$.

For each position $t$ independently choose one signed Pauli uniformly among the $m_t$ distinct values of $G_{P,t}$ over all $P$ with $b_t\ne0$ (do nothing if $m_t=0$). Keep a nonzero-absolute-bias $P$ if every position $t\in J(E_P)$ chose $G_{P,t}$. Each such generator has nonzero translation: row $t$ of $B_P$ is nonzero and the matrix is symmetric. Thus the marginal is
$$
                   \prod_{t\in J(E_P)} 1/m_t.                    \tag{4}
$$
In particular $m_t=0$ never appears as a divisor. Empty products are one.

**Intersection lemma.** Take survivors $P,Q$ and set $F=E_P\cap E_Q$. For $t\in J(F)$ the signed generators coincide, so $B_P e_t=B_Q e_t$ belongs to $F$. These common columns span $F$.

Indeed, let $W$ be the span of the coordinate vectors $e_t$ for $t\in J(F)$. The pairing between $W$ and $F$ is perfect by the projection property and equal dimensions. But
$$
          \ker B_P=E_P^\perp\subseteq F^\perp
$$
by symmetry. Thus $B_P$ is injective on $W$ and $B_P W=F$. In particular this works even when some of the coordinates in $J(E_P)\cap J(E_Q)$ are not in $J(F)$.

For each $x\in F$ a product of the common signed generators translates the origin to $x$. It fixes both vectors and assigns the same phase relative to zero. Their inner product is therefore $|F|p_P p_Q>0$ in our sign convention. By (2) they commute. This also covers $F=\{0\}$. Matching unsigned columns alone would not give the phase conclusion.
