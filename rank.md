# Charging rank, not multiplicity

For Pauli labels define the **commuting rank** of a list as the maximum size of a linearly independent commuting sublist of unsigned binary labels. Include duplicates and the identity if desired. For $u\ge0$ an upper bound on this rank, and arbitrary costs $d_j\ge0$, the stronger statement behind (3) is
$$
 \sum_j d_j\,p_j^h\exp\!\left[b(1-1/p_j)\right]
 \le L_h(b)^{-u}\max_{C\ {\rm commuting}}\sum_{j\in C} d_j       \tag{4}
$$
for **every** state, $p_j$ its absolute expectations, using value zero at $p_j=0$. Here $h\ge2$ is integral and $0<b\le1$.

Indeed, on the current list, the entire argument through the choice of $U_i$ on p. 3 works unchanged with costs, since (1) and both averages use those costs. Drop zero-cost entries at the start. Remove identities at the start, charging their total cost. At each step:

1. Pick the guaranteed pivot $i$ at a maximizing state on the current list, possibly a different state at each step. Keep $U_i$, discarding the other entries.
2. Add this pivot to the previously selected pivots. From $U_i$ remove **all** entries whose binary labels belong to the span of the selected pivots. Charge the sum of their costs.

Every subsequent pivot commutes with all previous ones and is outside their span. Thus there are at most $\lfloor u\rfloor$ steps. At a step with removed cost $a$ the old maximum satisfies $F_{\rm old}\le L_h^{-1}(F_{\rm new}+a)$ since $f\le1$ on the full unit interval. A nonempty positive-cost list always has positive maximum by taking an eigenstate of one entry. All charged entries from all steps, including initial identities, lie in the **same** isotropic span, hence commute. Iterating the bound gives (4) because $L_h\le1$.

By separation as on p. 2 there is one distribution on commuting subsets with marginal probabilities $L_h(b)^u f(p_j)$. Thus a list of rank at most $u$ on which $p_j\ge 1/v$ admits a fractional cover of cost at most
$$
 v^h\exp(b(v-1)) L_h(b)^{-u}.                                  \tag{5}
$$
In particular the list size itself need not be bounded. Merely deleting one pivot need not decrease the commuting rank.

The same proof works with $h=1$, $L_1(b)=b$, since the relevant infimum is now $\inf_{0<s\le1}[s+b(1-s)]=b$. For example, taking $b=1/v$ gives the alternative polynomial bound $e v^{u+1}$ at bounded commuting rank.
