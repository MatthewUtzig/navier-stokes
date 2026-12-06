# Sharper phase-tail estimate from a Hilbert-valued Hölder modulus

Date: 2026-12-06

Status: rigorous functional-analytic lemma; conditional DSS application; not a Navier–Stokes solution or blow-up result.

## Theorem

Let H be a Hilbert space, let Q_R:H->H be contractions, and let G:[0,P]->H satisfy
`||G(t)-G(s)||_H <= L |t-s|^alpha` for 0<alpha<=1. Set
`E_R = integral_0^P ||Q_R G(t)||_H^2 dt` and
`A_R = sup_t ||Q_R G(t)||_H^2`.

For L>0, the following bound holds:

```
A_R <= max(
  4 E_R/P,
  [2 E_R (8 L)^(1/alpha)]^(2 alpha/(2 alpha+1))
).
```

Consequently E_R -> 0 implies A_R -> 0, with a stronger exponent than the estimate obtained by applying a uniform M-bound to the squared norm.

If L=0, G is constant and A_R=E_R/P.

## Proof

Fix R and 0<a<A_R. Choose t0 with ||Q_R G(t0)||^2 >= a (or arbitrarily close, then pass to the limit). Write b=sqrt(a). Since Q_R is a contraction,
`||Q_R G(t)-Q_R G(t0)|| <= L |t-t0|^alpha`.

Let
`delta = min(P/2, (b/(8L))^(1/alpha))`.
At least one direction from t0 to an endpoint of [0,P] has length at least P/2. On the one-sided interval of length delta in that direction,
`||Q_R G(t)|| >= b - L delta^alpha >= 7b/8`.
Thus the squared norm is at least 49a/64, in particular at least a/2.

If delta=P/2, then E_R >= aP/4, hence a<=4E_R/P.

Otherwise,
`E_R >= (a/2)(sqrt(a)/(8L))^(1/alpha)`.
Rearranging gives
`a <= [2 E_R (8L)^(1/alpha)]^(2alpha/(2alpha+1))`.
Let a increase to A_R.

## Why this improves the earlier estimate

A direct estimate on the squared norm uses
`| ||QG(t)||^2 - ||QG(s)||^2 | <= 2 M L |t-s|^alpha`
and gives exponent alpha/(alpha+1), with an extraneous global amplitude bound M. The proof above works directly with the Hilbert norm near its almost-maximizer and obtains exponent 2alpha/(2alpha+1), without requiring a separate M bound.

## Navier–Stokes relevance and limitation

For a DSS profile, this can turn integrated spatial-tail decay into uniform-in-phase tail tightness if the *same profile field* has a uniform Hilbert-valued time-Hölder modulus and the Q_R are the relevant tail projections. The modulus must be derived from the actual profile PDE, pressure reconstruction, and parabolic estimates. Velocity continuity cannot be substituted for vorticity/strain continuity. This lemma does not establish the required PDE modulus, a DSS profile, or blow-up.

## Verification status

RIGOROUS_LEMMA: proved under the stated Hilbert-space hypotheses.
CONDITIONAL_APPLICATION: requires a PDE-derived uniform time-Hölder estimate.
NOT_A_BLOWUP_RESULT: no Navier–Stokes solution is constructed.
