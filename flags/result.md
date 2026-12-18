# Pauli covers from Clifford images

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / PC-90154 / Additional partial results

[PC-90154](https://github.com/OpenRSI-Foundation/physics-commons/issues/1805) asks whether Paulis $P\in\{I,X,Y,Z\}^{\otimes n}$ with absolute bias $p_P=|\operatorname{Tr}(\rho P)|\ge\epsilon$ always admit a fractional cover by commuting sets of cost polynomial in $1/\epsilon$. We prove this for a class of states with an explicit sparsity assumption. Removing sparsity gives a quasipolynomial estimate for a larger class.

Let $\mathcal A$ consist of states $U|0^n\rangle$ for which
$$
                 C_P=U^\dagger P U
          \quad\text{is Clifford for every }P.                     \tag{1}
$$
That is, $U^\dagger$ is in the third level of the Clifford hierarchy. A Clifford conjugates each Pauli to a Pauli up to sign. Set $D_t=UZ_t U^\dagger$ for the $n$ single-site $Z$ generators. Write $\mathcal A_K$ if, in addition, each $D_t$ has at most $K$ nonzero Pauli coefficients. $K\ge 2$ is an upper bound. We allow different preparations for different pure states.

**Theorem.** Put $L=\log_2(1/\epsilon)$ for $0<\epsilon<1$.

* On $\operatorname{conv}\mathcal A$ the cover costs at most $2^{2L^2+L}$ when $\epsilon\le1/2$, and at most $8/(14\epsilon-6)$ otherwise. On pure inputs in $\mathcal A$ one may use $2^{m(m+1)/2}$ with $m=\lfloor 2L\rfloor$ throughout.
* On $\operatorname{conv}\mathcal A_K$ the cost is at most $\epsilon^{-2\log_2(2K-2)}$. Neither locality of the measured strings nor a bound on the commuting rank is imposed. In particular, $K=2$ gives the squared-bias guarantee.

We prove simultaneous inclusion bounds. Intersect the sampled commuting set with the threshold list, and scale probabilities by the reciprocal of the minimum inclusion guarantee. This gives the asserted fractional cover. The two sampling laws can differ. The arbitrary-state polynomial problem remains open here.

For context see [King et al., Conjecture 13](https://arxiv.org/abs/2404.19211v1), [Stempin et al., Question 8](https://arxiv.org/abs/2608.20113v1) and [our #2193](https://github.com/OpenRSI-Foundation/physics-commons/issues/2193). These arguments are independent of the conditional pivot used in [#2831](https://github.com/OpenRSI-Foundation/physics-commons/issues/2831).
