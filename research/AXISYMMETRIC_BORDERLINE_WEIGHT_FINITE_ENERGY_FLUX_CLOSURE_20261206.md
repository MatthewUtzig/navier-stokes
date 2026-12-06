# A finite-energy admissible borderline weight for the axisymmetric swirl commutator

Date: 2026-12-06 UTC
Status: conditional weighted estimate and endpoint-flux lemma for smooth axisymmetric fields; not a blow-up theorem.

## 1. The weight

Set
\[
L(r)=\frac{r^2}{1+r^2},\qquad
\phi(r)=\frac{L(r)}r=\frac{r}{1+r^2}.
\]
Then
\[
\phi+r\phi'=L'(r)=\frac{2r}{(1+r^2)^2}\geq0.
\]
Unlike a compact cutoff, this weight has a \(1/r\) tail. The previous no-go theorem shows that this tail is necessary for a nonzero globally sign-preserving nonnegative weight.

The weight itself has infinite cylindrical radial mass, but its solution-weighted swirl observable can be finite.

## 2. Lifted energy quantities

For \(\xi=\xi(r,z)\), define (suppressing the common factor \(|S^3|\))
\[
E=\int_{\mathbb R}\int_0^\infty r^3|\xi|^2\,dr\,dz,
\qquad
D_r=\int_{\mathbb R}\int_0^\infty r^3|\partial_r\xi|^2\,dr\,dz.
\]
Assume \(\xi\) is smooth, has sufficient decay in \(z\), and \(E+D_r<\infty\).

The weighted observable associated with \(\phi\) is
\[
W=\int_{\mathbb R}\int_0^\infty
\phi(r)\,r|\xi|^2\,dr\,dz
=\int_{\mathbb R}\int_0^\infty L(r)|\xi|^2\,dr\,dz.
\]

## 3. Control of the weighted observable

Split at \(r=1\). For \(r\geq1\), \(L(r)\leq1\leq r^3\), so
\[
\int_{\mathbb R}\int_1^\infty L|\xi|^2\,dr\,dz\leq E.
\]

For \(0<r<1\), \(L(r)\leq r^2\). Cauchy–Schwarz and the four-dimensional radial Hardy inequality give
\[
\begin{aligned}
\int_{\mathbb R}\int_0^1 r^2|\xi|^2\,dr\,dz
&\leq
\left(\int_{\mathbb R}\int_0^1r^3|\xi|^2\right)^{1/2}
\left(\int_{\mathbb R}\int_0^1r|\xi|^2\right)^{1/2}\\
&\leq E^{1/2}D_r^{1/2}.
\end{aligned}
\]
Here the Hardy inequality is
\[
\int_{\mathbb R}\int_0^\infty r|\xi|^2\,dr\,dz
\leq
\int_{\mathbb R}\int_0^\infty r^3|\partial_r\xi|^2\,dr\,dz,
\]
with the sharp four-dimensional constant equal to one.

Therefore
\[
\boxed{W\leq E+\sqrt{E D_r}.}
\tag{1}
\]
Thus the noncompact sign-preserving weight has a finite solution-weighted observable controlled by the lifted \(L^2\) energy and radial gradient energy.

## 4. The endpoint flux at infinity

Let
\[
F(r)=\int_{\mathbb R}|\xi(r,z)|^2\,dz,\qquad
G(r)=\int_{\mathbb R}|\partial_r\xi(r,z)|^2\,dz.
\]
For smooth fields with the stated integrability,
\[
|F'(r)|\leq2\sqrt{F(r)G(r)}
\]
for almost every \(r\).

For \(R\geq1\), there exists \(s\in[R,R+1]\) with
\[
F(s)\leq\int_R^{R+1}F(r)\,dr
\leq R^{-3}E.
\]
Also,
\[
\begin{aligned}
\int_R^{R+1}|F'(r)|\,dr
&\leq2
\left(\int_R^{R+1}F\right)^{1/2}
\left(\int_R^{R+1}G\right)^{1/2}\\
&\leq2R^{-3}\sqrt{E D_r}.
\end{aligned}
\]
Consequently,
\[
F(R)\leq R^{-3}\left(E+2\sqrt{E D_r}\right),
\]
and hence
\[
\boxed{R F(R)\longrightarrow0\quad\text{as }R\to\infty.}
\tag{2}
\]
Since \(0\leq L(R)\leq1\), the outer boundary flux satisfies
\[
L(R)R F(R)\longrightarrow0.
\]
At the axis, smooth axisymmetric regularity and local \(z\)-integrability imply \(L(r)rF(r)=O(r^3F(r))\to0\).

Thus the endpoint term in the finite-interval integration-by-parts identity vanishes under these hypotheses.

## 5. Exact nonnegative commutator identity

For \(Q=-\partial_r(r\xi^2)\), integration by parts on \([a,R]\) gives
\[
\int_a^R\phi Q\,r\,dr
=\int_a^R L'(r)r\xi^2\,dr
-\big[L(r)r\xi(r)^2\big]_a^R.
\]
After integration in \(z\), the endpoint limits above yield
\[
\boxed{
\int_{\mathbb R}\int_0^\infty\phi Q\,r\,dr\,dz
=
\int_{\mathbb R}\int_0^\infty
\frac{2r^2}{(1+r^2)^2}|\xi|^2\,dr\,dz
\geq0.
}
\tag{3}
\]
Moreover, \(L'(r)r\leq2L(r)\), so the right side is finite and bounded by \(2W\).

## 6. What this advances—and what remains open

This resolves the scalar localization and endpoint-flux issue for this particular weight, conditional on the lifted \(H^1\)-type quantities and smoothness assumptions:

- The weight is nonnegative and globally sign-preserving.
- Its weighted swirl observable is controlled by \(E+\sqrt{ED_r}\).
- The outer boundary flux vanishes using a radial trace estimate.
- The resulting commutator is nonnegative and finite.

It does **not** close the full radial-strain estimate. The remaining work is to insert this weight into the complete coupled meridional/swirl identity and control every pressure, transport, diffusion, and cutoff-independent term without losing the sign or assuming the desired regularity.

In particular, (1) uses radial derivative energy, which is part of a smooth-solution enstrophy budget but is not uniformly bounded by the basic energy inequality alone. The estimate therefore cannot be promoted to an unconditional global bound.

**Conclusion:** the \(1/r\) tail is not merely a formal escape from the compact-cutoff no-go theorem. Under a natural lifted \(H^1\) hypothesis it yields a finite weighted observable and a vanishing boundary debt. The coupled PDE closure remains the decisive unresolved gate.


## 7. Sign orientation in the radial-strain equation

In the pressure-Poisson-recombined radial-strain equation, the swirl term appears as
\[
Q=-\xi^2-2r\xi\xi_r=-\partial_r(r\xi^2)
\]
with a **plus** sign on the right-hand side:
\[
D_ta=5a^2+6ab+2b^2+Q
+2r a_z u^z_r+p_{rr}+p_{zz}+\nu\Delta_5a.
\]
Therefore (3) says that this particular weighted spatial contribution is nonnegative. It must not be counted as a negative-strain production mechanism. In a compression argument based on negative \(a\), it is an opposing contribution at the level of this weighted identity. This is not a pointwise or material-trajectory statement: transport of the weight and all other terms still have to be included before drawing a dynamical conclusion.
