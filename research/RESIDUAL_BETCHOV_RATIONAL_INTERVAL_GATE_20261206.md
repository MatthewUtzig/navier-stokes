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

### Certificate residual bridge

The Alpöge–Buckmaster certificate supplies a direct conservative upper bound for the residual input. In its notation, \(F_\alpha^a\in\mathcal H=L^2((0,1)\times\mathbb R^3)\) and
\[
\mathcal T_{S(\alpha)}W_\alpha^a
+(W_\alpha^a\cdot\nabla)W_\alpha^a
+\sum_i\beta_i^a(\alpha)b_i
\simeq F_\alpha^a.
\]
Let \(R_a\) denote the unforced left-hand side. The Betchov identity pairs this residual with the divergence-free field \(-\Delta W_\alpha^a\), so only its Leray projection matters. Since the Leray projection is an orthogonal contraction on \(\mathcal H\), (7.9), (7.10), and (7.23) imply
\[
\begin{aligned}
\|\mathbb P R_a\|_{\mathcal H}
&=\left\|\mathbb P F_\alpha^a
-\sum_i\beta_i^a(\alpha)\mathbb P b_i\right\|_{\mathcal H}\\
&\leq\|F_\alpha^a\|_{\mathcal H}
+\left(\sum_i\|b_i\|_{\mathcal H}^2\right)^{1/2}|\beta^a(\alpha)|\\
&\leq\delta(\alpha)+b_*|\beta^a(\alpha)|.
\end{aligned}
\]
Thus the evaluator can be called with \(R_-=0\) and the outward upper bound \(R_+=\delta_++b_{*,+}\beta_+\), using its certificate-adapted wrapper. This avoids incorrectly treating an arbitrary representative of the residual modulo gradients as the quantity paired in the Betchov identity.

### Deriving enstrophy and peak-strain bounds from Appendix B scalars

The certificate also supplies two scalar conditions that close the remaining inputs. Its condition (7.28) gives
\[
B=\|\nabla W_\alpha^a\|_{\mathcal H}^2>\frac{4\varepsilon^2}{w_*}.
\]
The profile decay condition (7.8) gives
\[
|\nabla W_\alpha^a(\theta,y)|\le C_a(1+|y|)^{-2}.
\]
Since
\[
\int_{\mathbb R^3}(1+|y|)^{-4}\,dy
=4\pi\int_0^\infty\frac{r^2}{(1+r)^4}\,dr
=\frac{4\pi}{3},
\]
we obtain
\[
\frac{4\varepsilon^2}{w_*}<B\le X_*^2
\le\frac{4\pi C_a^2}{3}.
\]
Consequently, outward enclosures can be built from only \(\varepsilon,w_*,C_a\):
\[
B\in\left[\frac{4\varepsilon^2}{w_*},
\frac{4\pi_+ C_a^2}{3}\right],\qquad
X_*\in\left[\sqrt{\frac{4\varepsilon^2}{w_*}}_-,
C_a\sqrt{\frac{4\pi_+}{3}}_+\right],
\]
where the subscript signs denote rational lower/upper square-root bounds. The helper appendix_b_profile_bounds implements this step. Together with the residual bridge, evaluate_appendix_b_gate now screens a candidate using only the certificate scalars \(\nu,\delta,b_*,|\beta^a|,\varepsilon,w_*,C_a\). A rejection is a genuine incompatibility among these necessary bounds; passing remains only a necessary-condition check.

### A compact scalar compatibility inequality

The two bounds on \(X_*^2\) share the same exact factor of \(\pi\), so it cancels before intervalization:
\[
\frac{4\pi C_a^2}{3}\ge16\pi^2F(\nu,\eta)
\quad\Longrightarrow\quad
C_a^2\ge12\pi F(\nu,\eta).
\]
The certificate scalars imply
\[
\eta\le\eta_+:=
\frac{(\delta_++b_{*,+}\beta_+)\sqrt{w_*}}{2\varepsilon}.
\]
Using monotonicity of \(F\), every admissible certificate must therefore satisfy
\[
C_a^2\ge12\pi F(\nu_-,\eta_+),
\qquad \eta_+^2<\nu_-.
\]
The helper appendix_b_required_Ca_squared_lower returns a rigorous rational lower bound for this required \(C_a^2\). If the supplied \(C_a^2\) is smaller, the scalar certificate conditions are mutually incompatible, without needing to evaluate the full B or X integrals.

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

The certificate-adapted wrapper supplies the conservative residual enclosure \(R_2\in[0,\delta_++b_{*,+}\beta_+]\) from the paper's Hilbert-space residual and forcing data. It does not supply the enclosures for \(B\) or \(X_*\); those must be computed from the approximate-profile representation with validated whole-space tails and between-time-node estimates. A finite-box numerical computation cannot be used as an essential-supremum or whole-space enstrophy bound without those exterior and temporal certificates.

The Alpöge–Buckmaster certificate and independent interval verifier remain separate proof-critical dependencies. Once the actual certificate data are available, this gate can provide a reproducible necessary-condition screen without relying on the external verifier's current Arb wrapper. Passing the gate would only show consistency with this necessary inequality, not verify the full Appendix B conditions or establish blow-up.
