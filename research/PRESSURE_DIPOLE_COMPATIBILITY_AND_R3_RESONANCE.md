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

If \(W(s+P,y)=R W(s,R^{-1}y)\), then \(h(s+P,y)=h(s,R^{-1}y)\), and a change of variables gives \(M(s+P)=R M(s)\). The global pressure dipole therefore has exactly the twist needed in Section 7. Under only the radial moment hypothesis it can be time-dependent; under the stronger differentiated O(r^-2) tail hypothesis and boundary identity (12) below, it is determined by A and is constant when A is.

The preceding formula can be sharpened under the same differentiated tail hypothesis. Suppose
\[
W(s,y)=a(y)+R(s,y),\qquad a=r^{-1}A(\theta),
\]
with
\[
|\nabla^j R(s,y)|\le C r^{-2-j},\qquad j=0,1,2,
\]
uniformly in \(s\). Since \(\nabla\cdot W=0\),
\[
h=\nabla\cdot((W\cdot\nabla)W)
=\partial_i\partial_j(W_iW_j).
\]
For each \(k\), two integrations by parts on \(B_R\) give
\[
\int_{B_R} y_k h\,dy
=\int_{\partial B_R}y_k n_i\partial_j(W_iW_j)\,dS
-\int_{\partial B_R}n_jW_kW_j\,dS. \tag{11}
\]
The remainder bounds make the error in these boundary integrals \(O(R^{-1})\). Their limit therefore depends only on \(a\):
\[
M_k=\int_{S^2}\big(\theta_k B_r-A_kA_r\big)\,d\theta,
\]
where \(B_r\) is the radial component of \(r^3(a\cdot\nabla)a\). In spherical components,
\[
B_r=-A_r^2+A_T\cdot\nabla_{S^2}A_r-|A_T|^2.
\]
Using
\[
\operatorname{div}_{S^2}(\theta_kA_T)
=A_{T,k}-\theta_kA_r
\]
and integrating by parts on the sphere yields the explicit identity
\[
\boxed{
M=-\int_{S^2}\left(\theta\,|A|^2+2A_rA_T\right)\,d\theta.
} \tag{12}
\]
Consequently, under this stronger tail hypothesis the degree-one pressure coefficient is determined by the leading angular field:
\[
\boxed{
c=-\frac1{4\pi}\int_{S^2}
\left(\theta\,|A|^2+2A_rA_T\right)\,d\theta,
\qquad Q_1(\theta)=c\cdot\theta.
} \tag{13}
\]
In particular, if \(A\) is independent of similarity time, then \(c\) is also independent of similarity time. Without the differentiated \(O(r^{-2})\) remainder, the global moment may depend on the full profile and need not be determined by \(A\) alone. The paper's bare \(O(r^{-1})\) decay bound does not supply this stronger hypothesis.

### Exact nonzero-dipole tail check

Let \(\mu=\theta_3\), \(P_2(\mu)=(3\mu^2-1)/2\), and
\[
Y(\mu)=\mu+P_2(\mu),\qquad
A_r=2\mu+6P_2(\mu)=9\mu^2+2\mu-3,\qquad
A_T=\nabla_{S^2}Y.
\]
Then \(A_r+\operatorname{div}_{S^2}A_T=0\). This angular field has a smooth divergence-free global extension with the same exterior tail: set
\[
V=\sin\theta(1+3\mu)e_\phi
=(1+3z/r)(-y/r,x/r,0)
\]
and \(W=\nabla\times(\chi(r)V)\), where \(\chi\) is smooth, zero near the origin, and one for \(r\ge2\). Then \(W\) is smooth and divergence-free and equals \(a=r^{-1}A\) for \(r\ge2\).

Direct spherical differentiation gives
\[
H_A(\mu)=2(108\mu^4+45\mu^3-86\mu^2-27\mu+8),
\]
whose Legendre coefficients through degree four are
\[
\left(\frac{28}{15},\,0,\,\frac{184}{21},\,36,\,\frac{1728}{35}\right).
\]
Thus the degree-one source obstruction vanishes, but the global pressure dipole need not vanish. Formula (12) gives
\[
M_z=-2\pi\int_{-1}^{1}
\left[\mu\left(A_r^2+(1-\mu^2)(1+3\mu)^2\right)
+2A_r(1-\mu^2)(1+3\mu)\right]\,d\mu
=-16\pi,
\]
so \(c_z=-4\) and \(Q_1=-4\mu\). The non-resonant angular solution is
\[
Q_\perp=-\frac{14}{15}+\frac{46}{21}P_2
+\frac{18}{5}P_3+\frac{96}{35}P_4.
\]
This is an exact pressure-matching example, not a solution of the profile PDE and not a finite-energy velocity field. It demonstrates why the degree-one source compatibility condition must not be confused with setting the degree-one pressure coefficient to zero.

The identity and example are covered by the companion exact-rational regression script check_pressure_dipole_boundary_moment.py. They still do not prove that the Alpöge–Buckmaster profile satisfies the differentiated tail hypothesis or that such a profile exists.

### Exact Fourier-mode regression for the bounded coefficient solver

For a real Fourier mode
\[
F(s)=a\cos(\omega s)+b\sin(\omega s),
\]
the unique bounded periodic solution of \((\partial_s-1)C=F\) is
\[
C(s)=c\cos(\omega s)+d\sin(\omega s),
\quad
c=\frac{-a-\omega b}{1+\omega^2},
\quad
d=\frac{\omega a-b}{1+\omega^2}.
\]
Indeed, matching cosine and sine coefficients in \(C'-C=F\) gives
\(\omega d-c=a\) and \(-\omega c-d=b\). The denominator is strictly
positive for real \(\omega\), so no periodic resonance occurs at this
linear drift eigenvalue. The homogeneous solution is \(e^sD\), which is
unbounded unless \(D=0\); this gives uniqueness among bounded periodic
solutions. The companion script
check_twisted_periodic_coefficient.py checks these identities exactly
over rational test data. Finite Fourier sums follow by linearity; the
integral formula (8) supplies the bounded solution for general bounded
periodic forcing. This validates the coefficient ODE only, not existence
of the underlying Navier–Stokes profile.
