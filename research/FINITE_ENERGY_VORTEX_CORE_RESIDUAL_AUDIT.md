# Finite-energy vortex-core residual audit

**Status:** exact ansatz identities and a conditional pointwise residual bound. This is not an unforced solution or a blow-up construction.

## 1. A smooth finite-energy localized core

In cylindrical coordinates \((r,\theta,z)\), consider an axisymmetric pure-swirl field

\[
u(r,\theta,z,t)=f(r,z,t)e_\theta,\qquad u_r=u_z=0,
\]

with

\[
f(r,z,t)=\frac{c r}{r^2+a(t)^2}
\exp\!\left(-\frac{r^2}{R^2}-\frac{z^2}{L^2}\right),
\]

where \(c>0\), \(a(t)>0\), and \(R,L>0\) are fixed localization scales.

Near the axis, \(f(r,z,t)=(c/a^2)e^{-z^2/L^2}r+O(r^3)\), so \(f e_\theta\) is smooth in Cartesian coordinates. The Gaussian factors give finite kinetic energy and rapid spatial decay for every \(a(t)>0\). The field is divergence-free because it is axisymmetric and has only an azimuthal component.

The parameter \(c\) is the **inner-core circulation scale**, not the total circulation of the Gaussian-localized field. At \(z=0\),

\[
\Gamma(r)=2\pi r f(r,0)
=2\pi c\frac{r^2}{r^2+a^2}e^{-r^2/R^2}.
\]

For \(a\ll r\ll R\), this has the approximate plateau \(2\pi c\). Since \(r f\to0\) both at the axis and at infinity, the total circulation of the fully localized field is zero; an outer return-vorticity region compensates the core.

## 2. Pressure that cancels the radial centripetal term

For a pure swirl, the nonlinear acceleration is

\[
(u\cdot\nabla)u=-\frac{f^2}{r}e_r.
\]

Define the positive integral

\[
I(r;a,R)=\int_r^\infty
\frac{s e^{-2s^2/R^2}}{(s^2+a^2)^2}\,ds
\]

and choose

\[
p(r,z,t)=-c^2e^{-2z^2/L^2}I(r;a(t),R).
\]

Since
\[
\partial_r I=-\frac{r e^{-2r^2/R^2}}{(r^2+a^2)^2},
\]

we obtain

\[
p_r=\frac{f^2}{r}.
\]

Thus the radial momentum residual cancels exactly:

\[
-\frac{f^2}{r}+p_r=0.
\]

The integral also has the closed form

\[
I=\frac{e^{2a^2/R^2}}2
\left[
\frac{e^{-2(r^2+a^2)/R^2}}{r^2+a^2}
-\frac2{R^2}E_1\!\left(\frac{2(r^2+a^2)}{R^2}\right)
\right],
\]

where \(E_1(x)=\int_x^\infty e^{-s}s^{-1}\,ds\).

However, axial localization forces a nonzero axial pressure gradient:

\[
p_z=\frac{4c^2z}{L^2}e^{-2z^2/L^2}I(r;a,R).
\]

It is nonzero for \(z\ne0\). A pure-swirl field has no axial acceleration or axial viscous component to balance it.

## 3. Exact Navier–Stokes residual

Let

\[
\mathcal L_\theta f
=f_{rr}+\frac1r f_r+f_{zz}-\frac{f}{r^2}
\]

be the azimuthal component of the vector Laplacian. The body force required to make this ansatz an exact solution is
\[
F_{\rm req}
=u_t+(u\cdot\nabla)u+\nabla p-\nu\Delta u
=p_z e_z+(f_t-\nu\mathcal L_\theta f)e_\theta.
\]

The radial component is zero by the pressure construction. The core-radius derivative is

\[
f_t=-\frac{2ca\dot a\,r}{(r^2+a^2)^2}
\exp\!\left(-\frac{r^2}{R^2}-\frac{z^2}{L^2}\right).
\]

Set \(A=a/R\) and \(B=a/L\). Direct differentiation gives, at the core point \(r=a,z=0\),

\[
\mathcal L_\theta f(a,0)
=\frac{c}{a^3}e^{-A^2}
\left[-1+2A^4-2A^2-B^2\right],
\]

and

\[
f_t(a,0)=-\frac{c\dot a}{2a^2}e^{-A^2}.
\]

Consequently,

\[
F_{{\rm req},\theta}(a,0)
=\frac{c}{a^3}e^{-A^2}
\left[
-\frac{a\dot a}{2}
+\nu\left(1-2A^4+2A^2+B^2\right)
\right].
\]

If \(R\ge a\), then \(0<A\le1\) and
\[
1-2A^4+2A^2+B^2
=1+2A^2(1-A^2)+B^2\ge1.
\]

For a contracting or stationary core, \(\dot a\le0\), so both terms in the bracket are nonnegative. In particular,

\[
\boxed{
F_{{\rm req},\theta}(a,0)
\ge \frac{\nu c}{a^3}e^{-a^2/R^2}>0.
}
\]

This is an exact pointwise lower bound for the specified ansatz. It shows that shrinking the pure-swirl core does not balance its own viscosity: the time derivative and viscous residual reinforce one another at the core. A meridional flow must contribute additional transport/stretching terms if an unforced mechanism is to be possible.

The axial residual \(p_z\) is a separate localization obstruction. These are residuals of the ansatz, not a theorem excluding more general axisymmetric solutions.

## 4. A no-go lemma for pure-swirl-only finite-energy solutions

Suppose a smooth axisymmetric unforced Navier–Stokes solution on \(\mathbb R^3\) has \(u=f(r,z,t)e_\theta\) and \(u_r=u_z=0\). Its radial and axial momentum equations imply

\[
p_r=\frac{f^2}{r},\qquad p_z=0.
\]

Commuting mixed derivatives yields

\[
\partial_z\!\left(\frac{f^2}{r}\right)
=\partial_zp_r
=\partial_rp_z=0.
\]

For each fixed \(r,t\), \(f^2\) is therefore independent of \(z\). Smoothness and continuity imply that a nonzero \(f\) has constant sign along the connected \(z\)-axis, hence is itself independent of \(z\). Any nonzero such field has infinite kinetic energy after integration over \(z\in\mathbb R\). Therefore the only smooth finite-energy unforced solution in this pure-swirl-only class is the zero field.

**Scope:** this does not exclude axisymmetric solutions with nonzero radial/axial (meridional) velocity, nor does it exclude general three-dimensional blowup.

## 5. Energy cost of shrinking a fixed-amplitude core

The kinetic energy of the localized ansatz is

\[
E=\frac12\int_{\mathbb R^3}|u|^2\,dx
=\pi c^2L\sqrt{\frac\pi2}\,J(a,R),
\]

where

\[
J(a,R)=\int_0^\infty
\frac{r^3}{(r^2+a^2)^2}e^{-2r^2/R^2}\,dr.
\]

With \(x=2a^2/R^2\), integration gives

\[
J(a,R)=\frac12\left[(1+x)e^xE_1(x)-1\right].
\]

As \(a/R\downarrow0\),

\[
J(a,R)=\log(R/a)-\frac{\gamma+\log2+1}{2}+o(1).
\]

There is also a simple explicit lower bound. If \(R\ge100a\), then on \(10a\le r\le R/10\),

\[
\frac{r^4}{(r^2+a^2)^2}\ge\left(\frac{100}{101}\right)^2,
\qquad
e^{-2r^2/R^2}\ge1-\frac{2r^2}{R^2}\ge0.98.
\]

The product exceeds \(0.96\), so

\[
J(a,R)\ge0.96\int_{10a}^{R/10}\frac{dr}{r}
=0.96\log\!\left(\frac{R}{100a}\right).
\]

Thus fixed \(c,L,R\) produce logarithmically divergent kinetic energy as the core radius shrinks. To keep energy bounded with fixed \(L,R\), the amplitude must satisfy

\[
c(a)^2=O\!\left(\frac1{\log(R/a)}\right).
\]

The axial vorticity is

\[
\omega_z=\frac1r\partial_r(rf),\qquad
\omega_z(0,0)=\frac{2c}{a^2}.
\]

Even with \(c(a)\) decreasing like \(1/\sqrt{\log(R/a)}\), this pointwise vorticity scale can still diverge. This illustrates why the energy inequality alone does not control the peak vorticity; it does not establish that the required dynamics exist.

## 6. Research consequence and next mathematical task

The localized pure-swirl model isolates three constraints:

1. Axial localization creates an axial pressure residual.
2. A contracting core has a strictly positive azimuthal forcing residual at its center.
3. Fixed inner-core circulation amplitude costs logarithmically divergent energy.

The next useful model must include a finite-energy meridional strain. An axisymmetric divergence-free meridional field can be generated from a streamfunction:

\[
u_r=-\frac1r\partial_z\psi,\qquad
u_z=\frac1r\partial_r\psi.
\]

The local affine strain \(u_r=-\sigma r/2,\ u_z=\sigma z\) corresponds to \(\psi=(\sigma/2)r^2z\). Multiplying this streamfunction by smooth radial and axial cutoffs preserves incompressibility. The next branch should calculate the full residual, pressure, energy and matching errors for that cutoff strain coupled to the vortex core.

## 7. Reproducibility and evidence boundary

Run:

~~~sh
python3 -B research/verify_finite_energy_vortex_core.py
python3 -B -m unittest discover -s research -p 'test_finite_energy_vortex_core.py' -v
~~~

The checker uses exact rational arithmetic for the scaled core Laplacian and residual sign inequalities. It does not verify the PDE existence problem, the energy-integral asymptotics by interval quadrature, or any blow-up theorem.
