# C¹ tail control of the canonical DSS pressure

**Date:** 2026-12-05

**Status:** conditional analytic lemma. It derives the canonical pressure-value decay needed by pressure-flux arguments from only the velocity and first-derivative tail bounds. No Hessian bound is assumed.

## 1. Statement

Let \(W(s,\cdot):\mathbb R^3\to\mathbb R^3\) be smooth and divergence-free, with bounds uniform in similarity time:
\[
|W(s,y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_1(1+|y|)^{-2}.
\tag{1}
\]
Define
\[
F_i=W_j\partial_jW_i=\partial_j(W_iW_j),
\tag{2}
\]
where the equality uses \(\nabla\cdot W=0\). Let \(G(y)=(4\pi|y|)^{-1}\), so \(-\Delta G=\delta_0\), and choose the canonical Leray pressure
\[
-\Delta q=\partial_iF_i,\qquad q=\partial_iG*F_i
=\partial_i\partial_jG*(W_iW_j).
\tag{3}
\]
The convolution in the first representation is absolutely convergent. Then
\[
\boxed{|q(s,y)-c(s)|\le C(1+|y|)^{-2}.}
\tag{4}
\]
For the normalization in (3), \(c(s)=0\). An arbitrary time-dependent additive pressure gauge is absorbed into \(c(s)\).

For \(R=|y|\ge1\), the proof below gives the explicit tail constant
\[
C_{q,*}=C_0^2+\frac{41}{2}C_0C_1,
\qquad |q(s,y)-c(s)|\le C_{q,*}R^{-2}.
\tag{5}
\]
The all-radius \(O((1+R)^{-2})\) statement follows by enlarging the constant on a bounded set. In particular, no pointwise bound on \(\nabla^2W\) is needed.

## 2. Proof

From (1),
\[
|F(y)|\le C(1+|y|)^{-3}.
\tag{5}
\]
The divergence form in (2) gives a bounded centered-ball moment. For every \(R>0\),
\[
\begin{aligned}
\left|\int_{B_R}F_i(y)\,dy\right|
&=\left|\int_{\partial B_R}W_i(W\cdot n)\,dS\right|\\
&\le 4\pi C_0^2\frac{R^2}{(1+R)^2}
\le 4\pi C_0^2.
\end{aligned}
\tag{6}
\]
This cancellation is essential: the absolute integral of the \(O(r^{-3})\) bound need not be finite.

Put \(J_i(z)=\partial_iG(z)\). For \(z\ne0\),
\[
|J(z)|\le C|z|^{-2},\qquad
|\nabla J(z)|\le C|z|^{-3}.
\tag{7}
\]
The kernel \(J\) is locally integrable at the origin. At infinity, \(J(x-y)F(y)=O(|y|^{-5})\), so (3) is absolutely convergent.

Fix \(x\) with \(R=|x|\ge2\), and split the integral into
\[
N=\{|x-y|<R/2\},\quad
I=\{|y|\le R/2\},\quad
O=\{|y|>R/2,\ |x-y|\ge R/2\}.
\]
These regions cover \(\mathbb R^3\) up to their boundaries.

### 2.1 Near region

On \(N\), \(|y|\ge R/2\), hence \(|F(y)|\le CR^{-3}\). Therefore
\[
\begin{aligned}
\left|\int_N J(x-y)F(y)\,dy\right|
&\le CR^{-3}\int_{|z|<R/2}|z|^{-2}\,dz\\
&\le CR^{-3}\,R
\le CR^{-2}.
\end{aligned}
\tag{8}
\]
Unlike the pressure-gradient kernel, \(J\sim |z|^{-2}\) is locally integrable without subtracting a Taylor polynomial.

### 2.2 Inner region

For \(|y|\le R/2\), Taylor's theorem and (7) give
\[
J(x-y)=J(x)+O(R^{-3}|y|).
\]
The constant term is controlled by (6):
\[
\left|J(x)\cdot\int_{B_{R/2}}F(y)\,dy\right|
\le CR^{-2}.
\tag{9}
\]
For the remainder, (5) yields
\[
\begin{aligned}
R^{-3}\int_{B_{R/2}}|y||F(y)|\,dy
&\le CR^{-3}\int_0^{R/2}
r^3(1+r)^{-3}\,dr\\
&\le CR^{-3}R
\le CR^{-2}.
\end{aligned}
\tag{10}
\]
Thus the inner contribution is \(O(R^{-2})\).

### 2.3 Outer region

On the shell \(R/2<|y|<2R\) inside \(O\), both \(|x-y|\) and \(|y|\) are at least \(R/2\). Hence
\[
\left|\int_{O\cap\{|y|<2R\}}JF\,dy\right|
\le CR^{-2}R^{-3}R^3
\le CR^{-2}.
\tag{11}
\]
For \(|y|\ge2R\), \(|x-y|\ge |y|/2\), so
\[
\left|\int_{|y|\ge2R}J(x-y)F(y)\,dy\right|
\le C\int_{2R}^\infty r^{-2}r^{-3}r^2\,dr
\le CR^{-2}.
\tag{12}
\]
Combining (8)–(12) proves (4) for \(R\ge2\). The convolution representation and the local integrability of \(J\) give a uniform bound on bounded \(y\), completing the proof.

### 2.4 Explicit coefficient in the tail bound

Write \(C_F=C_0C_1\). For \(R=|x|\ge1\), the four-region proof above can be tracked as follows.

- Near region: \((1+|y|)^{-3}\le(1+R/2)^{-3}\le8R^{-3}\), while \(\int_{|z|<R/2}|J(z)|\,dz=R/2\). The contribution is at most \(4C_FR^{-2}\).
- Inner constant term: the centered-ball flux moment is at most \(4\pi C_0^2\), and \(|J(x)|=(4\pi R^2)^{-1}\). The contribution is at most \(C_0^2R^{-2}\).
- Inner Taylor remainder: \(\|\nabla J(z)\|_{\mathrm{op}}\le(2\pi)^{-1}|z|^{-3}\), hence it is at most \(4(\pi R^3)^{-1}\cdot 4\pi C_F\int_0^{R/2}r^3(1+r)^{-3}\,dr\le8C_FR^{-2}\).
- Outer shell: \(|J(x-y)|\le(\pi R^2)^{-1}\), and
  \[
  \int_{R/2<|y|<2R}|F(y)|\,dy
  \le4\pi C_F\int_{R/2}^{2R}\frac{r^2}{(1+r)^3}\,dr
  \le4\pi C_F\log4<8\pi C_F.
  \]
  Thus this contribution is at most \(8C_FR^{-2}\).
- Far region: \(|x-y|\ge|y|/2\), giving
  \[
  \int_{|y|\ge2R}|J(x-y)F(y)|\,dy
  \le4C_F\int_{2R}^{\infty}r^{-3}\,dr
  =\frac12C_FR^{-2}.
  \]

Adding the contributions gives
\[
|q(s,x)-c(s)|\le
\left(C_0^2+\left(4+8+8+\frac12\right)C_0C_1\right)R^{-2}
=\left(C_0^2+\frac{41}{2}C_0C_1\right)R^{-2}.
\]
The additive pressure gauge does not affect the spherical flux because \(\int_{\partial B_R}W\cdot n\,dS=0\).

## 3. Consequence for pressure flux

For a sphere of radius \(R\), (1) and (4) imply
\[
\left|\int_{\partial B_R}q\,W\cdot n\,dS\right|
\le CR^{-2}R^{-1}R^2
\le CR^{-1}\longrightarrow0.
\tag{13}
\]
Thus the pressure-value decay needed to discard the far-field spherical pressure flux follows from the \(C^1\) profile tail alone.

## 4. What this does not prove

- It does **not** give the pointwise estimate \(|\nabla q|\lesssim (1+|y|)^{-3}\). That stronger gradient estimate needs additional regularity, such as a Hessian tail bound, or a different pressure-gradient argument.
- It does not construct a DSS profile, verify the missing numerical certificate, prove stability, or establish finite-time blow-up.
- It applies to the canonical Leray pressure. Adding a nonconstant harmonic pressure component invalidates the stated normalization and must be treated separately.

The result removes a second-derivative hypothesis from the pressure-*value* and pressure-*flux* part of the DSS far-field audit; it does not remove derivative hypotheses from other parts of the profile argument.
