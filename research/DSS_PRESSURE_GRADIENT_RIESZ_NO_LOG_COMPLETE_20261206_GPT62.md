# Canonical Riesz-pressure gradient: complete no-log tail estimate

**Date:** 2026-12-06  
**Status:** conditional analytic lemma with explicit truncation and boundary accounting. It is not a profile construction or a blow-up theorem.

## Theorem

Let \(F=(F_{ij})\in C^2(\mathbb R^3)\) be a tensor field. Assume that \(F\) and its first two derivatives are bounded on compact sets and, for \(|x|\ge 2\),
\[
 |F(x)|\le C_0 |x|^{-2},\qquad
 |\nabla F(x)|\le C_1 |x|^{-3},\qquad
 |\nabla^2 F(x)|\le C_2 |x|^{-4}.
\]
Let \(q=R_iR_jF_{ij}\) be the canonical whole-space Riesz pressure, with any fixed standard sign convention. Then
\[
 |\nabla q(x)|\le C(1+|x|)^{-3}.
\]
The constant depends only on the displayed decay constants and the compact-core bounds. The estimate is uniform in a parameter \(s\) whenever all these bounds are uniform in \(s\).

For \(F=W\otimes W\), the assumptions follow from
\[
 |W|\lesssim r^{-1},\quad |\nabla W|\lesssim r^{-2},\quad
 |\nabla^2W|\lesssim r^{-3}
\]
outside a fixed ball, together with smoothness on the core.

## Kernel representation and local term

For each pair \(i,j\), the distribution kernel of \(T_{ij}=R_iR_j\) has the form
\[
 T_{ij}f=c_{ij}f+\operatorname{p.v.}(K_{ij}*f),
\]
where \(K_{ij}\) is homogeneous of degree \(-3\), has zero spherical mean, and satisfies
\[
 |K_{ij}(h)|\le C|h|^{-3},\qquad
 |\nabla K_{ij}(h)|\le C|h|^{-4}\quad(h\ne0).
\]
The local multiple of the identity contributes \(O(|\nabla F(x)|)=O(|x|^{-3})\) to \(\nabla q\). It must not be silently discarded.

Distributional commutation of constant-coefficient Fourier multipliers gives
\[
 \partial_k q=T_{ij}(\partial_kF_{ij}).
\]
Set \(g=\partial_kF_{ij}\), \(R=|x|\), and take \(R\ge4\). Then
\[
 |g(z)|\lesssim |z|^{-3},\qquad
 |\nabla g(z)|\lesssim |z|^{-4}
\]
outside the core.

## Near region: cancellation at the singularity

The principal-value contribution on \(|h|<R/2\), with \(h=x-z\), is
\[
 \operatorname{p.v.}\int_{|h|<R/2}K_{ij}(h)g(x-h)\,dh.
\]
Because \(K_{ij}\) has zero spherical mean, each truncated annulus has zero integral. Thus one may subtract \(g(x)\):
\[
 \int_{|h|<R/2}K_{ij}(h)[g(x-h)-g(x)]\,dh.
\]
For \(|h|<R/2\), the segment joining \(x\) and \(x-h\) stays at radius at least \(R/2\). Hence
\[
 |g(x-h)-g(x)|\le C R^{-4}|h|.
\]
In polar coordinates the absolute bound is
\[
 C R^{-4}\int_0^{R/2}\rho^{-3}\rho\,\rho^2\,d\rho
 \le C R^{-3}.
\]
This explicitly uses the derivative of \(g\), i.e. the second derivative of \(F\).

## Exterior region: transfer the derivative to the kernel

On \(|h|\ge R/2\), the kernel is nonsingular and \(g(x-h)=\partial_kF(x-h)\). First truncate to
\[
 \Omega_{R,M}=\{h:R/2<|h|<M\},\qquad M>2R.
\]
Integration by parts in \(z=x-h\) gives a bulk term bounded by
\[
 \int_{\Omega_{R,M}}|\nabla K_{ij}(h)|\,|F(x-h)|\,dh
\]
and boundary terms on the two spheres.

### Inner boundary

At \(|h|=R/2\), \(|K(h)|\lesssim R^{-3}\), \(|F(x-h)|\lesssim R^{-2}\), and the surface area is \(O(R^2)\). Its contribution is \(O(R^{-3})\).

### Outer boundary

At \(|h|=M\), for \(M>2R\), \(|x-h|\ge M/2\). Thus \(|K(h)F(x-h)|\lesssim M^{-5}\), and the surface area is \(O(M^2)\). The outer boundary is \(O(M^{-3})\), which tends to zero as \(M\to\infty\).

### Middle bulk: \(R/2<|h|\le2R\)

Here \(|\nabla K(h)|\lesssim R^{-4}\) and \(|x-h|\le3R\). The compact-core bound and the \(r^{-2}\) decay imply
\[
 \int_{|z|\le3R}|F(z)|\,dz
 \le C+C\int_2^{3R}r^{-2}r^2\,dr
 \le C R.
\]
Therefore this part is \(O(R^{-3})\).

### Far bulk: \(|h|>2R\)

Now \(|x-h|\ge|h|/2\), so
\[
 |\nabla K(h)|\,|F(x-h)|\lesssim |h|^{-4}|h|^{-2}=|h|^{-6}.
\]
Consequently
\[
 \int_{|h|>2R}|h|^{-6}\,dh
 \lesssim\int_{2R}^\infty r^{-4}\,dr
 \lesssim R^{-3}.
\]

Combining the near term, both exterior bulk regions, the two boundary limits, and the local identity term yields
\[
 \boxed{|\nabla q(x)|\le C R^{-3}\quad(R\ge4).}
\]
Smoothness controls the bounded core, giving the stated \((1+R)^{-3}\) form.

## Pressure-gauge condition

The estimate is for the canonical Riesz pressure. Solving only the Poisson equation
\[
 \Delta q=-\partial_i\partial_jF_{ij}
\]
determines \(q\) only up to a harmonic function of \(x\) (which may depend on \(s\)). A nonconstant harmonic addition changes \(\nabla q\). A profile argument must therefore either:
1. define pressure by the canonical whole-space Riesz transform with the required decay/normalization; or
2. prove that the harmonic remainder has zero gradient (or independently satisfies the same \(O(r^{-3})\) bound).

A function of similarity time alone is harmless because its spatial gradient vanishes.

## Navier–Stokes DSS specialization

For \(F=W\otimes W\), the no-log estimate is available provided the profile really has the three stated velocity derivative bounds and the canonical pressure gauge. The paper/Lean correspondence must establish these hypotheses for the actual profile, rather than infer them from the numerical candidate. In particular, the velocity decay alone must first be upgraded to the derivative bounds by the cited interior estimate, with constants uniform over the similarity period.

This lemma removes the logarithm in the pressure-gradient tail estimate. It does **not** establish a nonzero DSS profile, verify the Alpöge–Buckmaster certificate, perform physical finite-energy matching, or prove finite-time blow-up.

## Proof-audit checklist

- [x] Near singularity is handled by zero spherical mean and a first-order difference.
- [x] The local delta/identity term of \(R_iR_j\) is retained.
- [x] Exterior integration by parts is performed on a finite annulus before taking the outer radius to infinity.
- [x] Both inner and outer boundary terms are estimated.
- [x] The middle region uses the compact-core bound and the \(r^{-2}\) tensor decay.
- [x] The far region uses \(|x-h|\ge|h|/2\).
- [x] The harmonic pressure gauge is stated explicitly.
- [ ] Verify that the candidate DSS profile satisfies all derivative bounds uniformly in similarity time.
- [ ] Verify the canonical pressure normalization for the specific profile construction.
