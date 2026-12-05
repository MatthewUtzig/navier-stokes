# Weak DSS cubic-strain / Gagliardo–Nirenberg closure

**Date:** 2026-12-05
**Status:** conditional analytic consequence; algebraic optimization checked exactly; the weak enstrophy and Betchov inputs remain conditional on their separately stated proof obligations.
**Target:** the literal \`WeakPeriodicSimilarityProfileExists\` predicate in \`lean/Challenge.lean\`.

## 1. New consequence

Assume a nontrivial weak DSS profile for the unit-viscosity equation, and assume the weak enstrophy identity and weak Betchov identity recorded in:

- \`WEAK_DSS_ENSTROPHY_IDENTITY_20261205_GPT62.md\`;
- \`NS_WEAK_DSS_BETCHOV_CUBIC_STRAIN_IDENTITY_20261205T2145Z_GPT62.md\`.

Write
\[
 A=\frac1P\int_0^P\|\nabla\omega(s)\|_2^2\,ds>0,\qquad
 B=\frac1P\int_0^P\|\omega(s)\|_2^2\,ds>0,
\]
and let \(C\) be the common weak-predicate constant. Its gradient clause bounds the spatial integral of the squared operator norm of \(G=\nabla W\); in dimension three, \(\|G(s)\|_{L^2_F}^2\le 3C\) by the Frobenius/operator comparison.
Let \(C_{1/2}=2^{-1/6}\pi^{-1/3}\) be the sharp scalar fractional Sobolev constant. The scalar inequality applied to \(g=|S|_F\), together with Kato and Fourier interpolation, gives
\[
 \|\,|S|_F\,\|_3\le C_{1/2}\|S\|_2^{1/2}\|\nabla S\|_2^{1/2}

\]

Then every such profile must satisfy
\[
\boxed{B\le \frac{1}{256\pi^4}\,C^3,}
\qquad
\boxed{A\le \frac{1}{108\pi^4}\,C^3.}
\]
In particular, a proposed weak-profile certificate whose outward lower enclosure for \(B\) exceeds the first right-hand side is impossible under these hypotheses. Unlike the existing smooth-profile peak-amplitude floor, this is a period-averaged weak-class bound on A and B. It is a necessary-condition filter, not a construction or blow-up proof.

## 2. Derivation

For divergence-free \(W\), the Fourier-symbol identity gives
\[
 \|\nabla S(s)\|_2^2=\frac12\|\nabla\omega(s)\|_2^2,
 \qquad S=\tfrac12(\nabla W+\nabla W^{\mathsf T}).
\]
Also \(\|S(s)\|_2^2=\tfrac12\|G(s)\|_{L^2_F}^2\le\tfrac32 C\). Applying the scalar fractional Sobolev/Kato interpolation pointwise in \(s\), cubing, and using concavity of \(x^{3/4}\),
\[
\begin{aligned}
\overline{\int |S|^3}
&\le C_{1/2}^3 (3C/2)^{3/4}
 \overline{\|\nabla S\|_2^{3/2}}\\
&\le C_{1/2}^3 (3C/2)^{3/4}
 \left(\overline{\|\nabla S\|_2^2}\right)^{3/4}\\
&=C_{1/2}^3 (3C/2)^{3/4}(A/2)^{3/4}.
\end{aligned}
\]
The weak Betchov/enstrophy consequence gives the opposing lower bound
\[
 \overline{\int|S|^3}
 \ge\sqrt6\left(\frac34 A+\frac3{16}B\right).
\]
Combining,
\[
 \sqrt6\left(\frac34 A+\frac3{16}B\right)
 \le C_{1/2}^3\,2^{-3/4}(3C/2)^{3/4}A^{3/4}=\frac{3^{3/4}}{4\pi}C^{3/4}A^{3/4}. \tag{*}
\]

Dropping the positive \(B\)-term in (*) and dividing by \(A^{3/4}\) yields
\[
 A\le \frac{1}{108\pi^4}C^3.
\]
For the joint bound, put \(x=A/B>0\). Rearranging (*) gives
\[
 B^{1/4}\le
 \frac{3^{3/4}}{4\pi\sqrt6}C^{3/4}
 \frac{x^{3/4}}{3x/4+3/16}.
\]
Put \(t=4x\). The optimizer is certified without numerical calculus by the exact factorization
\[
 \frac43\left(\frac{3x}{4}+\frac3{16}\right)^4-x^3
 =\frac{(4x-3)^2\bigl(27(4x)^2+14(4x)+3\bigr)}{16384}\ge0.
\]
For \(x>0\), the quadratic factor is positive, and equality occurs exactly at \(x=3/4\). Hence
\[
 \max_{x>0}\frac{x^{3/4}}{3x/4+3/16}
 =\left(\frac43\right)^{1/4}
 =\frac43\left(\frac34\right)^{3/4}.
\]
At \(x=3/4\), the right-hand side simplifies exactly to \(C^{3/4}/(4\pi)\). Raising to the fourth power gives \(B\le C^3/(256\pi^4)\).

## 3. Scope and proof obligations

1. The weak predicate bounds the squared operator norm of \(G\); use \(\|S\|_2^2=\tfrac12\|G\|_{L^2_F}^2\) and \(\|G\|_F^2\le3\|G\|_{op}^2\).
2. The Fourier identity for \(\nabla S\) uses \(\nabla\cdot W=0\), with the Frobenius convention for matrix norms.
3. The scalar inequality is applied to \(g(s)=|S(s)|_F\in H^1\) for almost every \(s\); this follows from the weak \(G,H\) bounds once the derivative tensor conventions are aligned.
4. The lower bound uses the weak enstrophy identity and weak Betchov identity. Neither identity is asserted here without its separate Hilbert-triple, cutoff, approximation, and integrability audits.
5. The scalar constant is fixed to the sharp fractional Sobolev value \(C_{1/2}=2^{-1/6}\pi^{-1/3}\), whose theorem and normalization are recorded in BETCHOV_FRACTIONAL_SOBOLEV_ENSTROPHY_FLOOR_20261205.md. The coefficient is explicit; a machine-checkable certificate must still outward-round pi and C.
6. The bound does not imply finite-time blow-up, prove existence/nonexistence of a DSS profile, or bridge arbitrary singularities to DSS profiles.

## 4. Certificate-verifier use

Once the weak certificate exports its period and outward enclosures for \(A,B,C\), compute an outward enclosure for \(C^3/(256\pi^4)\). Reject only if the certified lower endpoint for \(B\) exceeds the certified upper endpoint of that quantity, with the fractional Sobolev constant and pi rigorously outward-rounded. Otherwise record the inequality as inconclusive; passing it does not validate the certificate.
