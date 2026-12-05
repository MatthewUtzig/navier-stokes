# Whole-period metric covariance barriers for the DSS Gaussian width

Status: conditional exact-rational enclosure, not a verified PDE solution.
Extends #594, #608 and #626. #638 may provide the ODE input. The source
drift boxes and periodicity are independent hypotheses. No deployment.

Let C=A^{-1} be the positive periodic covariance of the Gaussian width,
satisfying C'=BC+CB^T-4 nu I. The forward Gramian certificate of #608
gives positive bounds l0 P <= C(0)=C(L) <= u0 P for a rational SPD P.
It is possible to propagate these bounds without subtracting uncertain
positive matrices or inverting uncertain matrix boxes.

On each time cell suppose

    b_minus P <= BP+PB^T <= b_plus P,
    f_minus P <= 4 nu I <= f_plus P,     f_minus>0.

In backward time tau (measured from the right endpoint), the covariance
equation is dC/dtau=-BC-CB^T+4 nu I. If the right endpoint has bounds
l P <= C <= u P, then comparison with the two scalar equations

    dl/dtau = -b_plus l + f_minus,
    du/dtau = -b_minus u + f_plus

gives l(tau) P <= C <= u(tau) P on the cell. Both scalar solutions stay
positive. To prove the lower comparison, compute the forcing residual
of lP in the backward matrix equation:
l'P+l(BP+PB^T)-4 nu I <= 0. The upper residual is nonnegative.
Congruence by the backward homogeneous transition preserves the
Loewner order of the initial gap and forcing. No assumption of
instantaneous expansion is required; b_minus and b_plus may be negative.

For scalar rate b and forcing f>0, the exact positive solution from x0 is

    x(t)=f/b+(x0-f/b) exp(-bt)      (b != 0),
    x(t)=x0+ft                      (b == 0).

It is monotone or constant on a cell. Its whole-cell minimum/maximum
therefore occurs at an endpoint. Use exact rational Taylor bounds for
the positive exponential, reciprocal bounds for a negative argument,
and outward dyadic rounding at cell endpoints. The positive initial
homogeneous term is also a valid lower bound on the solution. Propagate
from C(L) backward through every cell, taking the cell minimum of lower
endpoints and maximum of upper endpoints. Intersect the independently
derived bounds at C(0) with the initial basepoint certificate. Matrix
inversion reverses the Loewner order, so

    l_cell P <= C <= u_cell P
    (1/u_cell) P^{-1} <= A <= (1/l_cell) P^{-1}.

A period-wide pair follows by min/max across cells. This bounds the
varying anisotropic Gaussian at every phase, not merely sampled phases.

## Exact verifier and limitations

The implementation reruns the #626 forward ODE enclosure and #608
Gramian check. It verifies both metric rate inequalities on every
whole-cell drift box using the sign-corner robust PSD test, and verifies
both noise inequalities exactly. A failed sufficient PSD check returns
INCONCLUSIVE. Exponential arguments are bounded by 16 and the Taylor
degree is 24; inputs exceeding budgets are rejected. Positive covariance
scales must survive outward rounding. All output source-verification,
full-PDE and dispatch flags remain false.

Eight local unit tests passed, including constant covariance, a
contracting phase followed by an expanding one, a non-diagonal metric,
uncertain rates, zero rates, failed witnesses, signed exponential
bounds and malformed/budget inputs.

Run: python3 -B research/test_dss_periodic_covariance_barriers.py

The method does not construct a Navier--Stokes profile or verify any
actual drift provenance, global nonlinear spatial remainder, weighted
integrals, PDE residual or finite-energy reconstruction. It removes
only the conditional whole-period Gaussian-width enclosure gap.
