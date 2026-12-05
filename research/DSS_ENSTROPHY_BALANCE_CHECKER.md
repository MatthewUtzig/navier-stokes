# DSS enstrophy-balance interval consistency checker

This checker tests whether certified interval bounds for the period-averaged stretching, enstrophy, and viscous dissipation are compatible with the localized enstrophy identity and a supplied cutoff-error budget.

## Identity

When the cutoff errors vanish, the periodic profile satisfies

\[
\overline{S}
=\frac14\overline{E}+\nu\overline{D},
\]

where \(S\) is the integrated vorticity-aligned strain, \(E=\|\Omega\|_2^2\), and \(D=\|\nabla\Omega\|_2^2\). At finite cutoff radius, the residual is bounded by the absolute cutoff-error budget \(\varepsilon_R\).

## Input schema

The JSON schema is dss-enstrophy-balance-real-v1 and contains:
- nu: positive exact rational viscosity;
- enstrophy: interval enclosure for the period-averaged enstrophy;
- dissipation: interval enclosure for period-averaged \(\|\nabla\Omega\|_2^2\);
- stretching: interval enclosure for the period-averaged \(\int\Omega^TS(W)\Omega\);
- cutoff_error_upper: nonnegative rational upper bound for the total cutoff error.

## Result statuses

- INCOMPATIBLE: the residual interval is disjoint from \([-\varepsilon_R,\varepsilon_R]\); the supplied bounds cannot satisfy the identity.
- CERTIFIED_WITHIN_FLUX_BUDGET: the entire residual interval lies inside the allowed cutoff-error interval.
- COMPATIBLE_BUT_INTERVAL_TOO_WIDE: the intervals overlap, but the supplied bounds are too broad to certify the budget.

The checker uses exact rational interval arithmetic. It rejects floating-point inputs.

## Run

    python3 research/test_dss_enstrophy_balance_check.py
    python3 research/dss_enstrophy_balance_check.py research/examples/dss_enstrophy_balance_compatible.json

## Scope boundary

The checker does not prove the PDE, periodicity, or the numerical enclosures. Those must be established independently. It only checks algebraic consistency of the supplied certified intervals with the derived identity and cutoff budget. A compatible result is not proof of a blow-up profile; an incompatible result can rule out the supplied interval data under the stated assumptions.
