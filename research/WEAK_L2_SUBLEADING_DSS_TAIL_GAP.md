# Weak-L2 subleading-tail gap after a stationary r^-1 DSS background

**Date:** 2026-12-05

**Status:** conditional asymptotic theorem for exact smooth unforced DSS profiles. It is not a profile-existence or blow-up theorem.

## 1. Setting and hypotheses

Let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) be smooth, globally divergence-free, and solve
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla W+W)+\nabla q=0,
\qquad \nu>0,
\]
with exact discrete orthogonal closure
\[
W(s+P,y)=QW(s,Q^{-1}y),
\qquad P>0,\quad Q\in O(3).
\]

Assume a stationary, divergence-free, \(Q\)-equivariant leading field
\[
a(y)=|y|^{-1}A(\widehat y),\qquad
a(Qy)=Qa(y),\qquad
y\cdot\nabla a+a=0.
\]
Assume \(a\) is smooth on punctured space and has zero flux through every sphere. The latter follows, for a smooth angular coefficient, from the homogeneous divergence-free identity
\[
A_r+\operatorname{div}_{S^2}A_T=0
\]
and integration over \(S^2\).

Set \(U=W-a\). Then \(U\) is divergence-free and inherits the same DSS closure. Let \(M:(r_0,\infty)\to(0,\infty)\) be measurable and slowly varying. For \(1<\beta<3\), define
\[
U_R(s,z):=\frac{R^\beta}{M(R)}U(s,Rz).
\]
Assume the full-scale weak limit
\[
U_R\rightharpoonup V
\quad\hbox{in }L^2((0,P)\times K)
\tag{H}
\]
for every compact annulus \(K\Subset\mathbb R^3\setminus\{0\}\), as \(R\to\infty\).

The limit \(V\) is divergence-free and inherits the orthogonal period closure. It is homogeneous of degree \(-\beta\): for fixed \(\lambda>0\),
\[
U_{\lambda R}(s,z)
=\lambda^\beta\frac{M(R)}{M(\lambda R)}U_R(s,\lambda z),
\]
and slow variation plus the full-scale weak limit imply
\[
V(s,z)=\lambda^\beta V(s,\lambda z).
\]

**Scale-coherence warning.** A weak limit along one arbitrary sequence \(R_j\) need not be homogeneous. A subsequential statement requires the same weak limit along \(\lambda R_j\) for every fixed \(\lambda>0\), or an independent proof of homogeneity.

## 2. Exact equation after subtracting the leading field

Because \(a\) is stationary and \(y\cdot\nabla a+a=0\), subtracting its drift from the profile equation gives
\[
\begin{aligned}
\partial_sU+\frac12(y\cdot\nabla U+U)
-\nu\Delta U-\nu\Delta a
+\operatorname{div}(a\otimes a)
+\operatorname{div}(a\otimes U+U\otimes a)\\
+\operatorname{div}(U\otimes U)+\nabla q=0.
\end{aligned}
\tag{1}
\]

Use \(a(Rz)=R^{-1}a(z)\) and \(U(s,Rz)=M(R)R^{-\beta}U_R(s,z)\). Define
\[
q_R(s,z):=\frac{R^{\beta-1}}{M(R)}q(s,Rz).
\]
Equation (1) becomes
\[
\begin{aligned}
\partial_sU_R+\frac12(z\cdot\nabla U_R+U_R)
-\nu R^{-2}\Delta U_R
-\nu\frac{R^{\beta-3}}{M(R)}\Delta a\\
+\frac{R^{\beta-3}}{M(R)}\operatorname{div}(a\otimes a)
+R^{-2}\operatorname{div}(a\otimes U_R+U_R\otimes a)\\
+M(R)R^{-1-\beta}\operatorname{div}(U_R\otimes U_R)
+\nabla q_R=0.
\end{aligned}
\tag{2}
\]

All coefficient fields involving only \(a\) are smooth and bounded on each compact annulus. Potter bounds for \(M\) and \(1/M\) show
\[
\frac{R^{\beta-3}}{M(R)}\to0,
\qquad
M(R)R^{-1-\beta}\to0
\qquad(1<\beta<3).
\]
For example, choose the Potter exponent \((3-\beta)/2\) for \(1/M\), and \((1+\beta)/2\) for \(M\).

## 3. Weak passage to the limiting profile equation

Weak convergence in (H) supplies a uniform local space-time \(L^2\) bound for \(U_R\). Test (2) against \(\eta(s)\Phi(z)\), where \(\eta\in C_c^\infty(0,P)\), \(\Phi\in C_c^\infty(K;\mathbb R^3)\), and \(\operatorname{div}\Phi=0\).

The pressure term vanishes exactly. The diffusion of \(U_R\) and the cross-convection terms with \(a\) are \(O(R^{-2})\) after testing. The leading-background diffusion and self-convection vanish with coefficient \(R^{\beta-3}/M(R)\). Finally,
\[
\left|\left\langle
M(R)R^{-1-\beta}U_R\otimes U_R,\eta\nabla\Phi
\right\rangle\right|
\le C M(R)R^{-1-\beta}\|U_R\|_{L^2((0,P)\times K)}^2
\longrightarrow0.
\]
No convergence of \(U_R\otimes U_R\) is needed.

The linear terms pass to the weak limit. Taking \(\Phi=\nabla\times\Psi\) yields
\[
\nabla\times\left(
\partial_sV+\frac12(z\cdot\nabla V+V)
\right)=0.
\tag{3}
\]
This argument uses neither a pointwise expansion of \(U\), a differentiated tail expansion, nor a pointwise pressure-gradient bound.

## 4. Distributional DSS monodromy eliminates the curl

Let \(\Omega=\nabla\times V\), a vector-valued distribution. Since \(V\) is homogeneous of degree \(-\beta\), (3) gives
\[
\partial_s\Omega+\frac{1-\beta}{2}\Omega=0,
\qquad
\Omega(s+P)=e^{(\beta-1)P/2}\Omega(s).
\tag{4}
\]
The inherited DSS closure independently gives
\[
\Omega(s+P,z)=\det(Q)Q\Omega(s,Q^{-1}z).
\tag{5}
\]
Thus the orthogonal action \(T_Q\Omega:=\det(Q)Q\Omega(Q^{-1}\cdot)\) satisfies
\[
T_Q\Omega=e^{(\beta-1)P/2}\Omega.
\]

Because \(\beta>1\), the multiplier is strictly greater than one. Iterating \(T_Q\) makes every nonzero distributional pairing grow exponentially. But \(Q^n\) remains in compact \(O(3)\), so the rotated compactly supported test fields remain bounded in every \(C^m\) seminorm on the same annulus. A distribution is bounded on such a family. Therefore every pairing vanishes:
\[
\boxed{\nabla\times V=0.}
\tag{6}
\]
This distributional argument does not assume that \(\Omega\) belongs to \(L^2\).

## 5. Harmonic-gradient classification and zero flux

Since \(V\) is curl-free and divergence-free, \(\Delta V=0\) distributionally on punctured space. Weyl's lemma makes \(V\) smooth there, and simple connectedness gives \(V=\nabla h\) for a harmonic potential homogeneous of degree \(1-\beta\in(-2,0)\).

Writing \(h(r,\theta)=r^k b(\theta)\), \(k=1-\beta\), gives
\[
\Delta_{S^2}b+k(k+1)b=0.
\]
The spherical-harmonic spectrum implies \(k=\ell\) or \(k=-\ell-1\). Since \(1-\beta<0\), only
\[
\beta=\ell+2,\qquad \ell=0,1,2,\ldots
\]
is possible. In the interval \(1<\beta<3\), the sole candidate is \(\beta=2\), the radial monopole
\[
V(z)=-c|z|^{-2}\widehat z.
\]

The field \(U=W-a\) has zero flux through every sphere: \(W\) is globally smooth and divergence-free, and \(a\) has zero flux by hypothesis. Surface traces need not pass under weak \(L^2\) convergence, so use radial-shell tests. For every \(\eta\in C_c^\infty(0,P)\) and \(\chi\in C_c^\infty((0,\infty))\),
\[
\int_0^P\eta(s)\int_0^\infty\chi(r)r^2
\int_{S^2}U_R(s,r\theta)\cdot\theta\,d\theta\,dr\,ds=0.
\]
This is a bounded linear functional on space-time annular \(L^2\), hence the same identity holds for \(V\). Since \(V\) is smooth and divergence-free, its spherical flux is constant in \(r\); the shell identity for every \(\eta\) forces that constant to be zero for almost every \(s\). The monopole has unit-sphere flux \(-4\pi c\), so \(c=0\).

Therefore
\[
\boxed{
V\equiv0\qquad\text{for every }1<\beta<3.
}
\tag{7}
\]

**Weak-L2 subleading-tail gap.** After subtracting a stationary, divergence-free, zero-flux \(r^{-1}\) background, no nonzero full-scale homogeneous weak annular \(L^2\) limit can occur at any exponent strictly between \(1\) and \(3\).

## 6. Approximate-profile residual condition

If (1) has residual \(\mathcal R\), define
\[
\mathcal R_R(s,z):=\frac{R^\beta}{M(R)}\mathcal R(s,Rz).
\]
It suffices that \(\nabla_z\times\mathcal R_R\to0\) in distributions on compact annuli. A sufficient \(L^p\) condition is
\[
\frac{R^{\beta-3/p}}{M(R)}
\|\mathcal R\|_{L^p((0,P)\times RK)}\to0,
\]
because this is exactly \(\|\mathcal R_R\|_{L^p((0,P)\times K)}\). Gradient residuals are invisible to the divergence-free curl tests.

## 7. Consequences for candidate-profile verification

After identifying a stationary leading field \(a\), a computer-assisted profile audit can use:

1. Annular \(L^2\) bounds for \(R^\beta U(s,Rz)/M(R)\).
2. Certified weak convergence against a dense family of space-time test fields.
3. Full-scale convergence or scale coherence, so the limit is homogeneous.
4. Exact DSS closure and the zero-flux identity for \(U\).
5. A vanishing normalized curl residual for approximate profiles.

A finite grid or a finite list of radii does not certify the limit \(R\to\infty\). A nonzero apparent intermediate coefficient may instead indicate finite-radius effects, a nonuniform tail, a non-power correction, or failure of one of the exact-profile hypotheses.

## 8. Scope and limitations

- The theorem assumes an exact smooth unforced DSS profile and an exact stationary homogeneous leading field \(a\).
- It assumes a full-scale weak \(L^2\) annular limit; boundedness alone gives subsequential limits but does not make them homogeneous.
- It does not address \(\beta=1\), the resonant \(\beta=3\) balance, or corrections with \(\beta>3\).
- For slowly varying \(M\), the \(\beta=3\) leading-background coefficient depends on \(1/M(R)\); the pure-power \(r^{-3}\) resonance corresponds to \(M\equiv1\).
- It does not construct the profile, verify the missing numerical certificate, establish smooth finite-energy matching, or prove finite-time blow-up.

**Research value:** this removes the uniform two-term velocity expansion from the subleading-tail gap theorem. It also removes differentiated asymptotics and pointwise pressure estimates, replacing them with annular weak \(L^2\) control, scale coherence, and a certified residual condition.
