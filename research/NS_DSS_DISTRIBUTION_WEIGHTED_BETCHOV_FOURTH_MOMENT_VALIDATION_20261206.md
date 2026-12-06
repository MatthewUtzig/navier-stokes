# NS-28 validation record

- **Branch:** `research/NS-28-dss-betchov-distribution-weighted-20261206`
- **Base:** `9d0a11f0a81ea484b4158685a7e4896a23a67216`
- **Host:** X48, scratch-backed isolated checkout.
- **Date:** 2026-12-06.

## Executed check

Command:

```bash
nice -n 19 timeout 10s env PYTHONDONTWRITEBYTECODE=1 \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  python3 -B research/test_dss_distribution_weighted_betchov_20261206.py
```

Exit code: `0`.

Output:

```text
PASS: exact-rational kappa identities, monotonicity, endpoints, and moment coefficients
```

The script uses only Python's standard-library `fractions.Fraction`. It checks the piecewise `kappa) formulas against `sigma^2/delta_min`, continuity at (r=1/2), endpoint values, exact derivative numerators, the (mu)-parameter conversion, and the high-skew coefficient table.

## Scope of validation

This is an algebraic regression check, not a numerical PDE simulation or an independent proof review. It does not validate:
- the residual-corrected enstrophy identity for a concrete profile;
- the cutoff/decay limits behind the Betchov and strain-mass identities;
- a profile-specific interval enclosure of (K);
- existence of a nonzero DSS profile or finite-time blow-up.

No X24 worker was dispatched and no cross-VPC artifact was transferred. The run was a single low-priority, bounded X48 process; the prior resource sample showed low CPU/I/O pressure and ample scratch/shared-memory capacity.


## Rebase and independent rerun — 2026-12-06

- **Rebased branch:** `research/ns28-dss-betchov-fourth-moment-20261206-rebased`.
- **Rebase base:** `f169a57d062d6e8f0c33e6e76f6165476860368c` (current `main` at rebase time). The intervening mainline correction to the similarity-drift sign was preserved; NS-28 is independent of that NS-07 correction.
- **Independent rerun:** `python3 -B -W error` on the exact-rational checker from `/dev/shm` on x24-24; output: `PASS: exact-rational kappa identities, monotonicity, endpoints, and moment coefficients`.
- The rerun was a tiny, bounded local algebra check, not a Moana-dispatched worker task. The host failed current fleet admission (root filesystem 93% occupied, I/O PSI about 39%, four D-state processes); no research workload was dispatched and no inter-instance artifact was transferred.
- The checker establishes only the displayed scalar identities and coefficients. The PDE hypotheses, profile existence, interval certificate, and blow-up conclusion remain outside its scope.
