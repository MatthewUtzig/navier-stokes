# Optimized logarithmic critical-L3 lower coefficient after DSS transfer

**Date:** 2026-12-05  
**Status:** conditional corollary; no new profile-existence or blow-up proof.

## Statement

Assume the hypotheses and transfer theorem in `DSS_PROFILE_TO_LOCALIZED_L3_BLOWUP_TRANSFER.md`. Let

`b_3>0`

be the period-mean logarithmic annular lower-growth constant from the positive-measure DSS phase-tail theorem. Then the localized finite-energy solution furnished by the claimed stability construction satisfies

[
\boxed{
\limsup_{t\uparrow T}
\frac{\|u(t)\|_{L^3(\mathbb R^3)}^3}
{\log(1/(T-t))}
\ge \frac{b_3}{4}.
}
\]

The inequality is understood in the extended-real sense.

## Derivation

The transfer argument already gives, for every fixed admissible threshold
(0<\alpha<b_3) and every fixed stability exponent
(0<\kappa<1/4),

[
\limsup_{t\uparrow T}
\frac{\|u(t)\|_3^3}{\log(1/(T-t))}
\ge \alpha\kappa.
\]

The left-hand side is one fixed extended-real number, independent of
((\alpha,\kappa)). Therefore it dominates the supremum of the right-hand
side over the open parameter rectangle:

[
\sup_{0<\alpha<b_3,\,0<\kappa<1/4}\alpha\kappa
=\left(\sup_{0<\alpha<b_3}\alpha\right)
 \left(\sup_{0<\kappa<1/4}\kappa\right)
=\frac{b_3}{4}.
]

No endpoint value of either parameter is required: taking the supremum of
valid inequalities is sufficient. The constants in the stability estimate
may depend on (\kappa); this does not affect the argument because each
fixed (\kappa<1/4) yields its own sequence approaching (T), and the
limsup is taken over all times approaching (T).

Using the definitions from
`DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md),

[
c_3=\frac{L_{\rm trace}^{3/2}}{4\sqrt{2\pi P}},
\qquad b_3=\frac{c_3}{P},
]

so the explicit coefficient is

[
\boxed{
\limsup_{t\uparrow T}
\frac{\|u(t)\|_3^3}{\log(1/(T-t))}
\ge
\frac{L_{\rm trace}^{3/2}}
{16\sqrt{2\pi}\,P^{3/2}}.
}
]

Here (L_{\rm trace}) is the positive radial trace constant, not the
limsup on the left.

## Exact-rational regression

The companion checker verifies the parameter supremum by rational
approximation from below, verifies monotonicity in both parameters, and
checks the symbolic coefficient identity (b_3/4=c_3/(4P)). It does not
verify the analytic hypotheses or the numerical certificate.

## Scope

This only sharpens the numerical constant in a conditional consequence of
the proposed DSS profile and its finite-codimension stability estimate. It
does not independently establish the profile, validate the missing
computer-assisted certificate, or prove unforced blow-up. All conclusions
remain conditional on the source theorem and its verification.

## Supersession note — 2026-12-05

The coefficient b_3/4 derived here is valid but conservative, not optimal under the same hypotheses. The annular tracking error is C_ann exp(n/2-kappa*s); it only needs to be o(n^(1/3)), so the phase can be synchronized at s=n/(2*kappa)+O(P), where the error is bounded. This improves the conditional coefficient to b_3/2. The stronger positive-measure-in-log-time proof and exact-rational checker are in DSS_LOCALIZED_L3_POSITIVE_MEASURE_LOG_TIME_WINDOWS_20261205_GPT62.md and check_dss_localized_l3_positive_measure_windows.py.
