# Pauli covers by conditioning

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal contributions | Proposed partial results for PC-90154 and PC-90277

The first part gives a fractional coloring of cost at most $\epsilon^{-1}\exp(1/\epsilon-1)$ in every dimension, and a second bound sensitive to commuting rank. The second part bounds collective Clifford gain by $O(n/(\log n)^2)$. Neither open problem is settled. We use natural logarithms.

## The conditional step

Let $P_1,\ldots,P_N$ be Hermitian involutions in finite dimension, each pair commuting or anticommuting. Join anticommuting pairs by an edge. We adapt the maximizing pivot and two weights of [Qian, #2809](https://github.com/OpenRSI-Foundation/physics-commons/issues/2809) to quantum states. Fix nonnegative costs $d_j$. For a subset $S$ define
$$
 F_f(S)=\max_\rho\sum_{j\in S} d_j f(|\operatorname{Tr}(\rho P_j)|).
$$
Here the maximum exists by compactness and runs over density matrices, $f(0)=f'(0)=0$, and $f$ is increasing, differentiable and convex on $[0,1]$. Assume $F=F_f(S)>0$.

At a maximizer $\rho$ flip the signs of individual $P_j$ to make the expectations $p_j$ nonnegative. Put
$$
 A=\sum_{j\in S}d_j f'(p_j) P_j,\quad
 T=\operatorname{Tr}(\rho A)=\sum_j d_j f'(p_j)p_j>0.
$$
The state is supported on the top eigenspace of $A$: varying it towards any state gives first derivative at most zero. This uses the even differentiable extension at zero. In detail $\operatorname{Tr}(A\sigma)\le T$ for all density matrices $\sigma$, so $A\rho=\rho A=T\rho$.

For a pivot $i$ write $U_i$ for the members of $S$ commuting with $P_i$, **including** $i$, and let
$$
 w_j=d_j f(p_j)/F,\qquad \mu_j=d_j f'(p_j)p_j/T,\qquad
 r_i=\sum_{U_i} w_j,\quad s_i=\sum_{U_i}\mu_j.
$$
The conditional state $\rho_i=(I+P_i)\rho(I+P_i)/(2+2p_i)$ is well defined. For $j\in U_i$ its signed expectation is
$$
 q_{ij}=\frac{p_j+\operatorname{Tr}(\rho P_iP_j)}{1+p_i}.
$$
Since $\{P_i,P_j\}=0$ off $U_i$, we have
$$
 \sum_{j\in U_i} d_j f'(p_j)\operatorname{Tr}(\rho P_iP_j)
 =\tfrac12\operatorname{Tr}(\rho\{A,P_i\})=T p_i.
$$
Subtracting the original signed expectations therefore gives
$$
 \sum_{j\in U_i}d_j f'(p_j)(q_{ij}-p_j)
   = T\,\frac{p_i(1-s_i)}{1+p_i}.                              \tag{1}
$$
This step uses involutions, beyond just an orthogonal representation of the edges. It is a mathematical comparison of states, not a measurement in the work extraction protocol.
