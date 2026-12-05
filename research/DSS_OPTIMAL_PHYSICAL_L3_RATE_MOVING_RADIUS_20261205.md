# Near-optimal physical critical-L3 growth from a moving DSS radius

**Date:** 2026-12-05
**Parent:** \`DSS_UNIFORM_PHYSICAL_L3_LOG_RATE_20261205.md\`
**Status:** quantitative conditional improvement; no profile, certificate, or blow-up solution is constructed.

## 1. Inputs

Normalize the singular time to \(T=1\), write \(\tau=1-t=e^{-s}\), and use
\[
u(t,x)=\tau^{-1/2}U\left(s,\frac{x-x_0}{\sqrt\tau}\right).
\]
Assume the candidate profile \(W\) and the actual rescaled solution \(U\) satisfy, for all sufficiently large \(s\),
\[
\int_{B_R}|W(s,y)|^3\,dy
\ge c_0\log(R/R_0),\qquad R\ge R_0,
\tag{1}
\]
and
\[
\|\nabla_y(U(s)-W(s))\|_2\le C_1e^{-\lambda s},
\qquad c_0,R_0,C_1,\lambda>0.
\tag{2}
\]
By the homogeneous Sobolev inequality and finite-ball Hölder,
\[
\|U(s)-W(s)\|_{L^3(B_R)}
\le A R^{1/2}e^{-\lambda s},
\qquad
A_{\rm ball}=C_SC_1(4\pi/3)^{1/6}.
\tag{3}
\]
The constants in (1)–(2) are assumed to be valid for the same profile and the same physical solution. This note does not certify them.

## 2. Near-maximal radius with polynomial slack

The previous transfer chose \(R(s)=R_0e^{\eta s}\) with fixed \(\eta<2\lambda\), leaving an exponential error \(e^{-(\lambda-\eta/2)s}\). Its conservative half-profile triangle split gives coefficient \(c_0\eta/8\).

Instead choose the moving radius
\[
\boxed{R(s)=R_0\frac{e^{2\lambda s}}{(1+s)^2}.}
\tag{4}
\]
This approaches the maximal exponential growth rate \(e^{2\lambda s}\), but keeps a polynomial slack. Define \(A:=A_{\rm ball}R_0^{1/2}\). Substitution into (3) gives
\[
\boxed{
\|U(s)-W(s)\|_{L^3(B_{R(s)})}
\le A(1+s)^{-1}.
}
\tag{5}
\]
Meanwhile (1) gives
\[
\|W(s)\|_{L^3(B_{R(s)})}^3
\ge c_0\big(2\lambda s-2\log(1+s)\big).
\tag{6}
\]
The tracking error now tends to zero polynomially, while the profile norm grows like \(s^{1/3}\). The radius is admissible once the logarithm in (6) is positive.

## 3. Quantitative lower bound and sharp asymptotic coefficient

Let \(0<\kappa<2\lambda\) and \(0<\theta<1\). For \(s\ge1\),
\[
\log(1+s)=\int_0^s\frac{dt}{1+t}
\le \int_0^s\frac{dt}{\sqrt{1+t}}
=2(\sqrt{1+s}-1)
\le2\sqrt{s}.
\]
Consequently, if
\[
s\ge \left(\frac{4}{2\lambda-\kappa}\right)^2,
\tag{7}
\]
then
\[
2\lambda s-2\log(1+s)
\ge2\lambda s-4\sqrt{s}
\ge\kappa s.
\tag{8}
\]
Also, if
\[
A^3\le\theta^3c_0\kappa s^4,
\tag{9}
\]
then
\[
\frac{A}{1+s}\le\frac As
\le\theta(c_0\kappa s)^{1/3}.
\tag{10}
\]
Combining (5), (6), (8), and (10) with the triangle inequality yields
\[
\begin{aligned}
\|U(s)\|_3
&\ge \|U(s)\|_{L^3(B_{R(s)})}\\
&\ge \|W(s)\|_{L^3(B_{R(s)})}
-\|U(s)-W(s)\|_{L^3(B_{R(s)})}\\
&\ge(1-\theta)(c_0\kappa s)^{1/3}.
\end{aligned}
\]
Critical \(L^3\) scaling is invariant, so
\[
\boxed{
\|u(1-e^{-s})\|_3^3
\ge(1-\theta)^3c_0\kappa s
}
\tag{11}
\]
for every sufficiently large \(s\).

Since \(\kappa<2\lambda\) and \(\theta>0\) are arbitrary, taking \(\kappa\uparrow2\lambda\) and \(\theta\downarrow0\) gives
\[
\boxed{
\liminf_{t\uparrow1}
\frac{\|u(t)\|_3^3}{\log(1/(1-t))}
\ge2c_0\lambda.
}
\tag{12}
\]
This is the optimal asymptotic coefficient supplied by the two inputs (1)–(2): the profile mass grows at rate \(2c_0\lambda s\), and the polynomially damped tracking error is \(o(s^{1/3})\).

Relative to the prior fixed-\(\eta\), half-profile estimate, the old best coefficient approaches \(c_0\lambda/4\), whereas (12) gives \(2c_0\lambda\): a factor of eight improvement in the asymptotic lower-bound coefficient. This comparison concerns the transfer estimate, not an independently optimal Navier–Stokes blow-up rate.

## 4. Exact rational onset certificate

Suppose the profile/stability inputs are supplied as one-sided rational enclosures:
\[
A\le A_{\rm hi},\qquad c_0\ge c_{\rm lo}>0,\qquad
\lambda\ge\lambda_{\rm lo}>0.
\]
Choose rational \(0<\kappa<2\lambda_{\rm lo}\) and \(0<\theta<1\). It is sufficient to choose an integer \(s_0\) satisfying
\[
\boxed{
s_0\ge\max\left\{
1,\ s_{\rm stab},\
\left(\frac{4}{2\lambda_{\rm lo}-\kappa}\right)^2,\
\left(\frac{A_{\rm hi}^3}
{\theta^3c_{\rm lo}\kappa}\right)^{1/4}
\right\}.
}
\tag{13}
\]
Then for every real \(s\ge s_0\),
\[
\|u(1-e^{-s})\|_3^3
\ge(1-\theta)^3c_{\rm lo}\kappa s.
\tag{14}
\]
The companion checker uses exact fractions, integer ceiling, and an exact integer fourth-root search. It does not evaluate logarithms, exponentials, or floating-point thresholds.

Run:
\`\`\`sh
python3 research/check_dss_optimal_physical_l3_rate.py
\`\`\`

The checker validates the sufficient onset inequalities, monotonicity for later \(s\), and convergence of certified coefficients to \(2c_{\rm lo}\lambda_{\rm lo}\). It does not certify \(A_{\rm hi},c_{\rm lo},\lambda_{\rm lo}\) from the PDE or a numerical profile.

## 5. Proof boundary and next obligation

This result is conditional on:
1. the uniform-in-\(s\), all-radii logarithmic profile lower bound (1);
2. the global homogeneous-\(H^1\) tracking estimate (2) for the actual nonlinear solution;
3. the exact similarity transform and homogeneous Sobolev embedding.

It does not verify the Alpöge–Buckmaster certificate, prove profile existence, or independently establish the nonlinear stability theorem. Its contribution is to sharpen the consequence of those claimed inputs and to provide a rational finite-onset certificate once their constants are available.

**Next decisive obligation:** obtain certified one-sided enclosures for the uniform profile-tail constant \(c_0\), the tracking rate \(\lambda\), and the Sobolev/tracking prefactor \(A\), all tied to the same exact solution and normalization.
