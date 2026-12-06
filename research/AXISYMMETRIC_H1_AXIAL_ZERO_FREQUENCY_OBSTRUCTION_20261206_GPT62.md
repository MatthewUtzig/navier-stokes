# H1-strengthened axial zero-frequency obstruction

Date: 2026-12-06 UTC
Status: kinematic counterexample in the finite-energy, finite-enstrophy class; not a Navier–Stokes trajectory or blow-up example.

## 1. Purpose

The preceding axial zero-frequency example used a divergence-free field with finite kinetic energy to show that the global radial-weighted strain pairing need not be absolutely integrable. This note strengthens the obstruction: the field can be chosen in the inhomogeneous spatial Sobolev class (H^1(\mathbb R^3)), so its kinetic energy and instantaneous enstrophy are both finite.

This still does not establish persistence under Navier–Stokes evolution. It rules out justifying the global pairing from a one-time (H^1) bound alone.

## 2. An axial profile in H2 but with nonintegrable derivative

Let
\[
\Psi(z)=z(1+z^2)^{1/8},\qquad
A(z)=(1+z^2)^{-9/16},\qquad
H(z)=A(z)\sin\Psi(z).
\]
These functions are smooth on the whole real line. As \,|z|\to\infty\,
\[
\Psi(z)\sim \operatorname{sgn}(z)|z|^{5/4},\quad
\Psi'(z)\sim \tfrac54 |z|^{1/4},\quad
\Psi''(z)=O(|z|^{-3/4}),\quad
A(z)\sim |z|^{-9/8}.
\]
Differentiating gives
\[
H'=A'\sin\Psi+A\Psi'\cos\Psi
=\tfrac54 |z|^{-7/8}(1+o(1))\cos\Psi
+O(|z|^{-17/8}),
\]
and
\[
H''=-A(\Psi')^2\sin\Psi
+2A'\Psi'\cos\Psi
+(A''+A\Psi'')\sin\Psi.
\]
The leading term in (H'') has amplitude (O(|z|^{-5/8})); all other terms are (O(|z|^{-15/8})) or smaller. Consequently (H,H',H''\in L^2(\mathbb R)), since the square of the leading (H'') envelope is (O(|z|^{-5/4})). Thus (H\in H^2(\mathbb R)).

On the other hand,
\[
\int_{1}^{\infty}|H'(z)|\,dz
\gtrsim \int_{z_0}^{\infty}z^{-7/8}|\cos\Psi(z)|\,dz=\infty.
\]
For the last divergence, set (t=\Psi(z)\); then (dz\asymp t^{-1/5}dt) and (z^{-7/8}\asymp t^{-7/10}), so the integral is comparable to
\[
\int^{\infty}t^{-9/10}|\cos t|\,dt,
\]
which diverges. The asymptotic lower bound can be made rigorous by restricting to fixed-width subintervals around the successive maxima of \,|\cos t|\, and using the uniform asymptotic expansion above.

## 3. Divergence-free axisymmetric field

Choose (k\in C_c^\infty((1,2))), nonzero, with
\[
\int_0^\infty r k(r)\,dr=0.
\]
Set
\[
F(r)=-\frac1r\int_0^r s k(s)\,ds.
\]
Then (F\in C_c^\infty((0,\infty))), and
\[
\frac1r\partial_r(rF)=-k.
\]
Define the axisymmetric no-swirl field
\[
u^r(r,z)=F(r)H'(z),\qquad
u^z(r,z)=k(r)H(z),\qquad u^\theta=0.
\]
It is smooth, vanishes near the axis, and
\[
\frac1r\partial_r(ru^r)+\partial_z u^z
=(-k)H'+kH'=0.
\]
Because (F,k) are smooth and compactly supported in (r), and (H\in H^2(\mathbb R)), the Cartesian vector field belongs to (H^1(\mathbb R^3)). In particular,
\[
\int_{\mathbb R}\int_0^\infty
(|u|^2+|\nabla u|^2)r\,dr\,dz<\infty.
\]

## 4. The global weighted pairing still fails

For any radial weight \,\phi\, that is positive on a subset of the support of (F) of positive measure (in particular (\phi(r)=r^2/(1+r^2))),
\[
\int_{\mathbb R}\int_0^\infty
|\phi(r)u^r(r,z)|\,dr\,dz
=
\left(\int_0^\infty\phi(r)|F(r)|\,dr\right)
\left(\int_{\mathbb R}|H'(z)|\,dz\right)
=\infty.
\]
Thus even finite kinetic energy plus finite instantaneous enstrophy does not make the constant-in-(z) weighted strain test an absolutely convergent Lebesgue pairing.

## 5. What this does and does not prove

**Proved:** the global weighted pairing cannot be justified solely from a pointwise-in-time (H^1(\mathbb R^3)) bound and incompressibility.

**Not proved:** that the pairing diverges for any Navier–Stokes solution, that the example is invariant under the flow, or that it creates a singularity.

A PDE proof may still recover a meaningful identity through:
- axial cutoffs with errors controlled uniformly as the cutoff expands;
- an evolution estimate for the axial low-frequency component;
- a distributional pairing with a specified limiting procedure;
- additional weighted decay propagated by the equation.

Pressure and mixed-gradient terms remain separate estimates. Any proposed closure must establish the cutoff limit along an actual solution, not merely for a kinematic field.

## 6. Consequence for the blow-up programme

This is a sharper obstruction to the compact radial-weight route: improving a velocity estimate from (L^2) to (H^1) is still insufficient to justify the global axial zero-frequency test. The next useful step is therefore not another radial weight, but a localized-in-(z) identity whose axial cutoff error is controlled by quantities available in the Leray energy class or by a rigorously propagated stronger norm.
