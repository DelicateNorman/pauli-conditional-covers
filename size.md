# A finite bound with two parameters

Let a list of $N\ge1$ Hermitian involutions as on p. 1 have commuting subsets of cardinality at most $u$. Suppose some state gives every entry absolute expectation at least $1/v$, with $u,v\ge1$. Multiplicities count as separate entries. For integers $h\ge2$ and $0<b\le1$ we prove
$$
 N\le u\,v^h\exp(b(v-1))\,L_h(b)^{-u},\qquad
 L_h(b)=b\left(\frac{h-b}{h-1}\right)^{h-1}.                  \tag{3}
$$

Use unit costs and
$$
 f(p)=p^h\exp(b(1-1/p)),\qquad g(p)=f(p)^{1/h}.
$$
Both vanish with derivative zero at zero; $g$ is increasing and convex since $g''=(b/h)^2\exp((b/h)(1-1/p))/p^3$ for $p>0$. Thus $f$ qualifies too. The following double convexity step is adapted from [Qingyun Qian, #2809, §1](https://github.com/OpenRSI-Foundation/physics-commons/issues/2809). We use the conditional identity on p. 1 instead of a handle rotation.

Use $w_j/r_i$ to average $g(|q_{ij}|)/g(p_j)$ over the positive-mass entries of $U_i$, taking $i$ in the support of $\mu$. Its mean is at least
$$
 1+\frac{T p_i(1-s_i)}{h F r_i(1+p_i)}
$$
by convexity of the even extension of $g$, $g'/g=f'/(h f)$ and (1). Taking the $h$th power bounds the corresponding average of the $f$ ratios from below. Hence $F_f(U_i)/F$ is at least $r_i$ times that power.

Set $s=\sum\mu_i r_i=\sum w_i s_i>0$. Use convexity again, with weights $\mu_i r_i/s$. Since
$$
 \frac{p_i^2 f'(p_i)}{1+p_i}=f(p_i)\frac{hp_i+b}{1+p_i}\ge b f(p_i),
$$
we get $\sum\mu_i F_f(U_i)/F\ge s(1+b(1-s)/(hs))^h\ge L_h(b)$. The minimum follows by differentiating in $(1-s)/s\ge0$, with minimizer $h(1-b)/(b(h-1))$. In particular $0<L_h\le1$. Remove the pivot from such a $U_i$, losing at most one in $F_f$; the maximum commuting size drops by at least one because the pivot can be adjoined. In at most $\lfloor u\rfloor$ steps the list is empty. Iteration gives $F_f\le uL_h(b)^{-u}$. Evaluate at the given state to obtain (3).
