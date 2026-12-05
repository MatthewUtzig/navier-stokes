# Certificate-ready gate for the period-averaged residual Betchov floor

**Date:** 2026-12-05
**Parent:** `BETCHOV_L2_PERIOD_AVERAGED_RESIDUAL_FLOOR.md`
**Status:** exact-arithmetic post-processing of certified enclosures; not a profile certificate or blow-up theorem.

## 1. Purpose

The period-averaged residual theorem gives a positive peak-strain floor exactly when
\[
\eta^2<\nu,\qquad
\eta=\frac{R_2}{\sqrt B},\qquad
R_2^2=\overline{\|\mathcal R\|_2^2},\quad
B=\overline{\|\nabla W\|_2^2}.
\]
Equivalently,
\[
\rho:=\frac{R_2^2}{\nu B}<1.
\]
This note turns that condition into a fail-closed gate for outward enclosures of a proposed approximate profile.

## 2. Input contract

The verifier must supply rational outward bounds
\[
\nu\ge\nu_0>0,\qquad
0\le R_2\le R_0,\qquad
B\ge B_0>0.
\]
The values \(\nu_0,R_0,B_0\) are rational endpoints, not floating-point estimates. Then
\[
\rho\le\rho_0:=\frac{R_0^2}{\nu_0B_0}.
\]
If \(\rho_0\ge1\), the period-averaged theorem cannot certify a positive floor from these enclosures and the gate returns **no positive floor certified**. This is not evidence that the profile fails to exist.

If \(\rho_0<1\), the theorem's positive-floor regime is certified.

## 3. Conservative explicit peak-strain floor

Set
\[
q=\frac{\eta}{\sqrt\nu}=\sqrt\rho,\qquad
a(q)=\sqrt{q^2+3}-q.
\]
Substitution of the exact optimizer \(z_*=(\sqrt{\eta^2+3\nu}-\eta)/(2\nu)\) into the period-averaged residual floor gives
\[
X_*\ge 4\sqrt3\,\pi\,\nu^{3/4}
\frac{a(q)-q}{\sqrt{a(q)}}.
\tag{1}
\]
The factor
\[
h(q)=\frac{a(q)-q}{\sqrt{a(q)}}
\]
is positive for \(0\le q<1\) and strictly decreasing. Indeed, \(a'(q)=q/\sqrt{q^2+3}-1<0\), and
\[
h(q)=\sqrt{a(q)}-\frac{q}{\sqrt{a(q)}}
\]
has strictly negative derivative.

Since \(q\le q_0:=\sqrt{\rho_0}<1\), \(\nu\ge\nu_0\), and \(h\) is decreasing, (1) implies
\[
X_*\ge 4\sqrt3\,\pi\,\nu_0^{3/4}h(q_0).
\tag{2}
\]
The implementation returns a rational lower bound for the right-hand side. Here the theorem's peak quantity is
\[
X_* = \operatorname*{ess,sup}_{s\in[0,P]}\|
abla W(s)\|_{L^2(\mathbb R^3)},
\]
not a spatial \(L^\infty\) norm. If a separate validated computation supplies an upper enclosure for this full-period (L^2)-gradient peak, `excludes_candidate(gate, peak_upper)` returns true only when that upper bound is strictly below the certified lower floor. Equality or overlapping enclosures are not treated as exclusion.

The existing DSS profile-bounds pipeline can supply such an upper enclosure when its pointwise decay hypothesis \(|
abla W(s,y)|\le L(1+|y|)^{-2}\) has been independently certified:
\[
X_*\le \sqrt{88/21}\,L.
\]
Thus a candidate profile can be screened by passing the pipeline's certified upper bound for \(X_*\) to `excludes_candidate`. This compares two independently derived enclosures of the same norm and can reject an inconsistent candidate before attempting the full fixed-point construction.

It uses:
- an upward dyadic enclosure of \(q_0=\sqrt{\rho_0}\);
- a downward dyadic enclosure of \(a(q_0)\);
- an upward dyadic enclosure of its square root in the denominator;
- a downward dyadic enclosure of \(\nu_0^{3/4}\);
- the elementary strict lower bounds \(\pi>3\) and \(\sqrt3>1732/1000\).

Every rounding direction is chosen to keep the returned peak-strain floor below the exact expression.

## 4. Exact gate and fail-closed behavior

The core threshold is evaluated without square roots:
\[
R_0^2<\nu_0B_0.
\]
All inputs must be finite rational enclosures with \(\nu_0>0\), \(B_0>0\), and \(R_0\ge0\). Invalid inputs are rejected. Equality at the threshold returns no positive floor. No floating-point conversion is used in the gate or the dyadic lower-bound calculation.

The companion script is:
`python3 research/residual_budget_certificate_gate.py`

## 5. Regression and limitations

The companion regression checks:
1. the exact rational ratio \(\rho_0=R_0^2/(\nu_0B_0)\);
2. strict rejection at \(\rho_0\ge1\);
3. positive rational lower bounds in the subcritical residual regime;
4. consistency with direct floating-point evaluations for sample inputs (smoke tests only);
5. the parent scalar minimization checker.

This tool only post-processes supplied enclosures. It does not establish:
- that a numerical residual enclosure is valid;
- that the profile satisfies the PDE hypotheses or decay assumptions;
- that the period-averaged enstrophy identity has no boundary flux;
- that the candidate can be corrected to an exact profile;
- that an exact profile yields a physical solution or finite-time blow-up.

For the Alpöge–Buckmaster construction, the actual certificate and complete verifier remain required. This gate is a necessary-condition screen to run only after those inputs are independently validated.
