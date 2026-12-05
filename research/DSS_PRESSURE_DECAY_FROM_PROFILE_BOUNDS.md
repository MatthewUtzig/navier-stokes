# Deriving DSS pressure decay from velocity-profile bounds

**Date:** 2026-12-05

**Status:** analytic conditional lemma; it derives the pressure-decay input used by the spherical energy-trace argument from the profile's velocity and second-derivative bounds.

## 1. Purpose

The DSS energy-trace identity uses a pressure-flux estimate of the form
\[
|\nabla q(s,y)|\le C(1+|y|)^{-3},
\qquad
|q(s,y)-c(s)|\le C(1+|y|)^{-2}.
\]
Those bounds have sometimes been carried as separate strong-profile hypotheses.

This note shows that they follow from the divergence-free velocity structure and the decay
\[
|W|\lesssim (1+|y|)^{-1},\quad
|\nabla W|\lesssim (1+|y|)^{-2},\quad
|\nabla^2W|\lesssim (1+|y|)^{-3},
\]
provided q is the canonical Leray pressure (no added nonconstant harmonic component). The constants are uniform in similarity time whenever the profile bounds are uniform in similarity time.

## 2. Statement

Let W(s,·) be a smooth divergence-free vector field on R^3, and suppose uniformly in s that
\[
\begin{aligned}
|W(s,y)|&\le C_0(1+|y|)^{-1},\\
|\nabla W(s,y)|&\le C_1(1+|y|)^{-2},\\
|\nabla^2W(s,y)|&\le C_2(1+|y|)^{-3}.
\end{aligned}
\tag{1}
\]
Let q be the canonical pressure satisfying
\[
-\Delta q=\partial_i\partial_j(W_iW_j),
\tag{2}
\]
with the usual Leray/Riesz-transform normalization.

Then there is a constant C, depending only on C_0,C_1,C_2 and local smooth bounds, such that
\[
\boxed{
|\nabla q(s,y)|\le C(1+|y|)^{-3}.
}
\tag{3}
\]
Moreover, there is a scalar c(s) such that
\[
\boxed{
|q(s,y)-c(s)|\le C(1+|y|)^{-2}.
}
\tag{4}
\]

## 3. Divergence structure and moment cancellation

Define
\[
F_i:=W_j\partial_jW_i.
\]
Since div W=0,
\[
F_i=\partial_j(W_iW_j).
\tag{5}
\]
The profile bounds imply
\[
|F(y)|\le C(1+|y|)^{-3},
\qquad
|\nabla F(y)|\le C(1+|y|)^{-4}.
\tag{6}
\]
Indeed,
\[
\partial_\ell F_i
=(\partial_\ell W_j)(\partial_jW_i)
+W_j\partial_\ell\partial_jW_i,
\]
and both terms decay as (1+|y|)^(-4).

The divergence identity (5) gives a key cancellation. For R≥1,
\[
\begin{aligned}
\left|\int_{B_R}F_i(y)\,dy\right|
&=\left|\int_{\partial B_R}W_i(W\cdot n)\,dS\right|\\
&\le 4\pi R^2 C_0^2(1+R)^{-2}
\le 4\pi C_0^2.
\end{aligned}
\tag{7}
\]
For R≤1 the same integral is bounded by local smoothness. Therefore
\[
\sup_{R>0}\left|\int_{B_R}F(y)\,dy\right|<\infty.
\tag{8}
\]
Although |F| is only O(r^(-3)) and need not be integrable at infinity, its vector integral over centered balls is uniformly bounded.

## 4. Pressure-gradient singular integral

Let G(y)=1/(4π|y|), the fundamental solution of -Δ in R^3. From (2) and (5),
\[
-\Delta q=\partial_iF_i,
\qquad
\partial_kq=\partial_k\partial_iG*F_i.
\tag{9}
\]
For z≠0, the kernel is
\[
K_{ki}(z)
=\frac{1}{4\pi}
\frac{3z_kz_i-|z|^2\delta_{ki}}{|z|^5}.
\tag{10}
\]
Distributionally, the Hessian also has a local delta contribution, which is bounded by C|F(y)| and hence is O((1+|y|)^(-3)). The principal-value kernel satisfies
\[
|K(z)|\le C|z|^{-3},
\qquad
|\nabla K(z)|\le C|z|^{-4},
\tag{11}
\]
and has zero spherical mean:
\[
\int_{S^2}(3\theta_k\theta_i-\delta_{ki})\,d\theta=0.
\tag{12}
\]
The integral representation is convergent at infinity because |K(x-y)F(y)|=O(|y|^(-6)) for |y|≫|x|.

## 5. Three-region estimate

Fix x with R=|x| sufficiently large. Split the principal-value integral into
\[
N=\{|x-y|<R/2\},\quad
I=\{|y|\le R/2\},\quad
O=\{|y|>R/2,\ |x-y|\ge R/2\}.
\]
These regions are disjoint and cover R^3 up to their boundaries.

### 5.1 Near region

Put z=x-y. On |z|<R/2 we have |x-z|≥R/2, so (6) gives
\[
|\nabla F(x-z)|\le CR^{-4}.
\]
The zero spherical mean (12) cancels the constant F(x) term on the centered ball:
\[
\operatorname{p.v.}\int_{|z|<R/2}K(z)F(x-z)\,dz
=
\int_{|z|<R/2}K(z)(F(x-z)-F(x))\,dz.
\]
Consequently,
\[
|I_N|
\le CR^{-4}\int_0^{R/2}\rho^{-3}\rho\,\rho^2\,d\rho
\le CR^{-3}.
\tag{13}
\]

### 5.2 Inner region

For |y|≤R/2, Taylor's theorem for the kernel gives
\[
K(x-y)=K(x)+O(R^{-4}|y|).
\]
Using (8), (11), and (6),
\[
\begin{aligned}
|I_I|
&\le CR^{-3}\left|\int_{B_{R/2}}F(y)\,dy\right|
+CR^{-4}\int_{B_{R/2}}|y||F(y)|\,dy\\
&\le CR^{-3}+CR^{-4}\int_0^{R/2}
r(1+r)^{-3}r^2\,dr\\
&\le CR^{-3}.
\end{aligned}
\tag{14}
\]
The bounded ball moment (8) is what removes the otherwise possible R^(-3) log R contribution from the inner region.

### 5.3 Outer region

Split O into R/2<|y|<2R and |y|≥2R. On the first part, |x-y|≥R/2, so
\[
|I_{O,1}|
\le CR^{-3}\,R^{-3}\,R^3
\le CR^{-3}.
\tag{15}
\]
On |y|≥2R, |x-y|≥|y|/2, hence
\[
|I_{O,2}|
\le C\int_{2R}^{\infty}
r^{-3}r^{-3}r^2\,dr
\le CR^{-3}.
\tag{16}
\]

Combining (13)–(16) with the local delta term proves (3) for large R. Smoothness handles bounded y, giving the global estimate.

## 6. Pressure normalization

For each direction theta, (3) implies that q(r theta) has a finite limit q_infinity(theta) as r tends to infinity and
\[
|q(r\theta)-q_\infty(\theta)|
\le C\int_r^\infty \rho^{-3}\,d\rho
\le Cr^{-2}.
\tag{17}
\]
For any two directions theta_1,theta_2, join r theta_1 to r theta_2 by a great-circle arc of length at most pi r. Then
\[
|q(r\theta_1)-q(r\theta_2)|
\le \pi r\sup_{|y|=r}|\nabla q(y)|
\le Cr^{-2}.
\]
Taking r to infinity shows q_infinity(theta) is independent of theta. Call the common value c(s). Equation (17) yields (4).

## 7. Consequence for the DSS energy-trace argument

Under (1), the pressure-gradient and normalized-pressure decay estimates used in the DSS spherical energy-flux identity are consequences, not independent assumptions, for the canonical pressure. Thus the pressure-decay hypothesis in the critical-L3 trace argument can be replaced by the profile's second-derivative decay bound and the canonical pressure normalization.

This does not remove the need to certify the second-derivative profile bound, nor does it verify the missing numerical profile certificate. It only removes a separate pressure-decay obligation once (1) is established.

## 8. Verification boundary

The analytic proof uses:
- divergence-free structure in (5) and the bounded centered-ball moment (8);
- the C^2 spatial decay in (6);
- the zero-mean Hessian kernel in (12);
- the canonical pressure representation (9).

The companion checker verifies the radial exponent ledger and angular cancellation bookkeeping. It does not prove the singular-integral representation or the PDE hypotheses.
