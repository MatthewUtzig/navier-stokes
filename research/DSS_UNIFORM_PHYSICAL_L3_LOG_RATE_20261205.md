# Uniform all-late-time physical critical-L3 growth from DSS tracking

**Date:** 2026-12-05  
**Status:** quantitative conditional corollary of the Alpöge–Buckmaster profile and stability estimates. It strengthens the existing positive-measure/sequence transfer to an all-sufficiently-late-times lower bound. It does not verify the missing profile certificate or independently prove profile existence.

## 1. Inputs from the claimed construction

Normalize the singular time to \(T=1\), write \(\tau=1-t=e^{-s}\), and set
\[
u(t,x)=\tau^{-1/2}U\left(s,\frac{x}{\sqrt{\tau}}\right).
\]

The paper supplies two relevant inputs.

**Uniform profile critical-tail lower bound.** After increasing \(R_0\) if necessary, there are \(c_0>0\) and \(R_0>0\) such that
\[
\boxed{
\int_{B_R}|W(s,y)|^3\,dy
\ge c_0\log(R/R_0)
\quad\text{for every }s\text{ and }R\ge R_0.
}
\tag{1}
\]
The paper states that the cubic integral is bounded above and below by positive multiples of \(\log R\), uniformly in similarity time, citing Barker–Prange, Corollary 1.1 with \(p=6\).

**Exponential profile tracking.** Theorem 1.1 gives
\[
\|\nabla_x(u(t)-u_1^*(t))\|_2
\le C(1-t)^{\lambda-1/4}.
\]
Under the similarity rescaling this is
\[
\boxed{
\|\nabla_y(U(s)-W(s))\|_2
\le C_1e^{-\lambda s}
}
\tag{2}
\]
for all sufficiently large \(s\), with \(\lambda>0\). The homogeneous Sobolev inequality gives
\[
\|U(s)-W(s)\|_6
\le C_S C_1e^{-\lambda s}.
\tag{3}
\]

The two inputs above are claims/estimates in the paper. This note composes them; it does not independently verify the certificate, the profile, or the stability theorem.

## 2. Growing-radius transfer

For every finite radius \(R\), Hölder gives
\[
\begin{aligned}
\|U(s)-W(s)\|_{L^3(B_R)}
&\le |B_R|^{1/6}\|U(s)-W(s)\|_6\\
&\le C_S C_1(4\pi/3)^{1/6}R^{1/2}e^{-\lambda s}.
\end{aligned}
\tag{4}
\]

Choose a growth exponent \(0<\eta<2\lambda\), and let
\[
R(s)=R_0e^{\eta s}.
\]
Then (4) becomes
\[
\boxed{
\|U(s)-W(s)\|_{L^3(B_{R(s)})}
\le A e^{-(\lambda-\eta/2)s},
\qquad
A=C_SC_1(4\pi/3)^{1/6}R_0^{1/2}.
}
\tag{5}
\]
The right side decays exponentially because \(\eta<2\lambda\).

At the same radius, (1) gives
\[
\|W(s)\|_{L^3(B_{R(s)})}
\ge \big(c_0\eta s\big)^{1/3}.
\tag{6}
\]
The profile lower bound grows, while the local tracking error decays. Therefore there is \(s_1\) such that for every \(s\ge s_1\),
\[
A e^{-(\lambda-\eta/2)s}
\le \frac12(c_0\eta s)^{1/3}.
\]
The triangle inequality yields
\[
\boxed{
\|U(s)\|_3^3
\ge \|U(s)\|_{L^3(B_{R(s)})}^3
\ge \frac{c_0\eta}{8}s
\quad(s\ge s_1).
}
\tag{7}
\]

Finally, critical \(L^3\) scaling is exact:
\[
\|u(t)\|_3^3=\|U(s)\|_3^3.
\]
Thus
\[
\boxed{
\|u(t)\|_3^3
\ge \frac{c_0\eta}{8}\log\frac1{1-t}
}
\tag{8}
\]
for every \(t\) sufficiently close to \(1\). Equivalently,
\[
\|u(t)\|_3
\ge \left(\frac{c_0\eta}{8}\log\frac1{1-t}\right)^{1/3}.
\]

This is an **all-late-time** lower bound, not merely a subsequence or positive-measure statement.

## 3. Convenient choice and generalization

Taking \(\eta=\lambda\) gives the simplest constants:
\[
\boxed{
\|u(t)\|_3^3
\ge \frac{c_0\lambda}{8}\log\frac1{1-t}
}
\tag{9}
\]
for all sufficiently late times.

More generally, if the profile satisfies
\[
\int_{B_R}|W(s)|^3
\ge c_0\big(\log(R/R_0)\big)^p
\]
for some \(p>0\), the same argument gives
\[
\|u(t)\|_3^3
\ge \frac{c_0\eta^p}{8}
\left(\log\frac1{1-t}\right)^p
\]
for all sufficiently late times. The Alpöge–Buckmaster tail corresponds to \(p=1\).

## 4. Explicit rational onset certificate

Let \(A_{\rm hi}\) be a rational upper bound for \(A\), \(c_{\rm lo}>0\) a rational lower bound for \(c_0\), and \(\lambda_{\rm lo}>0\) a rational lower bound for \(\lambda\). Choose a rational radius-growth rate
\[
0<\eta<2\lambda_{\rm lo},\qquad
\beta_{\rm lo}=\lambda_{\rm lo}-\eta/2>0.
\]
Then the tracking error is bounded by \(A_{\rm hi}e^{-\beta_{\rm lo}s}\), while the profile cube-norm lower bound is \(c_{\rm lo}\eta s\). It is enough to make
\[
A_{\rm hi}^3e^{-3\beta_{\rm lo}s}
\le \frac{c_{\rm lo}\eta s}{8}.
\]
Since \(e^{-x}\le(1+x)^{-1}\) for \(x\ge0\), the following rational inequality is sufficient:
\[
\boxed{
8A_{\rm hi}^3
\le c_{\rm lo}\eta s(1+3\beta_{\rm lo}s).
}
\tag{10}
\]
The right side is increasing for \(s>0\). The smallest integer \(n_0\) satisfying (10) and exceeding the certified stability start time therefore proves
\[
\|u(t)\|_3^3\ge\frac{c_{\rm lo}\eta}{8}s
\quad\text{for every }s\ge n_0.
\]
No floating-point logarithm or exponential is required.

The choice \(\eta=\lambda_{\rm lo}\) gives \(\beta_{\rm lo}=\lambda_{\rm lo}/2\) and the simple coefficient in (9). Taking \(\eta\) closer to \(2\lambda_{\rm lo}\) improves the asymptotic lower-bound coefficient, but makes \(\beta_{\rm lo}\) smaller and increases the certified onset. The checker exposes this coefficient/onset tradeoff.

The checker accepts only one-sided rational enclosures. It verifies the algebra and finds the minimal integer onset; it does not certify \(A_{\rm hi}\), \(c_{\rm lo}\), or \(\lambda_{\rm lo}\) from the PDE or numerical profile.

## 5. Why this improves the existing transfer result

The existing DSS profile-to-physical transfer fixes a large radius first, then shifts a positive-measure high-profile phase interval forward until the tracking error is small. That proves essential-supremum divergence.

Here the radius grows with similarity time. The local \(L^3\) loss is only \(R^{1/2}\), while the global \(L^6\) tracking error decays like \(e^{-\lambda s}\). Choosing \(R(s)=R_0e^{\eta s}\) with \(\eta<2\lambda\) makes the error decay despite the growing ball. The uniform logarithmic profile mass then gives the lower bound at every sufficiently late time.

This does not contradict the endpoint regularity criterion. It supplies an explicit divergence rate for the critical norm. A smooth continuation across \(T\) would have bounded \(L^3\) norm near \(T\), contrary to (8).

## 6. Scope and outstanding obligations

The result is conditional on:
1. the uniform-in-\(s\) profile lower bound (1);
2. the global homogeneous-\(H^1\) tracking estimate (2) for the actual constructed solution;
3. the standard homogeneous Sobolev embedding and the exact similarity transform.

It does not establish the missing numerical certificate, reproduce the interval-arithmetic computation, prove the profile exists, or independently verify the paper's nonlinear stability argument. It is a strengthened consequence of those claimed inputs, not a standalone solution of the Millennium problem.

## Follow-up: near-optimal moving radius

`DSS_OPTIMAL_PHYSICAL_L3_RATE_MOVING_RADIUS_20261205.md` replaces the fixed exponential radius by `R(s)=R_0 e^{2\lambda s}/(1+s)^2`. Under the same two claimed inputs, this improves the conditional asymptotic coefficient to `liminf ||u(t)||_3^3 / log(1/(1-t)) >= 2 c_0 lambda`. Its exact-rational onset checker is `check_dss_optimal_physical_l3_rate.py`. This sharpens the transfer consequence only; the profile and stability hypotheses remain external.

## References

- L. Alpöge and T. Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, Theorem 1.1 and the discussion following it; repository paper: paper/finite-time-blow-up-navier-stokes.pdf.
- Barker and Prange, cited in the paper for the uniform logarithmic cubic-integral bounds (Corollary 1.1, \(p=6\)).
- L. Escauriaza, G. Seregin and V. Šverák, “L_{3,\infty}-solutions of Navier–Stokes equations and backward uniqueness,” Russian Mathematical Surveys 58 (2003), 211–250.

