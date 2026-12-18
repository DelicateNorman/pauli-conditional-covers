# Uniformity and the constant

Let $r=v/u$, $b=(1+r)^{-1}$ and $D=\sqrt{uv}$. For (3), with $u,v\ge1$, take natural logarithms. Using $\log(1+x)\ge x-x^2/2$ at $x=(1-b)/(h-1)$ and $bv=u(1-b)$ gives
$$
 \begin{aligned}
 \log N
 &\le \log u+h\log v+u\log(1+r)+\frac{u(1-b)^2}{2(h-1)}\\
 &\le 2(h+1)\log D + u\log(1+r)+\frac{D}{2(h-1)}.
 \end{aligned}
$$
Here $(1-b)^2/\sqrt r=r^{3/2}/(1+r)^2\le1$ on both sides of one. Taking $h=1+\lceil\sqrt D\rceil$ proves uniformly as $D\to\infty$
$$
 \log N \le u\log(1+v/u)+O(\sqrt D\log(2D))
 \le (K+o(1))D,\quad
 K=\max_{r>0}\frac{\log(1+r)}{\sqrt r}.                       \tag{6}
$$
This includes sequences with $v/u$ tending to zero or infinity. We also have $N\le uv\exp(v-1)$ by p. 2, taking expected cardinality.

## Evaluating $K$

The maximizing $r$ is the unique positive solution of $2r/(1+r)=\log(1+r)$. Indeed the objective tends to zero at both ends, and the difference of the two sides has derivative $(1-r)/(1+r)^2$. At the solution
$$
 K^2=\frac{4r}{(1+r)^2}.
$$
In particular $0.64761023<K^2<0.64761025$. For an exact check, bracket $r$ by $3.92155363$ and $3.92155364$. To enclose $\log(1+r)$ put $z=r/(2+r)$ and use
$$
 2\sum_{j=0}^{49}\frac{z^{2j+1}}{2j+1}
 \quad\text{with remainder between zero and}\quad
 \frac{2z^{101}}{101(1-z^2)}.
$$
The difference $2r/(1+r)-\log(1+r)$ is positive and negative at the respective endpoints, and $4r/(1+r)^2$ decreases there. The constant here belongs to an upper bound, not a claim of optimality.
