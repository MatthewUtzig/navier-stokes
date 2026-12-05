# Navier–Stokes proof-engineering research

This directory contains independent reference checks and analytical audits supporting a careful examination of the 2026 unforced blow-up claim. It does **not** contain the authors' unpublished numerical certificate and does not establish the blow-up theorem.

## Reference certificate checks

| Area | Implementation | Tests | Scope |
|---|---|---:|---|
| Appendix B.39 | b39_tree_diagonal_dominance.py | 17 | Sufficient weighted diagonal-dominance witnesses and rooted-tree consistency |
| Appendix B.40 | b40_tree_matrix_reference.py | 20 | Exact-rational weighted row bounds and pivot gaps |
| Appendix B.41 | b41_orthogonal_complement_spd.py | 14 | Rank/orthogonality witnesses and interval LDL positivity on \(\ker(Y^T)\) |
| Cross-consistency | b39_b40_b41_bundle.py | 13 | Ensures shared \(m,w,U,H,K,H',K'\) and ordered global \(Y\) concatenation |

The B.39 diagonal-dominance condition is sufficient, not necessary. A failed sufficient witness is inconclusive. The bundle deliberately does not assume the B.41 global \(N\) matrix equals a sum of node \(N_\xi\) matrices until the exact theorem/certificate mapping establishes that identity.

## DSS analytical audits

- ESS_DSS_L3_COMPATIBILITY.md — backward-DSS scaling and the conditional strong-\(L^3\) endpoint obstruction.
- ess_dss_scaling.py — exact rational velocity norm scaling exponents; 9 tests.
- DSS_VORTICITY_ENSTROPHY_BALANCE.md — rescaled vorticity equation and localized enstrophy identity, retaining all cutoff terms.
- dss_vorticity_scaling.py — exact rational vorticity/enstrophy scaling; 8 tests.
- DSS_CUTOFF_FLUX_CERTIFICATE.md — cutoff-error bounds under independent \(W,\Omega,\nabla\Omega\) envelopes.
- dss_cutoff_flux_bounds.py — exact rational cutoff and boundary-flux bounds; 10 tests.
- DSS_ENSTROPHY_BALANCE_CHECKER.md — interval compatibility with the period-averaged enstrophy identity.
- dss_enstrophy_balance_check.py — exact interval residual checker; 11 tests.
- PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md — weak-annular rescaling classifies uniform homogeneous tails, global zero flux removes the \(r^{-2}\) monopole, and the \(r^{-3/2}\) tail is excluded under the stated exact-profile hypotheses.
- check_periodic_homogeneous_tail_selection.py — exact-rational regression for the homogeneous-tail and residual exponents.
- REGULARLY_VARYING_DSS_TAIL_SELECTION.md — extends the tail classification to positive slowly varying amplitudes, including logarithmic powers; excludes nonzero \(r^{-3/2}L(r)\) tails under uniform asymptotic hypotheses.
- check_regularly_varying_dss_tail_selection.py — exact-rational scaling regression for the slowly varying normalization and residual budget.
- DSS_VORTICITY_QUADRATIC_PEAK_CAP.md — retains the positive H1 vorticity dissipation term to derive a second, period-independent upper bound for peak enstrophy dissipation; check_dss_vorticity_quadratic_peak_cap.py verifies the quadratic root and the combined minimum with exact rational arithmetic.
- WEAK_L2_ANNULAR_DSS_TAIL_RIGIDITY.md — replaces uniform pointwise angular asymptotics by a full-scale weak space-time \(L^2_{\mathrm{loc}}\) annular limit, proves homogeneity by scale coherence, and retains the DSS vorticity/monodromy and zero-flux classification.
- check_weak_l2_annular_dss_tail_rigidity.py — exact-rational regression for Potter decay, weak-limit residual scaling, monodromy exponents, and harmonic-mode exceptions; it does not verify the analytic weak-limit argument.
- WEAK_L2_SUBLEADING_DSS_TAIL_GAP.md — extends the \(1<\beta<3\) subleading-tail exclusion after subtracting the stationary \(r^{-1}\) vortical background, replacing the uniform two-term expansion by a full-scale weak space-time \(L^2_{\mathrm{loc}}\) annular limit.
- check_weak_l2_subleading_dss_tail_gap.py — exact-rational regression for the slowly varying background, cross-interaction and self-interaction powers, residual scaling, DSS monodromy, and the \(\beta=2\) monopole exception.

The global DSS plus uniform \(L^2\cap\dot H^1\) profile scenario would imply strong \(L^3\) control by interpolation and trigger the Escauriaza–Seregin–Šverák endpoint criterion. This is a conditional compatibility check, not a refutation: the exact spatial scope, profile norms, periodicity, and perturbation argument must be audited.

## Run the full synthetic regression suite

From the repository root:

    python3 -B research/test_b40_tree_matrix_reference.py
    python3 -B research/test_b39_tree_diagonal_dominance.py
    python3 -B research/test_b41_orthogonal_complement_spd.py
    python3 -B research/test_b39_b40_b41_bundle.py
    python3 -B research/test_ess_dss_scaling.py
    python3 -B research/test_dss_vorticity_scaling.py
    python3 -B research/test_dss_cutoff_flux_bounds.py
    python3 -B research/test_dss_enstrophy_balance_check.py

Latest recorded result: 102/102 synthetic tests pass.

## Run the weak-L2 annular tail checker

    python3 -B research/check_weak_l2_annular_dss_tail_rigidity.py

This standalone exact-rational checker is not included in the 102-test count. It checks scaling and spectral bookkeeping only; it does not verify the weak-PDE limit, scale-coherent convergence, distributional monodromy, or the harmonic-potential proof.

## Evidence boundary

All fixtures are synthetic. The checkers validate only the supplied reference schemas. They do not validate:
- the authors' certificate bytes, hash algorithm, serialization, or complete file manifest;
- the external Arb/FLINT verifier;
- all earlier Appendix B hypotheses;
- B.41 global pivot coverage and free-variable/column-count conditions;
- the semantic correspondence between the full paper proof and its Lean formalization;
- the actual backward-DSS profile or its tail bounds.

## Highest-priority next steps

1. Obtain the complete certificate and exact serialization.
2. Map its actual fields into these reference schemas without assumptions.
3. Complete the missing B.41 global pivot/column-count checks from the exact theorem statement.
4. Audit the profile against the ESS compatibility conditions.
5. Establish the vorticity and derivative tail bounds needed to remove the cutoff errors.
6. Evaluate the period-averaged enstrophy balance on the actual profile.

Never mark the Navier–Stokes problem proved based solely on a passing synthetic test, a numerical plot, or a Lean kernel check whose formal statement has not been matched to the paper.

- research/RESIDUAL_AWARE_BETCHOV_TALENTI_PEAK_FLOOR.md derives a residual-aware Betchov–Talenti peak-enstrophy floor for smooth approximate DSS profiles under a uniform scalar residual-pairing margin; research/check_residual_aware_betchov_peak_floor.py checks the exact-rational minimization and constants. This is a conditional necessary bound, not a profile construction or blow-up theorem.

- research/RESIDUAL_PAIRING_TIME_INTERPOLATION_PEAK_FLOOR.md replaces the uniform pointwise residual-pairing hypothesis in the residual-aware peak enstrophy floor with a global H1-in-similarity-time bound on the scalar residual pairing; research/check_residual_pairing_time_interpolation.py checks the exact-rational threshold algebra and representative periodic Sobolev examples. This remains a conditional necessary criterion.

## Research orchestration

- [Moana Kernel design and fleet restoration plan](MOANA_KERNEL_DESIGN.md) — fail-closed X24 admission, verified private-VPC transport, cross-VPC cost controls, Zig/Python promotion gates, and the current fleet/runtime blockers. This is a design specification; it does not authorize worker dispatch.

## Weak DSS blow-down and endpoint bridge

- [Weak DSS vorticity blow-down](DSS_VORTICITY_WEAK_BLOWDOWN_LIMIT.md) — distributional transport of far-field vorticity tangents under first-derivative decay.
- [Velocity tangent Liouville lemma](DSS_VELOCITY_TANGENT_LIOUVILLE.md) — harmonic Liouville upgrade from vorticity transport to velocity transport.
- [Nonzero tangent (L^3) obstruction](NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md) — a nonzero weak-* velocity tangent forces essential unboundedness of the profile strong-(L^3) norm; the nonzero tangent and transfer estimates still require certification.
- [DSS logarithmic critical-L3 tail threshold](DSS_CRITICAL_L3_TAIL_OBSTRUCTION_20261205.md) — exact (1/3) logarithmic decay threshold separating a sufficient strong-(L^3) endpoint obstruction from tails compatible with nonzero blow-down mass.
- [Optimal positive-measure DSS phase/tail tradeoff](DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md) — reverse Fatou gives \(|E_\alpha|/P\ge(b_3-\alpha)/(C_U-\alpha)\) for every \(0\le\alpha<b_3\), with the optimal scalar-envelope bound and conditional automatic trace positivity for nonzero strong profiles; exact-rational checker passes 315 cases.
- [DSS profile-to-localized critical-L3 transfer](DSS_PROFILE_TO_LOCALIZED_L3_BLOWUP_TRANSFER.md) — transfers a positive-measure logarithmic annular L3 tail through the finite-codimension dot-H1 tracking estimate to an unbounded L3 sequence for the localized finite-energy solution, conditionally on the claimed profile and stability theorem.
- [Optimized DSS-to-localized L3 coefficient](DSS_PROFILE_TO_LOCALIZED_L3_OPTIMAL_LOG_COEFFICIENT.md) — improves the earlier conservative coefficient b3/4 to b3/2 by choosing phase-aligned similarity times at (n/2+m_kappa)/kappa rather than n/kappa; the exact-rational checker validates the delay, bounded-error asymptotics, and coefficient algebra.
- [Positive-measure-time DSS-to-localized L3 transfer](DSS_PROFILE_TO_LOCALIZED_L3_ESSENTIAL_UNBOUNDEDNESS.md) — finite-block selection upgrades the fixed-phase sequence lower bound to arbitrarily large physical L3 norms on positive-measure time sets in every terminal neighborhood, hence essential unboundedness under the stated suitability hypotheses.
- [Essential-unboundedness transfer checker](check_dss_profile_to_localized_l3_essential_unboundedness.py) — exact-rational checks for phase-block selection, period-ceiling error control, positive physical-time measure, and growth; it does not verify the measurable-set or PDE hypotheses.
- [Quantitative positive-measure-time L3 rate under a uniform radial trace bound](DSS_PROFILE_TO_LOCALIZED_L3_QUANTITATIVE_POSITIVE_MEASURE_RATE.md) — derives a phasewise annular lower bound q(s)-C/n from a uniform O(r^-2) radial L2-trace estimate; conditionally upgrades b3/2 to positive-measure time sets with the same logarithmic coefficient.
- [Uniform-trace rate checker](check_dss_profile_to_localized_l3_positive_measure_rate.py) — exact-rational checks for annular averaging, phase measure, period-ceiling timing, and the limiting coefficient; it does not verify the radial flux identity.
- [Positive-measure L3 rate by phase equicontinuity](DSS_PROFILE_TO_LOCALIZED_L3_POSITIVE_MEASURE_RATE_BY_EQUICONTINUITY.md) — profile-equation decay bounds make the annular averages equi-Lipschitz; Arzelà–Ascoli gives one positive-measure phase set for an annular subsequence, preserving the b3/2 coefficient on positive-measure time sets that occupy a uniform positive fraction of each logarithmic shell.
- [Equicontinuity transfer checker](check_dss_profile_to_localized_l3_equi_continuity.py) — exact-rational checks for the annular derivative bound, phase-set measure, uniform subsequence margin, and time-scale coefficient; it does not verify the PDE decay bounds.
- [Pressure-gradient decay from profile tails](DSS_PRESSURE_GRADIENT_DECAY_FROM_PROFILE_TAILS.md) — a three-region Calderón–Zygmund kernel estimate gives |∇q|=O(r^-3) from the DSS velocity tail bounds, conditional on the decaying Leray-pressure normalization; this supplies the pressure input for phase equicontinuity.

- research/MOMENT_BASED_WEIGHTED_KORN_BETCHOV_CLOSURE.md replaces pointwise derivative-tail constants with direct weighted Korn correction moments and retains the exact weighted drift-diffusion and Betchov defects, yielding a certificate-ready scalar profile constraint; research/check_moment_based_weighted_korn_closure.py checks the rational dissipation optimizer.

## CKN exterior derivative decay

- CKN_EXTERIOR_DERIVATIVE_DECAY_FROM_PROFILE_BOUND.md gives an explicit local/far pressure split and Caffarelli–Kohn–Nirenberg argument deriving exterior derivative decay from the single uniform \(O((1+|y|)^{-1})\) DSS velocity envelope, under the canonical pressure and suitable-solution hypotheses. It handles relative periodicity up to an orthogonal map and records the resulting \(B,A,C,D,E\) spatial-tail rates.
- check_ckn_exterior_profile_scaling.py provides exact-rational geometry, pressure-scaling, derivative-rescaling, and tail-integral regressions (13 tests). These checks do not prove the PDE regularity theorem or the existence of a profile.

Run the regression with:

    python3 -B research/check_ckn_exterior_profile_scaling.py

## Betchov–fractional Sobolev refinement

- [Betchov–fractional Sobolev enstrophy bound](BETCHOV_FRACTIONAL_SOBOLEV_ENSTROPHY_FLOOR_20261205.md) replaces the order-one Talenti/interpolation cubic-strain coefficient by the explicit \(d=3,s=1/2\) fractional-Sobolev route. It gives \(|N_{\rm adv}|\le (3\sqrt6\pi)^{-1}\|\nabla W\|_2^{3/2}\|\Delta W\|_2^{3/2}\), a 19.4% lower coefficient and a stronger conditional exact-profile peak-enstrophy floor.
- The companion exact-rational checker validates the fractional extremizer normalization, Fourier interpolation, Kato matrix inequality, trace-free cubic bound, Betchov algebra, divergence-free Fourier symbols, and residual-aware AM–GM constants. It passes normal, optimized, and double-optimized Python.
- Evidence boundary: the sharp fractional Sobolev theorem and Betchov/profile identities are analytical inputs. The checker validates algebra and coefficient propagation only; this remains a conditional necessary estimate, not a DSS profile construction or blow-up theorem.

## Fractional Betchov time-supremum closure

- [Fractional Betchov time-supremum closure](BETCHOV_FRACTIONAL_TIME_SUPREMUM_CLOSURE.md) combines the fractional-Sobolev nonlinear estimate with the period-averaged vorticity-enstrophy identity. It derives separate necessary essential-supremum lower bounds for \(\|\nabla W\|_2\) and \(\|\Delta W\|_2\), plus their product bound.
- The exact-rational checker validates the scalar optimizer locations, coefficient ratios, and AM–GM product floor. These are conditional profile obstructions, not profile existence or blow-up results.

## Fractional-Betchov to physical \dot H^1 transfer

- [Fractional-Betchov profile floor to physical blow-up](BETCHOV_FRACTIONAL_DOT_H1_BLOWUP_TRANSFER.md) combines the new periodic-profile amplitude floor with the exact similarity scaling and global \dot H^1 tracking lemma. It gives an explicit \((T-t)^{-1/4}\) physical gradient lower bound along a recurrent sequence, conditional on existence and global tracking.
- The companion checker validates the exact coefficient powers and similarity exponent. This is a conditional corollary, not a profile construction or unconditional blow-up theorem.

## Fractional homogeneous-Sobolev dilation coercivity

- [Fractional homogeneous-Sobolev dilation coercivity](FRACTIONAL_HOMOGENEOUS_DSS_DILATION_COERCIVITY.md) extends the integer-order DSS temporal-dilation identity to homogeneous Sobolev order \(\sigma\in\mathbb R\) and spatial dimension \(d\), with exact shift \((\sigma-(d/2-1))/2\). It identifies the Navier–Stokes critical Sobolev index as the unique zero-gap order and gives a fractional low-frequency scale-family obstruction.
- `check_fractional_homogeneous_dss_dilation_coercivity.py` checks the rational coefficients and scaling exponents; it does not prove the continuum operator identity or a blow-up theorem.

## Optimized phase-aligned critical-L3 transfer

- [Optimized DSS annular-delay coefficient](DSS_PROFILE_TO_LOCALIZED_L3_OPTIMAL_LOG_COEFFICIENT.md) sharpens the conditional profile-to-physical-solution transfer: matching the annular Hölder loss requires similarity time s ~ n/(2 kappa), not n/kappa, doubling the lower logarithmic L3 coefficient from b3/4 to b3/2.
- Run the exact-rational and asymptotic regression with: `python3 -B research/check_dss_profile_to_localized_l3_optimal_log_coefficient.py`.
- Evidence boundary: conditional on the profile phase-tail theorem and the paper's finite-codimension stability estimate; it does not construct the profile or verify the missing numerical certificate.

- [2026-12-05 multidisciplinary progress log](SESSION_20261205_MULTIDISCIPLINARY_PROGRESS.md) — master-session record of the DSS-to-L3 improvements, proof obligations, Moana identity hardening, live fleet observations, and publication blockers.

- [Homogeneous Sobolev transfer scaling obstruction](DSS_HOMOGENEOUS_TRANSFER_SCALING_OBSTRUCTION.md) — weighted/higher-derivative Sobolev transfer changes the annular loss and drift decay by compensating amounts, so the b3/2 coefficient is scaling-invariant absent additional structure.
- [Homogeneous transfer scaling checker](check_dss_homogeneous_transfer_scaling_obstruction.py) — exact-rational checks of the exponent identity, weighted-tail integrability and coefficient invariance.

- [Non-homogeneous local tracking target](DSS_NONHOMOGENEOUS_LOCAL_TRACKING_TARGET.md) — specifies the exact local L3 stability exponent needed to beat b3/2 and lists candidate PDE mechanisms; explicitly an open research target, not a proved estimate.

- [Finite-energy DSS profile matching radius](DSS_FINITE_ENERGY_PROFILE_MATCHING_RADIUS.md) — energy scaling bounds the radius on which a finite-energy rescaled solution can remain L2-close to a nonzero 1/r profile tail; this is a consistency constraint, not an L3 no-go theorem.

- [Direct mean-annular-mass to positive-measure blowup rate](DSS_MEAN_ANNULAR_MASS_TO_POSITIVE_MEASURE_BLOWUP_RATE.md) — if the radial-flux argument gives a positive phase-averaged annular lower bound along any unbounded sequence, each annulus supplies its own uniformly positive phase set; this bypasses Arzelà–Ascoli and pressure/equicontinuity inputs.
- [Mean-annular transfer checker](check_dss_mean_annular_mass_to_positive_measure_rate.py) — exact-rational checks for phase-set measure, period-ceiling timing, time-shell density and the limiting logarithmic coefficient.

- [Radial L2 trace to mean annular L3 bridge](DSS_RADIAL_L2_TRACE_TO_MEAN_ANNULAR_L3.md) — Hölder on phase × sphere converts a nonzero averaged radial L2 trace with O(r^-2) error into a positive mean-annular L3 lower bound, which feeds the direct time-set transfer.
- [Radial-trace bridge checker](check_dss_radial_l2_trace_to_mean_annular_l3.py) — exact-rational checks of the logarithmic radial averaging error and convergence rate; it does not verify the PDE radial-flux identity.

- [DSS radial trace flux identity and O(r^-2) limit](DSS_RADIAL_TRACE_FLUX_IDENTITY_AND_O_R2_LIMIT.md) — period-averaged local energy identity gives S'(R)=O(R^-3), hence a finite radial L2 trace L0 with S(R)=L0+O(R^-2), conditional on uniform profile and decaying pressure bounds. Nonvanishing L0 remains a separate step.

- [Nonzero radial trace via endpoint Liouville argument](DSS_NONZERO_RADIAL_TRACE_VIA_ESS_LIOUVILLE.md) — combines the radial flux limit, a phasewise transport recurrence from the profile PDE, and the L3 endpoint regularity theorem to rule out zero trace for a nonzero recurrent profile, subject to suitable-solution verification.
