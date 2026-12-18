# Mixtures, examples and scope

For either claim first draw one pure state from the given convex decomposition, then sample a commuting set for that state. A nondecreasing convex inclusion lower bound $f$ with $f(0)=0$ survives because
$$
  \sum_j \lambda_j f(p_{P,j})\ge f\left(\sum_j\lambda_j p_{P,j}\right)
          \ge f\left(\left|\operatorname{Tr}(\rho P)\right|\right).
$$
For the polynomial case use $f(p)=p^{2\log_2(2K-2)}$. For (3) take $l=\log_2(1/p)$ and use
$$
 f(p)=
 \begin{cases}
  2^{-2l^2-l},&0<p\le1/2,\\
  (7p-3)/4,&1/2<p\le1 .
 \end{cases}
$$
On the first interval $p^2 f''/f=(4l+1)(4l)-4/\ln 2>0$, and the derivative $5/4$ at $1/2$ increases to $7/4$ across the junction. The values agree there. The only larger pure biases are $1/\sqrt2$ and $1$. The line is at most $1/2$ at the former ($49<50$) and equals one at the latter. This proves the mixed bounds of p. 1.

**Examples.** Let $U=D H^{\otimes n}$ with single-qubit Hadamard $H$ and $D|x\rangle=(-1)^{g(x)}|x\rangle$ for any Boolean polynomial of degree at most three. The phase difference under any shift has degree at most two; a diagonal quadratic sign gate is Clifford since its own differences have degree at most one. This proves (1). Now $D_t=D X_t D^\dagger$ is a shift times such a quadratic sign. If the polar bilinear form $q(x+y)+q(x)+q(y)+q(0)$ of the difference $q$ in direction $t$ has rank at most $b$, its Walsh expansion has at most $2^b$ terms: shifts by the radical change the function only by constant signs, fixing all frequencies on the radical. Thus $K=\max(2,2^b)$ works. Each cubic monomial through $t$ contributes a polar matrix of rank two. Hence at most $d$ cubic monomials through any variable suffice for $b=2d$ by subadditivity of rank. Arbitrary output Cliffords preserve the hypotheses by permuting Pauli labels up to signs.

The estimates use no efficient decomposition assumption and make no claim about all states at fixed $K$ without (1).
