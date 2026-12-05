# Sharpness audit for the DSS L3 contamination threshold

**Date:** 2026-12-05
**Parent:** `DSS_L3_TRANSFER_MINIMAL_CONTAMINATION_THRESHOLD.md`
**Status:** exact measure-theoretic lemma; conditional transfer result only.

## Statement

Fix a profile phase interval I of length ell>0 inside one period window J of length P. Suppose the only information available about the bad-time set B in each late window is an upper bound on its Lebesgue measure.

The condition |B intersect J|<ell guarantees that I intersect (J\\B) has positive measure, because
|I intersect (J\\B)| >= |I|-|B intersect J| > 0.

The strict threshold is sharp among criteria that use only the measure of B: if |B intersect J|=ell, choose B=I. Then the good subset of I is empty. A larger bad-set allowance gives no stronger universal guarantee.

For a periodic profile, repeat this construction in each period: B is the union of the translated high-norm phase intervals. This shows that no measure-only condition allowing a full phase interval of contamination can guarantee even one good time in that interval.

## Consequence for the parent transfer lemma

The minimal-contamination condition is optimal as a *measure-only sufficient condition* for preserving a positive-measure subset of the selected high-norm phase interval. It is not necessary for a particular Navier–Stokes solution: additional structure in the tracking error may still force good times even when the total bad-time measure is at least ell.

The result does not construct a DSS profile, establish the contamination bound for a PDE solution, or prove Navier–Stokes blow-up. It sharpens only the set-measure step in the conditional profile-to-physical L3 transfer.

## Exact arithmetic companion

`check_dss_l3_contamination_sharpness.py` checks the lower bound and the equality counterexample using rational interval lengths. The checker is bookkeeping, not a substitute for the analytical measurability and PDE hypotheses.
