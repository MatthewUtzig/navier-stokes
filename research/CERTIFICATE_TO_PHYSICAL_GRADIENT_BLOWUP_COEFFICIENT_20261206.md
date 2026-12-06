# Certificate-to-physical-gradient blowup coefficient

**Date:** 2026-12-06
**Status:** conditional analytic corollary; not a certificate verification and not an independent blowup theorem.
**Target:** the unforced, three-dimensional incompressible Navier–Stokes equations.

## 1. Purpose

This note isolates a direct quantitative bridge from the Appendix B nontriviality condition and the weighted profile-correction estimate in Alpöge–Buckmaster, Theorems 7.1 and 1.1, to a positive physical-gradient blowup coefficient.

It avoids the earlier radial-trace route. No radial trace, pointwise radial profile witness, or exterior tail-to-trace implication is used in this argument.

The result remains conditional on the paper's analytic theorems and on the missing numerical certificate. It does not verify that certificate.

## 2. Normalized profile space and certificate data

Let \(K\) be the compact parameter box in the certificate. For each \(\alpha\in K\), let \(W^a_\alpha(\theta,y)\) denote the approximate profile, normalized to one period \(0\leq\theta\leq1\). Define

\[
\mathcal H=L^2\big((0,1)_\theta\times\mathbb R^3_y\big),
\qquad
A(\alpha)=\|\nabla_y W^a_\alpha\|_{\mathcal H}.
\]

Let \(w(y)\geq w_*>0\) be the spatial weight and let \(\epsilon_c\) be the profile-correction size in Theorem 7.1.

The certificate's nontriviality condition is, in this notation,

\[
4\epsilon_c^2
<
w_* A(\alpha)^2
\qquad (\alpha\in K).
\tag{2.1}
\]

The parameter dependence and uniform decay assumptions in the certificate make \(A(\alpha)\) continuous on compact \(K\). Thus (2.1) gives a strictly positive uniform gap. For a numerical coefficient, an independent verifier should emit rational enclosures

\[
A_*^-\leq\inf_{\alpha\in K}A(\alpha),\qquad
0< w_*^-\leq w_*,\qquad
0\leq\epsilon_c\leq\epsilon_c^+.
\tag{2.2}
\]

The lower bound \(A_*^-\) must cover the entire parameter box; evaluating a single sampled parameter is not sufficient.

## 3. Weighted correction implies an unweighted gradient gap

Let \(\alpha_*\in K\) be the parameter selected by the profile-existence argument, let \(W\) be the resulting exact profile, and set

\[
v=W-W^a_{\alpha_*}.
\]

The weighted estimate used in Theorem 7.1 has the form

\[
\int_0^1\!\int_{\mathbb R^3}
\left(|\Delta v|^2+w(y)|\nabla v|^2\right)\,dy\,d\theta
\leq 4\epsilon_c^2.
\tag{3.1}
\]

Since \(w(y)\geq w_*\), it follows that

\[
\|\nabla v\|_{\mathcal H}
\leq \frac{2\epsilon_c}{\sqrt{w_*}}
\leq \frac{2\epsilon_c^+}{\sqrt{w_*^-}}.
\tag{3.2}
\]

By the reverse triangle inequality and (2.2),

\[
\begin{aligned}
\|\nabla W\|_{\mathcal H}
&\geq A(\alpha_*)-\|\nabla v\|_{\mathcal H}\\
&\geq A_*^- -\frac{2\epsilon_c^+}{\sqrt{w_*^-}}.
\end{aligned}
\tag{3.3}
\]

For a fully rational receipt, supply \(q\in\mathbb Q_{>0}\) satisfying

\[
q^2<w_*^-,
\qquad
A_*^-q>2\epsilon_c^+.
\tag{3.4}
\]

Then

\[
\boxed{
\eta_*^-:=A_*^- -\frac{2\epsilon_c^+}{q}>0,
\qquad
\|\nabla W\|_{\mathcal H}>\eta_*^-.
}
\tag{3.5}
\]

All checks in (3.4)–(3.5) are exact rational comparisons. The strict certificate inequality (2.1), together with compactness and continuity, guarantees that a rational \(q\) as in (3.4) exists when the enclosures in (2.2) are valid and sufficiently sharp.

The script accompanying this note checks only the rational arithmetic in a receipt. It does not establish (2.1), (3.1), or the validity of the interval enclosures.

## 4. A nonzero phase and relative periodicity

Write the exact profile's similarity-time period as \(S>0\), with normalized phase \(\theta=s/S\). Define

\[
F(\theta)=\|\nabla_y W(S\theta,\cdot)\|_{L^2_y}.
\]

Equation (3.5) states

\[
\int_0^1 F(\theta)^2\,d\theta>(\eta_*^-)^2.
\]

The profile is smooth, so \(F\) is continuous. Therefore there is a phase \(\theta_0\in[0,1]\) for which

\[
F(\theta_0)>\eta_*^-.
\tag{4.1}
\]

The discrete self-similarity relation may include an orthogonal isometry,

\[
W(s+S,y)=R W(s,R^{-1}y),\qquad R^TR=I.
\]

Orthogonal changes of variables preserve the Frobenius norm of the gradient and Lebesgue measure. Hence

\[
\|\nabla W(s+S)\|_{L^2_y}
=
\|\nabla W(s)\|_{L^2_y}.
\]

Consequently, (4.1) recurs at every phase

\[
s_n=S(\theta_0+n),\qquad n=0,1,2,\ldots.
\tag{4.2}
\]

The normalization by \(\theta\) is useful: no factor \(\sqrt S\) and no separate uniform lower bound on \(S\) are needed for this phase-selection argument.

## 5. Transfer to the physical solution

Theorem 1.1's profile-tracking conclusion supplies

\[
\|\nabla_y(U(s)-W(s))\|_{L^2_y}\longrightarrow0
\qquad(s\to\infty),
\tag{5.1}
\]

where \(U\) is the physical solution in backward similarity variables. Combining (4.1)–(5.1),

\[
\liminf_{n\to\infty}
\|\nabla_y U(s_n)\|_{L^2_y}
\geq\eta_*^-.
\tag{5.2}
\]

For \(\tau=T-t\), the similarity transformation is

\[
u(t,x)=\tau^{-1/2}
U\left(\log\frac{T}{\tau},\frac{x}{\sqrt\tau}\right).
\]

Thus

\[
\nabla_x u=\tau^{-1}\nabla_y U,
\qquad dx=\tau^{3/2}dy,
\]

and therefore

\[
\|\nabla_xu(t)\|_{L^2_x}
=
\tau^{-1/4}\|\nabla_yU(s)\|_{L^2_y}.
\tag{5.3}
\]

Taking the sequence \(s_n\to\infty\) in (5.2)–(5.3) yields the conditional coefficient bound

\[
\boxed{
\limsup_{t\uparrow T}
(T-t)^{1/4}\|\nabla u(t)\|_{L^2_x}
\geq\eta_*^->0.
}
\tag{5.4}
\]

This is a positive subsequential/limsup coefficient. It is not a new proof of the full two-sided \(\asymp\) rate; the latter is a separate assertion of the paper's Theorem 1.1.

For general viscosity \(\nu>0\), the parabolic rescaling \(u_\nu(t,x)=\nu u_1(\nu t,x)\) changes the coefficient by \(\nu^{3/4}\).

## 6. What this improvement does and does not establish

**It establishes, conditionally:**

1. The certificate's weighted correction estimate controls the unweighted space-time gradient error.
2. The certificate's nontriviality margin transfers to a positive exact-profile gradient norm.
3. A positive period-averaged gradient norm supplies a nonzero phase.
4. Relative periodicity repeats that phase indefinitely.
5. The profile-tracking theorem transfers the phase witness to the physical solution.
6. The physical scaling exponent is exactly \(-1/4\).

**It does not establish:**

- That the numerical certificate exists or matches the printed digest.
- That the interval-arithmetic computations satisfy Appendix B.
- That the profile-existence theorem or the stability theorem is correct.
- A numerical value for \(\eta_*^-\).
- The full two-sided blowup-rate statement independently of Theorem 1.1.

The argument relies on the paper's smooth-profile and \(\dot H^1\)-tracking conclusions. The Lean package must not be cited as proving this quantitative corollary unless those exact statements are formalized and linked.

## 7. Certificate release and provenance gate

The upstream repository README states that the certificate and external 128-bit Arb/FLINT computation are not included. Upstream issue #8 also points out that the printed 64-hex digest does not specify the hash algorithm, byte serialization, or covered file list. Issue #9 records an independent Arb/FLINT verifier awaiting the certificate.

Therefore, the string

\[
\texttt{3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5}
\]

is recorded here only as the paper's printed digest. This note does **not** assume or label it SHA-256.

Before reporting a numerical \(\eta_*^-\), the certificate release must specify the digest algorithm, exact serialization, complete file manifest and per-file hashes; the verifier must then independently validate (2.1), (3.1), and the uniform enclosures in (2.2).

## 8. Reproduction

Run the dependency-free exact-rational tests:

\texttt{python3 -B -m unittest research.test_certificate_to_physical_gradient_coefficient -v}

The synthetic fixture is only an arithmetic sanity check. It is not the Alpöge–Buckmaster certificate and must never be presented as evidence that the certificate passes.

## References

- Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, 20 November 2026, Theorems 1.1 and 7.1, especially the weighted correction and nontriviality conditions in §7 and Appendix B: https://github.com/tristanbuckmaster/navier-stokes
- Upstream certificate provenance issue #8: https://github.com/tristanbuckmaster/navier-stokes/issues/8
- Independent verifier / certificate release issue #9: https://github.com/tristanbuckmaster/navier-stokes/issues/9
- Upstream Lean-to-paper comparison: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md
