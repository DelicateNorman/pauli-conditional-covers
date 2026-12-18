# Consequences for varying states

Choose $h=\lceil\sqrt{L/\log L}\rceil$ for large $n$. Then $D/L=1-O(\sqrt{\log L/L})$ and $A/S(M)=1+O(1/h)$, uniformly even when $M$ approaches zero or infinity. Since $S(M)^2/M=G(M):=M\log^2(1+1/M)$ is bounded, (10) yields
$$
 \frac{(\log n)^2}{n}\frac{M_k}{kM}
 \le G(M)+O\big(\sqrt{\log\log n/\log n}\big).                 \tag{11}
$$
Maximizing by p. 5 gives the claimed general bound. The right-hand leading term goes to zero at both ends.

## Necessary conditions for saturating this upper estimate

Suppose the left side of (11) tends to $K^2$ along any sequence. Since the maximum is unique, necessarily $M\to M_*=1/r_*$, where $r_*$ is the maximizing argument on p. 5. Furthermore, with $S_*=S(M_*)$, for each fixed $\epsilon>0$ all but $o(nk)$ frame rows satisfy
$$
 |L M a_i-S_*|<\epsilon,\qquad |L t_i-S_*|<\epsilon.           \tag{12}
$$
This holds for any maximizing frame and any independent assignment as on p. 6. Indeed, the exceptions and singletons counted on p. 8 contribute $o(n/L^2)$ after dividing by $k$. Every remaining row has $LMa_i,Lt_i\le S_*+o(1)$, so its rescaled score $L^2 a_i t_i$ is at most $K^2+o(1)$. Saturation of the average over $nk$ rows forces the retained fraction to tend to one and excludes any fixed deficit on a positive fraction.

We next prove that saturation would also imply **vanishing maximum single-copy bias** and that $1-o(1)$ of the frame would act on **exactly two** copies. We do not assert the existence of such a sequence. In particular this necessity concerns the new upper estimate, not the best known lower construction, which is on a smaller scale.
