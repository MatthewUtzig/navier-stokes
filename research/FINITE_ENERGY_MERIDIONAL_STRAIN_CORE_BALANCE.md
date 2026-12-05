# Finite-energy meridional strain coupled to a shrinking swirl core

**Status:** exact streamfunction identities, a necessary core swirl-balance condition, a pressure-free vorticity residual, and energy scaling. This is an ansatz audit, not an unforced solution or a blow-up construction.

## 1. Self-similar localized ansatz

Let \(a(t)>0\) be a shrinking length scale and choose fixed dimensionless cutoffs

\[
S=\kappa_s a,\quad H=\kappa_h a,\quad
R=\kappa_r a,\quad L=\kappa_l a.
\]

Generate the meridional velocity from the axisymmetric streamfunction

\[
\psi(r,z,t)=\frac{\sigma(t)}2 r^2z
\exp\!\left(-\frac{r^2}{S^2}-\frac{z^2}{H^2}\right),
\]

using

\[
u_r=-\frac1r\partial_z\psi,\qquad
u_z=\frac1r\partial_r\psi.
\]

Writing

\[
X=\frac{r^2}{S^2},\quad Y=\frac{z^2}{H^2},\quad
G=e^{-X-Y},\quad A=1-2Y,\quad B=1-X,
\]

gives

\[
u_r=-\frac{\sigma r}{2}GA,\qquad
u_z=\sigma zGB.
\]

This field is smooth at the axis, rapidly decaying, and exactly divergence-free. Near the origin it agrees to leading order with the affine strain \(u_r=-\sigma r/2,\ u_z=\sigma z\).

Couple it to a localized swirl

\[
u_\theta=f(r,z,t)=
\frac{cr}{r^2+a^2}
\exp\!\left(-\frac{r^2}{R^2}-\frac{z^2}{L^2}\right).
\]

For every \(a>0\), the combined field is smooth, divergence-free and finite-energy. The parameter \(c\) is the inner-core circulation scale. Set

\[
\lambda=-\frac{a\dot a}{\nu},\qquad
\mu=\frac{\sigma a^2}{\nu},\qquad
\eta=e^{-a^2/S^2}=e^{-1/\kappa_s^2}.
\]

The intended contracting regime has \(\lambda>0\) and \(\mu>0\).

## 2. Exact meridional differential identities

The streamfunction construction gives the divergence identity

\[
\frac{\partial_r u_r+u_r/r+\partial_z u_z}{\sigma G}
=-\frac{A(1-2X)}2-\frac A2+BA=0.
\]

The first derivatives are

\[
\partial_r u_r=-\frac{\sigma}{2}GA(1-2X),\qquad
\partial_z u_r=\frac{\sigma rz}{H^2}G(3-2Y),
\]

\[
\partial_r u_z=-\frac{2\sigma rz}{S^2}G(2-X),\qquad
\partial_z u_z=\sigma GBA.
\]

The meridional convective acceleration is

\[
u_r\partial_r u_r+u_z\partial_z u_r
=\sigma^2rG^2\left[
\frac{A^2(1-2X)}4+BY(3-2Y)
\right],
\]

\[
u_r\partial_r u_z+u_z\partial_z u_z
=\sigma^2zG^2A.
\]

The cylindrical vector Laplacian components are

\[
(\Delta u)_r
=\sigma rG\left[
\frac{2A(2-X)}{S^2}
+\frac{3-12Y+4Y^2}{H^2}
\right],
\]

\[
(\Delta u)_z
=-\sigma zG\left[
\frac{4(2-4X+X^2)}{S^2}
+\frac{2B(3-2Y)}{H^2}
\right].
\]

Because \(S,H\) vary proportionally to \(a(t)\),

\[
\dot X=-2X\frac{\dot a}{a},\quad
\dot Y=-2Y\frac{\dot a}{a},\quad
\dot G=2(X+Y)\frac{\dot a}{a}G,
\]

\[
\dot A=4Y\frac{\dot a}{a},\qquad
\dot B=2X\frac{\dot a}{a}.
\]

Consequently,

\[
\partial_tu_r=-\frac{rG}{2}\left[
\dot\sigma A+\sigma\frac{\dot a}{a}
\big(2(X+Y)A+4Y\big)
\right],
\]

\[
\partial_tu_z=zG\left[
\dot\sigma B+\sigma\frac{\dot a}{a}
\big(2(X+Y)B+2X\big)
\right].
\]

These identities are exact for the stated Gaussian streamfunction.

## 3. Pressure choice and full required-force residual

For the uncut affine strain, a pressure that balances its acceleration is

\[
p_{\rm aff}
=\left(\frac{\dot\sigma}{4}-\frac{\sigma^2}{8}\right)r^2
-\frac{\dot\sigma+\sigma^2}{2}z^2.
\]

For the swirl, define

\[
I(r;a,R)=\int_r^\infty
\frac{s e^{-2s^2/R^2}}{(s^2+a^2)^2}\,ds,\qquad
p_{\rm sw}=-c^2e^{-2z^2/L^2}I.
\]

Then \(\partial_rp_{\rm sw}=f^2/r\), cancelling the swirl's radial centripetal acceleration, while

\[
\partial_zp_{\rm sw}
=\frac{4c^2z}{L^2}e^{-2z^2/L^2}I.
\]

Take \(p=p_{\rm aff}+p_{\rm sw}\). The force required to make this prescribed velocity and pressure an exact solution is

\[
F=u_t+(u\cdot\nabla)u+\nabla p-\nu\Delta u.
\]

The radial component is

\[
\begin{aligned}
F_r={}&-\frac{rG}{2}\left[
\dot\sigma A+\sigma\frac{\dot a}{a}
\big(2(X+Y)A+4Y\big)\right]\\
&+\sigma^2rG^2\left[
\frac{A^2(1-2X)}4+BY(3-2Y)\right]\\
&+\left(\frac{\dot\sigma}{2}-\frac{\sigma^2}{4}\right)r\\
&-\nu\sigma rG\left[
\frac{2A(2-X)}{S^2}
+\frac{3-12Y+4Y^2}{H^2}\right].
\end{aligned}
\]

The axial component is

\[
\begin{aligned}
F_z={}&zG\left[
\dot\sigma B+\sigma\frac{\dot a}{a}
\big(2(X+Y)B+2X\big)\right]\\
&+\sigma^2zG^2A-(\dot\sigma+\sigma^2)z\\
&+\nu\sigma zG\left[
\frac{4(2-4X+X^2)}{S^2}
+\frac{2B(3-2Y)}{H^2}\right]\\
&+\frac{4c^2z}{L^2}e^{-2z^2/L^2}I(r;a,R).
\end{aligned}
\]

The azimuthal component is

\[
F_\theta=f_t+u_r f_r+u_z f_z+\frac{u_r}{r}f
-\nu\left(f_{rr}+\frac1r f_r+f_{zz}-\frac{f}{r^2}\right).
\]

The quadratic \(p_{\rm aff}\) matches the uncut affine core, but it has not been shown to solve the pressure-Poisson equation for the localized field. Thus \(F_r,F_z\) are the exact residuals for this explicit pressure choice, not a claim that this is the true pressure of a solution.

## 4. Necessary local swirl-balance condition

At \(r=a,z=0\), direct differentiation of the full self-similar cutoff profile gives

\[
F_\theta(a,0)=\frac{c}{a^3}e^{-1/\kappa_r^2}
\left[
\left(1-\frac{2}{\kappa_r^2}\right)
\left(-\frac{a\dot a}{2}
-\frac{\sigma a^2\eta}{4}\right)
+\nu C
\right],
\]

where

\[
C=1-\frac{2}{\kappa_r^4}
+\frac{2}{\kappa_r^2}+\frac1{\kappa_l^2}.
\]

Equivalently,

\[
\frac{a^3e^{1/\kappa_r^2}}{c\nu}F_\theta(a,0)
=
\left(1-\frac{2}{\kappa_r^2}\right)
\left(\frac{\lambda}{2}-\frac{\mu\eta}{4}\right)+C.
\]

For \(\kappa_r>\sqrt2\), a zero core residual requires

\[
\boxed{
\mu=\frac4\eta\left[
\frac{\lambda}{2}
+\frac{C}{1-2/\kappa_r^2}
\right].
}
\]

This is a necessary local strain threshold, not a sufficient solution condition.

There is a useful obstruction under material matching. If the core scale follows the radial velocity at its center,

\[
\dot a=u_r(a,0)=-\frac{\sigma a\eta}{2},
\]

then \(\lambda=\mu\eta/2\). The two strain/transport terms cancel and the normalized residual reduces to \(C>0\). For \(\kappa_r\ge1\), \(C\ge1\). Therefore this particular material-matched Gaussian core cannot satisfy the unforced swirl equation at its center. A zero core residual would require the profile radius to contract more slowly than the local material strain, or a different profile shape.

## 5. Pressure-independent meridional-vorticity test

A scalar pressure correction cannot repair a nonzero curl of the momentum residual. For axisymmetric flow, define

\[
\omega_\theta=\partial_z u_r-\partial_r u_z
=\sigma rzG\left[
\frac{3-2Y}{H^2}+\frac{2(2-X)}{S^2}
\right].
\]

For the pressure-free self-similar diagnostic, take \(\lambda,\mu,\kappa_s,\kappa_h,\kappa_r,\kappa_l\) and \(\gamma=c/\nu\) constant, so \(\dot a=-\lambda\nu/a\) and \(\sigma=\mu\nu/a^2\).

With \(\rho=r/a,\ \zeta=z/a\), set

\[
U_r=-\frac{\mu\rho}{2}GA,\qquad
U_z=\mu\zeta GB,\qquad
V=\frac{c}{\nu}\frac{\rho}{1+\rho^2}
e^{-\rho^2/\kappa_r^2-\zeta^2/\kappa_l^2},
\]

\[
\Omega=\frac{a^2}{\nu}\omega_\theta
=\mu\rho\zeta GQ,\qquad
Q=\frac{3-2Y}{\kappa_h^2}
+\frac{2(2-X)}{\kappa_s^2}.
\]

For an exact solution, the pressure-free vorticity equation requires

\[
\begin{aligned}
\mathcal R_\omega={}&
2\lambda\Omega+\lambda(\rho\Omega_\rho+\zeta\Omega_\zeta)
+U_r\Omega_\rho+U_z\Omega_\zeta
-\frac{U_r}{\rho}\Omega\\
&-\left(\Omega_{\rho\rho}+\frac1\rho\Omega_\rho
+\Omega_{\zeta\zeta}-\frac{\Omega}{\rho^2}\right)
-\frac{2V}{\rho}V_\zeta=0.
\end{aligned}
\]

This is the curl of the momentum residual; pressure disappears. The checker evaluates its analytic derivatives, not finite differences.

For reproducibility, define

\[
H_r=Q-\frac{4\rho^2}{\kappa_s^4}
-\frac{2\rho^2Q}{\kappa_s^2},\qquad
H_z=Q-\frac{4\zeta^2}{\kappa_h^4}
-\frac{2\zeta^2Q}{\kappa_h^2}.
\]

Then

\[
\Omega_\rho=\mu\zeta GH_r,\qquad
\Omega_\zeta=\mu\rho GH_z,
\]

\[
\Omega_{\rho\rho}=\mu\zeta G\left[
-\frac{12\rho}{\kappa_s^4}
-\frac{4\rho Q}{\kappa_s^2}
+\frac{8\rho^3}{\kappa_s^6}
-\frac{2\rho H_r}{\kappa_s^2}
\right],
\]

\[
\Omega_{\zeta\zeta}=\mu\rho G\left[
-\frac{12\zeta}{\kappa_h^4}
-\frac{4\zeta Q}{\kappa_h^2}
+\frac{8\zeta^3}{\kappa_h^6}
-\frac{2\zeta H_z}{\kappa_h^2}
\right].
\]

For the representative core-balanced parameters

\[
\kappa_s=\kappa_h=\kappa_r=\kappa_l=4,\quad
\lambda=1,\quad c/\nu=1,\quad
\mu\approx7.869655464,
\]

the analytic-derivative evaluation at \((\rho,\zeta)=(1,1/2)\) gives

\[
\mathcal R_\omega\approx18.7291790976\ne0.
\]

The residual is odd in \(\zeta\) and vanishes on the symmetry plane \(\zeta=0\), but it is nonzero away from that plane. Thus matching the swirl equation at one core point does not make the coupled strain/swirl profile solve the pressure-free meridional-vorticity equation. This is one sample parameter set, not a proof that no parameter set or more general profile can work.

## 6. Energy and dissipation scaling

The meridional kinetic energy can be integrated exactly:

\[
E_m=\frac12\int_{\mathbb R^3}(u_r^2+u_z^2)\,dx
=\pi\sigma^2\sqrt{\frac\pi2}
\left(\frac{3S^4H}{128}+\frac{S^2H^3}{32}\right).
\]

For \(S=\kappa_s a,\ H=\kappa_h a,\ \sigma=\mu\nu/a^2\),

\[
E_m=\pi\sqrt{\frac\pi2}\,\mu^2\nu^2a
\left(\frac{3\kappa_s^4\kappa_h}{128}
+\frac{\kappa_s^2\kappa_h^3}{32}\right)=O(a).
\]

The swirl energy has the form

\[
E_\theta=\pi c^2\kappa_l a\sqrt{\frac\pi2}\,J(\kappa_r),
\qquad
J(\kappa_r)=\int_0^\infty
\frac{\rho^3}{(1+\rho^2)^2}
e^{-2\rho^2/\kappa_r^2}\,d\rho,
\]

so \(E_\theta=O(a)\) for fixed cutoffs and \(c\). The total energy of this localized ansatz can therefore tend to zero even while velocity scales like \(a^{-1}\) and strain/vorticity scales like \(a^{-2}\). The energy inequality alone does not rule out this concentration scaling.

Under \(\dot a=-\lambda\nu/a\), the gradient integrals scale as

\[
\|\nabla u_m\|_2^2=O(\nu^2/a),\qquad
\|\nabla u_\theta\|_2^2=O(c^2/a).
\]

Their time-integrated viscous dissipation can remain finite as \(a\downarrow0\). These are scaling checks, not estimates for an actual solution.

## 7. Research consequence and next steps

This model provides a finite-energy, exactly divergence-free way to couple a local affine strain to a shrinking swirl core. It yields a necessary local strain threshold, but the material-matched core still has positive swirl residual, and a representative parameter set fails the pressure-free vorticity equation away from the midplane.

The next mathematical tasks are:

1. Replace the Gaussian streamfunction by a profile that solves the pressure-free meridional-vorticity equation, rather than only matching its local affine limit.
2. Solve the pressure-Poisson equation for the coupled profile and compare it with \(p_{\rm aff}+p_{\rm sw}\).
3. Search over the dimensionless cutoff parameters using the full spatial residual, not only the core balance.
4. If a promising profile emerges, validate it with interval arithmetic and then analyze its linearized spectrum.

## 8. Reproducibility

Run:

~~~sh
python3 -B research/verify_meridional_strain_core_balance.py
python3 -B -m unittest discover -s research -p 'test_meridional_strain_core_balance.py' -v
~~~

The checker uses exact rational arithmetic for divergence, core balance and energy coefficients, plus analytic derivatives in a floating-point pressure-free vorticity diagnostic. It does not prove existence of an unforced solution or finite-time blow-up.
