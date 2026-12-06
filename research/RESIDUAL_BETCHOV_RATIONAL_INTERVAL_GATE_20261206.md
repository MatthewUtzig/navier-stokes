# Exact-rational interval gate for the residual Betchov strain floor

**Date:** 2026-12-06
**Status:** reproducible exact-rational screening tool; conditional on certified input enclosures.
**Parent:** RESIDUAL_BETCHOV_CANCELLATION_FREE_CERTIFICATE.md.
**Scope:** evaluates one necessary profile inequality. It does not construct a profile, verify the Appendix B certificate, or prove blow-up.

## 1. Purpose

The existing cancellation-free residual Betchov estimate gives
\[
X_*^2\ge16\pi^2F(\nu,\eta),\qquad
F(\nu,\eta)=
\frac{27\nu(\nu-\eta^2)^2}
{(\eta^2+3\nu)^{3/2}+\eta(9\nu-\eta^2)},
\quad 0\le\eta<\sqrt\nu.
\]
The previous checker verifies the algebra for exact rational triples, while a production certificate gate needs outward bounds for interval-valued \(\nu,R_2,B,X_*\). This module supplies those bounds using only Python integers and fractions; it does not depend on binary floating point, Arb, or FLINT.

## 2. Input contract

The evaluator accepts rational enclosures
\[
\nu\in[\nu_-,\nu_+],\quad
R_2\in[R_-,R_+],\quad
B\in[B_-,B_+],\quad
X_*\in[X_-,X_+],
\]
where \(B\) is the normalized period average of \(\|\nabla W\|_2^2\), \(R_2\) is the normalized \(L_s^2L_x^2\) residual norm, and \(X_*\) is the essential supremum over the full similarity period.

The normalized residual ratio is enclosed by
\[
\eta_- = \frac{R_-}{\sqrt{B_+}},\qquad
\eta_+ = \frac{R_+}{\sqrt{B_-}}.
\]
Every square root is enclosed by dyadic rationals computed with integer square root. The positive-floor regime is accepted only if
\[
\eta_+^2<\nu_-.
\]

## 3. Exact outward arithmetic

For rational \(x\ge0\), the square-root routine returns dyadic \(L,U\) with
\[
L^2\le x\le U^2.
\]
For \(\pi\), the module uses Machin's identity
\[
\pi=16\arctan(1/5)-4\arctan(1/239)
\]
and the alternating arctangent series, retaining the correct lower/upper partial-sum parity. All operations are exact fractions.

The rationalized formula is evaluated as a positive numerator divided by a positive denominator. If
\[
s_-\le\sqrt{\eta^2+3\nu}\le s_+,
\]
then
\[
\frac{27\nu(\nu-\eta^2)^2}
{s_+^3+\eta(9\nu-\eta^2)}
\le F(\nu,\eta)\le
\frac{27\nu(\nu-\eta^2)^2}
{s_-^3+\eta(9\nu-\eta^2)}.
\]
Monotonicity from the parent theorem then gives the full-box enclosure
\[
F(\nu_-,\eta_+)\le F(\nu,\eta)\le F(\nu_+,\eta_-).
\]

## 4. Decision states

The evaluator returns one of:

- **CERTIFIED_REJECT:** \(X_+^2\) is strictly below the lower bound for the necessary strain floor. The assumed profile/residual hypotheses cannot all hold.
- **NECESSARY_GATE_SATISFIED:** \(X_-^2\) is at least the upper bound for the necessary floor. This one necessary inequality is satisfied throughout the input box; this is not profile existence.
- **INCONCLUSIVE:** the enclosures overlap; refine the input bounds.
- **REGIME_NOT_CERTIFIED:** the complete input box is not contained in \(\eta^2<\nu\), so no positive floor is certified.

## 5. Verification

Run:

```bash
python3 -B -m unittest discover -s research -p 'test_residual_betchov_interval_gate.py' -v
```

Tests cover outward square roots, Machin-series \(\pi\) bounds, the cancellation-free identity, a near-threshold case, all four gate outcomes, and conservative propagation of interval endpoints.

## 6. Limitations and next data required

The evaluator is rigorous only for the supplied rational enclosures. It does not produce \(R_2\), \(B\), or \(X_*\), nor certify their spatial tails or time interpolation. A finite-box numerical computation cannot be used as an essential-supremum or whole-space residual bound without validated exterior and between-time-node estimates.

The Alpöge–Buckmaster certificate and independent interval verifier remain separate proof-critical dependencies. Once the actual certificate, manifest, and verified enclosures are available, this gate can provide a reproducible necessary-condition screen without relying on the external verifier's current Arb wrapper.
