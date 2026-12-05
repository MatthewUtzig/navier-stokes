# Navier–Stokes master research session — 2026-12-05

## Objective

Primary objective remains a rigorous unforced finite-time blowup construction for 3D incompressible Navier–Stokes. This session extends the DSS-profile-to-localized-smooth-data analysis and hardens Moana's worker admission. No result in this log independently verifies the Alpöge–Buckmaster profile/certificate or resolves the Millennium problem.

## Mathematical improvements

1. **Positive-measure phase-tail estimate** — the phase set lower bound is quantified by
   \[
   |E_\alpha|/P\ge (b_3-\alpha)/(C_U-\alpha).
   \]
   The proof remains conditional on the profile's phase-averaged annular lower bound and uniform envelope.

2. **Optimized annular transfer** — phase-aligned similarity times reduce the required annular tracking error and improve the conditional sequence coefficient from \(b_3/4\) to \(b_3/2\).

3. **Positive-measure-time essential unboundedness** — finite-block selection converts the phase-tail limsup into arbitrarily large physical \(L^3\) norms on positive-measure time sets in every terminal interval. This avoids treating a null sequence as an \(L^\infty_tL^3_x\) obstruction.

4. **Quantitative positive-measure rate by equicontinuity** — the annular phase averages
   \[
   g_n(s)=n^{-1}\int_{A_n}|W(s,y)|^3dy
   \]
   are equi-Lipschitz if the profile equation supplies uniform \(|\partial_sW|\lesssim(1+|y|)^{-1}\). Arzelà–Ascoli then gives a single positive-measure phase set on which an entire annular subsequence has lower mass. The optimized transfer yields the same conditional \(b_3/2\) logarithmic coefficient on positive-measure time sets.

5. **Alternative uniform radial trace route** — a separate conditional lemma shows that a phase-uniform \(O(r^{-2})\) radial \(L^2\)-trace error would also give a pointwise annular lower bound \(g_n(s)\ge q(s)-C/n\). This is stronger than necessary if the equicontinuity hypotheses can be verified.

### Exact proof obligations

The equicontinuity route still requires checking the actual DSS profile theorem for:
- Uniform-in-phase \(W,\nabla W,\nabla^2W\) decay.
- A justified pressure-gradient bound at least \(|\nabla q|\lesssim(1+|y|)^{-1}\).
- Differentiability of \(g_n\) under the finite-annulus integral.
- The phase-average lower bound for all sufficiently large annular indices.
- Exact DSS recurrence and the finite-codimension \(\dot H^1\) tracking estimate.

The pressure-gradient bound must be derived from the pressure equation and the profile's actual normalization/decay; it must not be inferred from velocity decay alone.

### Regression checks

The following exact-rational scripts were added and run with a single CPU core:
- `check_dss_profile_to_localized_l3_essential_unboundedness.py`
- `check_dss_profile_to_localized_l3_positive_measure_rate.py`
- `check_dss_profile_to_localized_l3_equi_continuity.py`

They validate algebraic consequences, period-ceiling inequalities, measure bounds and limiting coefficients. They do not verify the PDE profile, pressure estimates, measurable-set selection, or stability theorem.

## Moana / fleet work

### Admission hardening

The Moana admission planner now requires:
- An explicit four-ID logical worker roster.
- An explicit worker role.
- An exact per-worker physical EC2 identity map containing instance ID, VPC ID and availability zone.
- Exact equality between worker receipts and the pinned physical map.
- Fail-closed behavior for missing, incomplete, extra or mismatched mappings.

The policy example intentionally leaves `required_worker_instances` empty and is non-dispatchable until the operator confirms the physical/logical mapping.

The Moana admission suite passes **37 tests**.

### Live identity snapshot

Read-only IMDSv2 metadata identified:
- `10.74.16.24`: `i-08b1e13be328a2340`, `m8gd.24xlarge`, VPC `vpc-0cab561576fe835b1`.
- `10.74.16.123`: `i-07b89812d57ccb1eb`, `r8gd.16xlarge`, same VPC/subnet.
- `10.74.16.152`: `i-0ba63d5deb39c9742`, `m8gd.24xlarge`, same VPC/subnet.
- `10.75.48.125`: `i-04b7ca5a909f690de`, `i4g.16xlarge`, a different VPC.

The first three share a VPC and subnet. The fourth is not an X24 instance type and is in the other VPC. The X48 hub is `gary-i8g48` at `10.75.48.74`; its current IMDSv2 call timed out, so the coordinator VPC ID still needs fresh attestation.

All four observed scratch mounts have more than 32 GiB free. The fresh root-volume check on `10.74.16.152` showed about 23 GiB free; the earlier full-root warning is stale. I/O pressure is high on `10.74.16.24`; CPU load is high on `10.75.48.125`.

See `MOANA_LIVE_EC2_IDENTITY_INVENTORY_20261205.md` in the Moana worktree for the detailed snapshot.

### Deployment boundary

- No worker was dispatched: the logical-to-physical roster is unresolved.
- No cross-VPC private route, VPC peering/TGW attestation, or no-NAT/no-IGW data path was verified.
- No bulk artifact synchronization was attempted.
- The current tools expose remote execution and file operations but no subagent-spawn API; no subagents are claimed to have been launched.
- No CPU-bound Python workload approached 100%; no Zig port was justified in this session.
- The broader Moana Kernel runtime-swapping/domain-plugin design remains a future workstream. Current changes harden admission, not hot code replacement.

## Git / publication state

Research improvements are committed locally on isolated feature worktrees. The main research worktree contains concurrent uncommitted work from another session, so it was not staged, reset or merged. A dry-run push was attempted, but remote publication/merge was not confirmed. No GitHub merge is claimed.

Before publishing:
1. Confirm the canonical four logical worker IDs and their physical EC2 mapping.
2. Reconcile the feature branches against the current GitHub base.
3. Obtain/confirm the repository writer/publication lease.
4. Re-run tests on the rebased branches and push feature branches for review.

## Next mathematical actions

1. Audit the exact Alpöge–Buckmaster profile theorem for the uniform derivative and pressure estimates needed by the equicontinuity lemma.
2. Reconstruct the phase-averaged annular lower bound directly from the profile flux identity.
3. Obtain and independently reproduce the missing numerical interval-arithmetic certificate.
4. Rebuild the conditional Lean development and audit theorem-statement fidelity.
5. Independently check the finite-codimension stability estimate and its constants.

The primary target remains unforced 3D blowup from smooth finite-energy initial data.

### Additional pressure estimate

A separate three-region Calderón–Zygmund argument now derives \(\nabla q=O(r^{-3})\) from the profile velocity tail bounds, conditional on the decaying Leray-pressure normalization and exclusion of an added harmonic-gradient component. See `DSS_PRESSURE_GRADIENT_DECAY_FROM_PROFILE_TAILS.md`. This supplies the pressure input needed for the annular phase-equicontinuity lemma; the normalization still needs to be checked against the exact profile theorem.

### Scaling audit of alternative transfer norms

A homogeneous weighted/higher-derivative Sobolev calculation shows the annular embedding loss \(a_{\delta,\sigma}=1/2+\sigma-\delta\) and drift-limited decay rate \(\kappa_{\delta,\sigma}=1/4+\sigma/2-\delta/2\) satisfy \(a_{\delta,\sigma}=2\kappa_{\delta,\sigma}\). Thus changing homogeneous norms alone does not improve the \(b_3/2\) coefficient; an improvement must exploit non-homogeneous structure, a stronger spectral gap, or a sharper local \(L^3\) stability mechanism. See `DSS_HOMOGENEOUS_TRANSFER_SCALING_OBSTRUCTION.md`.

### Next coefficient-improvement target

The homogeneous scaling audit identifies the next genuine mathematical gap: prove a profile-adapted local tracking estimate \(\|U-W\|_{L^3(A_n\cap\Omega_s)}\le Ce^{\eta n-\kappa s}\) with \(\eta<2\kappa\). This would improve the current \(b_3/2\) coefficient. Candidate routes are localized energy flux, modulation/spectral gap on the stable subspace, pressure/vorticity cancellation and frequency-localized estimates. No such improved estimate is claimed yet; see `DSS_NONHOMOGENEOUS_LOCAL_TRACKING_TARGET.md`.

### Finite-energy matching-radius check

The unforced energy inequality gives \(\|U(s)\|_2^2\le E_0e^{s/2}\) in similarity variables. If the DSS profile has a phasewise nonzero radial \(L^2\) trace, its dyadic-shell \(L^2\) mass is \(\gtrsim R^{1/2}\). Any L2-close matching shell must therefore satisfy \(R\lesssim e^{s/2}\), or \(s\gtrsim2\log R\). This matches the current b3/2 scale, but is not an L3 no-go theorem. See `DSS_FINITE_ENERGY_PROFILE_MATCHING_RADIUS.md`.

### Quantitative density of blowup-time sets

The equicontinuity transfer now also bounds the good-time set's relative measure inside each logarithmic-time shell: if \(\delta=(b_3-\beta)/(C_U-\beta)\), then \(|\mathcal T_j|/|I_{k_j}|\ge P\delta/(e^P-1)\ge\delta e^{-P}>0\). Thus the lower-bound times occupy a uniform positive fraction of every selected logarithmic shell, not merely a nonzero measure that may shrink relative to the shell. The exact-rational checker includes positive rational lower bounds for this density.

### Simpler mean-annulus route (preferred if the radial-flux bound supports it)

A direct argument now bypasses the equicontinuity/Arzelà–Ascoli step entirely. If the phase-average \(P^{-1}\int_0^P g_n\ge b_3\) holds along any unbounded sequence of annulus indices, the superlevel phase set may depend on \(n\) and still has uniform measure \(\ge P(b_3-\beta)/(C_U-\beta)\). Aligning each annulus with its own period block yields positive-measure physical-time sets with uniform positive density in each logarithmic shell and coefficient approaching \(b_3/2\). This is the preferred route if the existing radial-flux proof gives the mean-annulus hypothesis; it does not follow merely from a positive integral of the pointwise \(\limsup_n g_n(s)\). See `DSS_MEAN_ANNULAR_MASS_TO_POSITIVE_MEASURE_BLOWUP_RATE.md`.

### Closing the mean-annulus dependency

A separate bridge lemma now shows that if the existing phase-averaged radial L2 trace satisfies \(L(r)\ge L_0-Kr^{-2}\), then Hölder on phase × sphere gives a sphere-time L3 lower bound, and logarithmic radial averaging yields \(\liminf_n P^{-1}\int_0^P g_n\ge L_0^{3/2}/\sqrt{4\pi}>0\). This supplies the exact hypothesis needed by the simpler mean-annulus-to-time-set theorem. The remaining check is whether the published DSS flux identity really supplies this uniform-in-r trace estimate with O(r^-2) error. See `DSS_RADIAL_L2_TRACE_TO_MEAN_ANNULAR_L3.md`.

### Radial flux identity derived

The period-averaged profile energy identity is now written explicitly. With \(S(R)=\langle\int_{S^2}|RW(s,R\omega)|^2d\omega\rangle\), it reads \(\frac14(RS(R)-\int_0^R S(r)dr)+\mathcal E(R)+\mathcal F(R)=0\). Uniform \(r^{-1},r^{-2},r^{-3}\) decay of \(W,\nabla W,\nabla^2W\) and decaying pressure bounds give \(\mathcal E'(R),\mathcal F'(R)=O(R^{-2})\), hence \(S'(R)=O(R^{-3})\) and \(S(R)=L_0+O(R^{-2})\). The remaining issue is proving \(L_0>0\) for the nonzero recurrent profile, then matching the profile's exact pressure normalization and tail bounds to the published theorem. See `DSS_RADIAL_TRACE_FLUX_IDENTITY_AND_O_R2_LIMIT.md`.

### Nonzero radial trace: endpoint Liouville route

A phasewise upgrade now addresses the uniformity needed for the endpoint argument. The profile PDE gives \(\partial_sS+\frac12R\partial_RS=O(R^{-2})\) for \(S(s,R)=R^2\int_{S^2}|W(s,R\omega)|^2d\omega\). Integrating over one DSS period and using the rotation-invariant recurrence yields \(S(s,e^{P/2}R)=S(s,R)+O(R^{-2})\). Iteration gives a phasewise asymptotic trace; if its phase average \(L_0\) were zero, nonnegativity forces the full phasewise trace to vanish at rate O(R^-2). The Type-I bound then gives uniform-in-phase W∈L2∩L3. The profile-induced physical solution is finite-energy with uniform L3, so the Escauriaza–Seregin–Šverák endpoint criterion rules out a singularity; DSS periodicity then forces W=0. Thus a nonzero profile must have L0>0, provided the suitable/Leray extension and pressure-normalization details are verified. See `DSS_NONZERO_RADIAL_TRACE_VIA_ESS_LIOUVILLE.md`.

### Phasewise trace upgrade and ESS closure details

The phasewise trace upgrade is now explicit: \(S(s,R)=R^2\int_{S^2}|W(s,R\omega)|^2d\omega\) satisfies \(\partial_sS+\frac12R\partial_RS=\mathcal R\), with \(|\mathcal R|\lesssim R^{-2}\). Integrating over one DSS period along the drift characteristic gives \(S(s,e^{P/2}R)=S(s,R)+O(R^{-2})\). The geometric-radius limit is continuous and nonnegative; its phase average is the flux trace \(L_0\). If \(L_0=0\), the limit vanishes phasewise, giving uniform \(S(s,R)=O(R^{-2})\), hence uniform L2 and L3 integrability. The endpoint Liouville argument then forces the profile to vanish, subject to suitable-Leray extension checks. This closes the nonzero-trace step conditionally on the stated profile/pressure bounds.

### Current conditional proof dependency chain

`uniform DSS tail bounds + decaying Leray pressure` → `|∇q|=O(r^-3), |q|=O(r^-2)` → `period-averaged radial energy flux identity` → `S(R)=L0+O(R^-2)` → `phasewise transport recurrence` → `L0>0 for nonzero profiles via ESS endpoint Liouville` → `Hölder on phase × sphere` → `positive mean-annular L3 mass` → `annulus-dependent positive phase sets` → `positive-measure physical-time sets with uniform logarithmic-shell density` → conditional L3 blowup rate coefficient approaching `L0^(3/2)/(2√(4π))` (subject to the normalization of the radial trace and profile stability constants).
