# Supports and signed generators

Use the preparation from p. 1. Write $v_P=C_P|0^n\rangle$. The intersection test underlying both constructions is
$$
  PQ=-QP \quad\Longrightarrow\quad
  \operatorname{Re}\langle v_P,v_Q\rangle=0,                       \tag{2}
$$
since $PQ$ is then skew-Hermitian. Discard $p_P=0$ and multiply each remaining vector by a sign to have positive coefficient $p_P$ at the origin. Indeed $C_P$ is Hermitian. This does not change (2).

The following is the stabilizer expansion (compare [Dehaene and De Moor, Thm. 5](https://arxiv.org/abs/quant-ph/0304125v1)); we include a derivation. For fixed $P$ write $C=C_P$ and
$$
 G_{P,t}=C Z_t C,\qquad G_{P,t}|x\rangle
   =i^{c_t}(-1)^{z_t\cdot x}|x+b_t\rangle,
$$
using (1) and $C^2=I$. Here $x,b_t,z_t\in V=\mathbb F_2^n$ and $c_t\in\mathbb Z/4$. These signed generators fix $v_P$. Let $B_P$ have columns $b_t$ and $E_P=\operatorname{im} B_P$. The matrix $B_P$ is **symmetric**: the commutation sign of $G_{P,t}$ with $Z_s$ has exponent $(b_t)_s$. Conjugating by $C$ gives the sign of $Z_t$ with $G_{P,s}$, with exponent $(b_s)_t$.

The support of $v_P$ contains $E_P$ with constant modulus $p_P$, since generator products translate zero to every element there. Conversely, if $B_P u=0$, the product $C Z^u C$ is diagonal and its sign is positive since the origin occurs. Its $Z$-label therefore annihilates the entire support. These labels form a subspace of dimension $\dim\ker B_P$ by injectivity of conjugation. Their common annihilator has dimension $\operatorname{rank} B_P$, so equals $E_P$. Consequently
$$
 r_P=\dim E_P,\qquad p_P=2^{-r_P/2}.
$$
In particular unit bias means support only at zero. No independence assumption on the original list of Pauli labels is needed.
