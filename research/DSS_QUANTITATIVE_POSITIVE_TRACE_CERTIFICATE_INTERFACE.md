# Quantitative positive-trace certificate interface

**Purpose:** turn the qualitative theorem \(L>0\) into a reproducible numerical lower bound \(L_0>0\) once a validated profile certificate supplies a finite-radius trace enclosure.

## 1. Analytic input

Let
\[
S(R)=\int_0^P\int_{\mathbb S^2}|RW(s,R\theta)|^2\,d\theta\,ds,
\qquad
S(R)=L+E(R).
\]
Assume the analytic trace theorem supplies an explicit constant \(C_{\rm tr}\) and a verified radius range \(R\ge R_{\rm tr}\) such that
\[
|E(R)|\le \frac{C_{\rm tr}}{R^2}.
\tag{1}
\]
The strict-positivity argument establishes \(L>0\) qualitatively under its stated hypotheses. This note does not replace that theorem.

## 2. Finite-radius certificate to a lower bound

Suppose an interval-arithmetic certificate gives an outward-rounded enclosure
\[
S(R_0)\in[s_-,s_+],\qquad R_0\ge R_{\rm tr},
\]
with \(s_-\) a certified lower endpoint, and a certified upper bound \(C_{\rm tr}\le C_+\). Then
\[
L=S(R_0)-E(R_0)
\ge s_- - \frac{C_+}{R_0^2}.
\]
Therefore define
\[
\boxed{L_0:=s_- - C_+/R_0^2.}
\tag{2}
\]
If \(L_0>0\), then \(L\ge L_0>0\). No point estimate or floating-point rounding is permitted in this subtraction; use outward-rounded intervals or exact rational endpoints.

A sufficient radius condition is
\[
R_0>\sqrt{C_+/s_-},
\]
provided \(s_->0\) and \(R_0\ge R_{\rm tr}\). If the computed \(L_0\) is nonpositive, the certificate is inconclusive; it does not imply \(L\le0\).

## 3. Required certificate payload

The numerical branch must publish:

- profile/certificate SHA-256 and exact source revision;
- \(R_0\), \(R_{\rm tr}\), and the coordinate/normalization conventions;
- outward-rounded interval \([s_-,s_+]\) for the full phase-sphere integral \(S(R_0)\);
- the analytic derivation and certified upper endpoint \(C_+\) for the \(R^{-2}\) trace error;
- interval precision, quadrature rule, subdivision data, and tail enclosures;
- independent checker source and exact command to reproduce the result.

The trace integral must include the full period and sphere. A sampled phase, angular grid without validated quadrature error, or unvalidated interpolation is not a certificate.

## 4. Downstream use

Once \(L_0\) is certified:

1. The fixed-phase kinetic-energy lemma can use \(L\ge L_0\) to obtain an explicit positive phase-mass lower bound along a radius subsequence.
2. The finite-Lorentz tangent obstruction can use explicit positive-measure constants rather than an unspecified \(L>0\).
3. The divergence-free localization step can produce quantitative constants for the compactly supported data energy interval.

This interface is conditional on the analytic trace-error theorem and a validated finite-radius numerical enclosure. It supplies no numerical values until the profile certificate provides them.
