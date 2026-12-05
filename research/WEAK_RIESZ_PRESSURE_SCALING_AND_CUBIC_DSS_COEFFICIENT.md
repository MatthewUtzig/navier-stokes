# Weak Riesz-pressure scaling and the cubic DSS coefficient

**Date:** 2026-12-05  
**Status:** Conditional theorem for exact smooth unforced DSS profiles; no profile existence or blow-up conclusion.  
**Purpose:** Derive the pressure far-field limit and the first \(r^{-3}\) velocity correction from a uniform velocity tail, without differentiated asymptotics or pointwise pressure-gradient bounds.

## 1. Setup and statement

Let \(W\) be a smooth divergence-free solution of the unforced backward similarity-profile equation
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\nu\Delta W
\]
on \(\mathbb R\times\mathbb R^3\), with exact DSS equivariance
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad P>0,\quad Q\in O(3).
\]

Assume the stationary leading tail
\[
W(s,r\theta)=r^{-1}A(\theta)+o(r^{-1})
\]
uniformly for \(s\in[0,P]\) and \(\theta\in S^2\). Set
\[
a(y)=|y|^{-1}A(\widehat y).
\]
Assume \(a\) is divergence-free and \(Q\)-equivariant. These properties are supplied by the weak-annular leading-tail selection result.

Use the canonical whole-space pressure
\[
q=\mathcal R_i\mathcal R_j(W_iW_j),
\]
where \(\mathcal R_i\mathcal R_j\) has Fourier multiplier
\[
-\frac{\xi_i\xi_j}{|\xi|^2}.
\]
This solves
\[
-\Delta q=\partial_i\partial_j(W_iW_j).
\]
Since \(W=O(|y|^{-1})\), \(W\otimes W\in L^2(\mathbb R^3)\), so the canonical pressure is the \(L^2\) Riesz-transform representative (the irrelevant additive constant is fixed).

Define
\[
Q_A=\mathcal R_i\mathcal R_j(a_i a_j)
\]
as a homogeneous distribution, with the pairing on annuli specified below.

## 2. Weak pressure scaling lemma

For \(R\to\infty\), define
\[
T_R(s,z)=R^2(W\otimes W)(s,Rz),\qquad
q_R(s,z)=R^2q(s,Rz).
\]
Scale invariance of the double Riesz transform gives
\[
q_R=\mathcal R_i\mathcal R_j(T_{R,ij}).
\]
The uniform velocity tail implies
\[
T_R(s,z)\longrightarrow T_\infty(z)
=|z|^{-2}A(\widehat z)\otimes A(\widehat z)
\]
uniformly on every compact annulus, uniformly in \(s\in[0,P]\).

The required global controls are also uniform in \(R\) and \(s\):
\[
|T_R(z)|\le C|z|^{-2}\quad (R|z|\ge R_0),
\]
and the physical core contributes only
\[
\int_{|z|<R_0/R}|T_R(z)|\,dz=O(R^{-1}).
\]
In particular,
\[
\int_{|z|<\varepsilon}|T_R(z)|\,dz
\le C\varepsilon+O(R^{-1}).
\]

Let \(\varphi\in C_c^\infty(K)\), where \(K\Subset\mathbb R^3\setminus\{0\}\). The adjoint test
\(\Psi_{ij}=\mathcal R_i\mathcal R_j\varphi\) is smooth and bounded near the origin, and satisfies
\[
|\Psi_{ij}(z)|\le C_\varphi |z|^{-3}
\]
for large \(|z|\). Therefore
\[
\langle q_R,\varphi\rangle
=\langle T_{R,ij},\mathcal R_i\mathcal R_j\varphi\rangle
\longrightarrow
\langle T_{\infty,ij},\mathcal R_i\mathcal R_j\varphi\rangle
=\langle Q_A,\varphi\rangle.
\]
Indeed, split the pairing into \(|z|<\varepsilon\), a fixed annulus, and \(|z|>M\). The first part is \(O(\varepsilon)+O(R^{-1})\), the middle part converges uniformly, and the tail is \(O(M^{-2})\) because \(|T_R||\Psi|=O(|z|^{-5})\).

Thus
\[
\boxed{R^2q(s,R\cdot)\longrightarrow Q_A}
\]
in distributions on compact annuli, uniformly in similarity time. The limit is stationary, homogeneous of degree \(-2\), and \(Q\)-invariant. No derivative-tail estimate for \(W\) and no pointwise bound on \(\nabla q\) are used.

## 3. Pressure dipole selected by the velocity tail

Write the degree-\(-2\) pressure limit as
\[
Q_A(r\theta)=r^{-2}\mathcal Q_A(\theta),
\]
and let its degree-one spherical-harmonic component be
\[
r^{-2}b_A\cdot\theta.
\]

Choose a smooth radial cutoff \(\chi\) with \(\chi=1\) near zero and \(\chi=0\) for large radius, and put
\[
\phi_k(z)=z_k\chi(|z|).
\]
The pressure equation and two integrations by parts give
\[
\langle Q_A,-\Delta\phi_k\rangle
=\langle T_{\infty,ij},\partial_i\partial_j\phi_k\rangle.
\]
The left side isolates the degree-one pressure mode and equals \(4\pi(b_A)_k\).

For the right side, use
\[
\partial_i\partial_j(z_k\chi)
=\delta_{ik}\chi'\theta_j+\delta_{jk}\chi'\theta_i
+z_k\left(\chi''\theta_i\theta_j
+\frac{\chi'}{r}(\delta_{ij}-\theta_i\theta_j)\right).
\]
Since \(T_\infty=r^{-2}A\otimes A\), the radial integrals are
\[
\int_0^\infty\chi'(r)\,dr=-1,\qquad
\int_0^\infty r\chi''(r)\,dr=1.
\]
Writing \(A=A_r\theta+A_T\), the result is
\[
\langle T_{\infty,ij},\partial_i\partial_j\phi_k\rangle
=-\int_{S^2}\left(2A_r A_{T,k}+\theta_k|A|^2\right)d\theta.
\]
Consequently the global pressure dipole is selected by the leading velocity tail:
\[
\boxed{
b_A=-\frac1{4\pi}\int_{S^2}
\left(2A_rA_T+\theta|A|^2\right)d\theta.
}
\]
This cutoff-Hessian identity uses \(W\otimes W\), not derivatives of \(W\). It also shows that the pressure dipole is independent of similarity time. The homogeneous pressure limit has degree \(-2\), so there is no \(r^{-1}\) pressure monopole.

## 4. Weak-annular cubic-order equation

Now assume the uniform cubic expansion
\[
W(s,r\theta)=r^{-1}A(\theta)+r^{-3}C(s,\theta)+o(r^{-3})
\]
on \(s\in[0,P]\) and \(S^2\). Define
\[
U=W-a,\qquad U_R(s,z)=R^3U(s,Rz).
\]
Then
\[
U_R\longrightarrow V(s,z)=|z|^{-3}C(s,\widehat z)
\]
uniformly on compact annuli.

The profile equation in divergence form is
\[
\partial_s W+\frac12(y\cdot\nabla W+W)
+\nabla\cdot(W\otimes W)+\nabla q-\nu\Delta W=0.
\]
Subtract \(a\), rescale by \(R^3\), and use the pressure scaling lemma. The diffusion of \(U\), the cross-convection terms \(a\otimes U+U\otimes a\), and \(U\otimes U\) vanish with factors \(R^{-2}\), \(R^{-2}\), and \(R^{-4}\), respectively. The leading self-convection and diffusion of \(a\) survive.

The limit equation on every compact annulus is
\[
\partial_s V+\frac12(z\cdot\nabla V+V)
+\nabla\cdot(a\otimes a)+\nabla Q_A-\nu\Delta a=0.
\]
Set
\[
G_A=\nabla\cdot(a\otimes a)+\nabla Q_A-\nu\Delta a.
\]
The pressure Poisson equation implies \(\nabla\cdot G_A=0\). The field \(G_A\) is stationary, homogeneous of degree \(-3\), and \(Q\)-equivariant.

## 5. DSS eliminates the cubic homogeneous mode

Since \(V\) is homogeneous of degree \(-3\),
\[
\frac12(z\cdot\nabla V+V)=-V.
\]
Thus the cubic limit equation is
\[
\partial_s V-V+G_A=0.
\]
Its general solution is
\[
V(s,z)=G_A(z)+e^sH(z).
\]
The rescaled DSS relation is
\[
V(s+P,z)=QV(s,Q^{-1}z).
\]
Because \(G_A\) has the same \(Q\)-equivariance, the difference \(V-G_A\) must preserve its annular \(L^2\) norm over one DSS period. The ODE multiplies that norm by \(e^P\). Hence \(H=0\), and
\[
\boxed{
V=G_A,\qquad
C(\theta)=|z|^3G_A(z)\ \text{for }|z|=1.
}
\]
In particular, the cubic coefficient is stationary and is determined by the leading angular tail through the viscous term and the globally selected pressure \(Q_A\).

## 6. Relation to existing work and limitations

- \`PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md\` supplies stationarity and equivariance of the critical \(r^{-1}\) leading tail.
- \`WEAK_ANNULAR_SUBLEADING_TAIL_GAP.md\` excludes nonzero pure-power corrections with \(1<\beta<3\).
- Existing cubic coefficient and pressure-dipole calculations use differentiated far-field expansions or pointwise pressure/derivative bounds. The present argument replaces those with uniform velocity asymptotics, the canonical \(L^2\) Riesz pressure, and weak annular convergence.
- The pressure dipole formula is a global matching condition: its harmonic degree-one component is selected by the whole-space Riesz transform, not by the local angular Poisson equation alone.
- The theorem is conditional on the uniform leading and cubic velocity expansions. It does not prove those expansions exist, construct a DSS profile, or establish finite-time blow-up.
- The pressure scaling argument uses the canonical whole-space \(L^2\) pressure gauge. Other harmonic pressure additions are excluded by this normalization and smooth whole-space setting.

**Research consequence:** if an exact smooth DSS profile has a uniform \(r^{-1}A+r^{-3}C+o(r^{-3})\) tail, its cubic coefficient cannot be an arbitrary periodic angular mode. It must be the stationary coefficient \(G_A\) fixed by the leading tail and its global pressure dipole.

## 7. Radial mass correction determined by the leading tail

Let \(\mathcal Q_A(\theta)\) denote the angular pressure coefficient:
\[
Q_A(r\theta)=r^{-2}\mathcal Q_A(\theta).
\]
Since \(C(\theta)=G_A(\theta)\) on the unit sphere, the quadratic radial-mass coefficient
\[
c_2=\int_{S^2}A(\theta)\cdot C(\theta)\,d\theta
\]
is determined entirely by \(A\). Integration by parts on the sphere gives
\[
\boxed{
c_2
=\nu\int_{S^2}|\nabla_{S^2}A|^2\,d\theta
-\int_{S^2}
\left(\frac12|A|^2+\mathcal Q_A\right)A_r\,d\theta.
}
\]
Here the convection contribution is
\(\int A\cdot (A\cdot\nabla)A=-\frac12\int A_r|A|^2\), the pressure contribution is
\(\int A\cdot\nabla(r^{-2}\mathcal Q_A)=-\int\mathcal Q_A A_r\), and the viscous contribution is
\(\nu\int|\nabla_{S^2}A|^2\).

This is a tail-level coefficient identity, not a universal sign condition: the sign depends on the angular profile. It provides a direct consistency check for any candidate leading tail and its globally selected pressure.
