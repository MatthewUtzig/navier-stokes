# NS-09: Pressure-blind sign reversal for the lifted swirl-mass clock

**Date:** 2026-12-06
**Classification:** R2 — explicit smooth finite-energy construction, analytic identity, and exact-coefficient regression.
**Scope:** An obstruction to instantaneous pressure-only or energy-only sign closure. This is not a blow-up result.

## 1. The obstruction theorem

Let \(u=(u_r,u_\theta,u_z)\) be a smooth axisymmetric incompressible velocity on \(\mathbb R^3\), let
\[
q(r,z)=\frac{u_\theta(r,z)}r,
\]
and let \(U=(u_r y/r,u_z)\) be its standard lift to
\(\mathbb R^5=\mathbb R^4_y\times\mathbb R_z\), where \(r=|y|\).

There are two smooth, rapidly decaying, finite-energy, divergence-free axisymmetric initial velocities \(u^+\) and \(u^-\) such that:

1. \(q^+=q^-=e^{-r^2-z^2}\);
2. their kinetic-energy and enstrophy densities agree pointwise;
3. their decaying pressure fields agree;
4. the initial derivatives of \(M_2(t)=\int_{\mathbb R^5}q(t,Y)^2\,dY\) have strictly opposite signs:
\[
(M_2^+)'(0)<0<(M_2^-)'(0).
\]

Thus the instantaneous sign of the lifted swirl \(L^2\)-mass derivative is not determined by the pressure field, the swirl profile, or the usual kinetic-energy/enstrophy data. Any successful Q2 pressure/strain closure must retain signed meridional information or a time-dependent dynamical correlation; a pressure-only or energy-only sign rule is insufficient.

## 2. Lifted transport identity

The axisymmetric swirl equation for \(q=u_\theta/r\) is
\[
\partial_tq+u_r\partial_rq+u_z\partial_zq
+2\frac{u_r}{r}q
=\nu\left(\partial_{rr}q+\frac3r\partial_rq+\partial_{zz}q\right).
\]
Three-dimensional incompressibility gives
\[
\partial_ru_r+\frac{u_r}{r}+\partial_zu_z=0,
\qquad
\operatorname{div}_5U
=\partial_ru_r+\frac{3u_r}{r}+\partial_zu_z
=2\frac{u_r}{r}.
\]
Consequently
\[
\partial_tq+\operatorname{div}_5(Uq)=\nu\Delta_5q.
\]
For smooth decaying data, multiplication by \(2q\) and integration yields
\[
\boxed{\quad
M_2'(t)+\int_{\mathbb R^5}(\operatorname{div}_5U)q^2\,dY
+2\nu\int_{\mathbb R^5}|\nabla_5q|^2\,dY=0.
\quad} \tag{1}
\]
The middle term is the signed meridional-dilation contribution whose sign is at issue.

## 3. Explicit smooth finite-energy pair

Put
\[
a(s)=e^{-s},\qquad G(z)=e^{-z^2},\qquad
g(z)=G(z)^2=e^{-2z^2},
\qquad q(r,z)=a(r^2)G(z).
\]
Fix \(\nu>0\), set \(\lambda=9\nu\), and define the two meridional streamfunctions
\[
\psi_\varepsilon(r,z)=\varepsilon\lambda r^2a(r^2)g'(z),
\qquad \varepsilon\in\{+1,-1\}.
\]
With the standard axisymmetric streamfunction convention
\[
u_r^\varepsilon=-r^{-1}\partial_z\psi_\varepsilon,
\qquad
u_z^\varepsilon=r^{-1}\partial_r\psi_\varepsilon,
\]
this gives
\[
u_r^\varepsilon=-\varepsilon\lambda r a(r^2)g''(z),
\qquad
u_z^\varepsilon=
\varepsilon\lambda\big(2a(r^2)+2r^2a'(r^2)\big)g'(z).
\]
Set \(u_\theta^\varepsilon=rq\). In Cartesian coordinates,
\[
u_r^\varepsilon e_r
=-\varepsilon\lambda e^{-(x^2+y^2)}g''(z)(x,y,0),
\qquad
u_\theta^\varepsilon e_\theta
=q(-y,x,0),
\]
so the axis extension is smooth. Every component is a polynomial times a Gaussian; hence \(u^\varepsilon\in C^\infty\cap H^1(\mathbb R^3)\) and has finite energy. The streamfunction representation gives
\[
\partial_ru_r^\varepsilon+\frac{u_r^\varepsilon}{r}
+\partial_zu_z^\varepsilon=0.
\]
Moreover \(u_r^-=-u_r^+\), \(u_z^-=-u_z^+\), and \(u_\theta^-=u_\theta^+\), so \(q\) and \(|u|^2\) agree pointwise. The axisymmetric vorticity components are
\[
\omega_r=-\partial_zu_\theta,\qquad
\omega_\theta=\partial_zu_r-\partial_ru_z,\qquad
\omega_z=\frac1r\partial_r(ru_\theta).
\]
Under meridional reversal, \(\omega_r,\omega_z\) are unchanged and \(\omega_\theta\) changes sign; hence \(|\omega|^2\), the enstrophy density, also agrees pointwise. The cylindrical gradient matrix has the same componentwise squares, so \(|\nabla u|^2\) agrees as well.

## 4. The pressure is identical

For an incompressible velocity the pressure satisfies
\[
-\Delta p=\partial_i u_j\,\partial_j u_i
=\operatorname{tr}\big((\nabla u)^2\big).
\]
In the orthonormal cylindrical frame, the axisymmetric gradient matrix (rows are vector components, columns are derivative directions) is
\[
A=
\begin{pmatrix}
\partial_ru_r&-u_\theta/r&\partial_zu_r\\
\partial_ru_\theta&u_r/r&\partial_zu_\theta\\
\partial_ru_z&0&\partial_zu_z
\end{pmatrix}.
\]
Under the meridional reversal
\((u_r,u_z)\mapsto(-u_r,-u_z)\), the diagonal entries and the
\((r,z),(z,r)\) entries change sign. The swirl entries
\(A_{r\theta},A_{\theta r},A_{\theta z}\) are unchanged and
\(A_{z\theta}=0\). Since
\[
\operatorname{tr}(A^2)
=\sum_i A_{ii}^2+2\sum_{i<j}A_{ij}A_{ji},
\]
every term is invariant. Therefore the pressure Poisson source is
pointwise identical for \(u^+\) and \(u^-\). With the same decaying
normalization at infinity, their pressure fields (and pressure gradients)
are identical.

This is stronger than equality of a pressure norm: the full instantaneous
pressure field and the swirl profile coincide, while the meridional
dilation changes sign.

## 5. Exact evaluation of the two dilation clocks

Let \(dY\) be Lebesgue measure on \(\mathbb R^5\); in cylindrical
coordinates \(dY=2\pi^2r^3\,dr\,dz\). From
\(\operatorname{div}_5U^\varepsilon=2u_r^\varepsilon/r\),
\[
D_\varepsilon:=
\int_{\mathbb R^5}(\operatorname{div}_5U^\varepsilon)q^2\,dY
=-4\pi^2\varepsilon\lambda
\left(\int_0^\infty r^3e^{-3r^2}\,dr\right)
\left(\int_{\mathbb R}g''(z)g(z)\,dz\right).
\]
The Gaussian moments are exact:
\[
\int_0^\infty r^3e^{-3r^2}\,dr=\frac1{18},
\qquad
\int_{\mathbb R}g''g\,dz
=-\int_{\mathbb R}(g')^2\,dz=-\sqrt\pi.
\]
(The last equality follows from \(g'=-4ze^{-2z^2}\) and
\(\int_{\mathbb R}z^2e^{-4z^2}\,dz=\sqrt\pi/16\).)
It follows that
\[
\boxed{D_\varepsilon
=\varepsilon\frac{2\lambda}{9}\pi^{5/2}
=\varepsilon\,2\nu\pi^{5/2}.} \tag{2}
\]

The diffusion integral is also explicit. Since
\(|\nabla_5q|^2=4(r^2+z^2)e^{-2(r^2+z^2)}\),
\[
\boxed{\int_{\mathbb R^5}|\nabla_5q|^2\,dY
=\frac{5}{4\sqrt2}\pi^{5/2}.} \tag{3}
\]
Substituting (2)–(3) into (1) at \(t=0\) gives
\[
(M_2^+)'(0)
=-\nu\pi^{5/2}\left(2+\frac5{2\sqrt2}\right)<0,
\]
whereas
\[
(M_2^-)'(0)
=\nu\pi^{5/2}\left(2-\frac5{2\sqrt2}\right)>0.
\]
The second inequality is exact: \(2>5/(2\sqrt2)\) is equivalent to
\(4\sqrt2>5\), whose square is \(32>25\).

## 6. Consequence for the proof program

No estimate whose inputs are only the instantaneous pair \((p,q)\) and
the kinetic-energy/enstrophy data can determine the sign of the
\(q^2\)-dilation contribution in (1). In particular, a pressure-dual
argument cannot close the Q2 clock by assigning a universal favorable
sign to this term from pressure and scalar energy data alone.

A viable closure must add information that distinguishes the two
meridional orientations—for example, a signed strain observable tied to
the velocity, a time-integrated pressure/transport correlation, or a
trajectory-level persistence estimate. The obstruction does not rule out
such a dynamical estimate.

## 7. Limitations and next obligation

- Each datum is smooth and belongs to every Sobolev space, so it has a
  local classical Navier–Stokes solution. By continuity of the right-hand
  side of (1), the strict sign of \(M_2'(0)\) persists on a
  data-dependent, nonzero short-time interval. This upgrades the
  construction to a local trajectory statement.
- The two trajectories need not retain equal pressure after \(t=0\);
  no uniform lower bound on the persistence interval or long-time sign
  persistence is proved.
- The pair is not a pair of finite-time singular solutions, and the
  construction does not invalidate pressure estimates that explicitly
  retain meridional velocity/strain information.
- It does not prove blow-up or regularity.

**Next missing implication:** derive a trajectory-level estimate that
controls the signed meridional-dilation contribution over a nontrivial
time interval using information not invariant under
\((u_r,u_z)\mapsto(-u_r,-u_z)\).


## 8. Exact evolution of the mixed strain–swirl moment

Write \(s=u_r/r\). Dividing the radial momentum equation by \(r\)
and using \(u_\theta=rq\) gives the exact lifted equation
\[
\partial_ts+U\cdot\nabla_5s
=\nu\Delta_5s-s^2+q^2-\frac{\partial_rp}{r}.
\tag{4}
\]
Together with
\[
\partial_tq+U\cdot\nabla_5q+2sq=\nu\Delta_5q,
\]
this gives an evolution identity for
\[
I(t)=\int_{\mathbb R^5}s q^2\,dY.
\]
Differentiate, substitute both equations, combine the transport terms
as \(-U\cdot\nabla_5(sq^2)\), use
\(\operatorname{div}_5U=2s\), and integrate the Laplacians by parts.
The result is
\[
\boxed{
\begin{aligned}
I'(t)
&+3\int_{\mathbb R^5}s^2q^2\,dY
+4\nu\int_{\mathbb R^5}q\,\nabla_5s\cdot\nabla_5q\,dY\\
&+2\nu\int_{\mathbb R^5}s|\nabla_5q|^2\,dY
=\int_{\mathbb R^5}q^4\,dY
-\int_{\mathbb R^5}\frac{\partial_rp}{r}q^2\,dY .
\end{aligned}
} \tag{5}
\]
The pressure term has the exact dual representation
\[
\boxed{
\int_{\mathbb R^5}\frac{\partial_rp}{r}q^2\,dY
=-2\int_{\mathbb R^5}p
\left(\frac{q\,\partial_rq}{r}+\frac{q^2}{r^2}\right)dY.
} \tag{6}
\]
Indeed, integrate \(\nabla_5p\) against \(e_rq^2/r\) and use
\[
\operatorname{div}_5\left(e_r\frac{q^2}{r}\right)
=2\left(\frac{q\,\partial_rq}{r}+\frac{q^2}{r^2}\right).
\]
The boundary flux vanishes at the axis and at infinity for the smooth
decaying class considered here. In three-dimensional measure the same
pairing is
\[
\int_{\mathbb R^5}\frac{\partial_rp}{r}q^2\,dY
=\pi\int_{\mathbb R^3}r\,\partial_rp\,q^2\,dx
=-2\pi\int_{\mathbb R^3}p\,q\,\partial_ru_\theta\,dx.
\tag{7}
\]
Here \(\partial_ru_\theta=q+r\partial_rq\). The Riesz-transform
\(L^2\) bound for pressure and the \(L^2\)-\(L^6\) interpolation/Sobolev
inequality give the valid but non-closing estimate
\[
\left|\int_{\mathbb R^5}\frac{\partial_rp}{r}q^2\,dY\right|
\le C\|u\|_2^{1/2}\|\nabla u\|_2^{3/2}
\|q\,\partial_ru_\theta\|_{L^2(\mathbb R^3)}.
\tag{8}
\]
All norms in (8) are three-dimensional norms. Since
\(\partial_ru_\theta=\omega_z-q\), the remaining factor is
\(\|q(\omega_z-q)\|_{L^2(\mathbb R^3)}\). It is not controlled by
kinetic energy and enstrophy alone; an additional swirl--vorticity
product estimate is required. Thus (8) bounds the pressure term without
supplying its sign or closing the Q2 feedback.

For the sign-reversal pair above, \(I_\varepsilon=D_\varepsilon/2
=\varepsilon\nu\pi^{5/2}\), while \(p\) and \(q\) are identical.
Thus (5) identifies the precise additional signed strain/diffusion
correlations that accompany the pressure dual. It is an exact
trajectory identity, not a sign estimate: controlling the right-hand
pressure pairing and the two mixed diffusion terms over time remains
the next Q2 obligation.


## 9. Five-dimensional quartic-source scaling obstruction

The positive source \(\int_{\mathbb R^5}q^4\) in (5) cannot be bounded
by the lifted \(L^2\) mass and Fisher information alone, even within
smooth axisymmetric swirl fields. Choose nonzero
\(\varphi\in C_c^\infty((1,2))\) and
\(\chi\in C_c^\infty((-1,1))\), and set
\[
q_\lambda(r,z)=\lambda^{3/2}\varphi(\lambda r)\chi(\lambda z),
\qquad
u_\theta^\lambda=rq_\lambda,\qquad
u_r^\lambda=u_z^\lambda=0.
\]
For every \(\lambda\ge1\), this is a smooth compactly supported
divergence-free axisymmetric swirl field; its support stays away from
the axis for each fixed \(\lambda\). With \(\rho=\lambda r\) and
\(\zeta=\lambda z\), direct change of variables gives
\[
\|u^\lambda\|_{L^2(\mathbb R^3)}^2=C_E\lambda^{-2},
\qquad
\|\omega^\lambda\|_{L^2(\mathbb R^3)}^2=C_\omega,
\]
and
\[
\|q_\lambda\|_{L^2(\mathbb R^5)}^2=C_M\lambda^{-2},
\qquad
\|\nabla_5q_\lambda\|_{L^2(\mathbb R^5)}^2=C_F,
\qquad
\int_{\mathbb R^5}q_\lambda^4\,dY=C_4\lambda,
\]
where all constants are finite, and \(C_F,C_4>0\) for nonzero
profiles. The enstrophy scaling follows from
\[
\omega_r^\lambda=-r\partial_zq_\lambda,\qquad
\omega_z^\lambda=2q_\lambda+r\partial_rq_\lambda.
\]
A fixed disjoint smooth swirl background can be added if a positive
lower bound on total kinetic energy is desired; it does not change
the boundedness of energy/enstrophy or the divergence of the quartic
moment.

The associated pressure scales as
\(p_\lambda(x)=\lambda p_1(\lambda x)\), because
\(u^\lambda(x)=\lambda^{1/2}u^1(\lambda x)\). Hence the pressure dual
\(\int_{\mathbb R^5}(p_{\lambda,r}/r)q_\lambda^2\,dY\) has the same
\(\lambda\)-scaling as \(\int q_\lambda^4\). This does **not** show
that their difference in (5) diverges: cancellation between the
quartic and pressure terms remains possible and must be analyzed
jointly. It does show that neither term can be closed separately by
energy and enstrophy bounds.
