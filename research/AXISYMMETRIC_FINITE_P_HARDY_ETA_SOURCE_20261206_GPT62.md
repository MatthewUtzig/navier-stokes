# Axisymmetric 5D swirl: finite-p Hardy control of the eta source

Date: 2026-12-06 UTC

Status: exact conditional Hardy estimate for smooth decaying axisymmetric fields; not a trajectory closure or blow-up theorem.

## 1. Source in the five-dimensional lift

For `x' in R^4`, `r=|x'|`, and `|S^3|=2 pi^2`, the axisymmetric eta-energy source is

`F_4(t) = int_R int_0^infty r |xi|^4 dr dz = (1/(2 pi^2)) int_R5 |xi|^4/r^2 dX`.

More generally, for q >= 2 define

`F_q = (1/(2 pi^2)) int_R5 |xi|^q/r^2 dX`.

## 2. Hardy without an L-infinity hypothesis

Apply the sharp four-dimensional radial Hardy inequality in x' at each fixed z to `g=|xi|^(q/2)`:

`int_R4 |g|^2/r^2 dx' <= int_R4 |grad_(x') g|^2 dx'`.

Since `|grad g|^2=(q^2/4)|xi|^(q-2)|grad_(x')xi|^2`, integration in z yields

`F_q <= q^2/(8 pi^2) int_R5 |xi|^(q-2)|grad_(x')xi|^2 dX`.

For q=p+2 this uses the same weighted gradient appearing in the five-dimensional finite-(p+2) dissipation.

## 3. Comparison with the finite-(p+2) production/dissipation identity

The exact lifted identity at exponent q=p+2 is

`d/dt ||xi||_q^q + 4 nu (q-1)/q ||grad(|xi|^(q/2))||_2^2 = -2(q-1) int a |xi|^q`.

The dissipation term equals

`D_q = nu (q-1)q int |xi|^(q-2)|grad xi|^2 dX`.

Therefore

`F_q <= [q/(8 pi^2 nu (q-1))] D_q`.

Equivalently, for q=p+2,

`F_(p+2) <= [(p+2)/(8 pi^2 nu (p+1))] D_(p+2)`.

The prefactor tends to `1/(8 pi^2 nu)` as p tends to infinity. Unlike the earlier L-infinity-weighted Hardy estimate, this inequality requires no `||xi||_infinity` factor; it trades that hypothesis for one higher finite Lebesgue exponent and the corresponding dissipation.

## 4. The remaining coupling obstruction

The finite-p energy identity also contains the production term `-2(q-1) int a |xi|^q`. Thus the Hardy estimate controls the eta source by the q-level dissipation, but does not by itself control that dissipation in time. A closed argument still needs a same-trajectory bound on negative radial strain, or a cancellation/commutator estimate coupling the eta equation to the meridional streamfunction equation.

This is an estimate transfer, not a proof of global regularity or blow-up.
