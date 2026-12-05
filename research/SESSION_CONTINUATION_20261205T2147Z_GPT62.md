# Navier–Stokes continuation — 2026-12-05 21:47 UTC

## Mathematical slice

Added the previously referenced but missing exact-rational scalar checker:
`research/check_dss_log_time_integrated_l3_lower_bound_20261205.py`.

It checks:
- disjoint phase-window spacing (M=\lfloor 2\kappa P\rfloor+1>2\kappa P);
- exact finite-window lower sums using `fractions.Fraction`;
- the closed-form alpha optimizer against rational interior samples;
- the piecewise kappa supremum against rational interior samples;
- convergence of the normalized quadratic logarithmic-time sum to
  `delta_alpha * P * kappa / M`.

The checker is intentionally limited to scalar algebra. The proof still depends on the profile phase-density bound, DSS recurrence, localized physical-solution tracking, and the expanding-annulus transfer theorem. It does not establish a blow-up solution.

The first checker draft exposed a finite-window normalization issue: the finite-count ratio need not approach its limit from below because the starting index (n_0) shifts the average. The test was corrected to assert convergence with an explicit (O(1/J))-scale tolerance, not a false one-sided inequality. The checker then exited successfully under `nice -n 19 taskset -c 0 python3 -B`.

## Live fleet observations

Desktop Commander identities observed:
- X48 hub: `gary-i8g48`, private IP 10.75.48.74; IMDS reports instance `i-00a5050ab2ebdcd64`, type `i8g.48xlarge`; `nproc=192`. Load snapshot at 21:42 UTC was 93.81 / 93.44 / 98.53 (1/5/15 min), approximately 0.49 / 0.49 / 0.51 per vCPU. The Moana reconciliation note's prior “64 vCPU” coordinator label is stale. Hub AZ/VPC metadata was not successfully captured in this pass.
- Candidate `ip-10-74-16-24`: instance `i-08b1e13be328a2340`, `m8gd.24xlarge`, 96 vCPU, us-east-2b, VPC `vpc-0cab561576fe835b1`.
- Candidate `ip-10-74-16-123`: instance `i-07b89812d57ccb1eb`, `r8gd.16xlarge`, 64 vCPU, us-east-2b, VPC `vpc-0cab561576fe835b1`.
- Candidate `ip-10-74-16-152`: instance `i-0ba63d5deb39c9742`, `m8gd.24xlarge`, 96 vCPU, us-east-2b, VPC `vpc-0cab561576fe835b1`.

These three X24 candidates share one VPC and AZ, but the hub's VPC identity was not verified. The previous Moana manifest says the fourth candidate `ip-10-75-48-125` is in the hub VPC; its current load snapshot was 50.87 on 64 CPUs, above the configured 0.75 load-per-vCPU admission ceiling (0.795). The X48 hub load was elevated but not saturated.

No candidate was dispatched. Canonical Moana worker IDs, pinned role attestations, signed heartbeats, leases, fresh PSI/scratch receipts, and authenticated private application handshakes remain unverified. The current policy has dispatch and operator approval disabled. Cross-VPC transfer and public fallback remain prohibited. Do not infer a zero-egress route from matching AZ alone.

## P=NP relevance

No valid P=NP implication or shortcut to the PDE estimates was found. The bottleneck remains analytic: constructing a nonzero profile and proving quantitative expanding-window tracking for an unforced finite-energy solution. Complexity-theoretic search improvements can help automate finite symbolic exploration but cannot replace those continuum estimates.

## Publication and runtime status

The existing live reconciliation explicitly requires resolving the peer-safety/publication hold before GitHub merge/push. This session did not override that hold. The checker and this note are local X48 worktree changes only unless a later authorized publication clears the hold. No worker dispatch, cross-VPC transfer, Moana deployment, or CPU-heavy simulation was performed.


## Additional Moana local observations — 21:51 UTC

The existing read-only Moana worker probe was run locally on X24 .24 and .152; X24 .123 was sampled with an equivalent read-only procfs/filesystem query because the probe script was not present in its checked workspace. All three records are untrusted observations, not admissions.

| Endpoint | Load / vCPU | Available RAM | CPU PSI some | I/O PSI some/full | /home free | Root filesystem used |
|---|---:|---:|---:|---:|---:|---:|
| 10.74.16.24 | 0.185 | 312.0 GiB | 0.0% | 8.95% / 8.92% | 351.8 GiB | 86% |
| 10.74.16.123 | 0.333 | 406.9 GiB | 0.0% | 0.1% / 0.1% | 261.5 GiB | 89% |
| 10.74.16.152 | 0.122 | 328.5 GiB | 0.0% | 2.66% / 2.66% | 406.1 GiB | 95% |

Under the current example policy (I/O PSI maximum 5%, root-disk-used maximum 85%), .24 fails the I/O pressure and root-disk limits; .123 and .152 fail the root-disk limit. .24 also had incomplete D-state telemetry in its worker-probe result. The reported free space is on /home, not an independently attested dedicated scratch mount. No candidate has an authenticated canonical worker identity, pinned role, signed heartbeat, scheduler lease, or verified X48 private application handshake. Thus all remain observation-only and no dispatch is authorized.

These observations were collected with low-priority, single-CPU local commands. No numerical PDE sweep, full solver run, bulk transfer, cross-VPC route probe, or public fallback was used.


## Upstream blow-up proof audit

The existing Alpöge–Buckmaster audit in this worktree confirms that the upstream paper is a concrete unforced blow-up program, but its load-bearing numerical certificate is absent from the public repository snapshot. The paper's printed digest is not a complete release contract: the hash algorithm, canonical serialization/bytes, and covered file list are unspecified. The independent Arb/FLINT verifier's green dummy-data tests do not verify that missing certificate, and its field-coverage matrix still has unverified obligations among the 15 CellSystemCondition requirements.

The formal Lean package also does not encode every quantitative conclusion stated in the paper: the written smoothness, approximate-profile closeness, prescribed symmetries, blow-up rate, and similarity-variable convergence must be audited separately against the formal statements. No independent certificate verification or Clay resolution is established. The next high-value mathematical/reproducibility step is to obtain the actual certificate plus canonical hash/serialization specification, then close the field-by-field interval-verification matrix before treating the profile input as certified.


## Second mathematical slice: quadratic Taylor cancellation

Added DSS_PRESSURE_KERNEL_QUADRATIC_TAYLOR_CANCELLATION_20261205_GPT62.md and an exact-rational angular-moment checker. The derivative of the Newtonian Hessian kernel is odd and homogeneous of degree -4. Its zeroth and second moments vanish by parity; its first moment vanishes by the already-established exact second/fourth spherical-moment identity. Consequently the kernel annihilates every Taylor polynomial of degree at most two on a centered spherical annulus.

For a scalar component f in C^3 on the corresponding ball, with M3 = sup ||D^3 f||_op, the annular remainder obeys the explicit componentwise bound
\[
\left|\int_{a<|z|<b}H_{ijk}(z)f(x-z)\,dz\right|
\le 2M_3(b^2-a^2).
\]
The new checker uses exact rational sphere moments and enumerates 27 zeroth-moment, 81 first-moment, and 243 second-moment index combinations. It completed successfully on one pinned CPU at low priority.

This is a conditional local pressure-kernel estimate. It only improves the usable remainder if the actual DSS profile supplies favorable third-derivative bounds; the bound grows like M3*b^2 and is not itself a far-field decay improvement. The distributional contact term at the origin remains separate.
