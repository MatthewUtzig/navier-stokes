# Degree-one pressure compatibility and the resonant r^-3 profile coefficient

**Date:** 2026-12-05
**Status:** exact angular identity and conditional coefficient calculation
**Scope:** unforced 3D Navier–Stokes similarity profiles; this is not a profile-existence or blow-up theorem.

## 1. Leading homogeneous field and pressure equation

Let
\[
a(y)=r^{-1}A(\theta),\qquad
A=A_r\theta+A_T,\qquad \theta=y/r,
\]
where \(A_T\cdot\theta=0\). The divergence formula gives
\[
\nabla\cdot a=r^{-2}\big(A_r+\operatorname{div}_{S^2}A_T\big),
\]
so incompressibility is exactly
\[
A_r+\operatorname{div}_{S^2}A_T=0. \tag{1}
\]

Set \(b=(a\cdot\nabla)a=r^{-3}B(\theta)\) and
\[
H_A(\theta)=r^4\nabla\cdot b.
\]
For \(q=r^{-2}Q(\theta)\), the scalar polar Laplacian gives
\[
\Delta q=r^{-4}(\Delta_{S^2}+2)Q.
\]
Taking the divergence of the profile equation yields \(\Delta q=-\nabla\cdot b\), hence
\[
(\Delta_{S^2}+2)Q=-H_A. \tag{2}
\]

The operator \(\Delta_{S^2}+2\) has kernel exactly the degree-one spherical harmonics \(\operatorname{span}\{\theta_1,\theta_2,\theta_3\}\). Thus (2) is solvable only if the degree-one projection of \(H_A\) vanishes.

## 2. Automatic cancellation of the degree-one obstruction

Write \(B=B_r\theta+B_T\). The divergence formula for a degree-\(-3\) vector field gives
\[
H_A=-B_r+\operatorname{div}_{S^2}B_T.
\]
For each Cartesian coordinate \(\theta_k\), integration by parts on \(S^2\) gives
\[
\begin{aligned}
\int_{S^2}\theta_k H_A
&=-\int_{S^2}\big(\theta_kB_r+B_T\cdot\nabla_{S^2}\theta_k\big)\\
&=-\int_{S^2}B_k.
\end{aligned} \tag{3}
\]
Here \(\nabla_{S^2}\theta_k=e_k-\theta_k\theta\).

The Cartesian component of the convective coefficient is
\[
B_k=-A_rA_k+A_T\cdot\nabla_{S^2}A_k.
\]
Using (1) once more,
\[
\begin{aligned}
\int_{S^2}B_k
&=-\int_{S^2}A_rA_k
  -\int_{S^2}A_k\operatorname{div}_{S^2}A_T\\
&=-\int_{S^2}A_rA_k+\int_{S^2}A_kA_r=0.
\end{aligned}
\]
Consequently,
\[
\boxed{\int_{S^2}\theta H_A(\theta)\,d\theta=0.} \tag{4}
\]

This proves that the degree-one compatibility condition for (2) is automatic for every smooth divergence-free homogeneous degree-\(-1\) leading field. It is not an additional obstruction on \(A\).

## 3. Pressure normalization and logarithms

For spherical harmonic degree \(\ell\ne1\), equation (2) determines
\[
Q_\ell=\frac{(H_A)_\ell}{\ell(\ell+1)-2}.
\]
The degree-one component \(Q_1\) is not fixed by the exterior angular Poisson equation: it is a harmonic dipole term. Its value must be determined by the global pressure representation and any imposed symmetries; it must not be silently set to zero as a mere additive pressure constant.

If the source had a nonzero degree-one component \(h_1\), a logarithmic pressure term could compensate for it because
\[
\Delta\big(r^{-2}\log r\,Y_1(\theta)\big)
=-3r^{-4}Y_1(\theta).
\]
But (4) gives \(h_1=0\). Thus no degree-one logarithmic pressure correction is required at this order. This does not rule out logarithms generated at other orders or by weaker asymptotic hypotheses.

## 4. Divergence closure of the r^-3 forcing

Define
\[
F_A=-\nabla(r^{-2}Q)+\Delta a-b.
\]
It is homogeneous of degree \(-3\). Equation (2), equivalently \(\Delta q=-\nabla\cdot b\), and \(\nabla\cdot a=0\) imply
\[
\nabla\cdot F_A=-\Delta q+\Delta(\nabla\cdot a)-\nabla\cdot b=0. \tag{5}
\]
Thus, if \(F_A=r^{-3}\mathcal F_A(\theta)\), its angular coefficient satisfies the correct degree-\(-3\) constraint
\[
-\mathcal F_{A,r}+\operatorname{div}_{S^2}\mathcal F_{A,T}=0. \tag{6}
\]
This is precisely the constraint required of the degree-\(-3\) velocity coefficient; it is not the degree-\(-1\) constraint in (1).

Assume the differentiated far-field expansion
\[
W=r^{-1}A(\theta)+r^{-3}C(s,\theta)+o(r^{-3}),
\quad q=r^{-2}Q(\theta)+o(r^{-2}),
\]
with all remainders controlled strongly enough to match the \(r^{-3}\) terms. The similarity equation then gives
\[
(\partial_s-1)C=F_A. \tag{7}
\]
If \(F_A\) is independent of \(s\), the general solution is
\[
C(s)=-F_A+e^sD.
\]
A discrete twisted-periodicity condition whose spatial action is an \(L^2(S^2)\)-isometry forces \(D=0\), since \(e^P\|D\|_2=\|D\|_2\) for period \(P>0\). Therefore the formal coefficient is \(C=-F_A\), and (5) guarantees its divergence constraint.

A velocity correction \(r^{-3}\log r\,D(s,\theta)\) has logarithmic coefficient \((\partial_s-1)D\) under the linear similarity drift. In the absence of a logarithmic forcing, twisted periodicity again forces \(D=0\). This excludes a log-velocity term at this order under the stated expansion assumptions; it is not a statement about the full asymptotic series.

## 5. Exact worked regression example

Take
\[
A(\theta)=(\theta_2,-\theta_1,0),\qquad
a(x,y,z)=\left(\frac{y}{r^2},-\frac{x}{r^2},0\right).
\]
This is smooth on \(S^2\), tangential, divergence-free, and homogeneous of degree \(-1\). Direct differentiation gives
\[
b=(a\cdot\nabla)a=\left(-\frac{x}{r^4},-\frac{y}{r^4},0\right),
\quad
\nabla\cdot b=\frac{2(x^2+y^2-z^2)}{r^6}.
\]
The pressure
\[
q=-\frac{z^2}{r^4},\qquad Q=-\theta_3^2
\]
satisfies
\[
\Delta q=-\frac{2(x^2+y^2-z^2)}{r^6}=-\nabla\cdot b.
\]
In angular harmonics,
\[
H_A=2(1-2\theta_3^2)
=\frac23-\frac83P_2(\theta_3),\qquad
Q=-\frac13-\frac23P_2(\theta_3),
\]
so the pressure source has only degrees zero and two, with no degree-one component. The scalar polar Laplacian gives \(\Delta a=(-2y/r^4,2x/r^4,0)=-2a/r^2\), not zero. Including this term in \(F_A\) is necessary for the coefficient itself, while the pressure equation still guarantees \(\nabla\cdot F_A=0\). This gives an exact nontrivial check of the signs, radial powers, pressure equation, and divergence closure in (2)–(6).

## 6. Scope and remaining obligations

**Established:** the degree-one pressure-source cancellation (4), the pressure Poisson compatibility, the degree-\(-3\) divergence closure, and the conditional coefficient identities follow from exact spherical calculus and incompressibility.

**Not established:** that an actual Alpöge–Buckmaster profile has the assumed differentiated expansion; that its global pressure has a particular dipole coefficient; that the expansion can be differentiated termwise; or that the profile exists. The certificate and its interval-arithmetic verification remain separate obligations. These identities do not prove finite-time blow-up or global regularity.
## 7. General bounded twisted-periodic coefficient forcing

The local angular pressure equation determines \(Q_\ell\) for \(\ell\ne1\), but leaves the degree-one harmonic
\[
Q_1(s,\theta)=c(s)\cdot\theta
\]
undetermined. This term is not an additive pressure constant; it is fixed by global pressure matching. Even when the leading velocity coefficient \(A\) is independent of \(s\), the full profile hypotheses do not by themselves make \(c(s)\), and hence \(F_A(s)\), constant in \(s\).

The coefficient equation should therefore be solved for general bounded periodic forcing. If
\[
(\partial_s-1)C(s)=F(s)
\]
and \(F\) is bounded and \(P\)-periodic, define
\[
C(s)=-\int_0^\infty e^{-\tau}F(s+\tau)\,d\tau. \tag{8}
\]
Differentiating under the integral and integrating by parts in \(\tau\) gives
\[
C'(s)=F(s)+C(s),
\]
so (8) solves the coefficient equation. If the forcing is twisted-periodic,
\[
F(s+P,\theta)=R\,F(s,R^{-1}\theta),
\]
where \(R\) acts isometrically on \(S^2\), the integral in (8) inherits the same twisted periodicity.

This solution is unique among bounded twisted-periodic solutions: the difference of two solutions is \(e^sD(\theta)\), and twisted periodicity implies \(e^P\|D\|_{L^2(S^2)}=\|D\|_{L^2(S^2)}\), hence \(D=0\). For constant forcing, (8) reduces to \(C=-F\). Thus the constant-forcing formula in Section 4 is a special case, not a consequence of \(A_s=0\) alone.

The same bounded-periodicity argument excludes a homogeneous logarithmic velocity coefficient \(D(s,\theta)\) satisfying \((\partial_s-1)D=0\). The pressure dipole may still require a separate global matching calculation; (8) only propagates its contribution through the \(r^{-3}\) velocity coefficient.
## 8. Global matching of the harmonic pressure dipole

The degree-one component left free by the local equation (2) is determined by the global pressure, not by a local angular gauge choice. Let
\[
h(s,y)=\nabla\cdot((W\cdot\nabla)W),\qquad \Delta q=-h,
\]
and define its degree-one radial coefficient by
\[
g(s,r)=\frac{3}{4\pi}\int_{S^2}\theta\,h(s,r,\theta)\,d\theta,
\qquad h_1(s,r,\theta)=g(s,r)\cdot\theta.
\]
Write \(q_1(s,r,\theta)=\phi(s,r)\cdot\theta\). The degree-one radial Poisson equation is
\[
\phi''+\frac2r\phi'-\frac2{r^2}\phi=-g.
\]
The solution regular at the origin and decaying at infinity is
\[
\phi(s,r)=\frac13\left[
r^{-2}\int_0^r\rho^3g(s,\rho)\,d\rho
+r\int_r^\infty g(s,\rho)\,d\rho
\right]. \tag{9}
\]

If \(g(s,r)=O(r^{-5})\) uniformly in \(s\), then the first moment converges and
\[
\phi(s,r)=\frac{c(s)}{r^2}+O(r^{-3}),\qquad
c(s)=\frac13\int_0^\infty\rho^3g(s,\rho)\,d\rho.
\]
Equivalently, using spherical truncations,
\[
M(s)=\lim_{R\to\infty}\int_{|y|<R}y\,h(s,y)\,dy,
\qquad c(s)=\frac{M(s)}{4\pi}. \tag{10}
\]
Thus the previously undetermined pressure coefficient is
\[
Q_1(s,\theta)=\frac{M(s)}{4\pi}\cdot\theta.
\]

A sufficient tail hypothesis for \(g=O(r^{-5})\) is a differentiated expansion \(W=a+R\), \(a=r^{-1}A\), with \(|\nabla^jR|\le C r^{-2-j}\) for \(j=0,1,2\). It gives \(h=r^{-4}H_A+O(r^{-5})\); the degree-one projection of \(H_A\) vanishes by (4). The stronger tail hypothesis is essential: the paper's bare \(O(r^{-1})\) decay bound alone does not imply convergence of the first moment in (10).

If \(W(s+P,y)=R W(s,R^{-1}y)\), then \(h(s+P,y)=h(s,R^{-1}y)\), and a change of variables gives \(M(s+P)=R M(s)\). The global pressure dipole therefore has exactly the twist needed in Section 7. It need not be constant in similarity time.

This identifies the missing global matching datum under an explicit tail expansion. It does not prove that the Alpöge–Buckmaster profile has that expansion, and it does not determine \(M(s)\) without the full profile.
