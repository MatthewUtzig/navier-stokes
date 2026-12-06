# NS-10-S1: Critical-norm absorption of localized Q4 swirl compression

**Date:** 2026-12-06
**Evidence:** R1, conditional analytic estimate; exact-rational algebra/exponent regression.
**Scope:** Axisymmetric unforced Navier–Stokes with swirl on \(\mathbb R^3\), lifted to \(\mathbb R^5\).
**Status:** This is not a profile-existence theorem, a regularity theorem for the full velocity, or a finite-time blow-up proof.

## Result

Let \(u=(u^r,u^\theta,u^z)\) be a smooth axisymmetric solution with viscosity \(\nu>0\). Set
\[
F=\frac{u^\theta}{r},\qquad q=\frac{\omega^\theta}{r}.
\]
Lift axisymmetric scalars to \(y=(y',z)\in\mathbb R^4\times\mathbb R\), \(r=|y'|\), and define
\[
U(y',z)=\left(\frac{u^r(r,z)}{r}y',u^z(r,z)\right).
\]
Assume the canonical decaying stream-function lift satisfies
\[
\phi=\frac{\psi}{r^2}=(-\Delta_5)^{-1}q,
\]
with no added harmonic component. Write \(C_H\) for the operator norm of
\(\nabla(-\Delta_5)^{-1}:L^{5/3}(\mathbb R^5)\to L^{5/2}(\mathbb R^5)\),
and \(S_5\) for the Sobolev constant
\[
\|g\|_{10/3}\le S_5\|\nabla g\|_2,\qquad g\in C_c^\infty(\mathbb R^5).
\]
For a smooth compactly supported axisymmetric cutoff \(\eta(t,y)\), put
\[
\begin{aligned}
Z_\eta&=\int_{\mathbb R^5}\eta^2F^4,\\
D_\eta&=\int_{\mathbb R^5}\eta^2F^2|\nabla F|^2,\\
B_\eta&=\int_{\mathbb R^5}F^4|\nabla\eta|^2,\\
K_\eta&=\int_{\mathbb R^5}F^4\big(\partial_t(\eta^2)+U\cdot\nabla(\eta^2)+\nu\Delta_5(\eta^2)\big),\\
Q(t)&=\|q(t)\|_{L^{5/3}(\mathbb R^5)}.
\end{aligned}
\]
If \(Q(t)<\infty\), then for every \(\varepsilon>0\),
\[
\boxed{
Z_\eta'
+\left[12\nu-24C_HS_5^2(1+\varepsilon)Q(t)\right]D_\eta
\le |K_\eta|
+6C_HS_5^2(1+\varepsilon^{-1})Q(t)B_\eta.
}
\tag{1}
\]
In particular, the localized Q4 dissipation has a nonnegative coefficient whenever
\[
Q(t)\le \frac{\nu}{2C_HS_5^2(1+\varepsilon)}.
\tag{2}
\]
The threshold is invariant under Navier–Stokes scaling. The cutoff terms in (1) remain explicit and must not be discarded for a moving or finite core.

## 1. Lifted equations and the meridional strain potential

Three-dimensional incompressibility gives
\[
\partial_ru^r+\frac{u^r}{r}+\partial_zu^z=0.
\]
The divergence of the lifted field is therefore
\[
\operatorname{div}_5U
=\partial_ru^r+\frac{3u^r}{r}+\partial_zu^z
=2\frac{u^r}{r}.
\]
The azimuthal momentum equation, after setting \(F=u^\theta/r\), becomes
\[
\partial_tF+U\cdot\nabla_5F+F\operatorname{div}_5U
=\nu\Delta_5F,
\]
or equivalently
\[
\partial_tF+\operatorname{div}_5(UF)=\nu\Delta_5F.
\tag{3}
\]

For the meridional stream function use
\[
u^r=-\frac{\partial_z\psi}{r},\qquad
u^z=\frac{\partial_r\psi}{r},\qquad
\phi=\frac{\psi}{r^2}.
\]
Direct differentiation yields
\[
-\Delta_5\phi=\frac{\omega^\theta}{r}=q,\qquad
\frac{u^r}{r}=-\partial_z\phi.
\]
Under the stated decaying-potential normalization,
\[
\operatorname{div}_5U=-2\partial_z(-\Delta_5)^{-1}q,
\qquad
\|\operatorname{div}_5U\|_{5/2}\le 2C_H Q(t).
\tag{4}
\]
The estimate is Hardy–Littlewood–Sobolev for the order-one Riesz potential in dimension five. It does not assume a sign for \(q\) or \(F\).

## 2. Exact localized Q4 identity

Multiplying (3) by \(4\eta^2F^3\), integrating over \(\mathbb R^5\), and integrating by parts gives
\[
\boxed{
Z_\eta'+3\int\eta^2(\operatorname{div}_5U)F^4
+12\nu D_\eta=K_\eta.
}
\tag{5}
\]
The identity includes the time derivative of the cutoff. In particular, it is valid for a moving core; the term \(\partial_t(\eta^2)\) is essential. Compact support of \(\eta\) makes the integrations local. Smooth axis regularity supplies the regular radial lift at \(r=0\).

## 3. Critical compression estimate

Hölder, (4), and the five-dimensional Sobolev inequality give
\[
\begin{aligned}
3\left|\int\eta^2(\operatorname{div}_5U)F^4\right|
&\le 3\|\operatorname{div}_5U\|_{5/2}
       \|\eta^2F^4\|_{5/3}\\
&\le 6C_HQ\,\|\eta F^2\|_{10/3}^2\\
&\le 6C_HQ S_5^2\,\|\nabla(\eta F^2)\|_2^2.
\end{aligned}
\tag{6}
\]
The middle equality of exponents is exact:
\[
\|\eta^2F^4\|_{5/3}=\|\eta F^2\|_{10/3}^2.
\]
For any \(\varepsilon>0\), Young's inequality yields
\[
\begin{aligned}
\|\nabla(\eta F^2)\|_2^2
&\le (1+\varepsilon)\int\eta^2|\nabla(F^2)|^2
 +(1+\varepsilon^{-1})\int F^4|\nabla\eta|^2\\
&=4(1+\varepsilon)D_\eta
 +(1+\varepsilon^{-1})B_\eta.
\end{aligned}
\tag{7}
\]

Substituting (7) into (6) gives
\[
3\left|\int\eta^2(\operatorname{div}_5U)F^4\right|
\le 24C_HS_5^2(1+\varepsilon)Q D_\eta
 +6C_HS_5^2(1+\varepsilon^{-1})Q B_\eta.
\tag{8}
\]
Combining (5) and (8) proves (1). The constants \(24\) and \(6\) include the factor \(2\) in \(\operatorname{div}_5U=2u^r/r\); dropping it would give an incorrect threshold.

## 4. Moving anisotropic core and boundary leakage

For a moving cylindrical core, choose
\[
\eta(t,r,z)=\eta_0\left(\frac r{R_r(t)},
                    \frac{z-c(t)}{R_z(t)}\right),
\qquad \chi=\eta^2.
\]
The transport derivative is exactly
\[
\begin{aligned}
\partial_t\chi+U\cdot\nabla_5\chi
={}&\left(u^r-\frac{\dot R_r}{R_r}r\right)\partial_r\chi\\
&+\left(u^z-\dot c-\frac{\dot R_z}{R_z}(z-c)\right)\partial_z\chi.
\end{aligned}
\tag{9}
\]
Thus the axial flux depends on velocity relative to the moving center and axial dilation, not on an arbitrary absolute axial velocity. If the derivatives of \(\chi\) and \(\Delta_5\chi\) are supported in a transition region \(\mathcal A(t)\), with
\[
\|\partial_r\chi\|_\infty\le C_\eta/R_r,\quad
\|\partial_z\chi\|_\infty\le C_\eta/R_z,\quad
\|\Delta_5\chi\|_\infty\le C_\eta(R_r^{-2}+R_z^{-2}),
\]
then
\[
|K_\eta|\le C_\eta\left[
\frac{V_r}{R_r}+\frac{V_z}{R_z}
+\nu(R_r^{-2}+R_z^{-2})\right]\int_{\mathcal A(t)}F^4,
\tag{10}
\]
where
\[
\begin{aligned}
V_r&=\sup_{\mathcal A(t)}
\left|u^r-\frac{\dot R_r}{R_r}r\right|,\\
V_z&=\sup_{\mathcal A(t)}
\left|u^z-\dot c-\frac{\dot R_z}{R_z}(z-c)\right|.
\end{aligned}
\]
Here \(C_\eta\) depends only on the fixed cutoff shape. A smooth radial cutoff is taken constant near \(r=0\), so the lifted radial Laplacian has no axis singularity.

## 5. Global consequence and interpretation

If the global integrations are justified, \(F^4\) is integrable, and the cutoff terms vanish along an exhausting sequence, the unlocalized Sobolev estimate gives the sharper global statement
\[
Z_4'+[12\nu-24C_HS_5^2Q(t)]D_4\le0.
\tag{11}
\]
Consequently, \(Q(t)\le\nu/(2C_HS_5^2)\) on an interval is sufficient for \(Z_4\) to be nonincreasing there. The local estimate (1) is more useful for a finite moving core because it retains the explicit boundary debt and the adjustable Young parameter.

The norm \(Q=\|\omega^\theta/r\|_{L^{5/3}(\mathbb R^5)}\) is critical: under Navier–Stokes scaling, \(q_\lambda(y,t)=\lambda^3q(\lambda y,\lambda^2t)\), so its \(L^{5/3}(\mathbb R^5)\) norm is invariant. Likewise \(\operatorname{div}_5U\) scales as \(\lambda^2\) and its \(L^{5/2}\) norm is invariant. The threshold is therefore dimensionally consistent.

## 6. Limitations and next obligation

- The result is conditional on the canonical decaying stream-function potential representation and \(q(t)\in L^{5/3}(\mathbb R^5)\).
- Finite kinetic energy and enstrophy alone do not establish a uniform \(L^{5/3}(\mathbb R^5)\) bound for \(q\); this trajectory-level estimate is the missing feedback.
- The estimate controls the swirl quartic moment, not all velocity components or the full regularity criterion.
- No argument here forces \(Q(t)\) to cross the threshold, constructs an actual singular trajectory, or proves finite-time blow-up.
- \(C_H\) and \(S_5\) are named operator constants; this note does not claim their sharp numerical values.
- The companion exact-rational checker validates exponent identities, coefficient bookkeeping, critical scaling, the moving-cutoff drift formula, and a manufactured Gaussian solution of the lifted scalar equation against the quartic identity. It does not validate the axisymmetric PDE reductions, the stream-function normalization, or the HLS/Sobolev theorems.

**Next task:** determine whether the coupled meridional-vorticity evolution and finite-energy hypotheses give a trajectory-level bound or lower-growth alternative for \(Q(t)\), and quantify how that alternative interacts with the moving-core boundary term (10).
