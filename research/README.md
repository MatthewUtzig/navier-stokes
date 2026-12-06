# Navier–Stokes proof-engineering research

This directory contains independent reference checks and analytical audits supporting a careful examination of the 2026 unforced blow-up claim. It does **not** contain the authors' unpublished numerical certificate and does not establish the blow-up theorem.

- [SESSION_CONTINUATION_20261205T0957Z_GPT62.md](SESSION_CONTINUATION_20261205T0957Z_GPT62.md) — moving-lattice rigidity, period-averaged residual Betchov floor, Moana preflight fix, and current fleet admission status.
- [MOVING_LATTICE_PROFILE_RIGIDITY.md](MOVING_LATTICE_PROFILE_RIGIDITY.md) — a continuous-period group argument ruling out nonconstant stationary spatial profiles on an expanding lattice.
- [BETCHOV_L2_PERIOD_AVERAGED_RESIDUAL_FLOOR.md](BETCHOV_L2_PERIOD_AVERAGED_RESIDUAL_FLOOR.md) — explicit peak-strain lower bound from a period-averaged residual budget.

- [DSS periodic-coefficient Fourier resolvent](DSS_PERIODIC_COEFFICIENT_FOURIER_RESOLVENT.md) — proves the full Fourier multiplier formula for periodic coefficient ODEs, including resonant mean compatibility and a sharp Sobolev multiplier bound; exact-rational regression included.
- [Quantitative finite-group pressure-resonance selection rule](QUANTITATIVE_FINITE_GROUP_PRESSURE_RESONANCE_DEFECT_20261205.md) — proves that exact finite-group symmetry restricts the degree-\(2k+1\) pressure resonance to invariant spherical harmonics, and gives a quantitative bound for approximate equivariance defects; exact-rational algebra/parity checker included.
- [Relative-periodic DSS Floquet resolvent](DSS_RELATIVE_PERIODIC_FLOQUET_RESOLVENT.md) — extends the coefficient resolvent to unitary spatial monodromy, derives the resonant pressure-block multiplier, identifies invariant-mode compatibility and angular small divisors, and includes exact-rational finite-band checks.
- [Finite-order rotation pressure-response bound](DSS_FINITE_ORDER_ROTATION_PRESSURE_RESPONSE_BOUND_20261205.md) — composes the finite-group source-defect bound with the Floquet pressure gap, yielding an explicit non-invariant pressure-response estimate while preserving the invariant-mode solvability gate; exact-rational checker included.
- [D19 space-time pressure resonance gap](DSS_D19_SPATIOTEMPORAL_PRESSURE_RESONANCE_GAP_20261205.md) — applies the candidate's actual D19 spatial symmetry and half-period screw law; eliminates zero-frequency odd pressure resonances through radial order 18 and identifies the first possible mean resonance at degree 39, azimuthal modes ±38; exact-integer/rational checker included.
- [First D19-allowed vector pressure coupling](DSS_D19_FIRST_ALLOWED_VECTOR_PRESSURE_COUPLING_20261205.md) — constructs the lowest symmetry-compatible divergence-free poloidal mode pair at radial orders 9 and 10 and proves its exact vector pressure-source projection onto the first resonant mode (39,38,0) is nonzero; Gaussian-rational checker included.
- [D19 bilinear high-high spectral tails](DSS_D19_BILINEAR_HIGH_HIGH_SPECTRAL_TAIL_20261206.md) — uses the degree-37 Gaunt selection band and opposite-frequency pairing to improve the conditional angular and Fourier truncation rates to O(N^-2α) and O(M^-2α) when both factors have the corresponding Sobolev bounds; exact-rational checker and nine regression tests included.
- [check_dss_d19_bilinear_high_high_tail.py](check_dss_d19_bilinear_high_high_tail.py) and [test_dss_d19_bilinear_high_high_tail.py](test_dss_d19_bilinear_high_high_tail.py) — verify the angular cutoff shift, its sharp triangle-rule boundary, opposite-frequency pairing, and weighted Cauchy factors using exact integer/rational arithmetic.

## Reference certificate checks

| Area | Implementation | Tests | Scope |
|---|---|---:|---|
| Appendix B.39 | b39_tree_diagonal_dominance.py | 17 | Sufficient weighted diagonal-dominance witnesses and rooted-tree consistency |
| Appendix B.40 | b40_tree_matrix_reference.py | 20 | Exact-rational weighted row bounds and pivot gaps |
| Appendix B.41 | b41_orthogonal_complement_spd.py | 14 | Rank/orthogonality witnesses and interval LDL positivity on \(\ker(Y^T)\) |
| Cross-consistency | b39_b40_b41_bundle.py | 13 | Ensures shared \(m,w,U,H,K,H',K'\) and ordered global \(Y\) concatenation |

The B.39 diagonal-dominance condition is sufficient, not necessary. A failed sufficient witness is inconclusive. The bundle deliberately does not assume the B.41 global \(N\) matrix equals a sum of node \(N_\xi\) matrices until the exact theorem/certificate mapping establishes that identity.

## Master baseline and state survey

- [Master research prompt](MASTER_PROMPT.md) — governing branch instructions, including the 5 December radial-energy sign correction and Moana fleet admission gates.
- [State of research survey](STATE_OF_RESEARCH_2026-12-05.md) — public research landscape plus the internal 13:15 UTC proof-audit update.
- [Moana four-X24 identity refresh](MOANA_X24_FOUR_WORKER_IDENTITY_REFRESH_20261205T1920Z.md) — latest IMDSv2 identity map, actual X24 count, VPC separation, resource/admission state, and the fail-closed four-worker policy.

## DSS analytical audits

- [DSS_QUANTITATIVE_LOCAL_SERRIN_MASS_FROM_PROFILE_ENSTROPHY_20261205.md](DSS_QUANTITATIVE_LOCAL_SERRIN_MASS_FROM_PROFILE_ENSTROPHY_20261205.md) — converts the uniform profile enstrophy floor and pointwise first/second derivative decay into an explicit fixed ball with a uniform positive velocity L^4^8 mass floor, strengthening the qualitative local Serrin obstruction.
- [check_dss_quantitative_local_serrin_mass.py](check_dss_quantitative_local_serrin_mass.py) — exact-rational checks for the tail radius, volume bound, gradient-to-velocity witness, and positive local mass floor.

- [THEOREM11_LOCAL_SERRIN_NORM_DIVERGENCE_20261205.md](THEOREM11_LOCAL_SERRIN_NORM_DIVERGENCE_20261205.md) — derives divergence of the velocity Serrin-critical L^8_t L^4_x norm from Theorem 1.1 using only global dot-H1 convergence, local Sobolev embedding, and positive periodic profile mass; gives an explicit NM+O(1) local-ball accumulation remainder without assuming global L^4 convergence.
- [check_theorem11_local_serrin_norm_divergence.py](check_theorem11_local_serrin_norm_divergence.py) — exact-rational scaling, local embedding, eighth-power remainder, positive-mass, and exponential-summability checks.
- [THEOREM11_POINTWISE_SERRIN_L4_LOWER_BOUND_20261205.md](THEOREM11_POINTWISE_SERRIN_L4_LOWER_BOUND_20261205.md) — combines the uniform fixed-ball profile L4^8 floor with global dot-H1 convergence to prove a pointwise physical lower bound: liminf (T-t)||u(t)||_4^8 >= Lambda.
- [check_theorem11_pointwise_serrin_l4_lower_bound.py](check_theorem11_pointwise_serrin_l4_lower_bound.py) — exact-rational checks for the onset absorption, physical similarity exponents, and Serrin-critical relation.

- [DSS_VANISHING_PROFILE_DEFECT_SUBLINEAR_ACCUMULATION_20261205.md](DSS_VANISHING_PROFILE_DEFECT_SUBLINEAR_ACCUMULATION_20261205.md) — proves that blockwise L^a_s convergence of the profile defect to zero preserves positive periodic critical-observable mass with cumulative error o(N), even with nonsummable global error and growing temporal spikes; gives algebraic-rate bounds and an exact-rational checker. This is conditional and does not construct a Navier–Stokes profile.
- [DSS_PROFILE_DECAY_CRITICAL_PERIOD_MASSES_20261205.md](DSS_PROFILE_DECAY_CRITICAL_PERIOD_MASSES_20261205.md) — derives finite, strictly positive period masses for three critical observables (u in L^8_s L^4_y, gradient in L^2_s L^3_y, Hessian in L^2_s L^{3/2}_y) from the formal DSS profile's decay, smoothness, nontriviality, and isometric relative periodicity. The separate L^4_s L^2_y gradient bridge supplied by Theorem 1.1 is audited in the following note.
- [check_dss_profile_decay_critical_period_masses.py](check_dss_profile_decay_critical_period_masses.py) — exact-rational checks for critical scaling pairs, radial integral coefficients, and the p>3 spatial integrability threshold.

- [THEOREM11_DSS_GRADIENT_CRITICAL_NORM_ACCUMULATION_20261205.md](THEOREM11_DSS_GRADIENT_CRITICAL_NORM_ACCUMULATION_20261205.md) — applies Theorem 1.1's global exponential \dot H^1 profile convergence to the critical gradient pair L^4_s L^2_y, proving NM+O(1) accumulation with an explicit remainder and divergence of the physical L^4_t L^2_x gradient norm. Conditional on the paper's theorem/certificate, not an independent verification.
- [check_theorem11_dss_gradient_critical_accumulation.py](check_theorem11_dss_gradient_critical_accumulation.py) — exact-rational scaling, physical-time identity, remainder-antiderivative, positive-mass and exponential-summability checks.

- [BETCHOV_PEAK_TO_PERIOD_ENSTROPHY_FLOOR.md](BETCHOV_PEAK_TO_PERIOD_ENSTROPHY_FLOOR.md) — valid peak-persistence argument converting the pointwise enstrophy peak into a profile-constant-dependent period-integrated floor, without the invalid time-Hölder step.

- [BETCHOV_TIME_HOLDER_OBSTRUCTION.md](BETCHOV_TIME_HOLDER_OBSTRUCTION.md) — exact smooth synchronized-spike counterexample showing that the unweighted time-Hölder step in PR #77 is invalid; records the valid peak-factor repair and the already-merged residual-budget result in PR #230. The checker verifies scaling only, not a Navier–Stokes counterexample.

- [Finite-radius critical-tail coefficient enclosure](FINITE_RADIUS_CRITICAL_TAIL_COEFFICIENT_ENCLOSURE_20261205.md) — corrected sign; lower/upper L bounds use E-4 nu G and explicitly retain the zero-trace branch when the certified lower endpoint is zero.

- [Radial energy and spherical-trace sign correction](CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md) and [quantitative corrected trace law](QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md) correct the viscous term to E-4 nu G=R S+remainder. The radial identity proves L>=0, not L>0; downstream critical-L3 tail claims require an independent positive-trace argument. The zero-trace interpolation/Kato route is conditional on its six explicit gates.
- [Zero-trace exclusion from the phase-resolved global energy ODE](DSS_ZERO_TRACE_GLOBAL_ENERGY_ODE.md) derives S(R)=O(R^-2) in the L=0 branch, passes the local energy identity to a periodic scalar ODE, and obtains uniform profile L2/H1/L3 bounds; Kato continuation then excludes a singular zero-trace profile under the stated strong-tail and reconstruction hypotheses.
- check_dss_zero_trace_global_energy_ode.py checks the local-energy coefficients, radial decay powers, periodic-kernel normalization, and L2/L6-to-L3 interpolation with exact rational arithmetic; it does not verify the PDE passage or profile hypotheses.
- The exact-rational spherical-trace regression now checks the corrected sign and an algebraically admissible L=0, G_infty>0 branch.

- DSS_LOGARITHMIC_PHASE_WINDOW_FROM_POINTWISE_TAILS.md — sharpens the local similarity-time derivative envelope from a crude O(R) drift bound to O((log R)^(1/3)) under uniform pointwise velocity, derivative, Laplacian, and pressure-gradient tails; at the logarithmic radius R(M), this gives L_R=O(M) and a uniform positive phase-window lower bound. Conditional on all four tail hypotheses.
- check_dss_logarithmic_phase_window.py and test_dss_logarithmic_phase_window.py — exact beta-integral and scaling regressions; they do not certify the profile tails or construct a DSS profile.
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
- DSS_SUBLEADING_TAIL_TO_LAPLACIAN_L2.md — combines leading weak-annular stationarity with a differentiated subleading tail to derive \(\Delta W\in L^2\) without a pointwise second-derivative hypothesis; explicitly avoids the invalid inference that an \(L^2\) combination separates into two \(L^2\) summands.
- check_dss_subleading_tail_laplacian_l2.py — exact-rational regression for the radial integrability threshold \(\delta>1/2\), the leading \(r^{-1}\) nonintegrable tail, and the derivative/cutoff terms.
- DSS_TAIL_TO_LAPLACIAN_L2_WITHOUT_TIME_DERIVATIVE_ASSUMPTION.md — an annular distributional test forces the leading homogeneous coefficient to be stationary without a bound on the time derivative of the remainder or exact DSS closure; heat-equation maximal regularity then yields local L2 control of the Laplacian for a subleading exponent delta>1/2.
- check_dss_tail_annular_separation.py — exact-rational regression for the annular scaling exponents and the delta=1/2 endpoint; not a PDE proof.
- DSS_GRADIENT_ENERGY_ZERO_SLICE_RIGIDITY.md — extends zero-slice uniqueness to non-L2 velocity profiles with finite L2 gradient/Laplacian; a trace-free gradient-energy identity plus relative DSS gives a positive uniform dot-H1 profile norm. Conditional on the subleading-tail and canonical-pressure bounds.
- check_dss_gradient_energy_zero_slice_rigidity.py — exact-rational regression for the gradient-energy coefficients, Gagliardo–Nirenberg/Young exponents, and the sharp trace-free cubic matrix inequality; it does not prove the PDE identity or tail hypotheses.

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

Latest recorded result: 146/146 synthetic tests pass (2026-12-05, after rebase onto current main).

## Run the gradient-energy zero-slice checker

    python3 -B research/check_dss_gradient_energy_zero_slice_rigidity.py

This standalone exact-rational checker is not included in the 146-test suite. It checks algebraic coefficients and the trace-free cubic inequality on a finite exact test set; it does not verify the PDE integrations by parts, the tail lemma, or a DSS profile.

## Run the weak-L2 annular tail checker

    python3 -B research/check_weak_l2_annular_dss_tail_rigidity.py

This standalone exact-rational checker is not included in the 146-test count. It checks scaling and spectral bookkeeping only; it does not verify the weak-PDE limit, scale-coherent convergence, distributional monodromy, or the harmonic-potential proof.

## Run the physical finite-Lorentz growth checker

    python3 -B research/check_dss_profile_to_physical_finite_lorentz_growth.py

This standalone exact-rational checker uses a synthetic fixture. It verifies the shell-count constants, a rational exponential enclosure for disjoint Lorentz level intervals, and a representative finite-volume L6-to-Lorentz error absorption. It does not verify the nonzero tangent, the uniform tail, the DSS profile, or the physical-solution stability estimate.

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

- [Moana X48 identity and VPC correction, 2026-12-05 11:24 UTC](MOANA_X48_IDENTITY_AND_VPC_CORRECTION_20261205T1124Z.md) — corrects the X48 identity to gary-i8g48 / ip-10-75-48-74; ip-10-75-48-125 is a secondary X64 host. Records the distinct X24/X48 VPCs and the still-unverified inter-VPC route.
- [Moana live fleet recheck, 2026-12-05 11:17 UTC](MOANA_LIVE_FLEET_RECHECK_20261205T1117Z.md) — current connected-host telemetry, identity/enrollment gaps, disk-pressure decisions, and fail-closed dispatch status.
- [Moana Kernel design and fleet restoration plan](MOANA_KERNEL_DESIGN.md) — fail-closed X24 admission, verified private-VPC transport, cross-VPC cost controls, Zig/Python promotion gates, and the current fleet/runtime blockers. This is a design specification; it does not authorize worker dispatch.

## Weak DSS blow-down and endpoint bridge

- [Weak DSS vorticity blow-down](DSS_VORTICITY_WEAK_BLOWDOWN_LIMIT.md) — distributional transport of far-field vorticity tangents under first-derivative decay.
- [Velocity tangent Liouville lemma](DSS_VELOCITY_TANGENT_LIOUVILLE.md) — harmonic Liouville upgrade from vorticity transport to velocity transport.
- [Floquet–Hodge gap for log-periodic velocity tails](DSS_FLOQUET_HODGE_GAP_FOR_LOG_PERIODIC_TAILS.md) — extends the sharp (4/3) spherical Hodge inequality to twisted log-periodic tangents, with explicit control of logarithmic oscillation and distance from the rotation-invariant Stokeslet subspace; conditional kinematic result, not a profile-existence or blow-up proof.
- [DSS period-averaged critical-L3 tail lower bound](DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md) — derives logarithmically divergent profile L3 mass conditional on an independently established positive spherical energy-trace limit L>0; the corrected radial finite-part identity alone proves only L>=0.
- [DSS profile-to-physical L3 growth](DSS_PROFILE_TO_PHYSICAL_L3_GROWTH_RATE.md) — transfers that profile lower bound to the localized whole-space solution using exponential similarity-variable L6 stability; conditionally gives an n^(1/3) L3 lower bound on a positive-measure subset of every sufficiently late similarity period.
- [DSS critical-norm nonextendibility gate](DSS_L3_NONEXTENDIBILITY_FINAL_GATE_20261205.md) — records the precise suitable-weak-solution and finite-energy hypotheses under which terminal essential-unboundedness of the physical L3 norm rules out smooth continuation by the Escauriaza–Seregin–Šverák endpoint criterion; conditional, not a profile construction.
- [Quantitative L3 transfer with vanishing tracking error on shrinking annuli](DSS_L3_QUANTITATIVE_VANISHING_ERROR_SHRINKING_ANNULI.md) — removes the prescribed exponential rate, selects each period's annulus from its actual L6 error envelope, and obtains a diverging positive-measure L3 lower bound while the physical annuli shrink to the singular point.
- [Exact-rational checker](check_dss_l3_quantitative_vanishing_error_shrinking_annuli.py) — checks the phase-measure constant, Hölder exponent, envelope/radius algebra, critical scaling, positive time measure, and shrinking-annulus estimates.
- [DSS profile-to-physical L3 checker](check_dss_profile_to_physical_l3_growth_rate.py) — exact-rational phase-measure, Hölder-scaling and stability-exponent bookkeeping, plus a numerical asymptotic smoke check.
- [Minimal DSS-to-physical critical-L3 transfer by recurrent phase-set overlap](DSS_L3_TRANSFER_SUBSEQUENCE_PHASE_SET.md) — replaces period-average profile growth and pointwise/density-based tracking by positive-measure high-profile phases and infinitely many positive-measure good overlaps; it also yields concentration on arbitrary shrinking physical balls. Conditional transfer only, not a profile construction.
- [Minimal phase-set transfer checker](check_dss_l3_transfer_subsequence_phase_set.py) — exact-rational examples for summable good-time overlaps, finite period-average profile mass, shrinking-radius selection, and critical-L3 scaling; does not verify PDE hypotheses.
- [Local L2-to-critical-L3 interpolation bridge](DSS_L3_LOCAL_INTERPOLATION_BRIDGE.md) — proves that periodwise local L2 convergence plus a bounded local Lq-in-time H1 moment for any q>3 forces vanishing local L3 tracking error and a uniform positive-measure phase overlap; q=3 is the sharp threshold for this interpolation/truncation route.
- [Local interpolation bridge checker](check_dss_l3_local_interpolation_bridge.py) — exact-rational q=4 decay and q=3 spike counterexample; it does not verify the PDE estimates needed to establish the hypotheses.
- [DSS profile-to-physical finite-Lorentz growth](DSS_PROFILE_TO_PHYSICAL_FINITE_LORENTZ_GROWTH.md) — combines the nonzero radial velocity-tangent shell obstruction with exponential similarity-time L6 tracking; conditionally proves unbounded physical L^{3,q} norms for every finite q>=1 on a common positive-measure phase set.
- [DSS physical finite-Lorentz checker](check_dss_profile_to_physical_finite_lorentz_growth.py) — exact-rational phase, shell-count, exponential-enclosure, and finite-volume stability-error checks using a synthetic fixture; it does not verify the profile or PDE hypotheses.
- [Nonzero tangent (L^3) obstruction](NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md) — a nonzero weak-* velocity tangent forces essential unboundedness of the profile strong-(L^3) norm; the nonzero tangent and transfer estimates still require certification.
- [Positive trace forces a nonzero blow-down tangent](DSS_NONZERO_TANGENT_FROM_TRACE.md) — canonical Riesz pressure decay plus a profile-equation H^-1 time estimate yields uniform time Hölder control; Arzelà–Ascoli then passes the every-sphere trace lower bound to a nonzero tangent. The profile-to-solution L6 transfer and numerical certificate remain separate gates.
- [DSS logarithmic critical-L3 tail threshold](DSS_CRITICAL_L3_TAIL_OBSTRUCTION_20261205.md) — exact (1/3) logarithmic decay threshold separating a sufficient strong-(L^3) endpoint obstruction from tails compatible with nonzero blow-down mass.
- [Asymptotically DSS critical mixed-norm accumulation](ASYMPTOTIC_DSS_CRITICAL_MIXED_NORM_ACCUMULATION_20261205.md) — extends exact DSS period accumulation to profiles whose period translates converge in a nonzero critical Bochner norm; proves linear divergence of the physical critical mixed norm, conditional on that strong convergence.
- [Asymptotically DSS accumulation checker](check_asymptotic_dss_critical_accumulation.py) — exact-rational checks of the positive period lower bound, linear partial-sum growth, and geometric noncritical weights; does not establish PDE profile convergence.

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

## Fixed-physical-radius cutoff localization

- [Fixed-physical-radius cutoff cancellation](MOVING_CUTOFF_DILATION_CANCELLATION.md) proves the exact identity \(\partial_s\chi_R+\frac12y\cdot\nabla\chi_R=0\) for a cutoff radius growing as \(e^{s/2}\), and derives the scale-covariant Bogovskii-correction residual. Under a stationary \(1/r\) leading tail and a differentiated \(O(r^{-1-\sigma})\) remainder, the correction residual decays for \(\sigma>1/2\).
- `check_moving_cutoff_scaling.py` checks the cutoff commutator, fixed-physical-radius scaling, annular corrector exponents, and the \(\sigma>1/2\) threshold with exact rational arithmetic. The analytic pressure decay, profile tail, Bogovskii estimates, and full localization theorem remain explicit obligations.

## Lp fractional DSS dilation-duality coercivity

- [Lp fractional DSS dilation-duality coercivity](LP_FRACTIONAL_DSS_DILATION_DUALITY_COERCIVITY.md) extends the fractional temporal-dilation identity to \(L^p\)-based homogeneous Sobolev spaces. It gives the exact shift \((\sigma-(d/p-1))/2\), identifying both critical \(L^3\) and \(\dot H^{1/2}\) in three dimensions as zero-gap endpoints.
- `check_lp_dss_dilation_coercivity.py` checks rational critical indices, duality shifts, endpoint examples, and the \(L^{-2}\) large-scale residual/profile scaling. It does not prove the continuum duality identity or a blow-up theorem.

## Finite-window peak-Laplacian barrier

- [Residual-aware peak-Laplacian window barrier](RESIDUAL_AWARE_PEAK_LAPLACIAN_WINDOW_BARRIER.md) — combines the residual-aware spectral-alignment inequality with sharp trace-free Sobolev interpolation to bound the finite-window peak of the Laplacian while retaining residual and endpoint defects. This is a necessary profile constraint, not a blow-up theorem.
- [Exact-rational checker](check_residual_aware_peak_laplacian_window_barrier.py) — checks the trace-free pointwise factor, time/weighted Cauchy inequalities, endpoint bookkeeping, and the optimized scalar constant.

## C1-only canonical pressure-value decay

- [C1 tail control of the canonical DSS pressure](DSS_PRESSURE_VALUE_DECAY_FROM_C1_PROFILE.md) proves the canonical pressure-value tail `q-c(s)=O(r^-2)` and vanishing spherical pressure flux using only `W=O(r^-1)` and `grad W=O(r^-2)`; no Hessian tail is required.
- `check_dss_pressure_value_decay_from_c1_profile.py` checks the exact radial exponents and local/far-field integrability. It does not prove the singular-integral estimate or profile existence.

## DSS pressure-gradient decay from C2 profile tails

- [DSS pressure decay from profile bounds](DSS_PRESSURE_DECAY_FROM_PROFILE_BOUNDS.md) derives the canonical pressure-gradient O(r^-3) and normalized pressure O(r^-2) bounds from divergence-free structure and uniform O(r^-1), O(r^-2), O(r^-3) velocity, gradient and Hessian decay.
- `check_dss_pressure_decay_from_profile_bounds.py` checks the kernel, moment-cancellation and radial-decay exponent ledger; it does not prove the singular-integral estimate.

## Nontrivial DSS profile local enstrophy

- [Uniform local enstrophy for nontrivial DSS profiles](NONTRIVIAL_DSS_PROFILE_UNIFORM_LOCAL_ENSTROPHY.md) proves conditional forward non-extinction of vorticity enstrophy, then uses period compactness to obtain a fixed-ball gradient lower bound and the physical `(T-t)^(-1/4)` scaling.
- `check_dss_nontrivial_local_enstrophy.py` checks the drift coefficient, local vorticity-to-gradient factor, similarity scaling and perturbation margin; the PDE identity and compactness hypotheses remain analytic assumptions.

## Finite-radius DSS tail coefficient
- [Finite-radius enclosure for the DSS critical-tail coefficient](FINITE_RADIUS_CRITICAL_TAIL_COEFFICIENT_ENCLOSURE_20261205.md)
- Exact-rational checker: `check_finite_radius_critical_tail_coefficient_enclosure.py` (validates interval arithmetic only; it does not certify profile data or quadrature)
- Example input: `examples/finite_radius_critical_tail_coefficient.example.json`


## Explicit DSS-to-physical L3 onset index
- [Explicit onset index for DSS-to-physical critical-L3 growth](EXPLICIT_DSS_PHYSICAL_L3_ONSET_INDEX_20261205.md)
- Exact-rational checker: `check_explicit_dss_physical_l3_onset_index.py`
- Example input: `examples/explicit_dss_physical_l3_onset_index.example.json`

## Explicit local-enstrophy radius
- [Explicit DSS local-enstrophy radius](DSS_EXPLICIT_LOCAL_ENSTROPHY_RADIUS.md) turns a certified positive period-minimum enstrophy and uniform `|curl W| <= C r^-2` tail into an explicit integer ball radius and gradient lower bound.
- `check_dss_explicit_local_enstrophy_radius.py` checks the rational radius, tail budget, and outward dyadic square-root bound. It does not validate the input profile bounds.


## Lean profile to vorticity-enstrophy bridge
- [Lean-to-enstrophy bridge audit](LEAN_PROFILE_TO_ENSTROPHY_BRIDGE_AUDIT_20261205.md) maps the strong DSS profile hypotheses to the nontrivial-profile enstrophy lemma, checks the vorticity drift sign and cutoff flux powers, and isolates the still-unformalized enstrophy identity.


## Canonical-pressure zero-trace DSS bridge
- [Canonical Riesz-pressure control in the zero-trace DSS bootstrap](ZERO_TRACE_CANONICAL_PRESSURE_HMINUS1_20261205.md) proves the canonical pressure estimate in global homogeneous `H^-1` under the stated `W=O(r^-1)` tail and Riesz-pressure gauge, then records its logarithmic-annulus pullback and conditional zero-trace consequences.
- `check_zero_trace_canonical_pressure_hminus1.py` checks the multiplier normalization, exact rational contraction inequalities, annular scaling, interpolation exponents, and critical `L^3` tail powers. It does not prove the analytic PDE hypotheses or profile existence.


## Log-annular similarity-time regularity
- [Uniform local H^-1 bound for DSS similarity-time derivatives](DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md) writes the full log-radial profile equation, identifies the quadratic transport term, and bounds diffusion/nonlinearity by `O(R^-2)`, pressure by `O(R^-3/2)`, and drift uniformly.
- `check_dss_log_annular_hminus1_time_derivative.py` checks the annular powers and the resulting `1/2` and `1/5` time-modulus exponents. The weak-form estimates remain analytical obligations under the stated profile envelope.

## DSS enstrophy time-regularity bridge
- [Time regularity bridge for the DSS enstrophy identity](DSS_ENSTROPHY_TIME_REGULARITY_HMINUS1_BRIDGE.md) derives Ω_s in L2_loc(H^-1) from the profile's first- and second-derivative decay, while Ω is in L2_loc(H^1). The Hilbert-triple chain rule then justifies absolute continuity and differentiation of enstrophy. This closes a time-differentiation proof obligation conditionally; it does not construct a profile or establish blow-up.

## DSS Hodge-equality far-field obstruction
- [Degree-one Hodge-equality tail obstruction](DSS_HODGE_EQUALITY_STOKESLET_OBSTRUCTION_20261205.md) derives the stationary leading angular equation and shows that the sharp degree-one poloidal equality mode is a Stokeslet whose nonlinear acceleration has nonzero curl, so pressure cannot close the far-field equation under the stated differentiated asymptotics.
- `check_dss_hodge_equality_stokeslet_obstruction.py` checks divergence, the Stokeslet Laplacian identity, and the nonzero curl coefficient with exact rational samples. This excludes only the equality family under additional asymptotic hypotheses; it does not exclude near-equality tails or establish profile existence.

## General non-tangential DSS tail cutoff

- [General solenoidal tail cutoff and Laplacian-energy closure](DSS_GENERAL_SOLENOIDAL_TAIL_LAPLACIAN_L2.md) extends the conditional \\(\\Delta W\\in L^2\\) reduction to a general critical \\(r^{-1}A(\\theta)\\) tail with radial component. It solves \\(\\Delta_{S^2}\\phi=A_r\\) and adds the annular correction \\(-\\chi'(r)\\nabla_{S^2}\\phi\\), giving an exactly divergence-free cutoff without assuming \\(A_r=0\\).
- The proof first freezes \\(A\\) by the independent homogeneous-tail amplitude equation, then subtracts a stationary cutoff. This avoids inferring \\(\\partial_s A\\in L^2\\) from an equation in which the uncontrolled \\(\\Delta V\\) could cancel it. The remainder's \\(\\partial_sR\\in L^2\\) bound is derived from the profile equation, so it is not a separate tail hypothesis.
- `check_dss_general_solenoidal_tail_cutoff.py` passes 12 exact Legendre eigen identities, 12 mean-zero/Poisson checks, and 972 exact-rational divergence-cancellation cases. This is a regression check, not a verification of the profile's tail hypotheses.
## Cancellation-free residual Betchov certificate

- [Cancellation-free residual Betchov peak-strain certificate](RESIDUAL_BETCHOV_CANCELLATION_FREE_CERTIFICATE.md) rewrites the period-averaged residual floor as a positive rationalized expression, proves monotonicity in viscosity and normalized residual, and gives a three-way interval-certificate decision rule.
- [Exact-rational regression](check_residual_betchov_cancellation_free_certificate.py) checks the algebra, zero-residual and threshold limits, monotonicity signs, and a near-threshold case. It does not implement Arb/FLINT interval arithmetic or verify profile data.


## Strict stationary DSS Hodge-excess gap
- [Strict Hodge-excess gap for stationary homogeneous tails](DSS_STATIONARY_HODGE_EXCESS_STRICT_GAP_20261205.md) combines the spherical-harmonic gap with the Stokeslet equality-mode obstruction to obtain a nonquantitative positive excess bound at fixed viscosity and angular amplitude, conditional on the stationary homogeneous coefficient equation.
- `check_dss_stationary_hodge_excess_strict_gap.py` checks the explicit poloidal/toroidal H1 coercivity constants and the nonzero Stokeslet curl using exact rational arithmetic. The compactness theorem and profile asymptotics remain analytical obligations.
## Explicit DSS enstrophy H^-1 bound
- [Explicit H^-1 time-derivative bound for DSS vorticity](DSS_ENSTROPHY_EXPLICIT_HMINUS1_BOUND_20261205.md) gives a quantitative dual-norm bound and an explicit Lipschitz modulus for enstrophy from the assumed velocity/vorticity spatial envelopes. It remains conditional on those envelopes and profile existence.
- Exact-rational radial-integral regression: check_dss_enstrophy_hminus1_constants.py.


## Explicit profile enstrophy floor
- [Explicit enstrophy floor from a nontrivial DSS profile witness](DSS_PROFILE_EXPLICIT_ENSTROPHY_FLOOR_20261205.md) converts one quantitative pointwise nontriviality witness, a uniform gradient bound, Sobolev, and relative-periodic enstrophy evolution into a period-wide positive enstrophy lower bound.
- Exact-rational algebra checker: `check_dss_profile_explicit_enstrophy_floor.py`. It verifies the scalar lower-bound expression only; it does not validate profile inputs.


## DSS profile witness to explicit local enstrophy
- [From a DSS profile witness to an explicit local gradient lower bound](DSS_PROFILE_WITNESS_TO_LOCAL_ENSTROPHY_20261205.md) composes the witness-derived period-wide enstrophy floor with the certified vorticity-tail radius estimate.
- Exact-rational composition checker: `check_dss_profile_witness_local_enstrophy.py`. It checks rational propagation and downward dyadic rounding only, not profile inputs.


## Exact Landau-tail Hodge defect
- [Landau DSS Hodge-excess positive series](LANDAU_DSS_HODGE_EXCESS_POSITIVE_SERIES_20261205.md) computes the kinetic and vorticity angular masses of the degree-minus-one Landau family and derives an exact positive power series for `M - 4L/3`; the sharp Hodge ratio is approached only as the angular amplitude tends to zero.
- `check_landau_dss_hodge_excess_positive_series.py` checks the exact rational coefficients, strict positivity, and leading ratio asymptotic. The application to a DSS profile remains conditional on differentiated far-field convergence and stationarity.


## Explicit Landau Hodge gap from tail amplitude
- [Explicit amplitude-dependent Landau Hodge gap](LANDAU_HODGE_GAP_EXPLICIT_AMPLITUDE_BOUND_20261205.md) proves a coefficientwise series inequality and converts it into a quantitative lower bound for `M/L - 4/3` in terms of the normalized Landau kinetic-tail amplitude.
- `check_landau_hodge_gap_explicit_amplitude_bound.py` checks the coefficient factorization, positivity, geometric-series amplitude bound, and rational sample cases. DSS application remains conditional on the stationary far-field classification.
## Quadratic Landau Hodge-defect bound
- [Quadratic Landau Hodge-defect bound](LANDAU_HODGE_GAP_QUADRATIC_AMPLITUDE_BOUND_20261205.md) strengthens the previous amplitude estimate to `I_M - 4 I_L/3 > I_L^2/9`, equivalently `M_a - 4 L_a/3 > L_a^2/(18 pi nu^2)`. The coefficient proof uses an exact convolution identity and a harmonic-sum inequality.
- `check_landau_hodge_gap_quadratic_amplitude_bound.py` checks the convolution identity, exceptional low-order coefficients, strict harmonic bound, rational sample series, and sharp small-amplitude constant. The DSS application remains conditional on the stationary far-field classification.

## Fully explicit Sobolev-four DSS local floor
- [Explicit Sobolev constant and fully explicit DSS enstrophy floor](DSS_PROFILE_EXPLICIT_SOBOLEV4_LOCAL_FLOOR_20261205.md) proves the conservative vector Sobolev constant C_S=4 from the L1 Sobolev/Loomis–Whitney inequality, removing the free Sobolev input from the witness-to-local-gradient bound.
- Exact-rational checker: check_dss_profile_sobolev4_local_floor.py.


## Explicit physical gradient blow-up rate
- [Explicit two-sided physical gradient blow-up rate from a DSS profile witness](DSS_EXPLICIT_PHYSICAL_GRADIENT_BLOWUP_RATE_20261205.md) combines the explicit profile enstrophy floor with the exact similarity change of variables to produce conditional lower and upper `(T-t)^(-1/4)` constants.
- Exact-rational/dyadic checker: `check_dss_explicit_physical_gradient_rate.py`.


## Divergence-free curl/gradient identity
- [Cutoff proof of the divergence-free curl/gradient L2 identity](DIVERGENCE_FREE_CURL_GRADIENT_L2_IDENTITY_20261205.md) proves ||grad W||₂ = ||curl W||₂ for divergence-free W in L6 with grad W in L2, without assuming W itself is L2. The critical DSS tail also yields an explicit O(R^-1/2) homogeneous-H1 cutoff rate.
- Exact-rational cutoff exponent checker: `check_divfree_curl_gradient_cutoff.py`.


## DSS stability transfer to physical gradient blow-up
- [Transfer the DSS gradient blow-up rate through exponential stability](DSS_STABILITY_TO_PHYSICAL_GRADIENT_RATE_20261205.md) gives an explicit similarity-time onset after which the exponentially small profile error is less than half the certified profile gradient lower bound, yielding a two-sided physical `(T-t)^(-1/4)` rate for the perturbed solution.
- Exact-rational/dyadic onset checker: `check_dss_stability_physical_gradient_rate.py`.


## Moana admission resource gates

- The pure planner checks a four-worker, revision-pinned canonical roster; exact worker role, instance ID/type, architecture, VPC, and availability-zone matches; identity attestation; private-route and private-application-handshake evidence; no-NAT/IGW and transfer-cost-path evidence; fresh telemetry; CPU/I/O PSI; D-state count; memory/scratch capacity; root-disk utilization; CPU slots; and active jobs.
- The v3 roster contract requires a canonical JSON SHA-256 digest, a non-empty board revision, a separate attestation digest from the trusted control plane, and worker receipts echoing the revision and roster digest. The digest covers exactly `role`, `instance_id`, `instance_type`, `architecture`, `vpc_id`, and `availability_zone` for each worker ID.
- The planner now requires trusted-control-plane evidence for registration, signed-heartbeat freshness, persistent scratch mount identity, exact plugin ABI, and exact kernel digest, including SHA-256 evidence fields. It validates presence, freshness, and digest equality but does not itself verify the cryptographic signatures behind those attestations; the host control plane must do that. The example policy leaves the roster empty/unattested and kernel digest unset, and keeps dispatch disabled.
- Dispatch requires explicit operator approval. The planner does not itself spawn LLM subagents or establish remote sessions; no such launch API is exposed by the connected tool surface.
- `test_moana_admission_strict_numeric.py` adds fail-closed validation for malformed numeric telemetry, huge integer overflow, negative policy limits, and invalid PSI percentage thresholds.

## Moana fleet roster and private-VPC admission
- [Current four-X24 identity roster](MOANA_CANONICAL_X24_ALLOWLIST_20261205.md) records the four required logical slots, the two currently identified physical X24 candidates, and the outstanding enrollment/network gates.
- [Moana X24 roster reconciliation](MOANA_ROLE_ROSTER_CONFLICT_20261205.md) supersedes the earlier conflicting role map. The policy supports same-VPC or attested private VPC-peering/Transit-Gateway paths, but dispatch remains disabled until all four worker identities, private routes, transfer-cost receipts, and operator approval are verified.

## DSS profile certificate-ready bound pipeline
- dss_profile_bounds_pipeline.py combines exact-rational witness, enstrophy, local-radius, profile-rate, and stability-onset calculations.
- Input contract: dss_profile_bounds_input.schema.json; synthetic example: dss_profile_bounds_example.json.
- All caller-supplied profile/stability inputs are explicitly labelled not independently verified; the tool does not validate PDE residuals, numerical certificates, or profile existence.


## Explicit onset for the DSS physical L3 lower bound
- [Explicit onset index for the DSS-to-physical L3 lower bound](DSS_EXPLICIT_L3_ONSET_INDEX_20261205.md) replaces the qualitative “sufficiently large n” stability comparison with a monotone exact-rational cubic inequality and a minimal integer onset search; its new optimizer minimizes the certified onset over all admissible radius-growth exponents and returns an exact rational exponent in both the interior and boundary regimes.
- Exact-rational onset checker: `check_dss_explicit_l3_onset_index.py`.


## Pointwise logarithmic L3 blow-up sequence
- [Pointwise sequence extraction from the DSS physical L3 phase-set bound](DSS_POINTWISE_L3_LOG_SEQUENCE_20261205.md) selects one physical time from each positive-measure geometric window and obtains an explicit logarithmic lower bound on the cube of the critical L3 norm.
- Exact-rational sequence checker: `check_dss_pointwise_l3_log_sequence.py`.


## Time-integrated canonical pressure variation

- [Time-integrated canonical pressure control for DSS phase tracking](DSS_L3_TIME_INTEGRATED_PRESSURE_VARIATION.md) replaces period-uniform pressure factors by profile mixed norms \(L^2_sL^\infty_y\) and \(L^2_sL^3_y\) over one similarity period, yielding an \(L^1_sL^3_y\) pressure contribution and a profile-dependent total-variation modulus. Uniform phase windows still require a uniform-integrability hypothesis; this is conditional and does not construct a profile or prove blow-up.
- The estimate extends to every conjugate pair `1/a + 1/b = 1`; conjugacy is the Hölder condition, while physical dilation acts on a DSS profile by a similarity-time shift. A single-period bound does not imply finite physical-time norms across infinitely many periods.
- [Profile versus physical scaling audit](DSS_PRESSURE_PROFILE_PHYSICAL_SCALING_AUDIT_20261205.md) derives the profile shift, exact pressure-gradient/time-Jacobian identity, and exponential weights in physical mixed norms.
- [Exact periodic weighted-tail identity](DSS_PERIODIC_PROFILE_WEIGHTED_TAIL_SUM_IDENTITY_20261205.md) gives the exact geometric accumulation of a nonzero periodic profile's physical mixed norm: finite for negative weight, linear at criticality, and geometric for positive weight. It is conditional on the profile ansatz and is not a blow-up theorem.
- [Asymptotically periodic critical-norm accumulation](DSS_ASYMPTOTIC_PERIODIC_CRITICAL_NORM_ACCUMULATION_20261205.md) extends the critical linear divergence law to an observable with an L1 similarity-time defect from a nonzero periodic reference; its exact-rational regression is `check_dss_asymptotic_periodic_critical_accumulation.py`. Proving the PDE supplies this quantitative defect remains open.
- Exact-rational regression: `check_dss_time_integrated_pressure_variation.py` verifies Cauchy–Schwarz, unbounded time-envelope examples, physical scaling cancellation, periodic profile-shift invariance, and similarity-time Jacobian exponents; analytic hypotheses remain external.

## Exponential physical-time measure floor for DSS L3 windows
- [Exponential physical-time measure floor for DSS L3 blow-up windows](DSS_PHYSICAL_L3_WINDOW_MEASURE_FLOOR_20261205.md) converts the similarity phase-set measure into an exponential physical-time lower bound and an exact-rational enclosure. It corrects the reversed e^-x inequality; no polynomial 1/n duration claim is made.
- Exact-rational checker: `check_dss_physical_l3_window_measure.py`.


## Global pressure matching

- [Global Riesz-pressure matching for log-periodic dipole tails](DSS_LOG_PERIODIC_GLOBAL_PRESSURE_DIPOLE_MATCHING.md) — computes the degree-one pressure kernel constant from a renormalized core stress moment and gives the Floquet multiplier and integrable-error extension.
## Endpoint uniform-integrability criterion for DSS L3 tracking
- [Endpoint uniform-integrability criterion for DSS critical-L3 phase overlap](DSS_L3_ENDPOINT_UNIFORM_INTEGRABILITY.md) weakens the bounded `L^q_t H^1_x`, `q>3`, tracking hypothesis to uniform integrability of the cubic local-H1 envelope. It supplies an explicit tail-modulus inequality, recovers the previous power-moment rate, and shows why a bounded cubic moment without uniform integrability is insufficient.
- Exact-rational checker: `check_dss_l3_endpoint_uniform_integrability.py`. Scalar checks only; the PDE derivation of uniform integrability remains open.

## Two-sided moving-torus DSS rigidity
- `MOVING_TORUS_TWO_SIDED_DSS_RIGIDITY.md` proves that a continuous profile periodic on the full moving lattice `e^(s/2) Lambda` for every similarity time and satisfying exact two-sided relative-DSS closure must be spatially constant. Backward DSS iterates generate full-rank period lattices with covering radius tending to zero, without any arithmetic assumption on the one-step scale factor.
- `check_moving_torus_two_sided_dss_rigidity.py` checks rational one-step examples, geometric mesh decay under backward iteration, and orthogonal rotation invariance. The checker validates scaling arithmetic only; the topological proof is in the note. The result is specific to full-line moving-torus profiles and does not apply to whole-space DSS profiles or one-sided extensions without the missing hypotheses.

- [Critical DSS pressure-dipole resonance cancellation](PRESSURE_DIPOLE_RESONANCE_FOR_CRITICAL_DSS_TAIL.md) — the degree-one projection of the leading quadratic pressure source vanishes for divergence-free homogeneous (r^{-1}) velocity tails.
- [Pressure-dipole Hodge-defect bound](PRESSURE_DIPOLE_HODGE_DEFECT_BOUND.md) — bounds the global pressure dipole by the tail's distance from the Stokeslet equality family; defines the first moment as a spherical principal value and includes an exact nonzero-dipole example.
- [Spherical Hodge gap for critical DSS tails](SPHERICAL_HODGE_GAP_FOR_CRITICAL_DSS_TAIL.md) — corrected poloidal/toroidal modal curl energies and the (2/3) residual spectral gap, with exact-rational regression checks.

## Exact periodic shear-flow obstruction to energy-only uniform integrability
- [Exact periodic Navier–Stokes obstruction to energy-only cubic-H1 uniform integrability](DSS_L3_PERIODIC_SHEAR_ENERGY_UI_OBSTRUCTION.md) constructs smooth unforced shear solutions on `T^3` with vanishing `L^2_t L^2_x`, bounded energy-class `L^2_t H^1_x`, but diverging cubic `H^1` moments and tails. This blocks deriving the endpoint UI hypothesis from the energy inequality alone; it is not a blow-up example or a counterexample to stronger similarity-time stability.
- Exact-rational bound checker: `check_dss_l3_periodic_shear_energy_ui_obstruction.py`.


## Quantitative pressure resolvent bounds

- [Quantitative Mellin resolvent bounds for nonresonant DSS pressure modes](DSS_PRESSURE_MELLIN_H2_ESTIMATES.md) — gives sharp uniform \(L^2\), logarithmic-derivative, angular-derivative and spectral-\(H^2\) constants for all pressure modes \(\ell\ge2\), with the degree-one core dipole treated separately.
## Pressure Mellin multipoles

- [Mellin filters and core multipoles for all DSS pressure harmonics](DSS_PRESSURE_MELLIN_MULTIPOLE_FILTERS.md) — gives the two-sided exponential filters for all \(\ell\ge2\), isolates the unique \(\ell=1,k=0\) persistent dipole resonance, and records the \(\ell=0\) global monopole compatibility.
## Energy-class convergence-in-measure bridge for DSS L3 phase overlap
- [Energy-class convergence-in-measure bridge for DSS L3 phase overlap](DSS_L3_ENERGY_CLASS_MEASURE_OVERLAP.md) proves that vanishing periodwise local `L^2` tracking plus a bounded periodwise local `L^2_t H^1_x` moment forces the set of times with large local `L^3` error to have measure tending to zero. This is sufficient for positive-measure high-profile phase overlap and removes the `q>3`/cubic-UI requirements from that specific nonextendibility gate; it does not prove full space-time `L^3` convergence.
- Exact-rational checker: `check_dss_l3_energy_class_measure_overlap.py`.

## Dual-lattice annihilator criterion for moving-period rigidity
- **MOVING_LATTICE_DUAL_ANNIHILATOR_CRITERION.md** gives the exact closure of the additive period group generated by two full-rank lattices, in terms of integer dual resonances. It distinguishes full density from partial directional density and identifies the surviving characters.
- Exact-rational/Pell companion: **check_moving_lattice_dual_annihilator.py**; unit tests: **test_moving_lattice_dual_annihilator.py**. These check rational residue-class kernels and small-period witnesses, not the double-annihilator theorem or any PDE statement.


## Log-periodic pressure oscillation controlled by the Hodge defect
- **DSS_LOG_PERIODIC_PRESSURE_OSCILLATION_HODGE_BOUND.md** derives the exact flux decomposition \(H=S'-T\) and bounds the nonzero log-frequency degree-one pressure coefficient by the Floquet–Hodge defect in the untwisted periodic case \(Q=I\). The zero-frequency harmonic dipole remains a separate global pressure-matching problem.
- Algebraic regression: **check_dss_log_periodic_pressure_hodge_bound.py**; unit tests: **test_dss_log_periodic_pressure_hodge_bound.py**. These verify Fourier-multiplier inequalities and the manufactured-example norm ratio, not the PDE estimate itself.
## First higher pressure resonance in an axisymmetric DSS tail

- [First higher pressure resonance](DSS_PRESSURE_L3_LOG_RESONANCE_20261205.md) computes the first \(r^{-6}\) cross-interaction pressure source for the normalized axisymmetric non-tangential \(r^{-1}\) tail \(A_r=\alpha\cos\theta\), \(A_\theta=-\alpha\sin\theta/2\). Its \(l=3\) coefficient is \(-93\alpha^3/10\), independent of viscosity, and resonates with the \(r^{-4}P_3\) Laplacian kernel.
- The resonance forces \(q_1^{\log}=-(93/70)\alpha^3r^{-4}\log r\,P_3\) and the divergence-free velocity log coefficient \(r^{-5}\log r\,\alpha^3((93/35)P_3e_r-(93/140)\nabla_{S^2}P_3)\), under the stated differentiated expansion. The \(l=3\) coefficient is unchanged by an arbitrary axisymmetric \(l=1\) pressure-dipole contribution.
- research/check_pressure_l3_log_resonance.py uses exact rational polynomial arithmetic to check the leading pressure source, first correction, cross-interaction source, resonant coefficient, log-velocity divergence/momentum cancellation, and invariance under an axisymmetric l=1 pressure dipole.
- Evidence boundary: this is a conditional asymptotic calculation for one angular mode. It does not establish that the claimed profile has this tail, verify the missing certificate, or prove blow-up. The differentiated expansion and particular leading angular mode remain explicit hypotheses; the axisymmetric l=1 pressure dipole is shown not to affect the l=3 resonance.

## Riesz pressure trace: corrected outward dilation limit
- **RESONANT_R3_RIESZ_PRESSURE_TRACE_OUTWARD_LIMIT_CORRECTION.md** corrects the direction of the discrete dilation iteration for lambda=e^L>1, proves uniform Cauchy convergence along r_n=lambda^n rho, and obtains the periodic trace with O(r^-1) error, conditional on the established uniform increment estimate.
- Exact-rational regression: **check_resonant_r3_riesz_pressure_trace_outward_limit.py**; unit tests: **test_resonant_r3_riesz_pressure_trace_outward_limit.py**.


## Moana result evidence promotion gate
- [Moana result-evidence gate hardening](MOANA_RESULT_EVIDENCE_GATE_HARDENING_20261205.md) records fail-closed validation for nonzero exit codes, proof-grade test completion, malformed nested records, and mandatory explicit validation before claim classification.
- Regression coverage: `research/test_moana_contracts.py`. Structural result integrity does not replace independent certificate, Lean, or theorem-correspondence verification.

## Moana live fleet recheck
- [Live X48/X24 recheck at 12:55 UTC](MOANA_LIVE_FLEET_RECHECK_20261205T1255Z.md) records current resource pressure, scratch observations, coordinator timeouts, and the continuing no-dispatch decision.


## DSS global H1 tracking to BKM divergence
- [Global DSS H1 tracking to BKM transfer](DSS_GLOBAL_H1_TRACKING_TO_BKM_TRANSFER.md) proves a positive BKM contribution on every sufficiently late similarity period from global homogeneous-H1 tracking and nonzero local vorticity mass. Its hypotheses remain conditional on the exact profile and stability theorem.
- Exact-rational checker and regression: `check_dss_h1_tracking_to_bkm.py`, `test_dss_h1_tracking_to_bkm.py`. The regression's spatial tail-radius check uses the spatial-decay constant, not the independent time-derivative bound.

## DSS BKM Sobolev and Besov hierarchy
- [DSS-to-BKM Sobolev/Besov hierarchy](DSS_BKM_SOBOLEV_BESOV_HIERARCHY.md) extends the H^{8/3} corollary to every homogeneous H^s order s>5/2 and gives the homogeneous Besov endpoint embedding bound. It is conditional on the BKM slab lower bound and does not certify the DSS profile.
- Exact-rational checker and tests: `check_dss_bkm_sobolev_besov_hierarchy.py`, `test_dss_bkm_sobolev_besov_hierarchy.py`.

## Uniform all-late-time physical critical-L3 growth
- [Uniform physical L3 logarithmic growth from growing-radius DSS tracking](DSS_UNIFORM_PHYSICAL_L3_LOG_RATE_20261205.md) uses the paper's uniform profile log-tail lower bound and exponential homogeneous-H1 tracking. Taking a similarity radius that grows exponentially more slowly than the inverse tracking error gives an all-sufficiently-late-times physical bound, rather than only a high-norm sequence or positive-measure windows.
- The note includes a rational onset inequality and the coefficient/onset tradeoff as the radius-growth rate approaches twice the stability rate.
- Exact-rational checker: `check_dss_uniform_physical_l3_log_rate.py`; unit tests: `test_dss_uniform_physical_l3_log_rate.py`. The checker validates scaling, Hölder loss, and rational onset only; profile and stability constants remain externally certified inputs.


## Exact divergence-free Hodge sharpening for DSS-to-BKM transfer
- The global tracking-to-BKM estimate uses the homogeneous Hodge identity to obtain `||curl E||_2 = ||grad E||_2` for divergence-free tracking error, replacing the previous coarse `sqrt(2)`/`3/2` constant by `1`.
- The exact-rational checker bounds the per-period curl-error integral from the tracking constant, period and exponential-decay envelope; regression tests verify the improved `2/3` error-budget factor.

## Physical DSS mixed-norm period-sum audit

- [DSS_PHYSICAL_MIXED_NORM_PERIOD_SUM_20261205.md](DSS_PHYSICAL_MIXED_NORM_PERIOD_SUM_20261205.md) — exact period decomposition of physical mixed norms under backward similarity variables; classifies terminal-time integrability by the scaling exponent and includes relative periodicity under orthogonal spatial monodromy.
- [check_dss_physical_mixed_norm_period_sum.py](check_dss_physical_mixed_norm_period_sum.py) — exact-rational regression for critical velocity/gradient exponents, geometric period sums, and orthogonal invariance. It does not verify a PDE profile or construct blow-up.

## DSS gradient blow-up phase audit

- [DSS_GRADIENT_BLOWUP_PHASE_LOWER_BOUND_20261205.md](DSS_GRADIENT_BLOWUP_PHASE_LOWER_BOUND_20261205.md) — distinguishes a positive period-averaged profile gradient from a strict positive all-phase minimum; the former gives a repeated phase-window/subsequence lower bound, the latter a full-time two-sided rate; includes the reverse-triangle perturbation step for vanishing \\dot H^1 profile error.
- [check_dss_gradient_blowup_phase_lower_bound.py](check_dss_gradient_blowup_phase_lower_bound.py) — synthetic rational regression for the logical distinction. It does not evaluate trigonometric functions or verify a PDE profile.
## Physical mixed-norm scaling clarification (2026-12-05)

- `DSS_PHYSICAL_MIXED_NORM_CRITICALITY_LEMMA_20261205T1145Z_GPT62.md` derives the exact physical-time weight for arbitrary spatial derivative order and dimension, distinguishing scale-critical physical norms from one-period profile norms. Its exact-rational checker covers dimensions 2–8 and derivative orders 0–3; this is a scaling identity, not a regularity theorem.
- `DSS_PRESSURE_PROFILE_PHYSICAL_SCALING_AUDIT_20261205.md` derives the similarity-time translation induced by physical dilation, the exact pressure-gradient/time-Jacobian identity, and the exponential weights in physical mixed norms.
- `DSS_L3_TIME_INTEGRATED_PRESSURE_VARIATION.md` and `check_dss_time_integrated_pressure_variation.py` now distinguish similarity-profile norms from physical-field norms and test phase-shift invariance and scaling exponents exactly.

## Complete resonant pressure logarithm recursion

- [Complete triangular inversion of the resonant radial pressure operator](D19_COMPLETE_RESONANT_LOG_RECURSION.md) derives the full lower-log polynomial particular solution for the decaying spherical-harmonic resonance, not only the leading logarithmic coefficient. For a polynomial source S(z), it gives an exact finite sum for every coefficient and keeps the Poisson sign convention explicit.
- Exact rational checker: `check_d19_resonant_log_recursion.py`; regression: `test_d19_resonant_log_recursion.py`. These validate the radial ODE identity for one resonant angular channel; they do not compute the candidate profile's source projection or establish blow-up.

## Nonresonant radial Floquet polynomial inverse

- [Finite polynomial inverse for nonresonant radial Floquet modes](D19_NONRESONANT_FLOQUET_POLYNOMIAL_INVERSE.md) gives the exact finite Neumann inverse of the conjugated radial Laplacian on polynomial-log amplitudes whenever the radial indicial multiplier is nonzero. Resonant exponents are explicitly excluded and handled by the separate logarithmic recursion.
- Exact rational checker: `check_d19_nonresonant_floquet_inverse.py`; regression: `test_d19_nonresonant_floquet_inverse.py`. This is a modewise operator identity, not a DSS profile calculation or blow-up result.
## One-sign-swirl exclusion of the full leading toroidal DSS tangent
- [Full toroidal-tail exclusion from angular momentum](DSS_AXISYMMETRIC_SWIRL_L1_TOROIDAL_EXCLUSION.md) first uses finite conserved axial angular momentum to force the periodic \(l=1\) projection to vanish, then uses strong local \(L^6\) tracking and the closed one-sign cone to show the entire leading \(F_\theta(\xi,\theta)\) vanishes. Under odd axisymmetric symmetry, the \(36/7\) Hodge gap follows from the remaining poloidal modes; higher-order/subleading swirl is not excluded.
- Exact-rational scaling/spectral regression: **check_dss_axisymmetric_swirl_l1_toroidal_exclusion.py**; run in normal, **-O**, and **-OO** modes. The full sign-inheritance corollary is an analytic argument, not a finite-grid numerical check.
- Evidence boundary: conditional on the profile's uniform far-field tangent expansion, periodicity, strict \(L^6\) tracking, one-sign swirl, and finite angular momentum. It excludes the complete leading toroidal tail; it does not construct a profile or prove blow-up.

## Fractional Sobolev tracking bridge

- [Fractional DSS Sobolev tracking criterion](FRACTIONAL_DSS_SOBOLEV_TRACKING_CRITERION.md) extends the global dot-H1 tracking implication to any homogeneous Sobolev order sigma>1/2, provided the actual profile is nonzero in that norm and the perturbation converges globally in the same norm. The critical sigma=1/2 is scale invariant and gives no divergence by this argument.
- [Exact-rational scaling checker](check_fractional_dss_sobolev_tracking.py) verifies the scaling exponent and critical threshold; it does not validate profile existence or the required global tracking estimate.


## Inverse-radius profile membership in fractional Sobolev spaces

- [DSS inverse-radius fractional Sobolev membership](DSS_PROFILE_INVERSE_RADIUS_FRACTIONAL_SOBOLEV.md) proves by dyadic Littlewood–Paley estimates that smooth profiles with `W=O(r^-1)` and `grad W=O(r^-2)` belong to global homogeneous `dot H^sigma` for `1/2 < sigma < 1`, with `dot H^1` membership from the gradient tail. This supplies the profile-side norm hypothesis for the fractional tracking bridge, but not global perturbation tracking.
- [Exact-rational dyadic exponent checker](check_dss_profile_inverse_radius_fractional_sobolev.py) verifies the low/high frequency convergence window and endpoint exponents; it does not verify the profile's pointwise tail constants.
- [Moana fleet integration](MOANA_FLEET_INTEGRATION_20261205.md) — sanitized EC2 identity audit, corrected X48/X24 role map, VPC/billing guardrails, worker admission thresholds, signed enrollment contract, and safe Zig/Python Moana Kernel architecture; no unverified worker dispatch is claimed.

- [DSS L3 endpoint from an r^-1 tail](LOCAL_DSS_L3_ENDPOINT_FROM_RINV_TAIL.md) — derives logarithmic L3 growth on expanding similarity balls and the exact global Lm transfer-rate threshold needed to carry it to fixed physical space; for m=6, kappa≥1/4.

- [Divergence-free cutoff for a 1/r DSS tail](DIVERGENCE_FREE_CUTOFF_FOR_RINV_DSS_TAIL.md) — constructs smooth compactly supported divergence-free finite-energy approximants with O(R^-1/2) homogeneous-H1 error using a right inverse of divergence on a reference annulus; the L2 norm grows like R^1/2 and stable-manifold persistence remains separate.

- [Stable-manifold correction for compact DSS cutoffs](STABLE_MANIFOLD_CORRECTION_FOR_COMPACT_DSS_CUTOFFS.md) — quantitative IFT bridge from the O(R^-1/2) divergence-free cutoff to exact finite-codimension constraints. In dot-H1_sigma, compact-support transversality follows automatically from surjectivity by density; the actual PDE stable manifold and surjectivity remain open.

- [Compact solenoidal density implies stable-manifold correction directions](COMPACT_SOLENOIDAL_DENSITY_IMP_USES_SURJECTIVITY.md) proves that a continuous surjective map from a Banach space to finite-dimensional R^N maps any dense linear subspace onto R^N. Thus, in dot-H1_sigma defined as the closure of compactly supported solenoidal fields, the finite-codimension stable-manifold correction directions are automatic.


## External numerical-certificate verifier audit

- [External Arb verifier interval-semantics audit](EXTERNAL_ARB_VERIFIER_INTERVAL_SEMANTICS_AUDIT_20261205.md) records the binary64 equality defect in the inspected verifier main branch, the user's open upstream fix PR, its pending CI approval state, and the mathematical checks still missing before any certificate result is trustworthy.
- [Serrin-admissible-region obstruction](LOCAL_DSS_FULL_SERRIN_RAY.md) — conditional divergence for every Serrin-admissible pair with 3<p≤∞, using strong orbit continuity, rotation/dilation covariance, and the transfer estimate; the p=3 endpoint remains open to this argument.

## Full Serrin-ray divergence from local L2 tracking
- [Full critical Serrin-ray divergence from local L2 tracking](LOCAL_DSS_FULL_SERRIN_RAY_FROM_L2.md) weakens the strong profile-space transfer hypothesis to periodwise local L2 convergence plus a bounded local L^{q0}_s H1_x moment for any q0>3. It combines the local interpolation bridge with a nonzero recurrent profile window to obtain divergence throughout the finite Serrin-admissible region p>3; all tracking/profile hypotheses remain conditional.
- Exact-rational checker: `check_local_dss_full_serrin_ray_from_l2.py`; together with `check_dss_l3_local_interpolation_bridge.py`, it checks the interpolation threshold, Serrin scaling, and the p=3 endpoint distinction, not the PDE hypotheses.
- [Time-endpoint completion for local-L2 DSS Serrin divergence](LOCAL_DSS_SERRIN_TIME_ENDPOINTS_FROM_L2.md) adds the q=infinity time endpoint for every p>3, all finite p=infinity time exponents q>=2, and a conditional p=3 ESS endpoint under a non-L3 profile tail plus local tracking at every fixed radius.
- Exact-rational checker: `check_local_dss_serrin_time_endpoints_from_l2.py` verifies the exponent regions and endpoint signs; it does not verify the profile tail or PDE tracking assumptions.

## DSS characteristic tail and ESS zero-trace exclusion

- [Global characteristic tail profile](DSS_GLOBAL_CHARACTERISTIC_TAIL_PROFILE.md) constructs the log-periodic leading tail with an O(r^-2) remainder under uniform second-derivative and pressure-gradient bounds, then excludes a zero L2 tail trace using the Escauriaza–Seregin–Šverák endpoint theorem. The zero-trace contradiction explicitly verifies finite energy, pressure integrability, cutoff-flux decay, and recurring shrinking-ball gradient blow-up. The result remains conditional on the paper's smooth-profile theorem, canonical pressure identification, and the unavailable numerical certificate.
- [Energy-based ESS zero-trace exclusion](DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md) gives an independent route under the first-order velocity tail and canonical pressure bounds: the zero-trace alternative yields a whole-space periodic energy ODE, uniform L2 and L3 profile bounds, and an ESS contradiction. It explicitly uses the standard similarity clock s=-log(T-t), distinguishes period-averaged from period-integrated trace constants, and extends the a.e. energy bound to every phase by Fatou. This remains conditional on the profile/shell hypotheses and the manuscript's profile-to-physical blow-up statement.
- [Energy-based ESS scaling checker](check_dss_zero_trace_ess_scaling.py) checks similarity exponents, the local-energy time coefficient, and elementary time integrability; it does not verify the PDE estimates or ESS theorem.
- [Exact-rational regression](check_dss_global_characteristic_tail_profile.py) checks the averaging, scaling, tail-integrability, and cutoff-flux exponents only; it does not verify the PDE profile, certificate, or blow-up theorem.


## Radial-profile algebraic tail and WKB stable-manifold audit

- [Algebraic far-field expansion](RADIAL_PROFILE_ALGEBRAIC_FAR_FIELD.md) derives `F(X) ~ C X^-p (1+b/X+...)` for the reduced symmetry-plane ODE and gives an exact-rational coefficient checker. It is a conditional tail expansion, not global profile existence.
- [Far-field WKB modes and shooting codimension](RADIAL_PROFILE_FAR_FIELD_STABLE_MANIFOLD_WKB_20261205.md) derives the algebraic mode, a stretched-exponential pair, and a fast exponential mode. Formal mode counting suggests two decaying directions and two growing directions, so a one-parameter axis shoot with fixed `F(0)` is generically under-parameterized. The exact-rational verifier checks six coefficient balances; it does not prove an exponential dichotomy or nonlinear stable manifold.
- Verifiers: `verify_radial_profile_algebraic_tail.py` and `verify_radial_profile_wkb_mode_balance.py`; tests: `test_radial_profile_algebraic_tail.py` and `test_radial_profile_wkb_mode_balance.py`. Run from this directory with `python3 -B -W error -m unittest discover -s . -p 'test_radial_profile*.py'`.

## Quantitative DSS tail-to-L3 endpoint

- [Quantitative 1/r DSS tail implies logarithmic L3 mass](DSS_TAIL_QUANTITATIVE_L3_ENDPOINT.md) turns a nonzero leading coefficient on a positive phase-angle patch and a uniform O(r^-2) remainder into an explicit logarithmic lower bound for local L3 mass. It gives the radius R_M needed by the local-L2/H1 ESS endpoint argument and makes the exponential-in-M^3 radius cost explicit.
- Exact-rational checker: `check_dss_tail_quantitative_l3_endpoint.py` verifies the remainder threshold, logarithmic-radius constants, and beta=1 radial-integrability threshold only; it does not verify the profile expansion or PDE hypotheses.

## Two-mode axisymmetric pressure resonance
- [Two-mode axisymmetric pressure resonance audit](DSS_PRESSURE_L3_RESONANCE_TWO_MODE_AUDIT_20261205.md) generalizes the pure-l=1 r^-1 tail calculation to a divergence-free l=1+l=2 no-swirl tail. It derives the r^-3 velocity correction from the backward similarity dilation operator and the r^-5 pressure source from the next coefficient equation. The first P3 pressure resonance is the exact cubic compatibility polynomial in the two tail amplitudes, viscosity, and the harmonic pressure dipole; it can cancel for nonzero mixed modes, so the one-mode logarithm is not a universal obstruction.
- Exact-rational checker: check_dss_pressure_l3_resonance_two_mode.py; it verifies the leading pressure source, pressure solve, divergence constraints, cross-interaction, and P3 projection using only fractions.Fraction.
- Independent cylindrical-coordinate regression: check_dss_pressure_l3_resonance_cylindrical.py re-derives the vector Laplacian and quadratic cross-interaction from cylindrical derivatives and compares them with the spherical formulas over 226 exact-rational parameter cases. This is a coordinate-level algebra check, not a profile or blow-up proof.

## Axisymmetric pressure-dipole coupling and L=3 selection rules
- [Axisymmetric poloidal pressure-dipole coupling](DSS_AXISYMMETRIC_POLOIDAL_PRESSURE_DIPOLE_L2_L4_20261205.md) derives the exact degree-ell source and adjacent Legendre expansion. Its P3 projection receives only ell=2 and ell=4 contributions, with coefficients `-6 beta a2` and `-20 beta a4`; the dipole part cancels when `a4=-3a2/10`, without implying cancellation of the full resonance.
- [Axisymmetric toroidal-dipole cancellation](DSS_AXISYMMETRIC_TOROIDAL_DIPOLE_CANCELLATION_20261205.md) shows that the axisymmetric pure-azimuthal toroidal cross term is divergence-free and contributes no scalar pressure source.
- [DSS pressure L3 selection rules](DSS_PRESSURE_L3_SELECTION_RULES_20261205.md) records inversion parity, SO(3) triangle and azimuthal-index, and cyclic-symmetry necessary conditions for pressure-resonance channels. Its exact checker includes the intermediate azimuthal coupling and verifies the sign of -Delta(r^-4 P_L), whose coefficient is L(L+1)-12, together with the +7 logarithmic normalization at L=3.
- [Toroidal parity in the DSS pressure L3 resonance](DSS_PRESSURE_L3_TOROIDAL_PARITY_20261205.md) extends the necessary selection rules to toroidal vector spherical harmonics and distinguishes permitted channels from nonzero coefficients.
- Exact-rational/integer-only checkers: `check_dss_axisymmetric_poloidal_pressure_dipole_l2_l4.py`, `check_dss_axisymmetric_toroidal_dipole_cancellation.py`, `check_dss_pressure_l3_selection_rules.py`, and `check_dss_pressure_l3_toroidal_parity.py`.

These are outer-tail coefficient and selection-rule calculations only. They do not certify a global DSS profile, close the profile equations, establish stability, or prove finite-time blow-up.

## Periodic DSS coefficient resolvents and monodromy
- [Periodic coefficient forcing audit](DSS_PERIODIC_COEFFICIENT_FORCING_AUDIT.md) records why periodicity alone does not imply coefficient stationarity: a nonconstant periodic forcing generally produces a nonconstant periodic response.
- [Quantitative periodic coefficient resolvent](DSS_PERIODIC_COEFFICIENT_RESOLVENT_LEMMA_20261205.md) gives the exact Fourier-mode inverse and separates the resonant mean from nonzero modes.
- [Mean-zero periodic Sobolev bound](DSS_PERIODIC_RESOLVENT_SOBOLEV_BOUND_20261205.md) establishes the sharp nonzero-mode (H^r) resolvent constant and the derivative multiplier bound.
- [Floquet-shifted resolvent](DSS_FLOQUET_SHIFTED_RESOLVENT_20261205.md) incorporates constant skew-adjoint angular phase generators; the correct gap is measured against the shifted spectrum, not the untwisted temporal frequency.
- [Periodic monodromy resolvent](DSS_PERIODIC_MONODROMY_RESOLVENT_20261205.md) handles time-dependent, potentially noncommuting skew-adjoint generators through the one-period unitary evolution and its fixed space.
- [Uniform H1 monodromy resolvent bound](DSS_PERIODIC_MONODROMY_H1_RESOLVENT_BOUND_20261205.md) upgrades the boundary map to an explicit periodic H1 estimate for bounded skew-adjoint K(s), with the exact nonresonant monodromy gap and a gauge-fixed resonant estimate.
- Exact-rational finite-mode checkers: `check_dss_periodic_coefficient_resolvent.py`, `check_dss_periodic_resolvent_sobolev.py`, `check_dss_floquet_shifted_resolvent.py`, `check_dss_periodic_monodromy.py`, and `check_dss_periodic_monodromy_h1_resolvent.py`.

These are coefficient-level ODE and finite-dimensional evolution lemmas. Their application to a Navier–Stokes DSS profile remains conditional on deriving the coefficient equations, co-moving frame, pressure matching, and controlled asymptotic remainder from the PDE.


## Simultaneous all-order pressure-resonance parity
- [Simultaneous all-order parity non-cancellation](DSS_SIMULTANEOUS_ALL_ORDER_PARITY_NONCANCELLATION_20261205.md) strengthens the separate-pair calculation for the prescribed tail U + sum a_k V_k: U is inversion-even, each V_k is inversion-odd, and all V_i-V_j pressure sources are even. They therefore cannot cancel the odd L=2k+1 resonant projection, which remains -8 k^2 a_k. The vector convention is V_k = e_2 x grad(g_k); the earlier note and checker are corrected to match the actual exact-rational implementation.
- Exact-rational polynomial checker: check_dss_simultaneous_parity_noncancellation.py; it checks the complete V_i-V_j source parity for every i+j=k, k=2..8, together with the all-order U-V_k resonant coefficient.
- Scope: this is a coherent homogeneous-tail algebraic lemma, not a profile satisfying the full Navier–Stokes recurrence, not a finite-energy construction, and not a blow-up theorem.

## Quantitative DSS terminal-window L3 modulus

- [DSS terminal-window L3 modulus](DSS_TERMINAL_WINDOW_L3_MODULUS.md) strengthens the conditional inverse-radius-tail endpoint obstruction to a logarithmic L3 lower bound on a time set of measure at least a fixed positive fraction of every terminal interval.
- Exact-rational checker: `check_dss_terminal_window_l3_modulus.py`; it verifies the recurrence-window index inequalities, not the profile tail or solution-to-profile estimate.

## Exact-rational Neumann certificate for matrix invertibility

- [Interval-matrix Neumann invertibility certificate](NEUMANN_INTERVAL_MATRIX_INVERTIBILITY_CERTIFICATE_20261205.md) proves that an outward interval bound `q >= ||I - V B||_infinity < 1` certifies every matrix in the supplied interval box is invertible, with `||V^-1||_infinity <= ||B||_infinity/(1-q)`. The exact-rational Moana pack computes the residual and bound itself; it rejects `q >= 1` as inconclusive. This is a reusable finite-dimensional certificate primitive, not a validation of the missing Alpöge–Buckmaster certificate or a blow-up theorem.

## Momentum-parity obstruction for the prescribed U + sum a_k V_k tail
- [Momentum-parity obstruction](DSS_MOMENTUM_PARITY_OBSTRUCTION_U_V_TAIL_20261205.md) computes the even U-V_k cross-convection and shows its curl is nonzero at k=1: curl(C_1)_x(1,1,1) = -2 a_1/(3 sqrt(3)). The subleading V_i-V_j convection is odd and cannot cancel this even term; pressure can cancel it only if the cross convection is a gradient. This rules out the prescribed parity-restricted tail when a_1 is nonzero, not a general DSS profile.
- Exact-rational polynomial checker: check_dss_momentum_parity_obstruction.py; it verifies the nonzero curl witness and the parity of all subleading cross terms through k=8.

## Exponential profile-error to critical-observable accumulation

- [Exponential profile-error to critical-observable accumulation](DSS_EXPONENTIAL_PROFILE_DEFECT_TO_CRITICAL_NORM_20261205.md) gives an explicit sufficient condition: uniform boundedness plus exponential convergence in the relevant profile norm makes the powered observable defect integrable, with error at most `a K^(a-1) C exp(-delta s0)/delta`. Proving the PDE provides that decay remains open.
- Exact-rational regression: `check_dss_exponential_profile_defect.py` checks the bounded-interval power inequality and integrated prefactor; it does not establish a PDE stability estimate.


## Parity closure of the DSS velocity recurrence
- [Parity closure of the velocity-coefficient recurrence](DSS_PARITY_CLOSURE_OF_VELOCITY_RECURRENCE_20261205.md) derives the inversion-parity rules for the projected similarity recurrence. It explains why the leading even U is admissible at the first projected order because Delta U = 2 grad(z/r^3) is a pure gradient, then shows the prescribed even/odd U+sum a_k V_k pattern fails at the next order because the even U-V_1 solenoidal interaction has nonzero curl.
- Exact-rational checker: check_dss_parity_recurrence.py; it verifies the leading gradient identity, harmonicity, and first-order curl witness. The conclusion excludes only the stated single-parity tail; mixed-parity coefficient families remain open.

## Exact interval equality and separation audit

- [Exact interval equality, separation, and ordering audit](INTERVAL_EQUALITY_AND_SEPARATION_AUDIT_20261205.md) gives a concrete binary64 collision witness (1 versus 1 + 2^-60) and supplies exact-rational reference predicates for equality of singleton enclosures, zero exclusion, and definite ordering/disjointness. It complements the Neumann invertibility pack; it does not validate Arb inputs or the missing DSS certificate.


## First velocity-recurrence mismatch for the proposed V1 correction
- [First velocity-recurrence mismatch](DSS_FIRST_VELOCITY_RECURRENCE_MISMATCH_20261205.md) derives the first coefficient equation and shows the candidate W1=a1(s)V1 cannot satisfy it: curl((U·grad)U) has a nonzero x^4*y*z coefficient absent from curl(V1). The leading viscous term Delta U is a pure harmonic-pressure gradient and does not alter this curl comparison.
- Exact-rational checker: check_dss_first_recurrence_mismatch.py. The constructive follow-up is to compute the full Leray projection P((U·grad)U) and decompose it into vector spherical harmonics.


## Exact first-correction L=3 pressure resonance for the axisymmetric U profile
- [First-correction L=3 pressure resonance](DSS_FIRST_CORRECTION_L3_PRESSURE_RESONANCE_20261205.md) derives the actual first velocity coefficient W1=P((U·grad)U), rather than the guessed single V1 mode, and computes the complete U-W1 pressure source. Its zonal L=3 coefficient is -372/5, forcing the secular pressure term -372/35 eta P3; this excludes a periodic pressure expansion for this specified leading U.
- Exact-rational checker: check_dss_first_correction_pressure_resonance.py. It verifies the first recurrence, W1, full source polynomial, Legendre projection, and secular coefficient.

## Two-sided Neumann interval-matrix certificate

- [Two-sided Neumann certificate](TWO_SIDED_NEUMANN_INTERVAL_MATRIX_CERTIFICATE_20261205.md) proves that either strict contraction of I - V B or I - B V certifies invertibility, with the corresponding inverse-norm bound. It includes an exact rational example where the right residual is 10 but the left residual is 1/10, so a one-sided check would miss a valid certificate.

## Weighted Neumann interval-matrix certificate

- [Weighted Neumann certificate](WEIGHTED_NEUMANN_INTERVAL_MATRIX_CERTIFICATE_20261205.md) proves a weighted induced-infinity contraction criterion and converts it to an ordinary inverse-norm bound. Its exact 2x2 example has unweighted residual 11/10 but weighted residual 11/100 using rational weights (10, 1), so weighting certifies a case the unweighted test cannot.


## Canonical pressure dipole for finite axisymmetric poloidal tails

- [Canonical pressure dipole as an adjacent-mode quadratic form](DSS_CANONICAL_PRESSURE_DIPOLE_LEGENDRE_COUPLING_20261205.md) specializes the global Riesz-pressure moment to finite axisymmetric poloidal Legendre sums. The exact dipole is a nearest-neighbor quadratic form in the mode amplitudes; for P1+P2, beta = -a1*a2/3.
- The canonical substitution changes the audited two-mode P3 coefficient to g3 = -a1*(279*a1^2 + 247*a2^2 - 1296*nu*a2)/30. It fixes the pressure dipole rather than treating it as a free harmonic coefficient, but still admits algebraic cancellation branches.
- Exact-rational checker: check_dss_canonical_pressure_dipole_modes.py. It compares the boundary-flux formula with the global stress-moment formula, checks every degree pair through ten and multi-mode sums through degree twelve, and substitutes the canonical dipole into the previously audited two-mode resonance.
- Scope: this is a conditional far-field compatibility identity, not a profile construction, certificate validation, or blow-up theorem.


### Appendix B.41 global certificate gate

Added the Moana reference pack `navier-stokes.b41-global-conditions`. It
checks global pivot coverage, positive pivot slacks, an exact Gram witness
for root-front PSD, real/complex column realification, local/global column
bijection, and the total-column bound (|C|\le|B|). It is reference-schema
only; upstream certificate mapping and numerical data remain unavailable.
See `moana-kernel/packs/navier_stokes/b41_global_conditions/README.md` and
`research/APPENDIX_B_CERTIFICATE_AND_JOIN_AUDIT_20261205.md`.


### Piecewise C2 plane-join gate

Added `navier-stokes.c2-plane-join`, an exact-rational reference checker for
one-sided jets through order two at `eta=0`, with explicit reflected-coordinate
sign handling. It is not mapped to the upstream certificate; see
`moana-kernel/packs/navier_stokes/c2_plane_join/README.md`.

### B.41 rank-bound generalization

B.41 pack version 0.2.0 now computes the exact rational rank of the global
column matrix. Since `rank(Y) = rank(Y^T)`, the dimension condition
`rank(Y) <= |B|` implies `dim ker(Y^T) >= |A|`, even when the raw number of
columns exceeds `|B|`. This is a derived extension; the current Lean
`PassesPivotCount` proof still uses the paper's raw column-count hypothesis.
See `research/B41_RANK_BOUND_GENERALIZATION_20261205.md`.

## Quantitative whole-space localization constants

- [DSS vector-potential cutoff with explicit constants](DSS_VECTOR_POTENTIAL_CUTOFF_EXPLICIT_CONSTANTS_20261205_GPT62.md) gives a closed-form homogeneous-`H^1` cutoff constant, a rational sufficient cutoff radius in terms of the Proposition 2.1 stability threshold, and an explicit `O(epsilon_0^-2)` finite-energy budget. It is conditional on the recurrent profile bounds and does not verify the certificate or the stability threshold.
- [Exact-rational cutoff-constant checker](check_dss_vector_potential_cutoff_constants.py) checks the coefficient algebra, rational `pi < 22/7` bounds, and radius/energy scaling; it is a regression check, not the analytic proof.

## Weak-profile BKM transfer (2026-12-05)

- `DSS_WEAK_PROFILE_TO_BKM_TRANSFER.md` derives positive finite-ball vorticity mass from the weak relatively periodic profile hypotheses, corrects the operator-norm-to-Hilbert--Schmidt factor in dimension three, and proves BKM divergence under merely vanishing global `dot H^1` tracking.
- `check_dss_weak_profile_to_bkm_transfer.py` and `test_dss_weak_profile_to_bkm_transfer.py` check the supplied scalar bounds and outward rational square-root rounding. They do not certify a profile or a PDE tracking estimate.
- Reproduce with `python3 -B research/check_dss_weak_profile_to_bkm_transfer.py` and `python3 -B research/test_dss_weak_profile_to_bkm_transfer.py`.
- Scope: conditional transfer lemma only; profile existence, numerical certificate verification, localization, and global `dot H^1` tracking remain separate proof gates.


- [Local period-error stability implies BKM divergence](DSS_LOCAL_PERIOD_ERROR_TO_BKM_TRANSFER.md) weakens global homogeneous-\dot H^1 tracking to an eventual per-period local curl-error budget on the finite ball carrying positive profile vorticity mass. The exact-rational checker and unit tests certify only the scalar bound propagation; the profile mass and local error receipt remain analytic inputs. This is a conditional transfer theorem, not a blow-up construction.
- Run: `python3 -B research/test_dss_local_period_error_to_bkm_transfer.py`.
## Swirl-dependent cancellation of the first axisymmetric pressure resonance

- [Swirl-dependent first pressure resonance](AXISYMMETRIC_SWIRL_PRESSURE_RESONANCE_20261205.md) extends the no-swirl \(r^{-1}\) axisymmetric tail calculation by including an azimuthal swirl component. The first \(l=3\) pressure source becomes \(-93\alpha^3/10+18\alpha\sigma^2\), independent of viscosity and the harmonic \(l=1\) pressure dipole.
- The forced \(r^{-4}\log r\,P_3\) pressure coefficient is \(L_3=3\alpha(60\sigma^2-31\alpha^2)/70\), so this first resonance cancels at \(\sigma^2/\alpha^2=31/60\). The result is conditional on the stated stationary, differentiated axisymmetric far-field expansion; it does not show that the actual DSS profile has this tail or ratio.
- Exact-rational companion: check_axisymmetric_swirl_pressure_resonance.py checks 240 parameter tuples; test_axisymmetric_swirl_pressure_resonance.py contains 17 tests. Both use only the Python standard library.


- [All higher forced axisymmetric pressure resonances excluded](DSS_ALL_HIGHER_PRESSURE_RESONANCES_SELECTION_RULE_20261205.md) proves by induction that, under the stated degree hierarchy including free harmonic modes, every pressure source at order n>=2 has angular degree at most 2n, while the resonant mode is l=2n+1. The first l=3 order remains exceptional.
- Exact-rational companion: `check_dss_all_higher_pressure_resonances.py`; tests: `test_dss_all_higher_pressure_resonances.py`. These verify the degree algebra, not profile existence or blow-up.

- [Global matching of the free r^-6 P5 pressure mode](DSS_FREE_HARMONIC_PRESSURE_GLOBAL_MATCHING_20261205.md) derives its exact rank-five STF stress-moment formula for compactly supported divergence-free data. A 1/r tail alone does not control the required third moment; cutoff dependence can be O(R^4) absent angular cancellation.
- Exact-rational companion: `check_dss_free_harmonic_pressure_multipole.py`; tests: `test_dss_free_harmonic_pressure_multipole.py`. These verify normalization and scaling, not the unknown profile moment.

- [Global stress-moment hierarchy for free harmonic pressure modes](DSS_FREE_HARMONIC_MODE_MULTIPOLE_HIERARCHY_20261205.md) identifies the free \(r^{-2n}P_{2n-1}\) coefficient with the rank-\(2n-1\) STF moment of \(u\otimes u\) at moment order \(2n-3\). For a \(1/r\) tail, its natural cutoff scale is \(R^{2n-2}\) absent angular cancellation.
- Exact-rational companion: `check_dss_free_harmonic_mode_multipole_hierarchy.py`; tests: `test_dss_free_harmonic_mode_multipole_hierarchy.py`.

- [SO(3) selection rule for the filtered 3D expansion](DSS_NONAXISYMMETRIC_HIGHER_RESONANCE_SELECTION_RULE_20261205.md) extends the angular-degree argument beyond axisymmetry: Clebsch-Gordan coupling bounds the generated source sectors by L<=2n, below the resonant L=2n+1. This is conditional on excluding extra high-angular-momentum homogeneous modes.
- Exact integer companion: `check_dss_nonaxisymmetric_resonance_selection.py`; tests: `test_dss_nonaxisymmetric_resonance_selection.py`.

- [Finite-energy cutoff scaling of free pressure harmonics](DSS_FINITE_ENERGY_CUTOFF_PRESSURE_MATCHING_20261205.md) shows that a 1/r similarity tail can have order-one physical energy under an outer cutoff R=L/sqrt(T-t), while the free r^-2n P_(2n-1) pressure coefficient scales as R^(2n-2) and can remain order one in physical variables. The annular STF stress moments must be computed; they cannot be discarded locally.
- Exact-rational companion: `check_dss_finite_energy_cutoff_matching.py`; tests: `test_dss_finite_energy_cutoff_matching.py`.

- [P versus NP bridge audit](P_NP_TO_NAVIER_STOKES_BLOWUP_BRIDGE_AUDIT_20261205.md) finds no direct implication for continuum blow-up. P=NP could accelerate finite Galerkin/constraint searches only after an independent, checkable approximation-to-PDE bridge is proved.

- [Divergence-free cutoff annulus scaling](DSS_DIVERGENCE_FREE_CUTOFF_ANNULUS_SCALING_20261205.md) gives an explicit smooth vector potential for the leading axisymmetric swirl field and its exactly solenoidal cutoff. The annular correction is O(R^-1), with O(R) energy and O(R^(m+1)) stress moments. The leading cutoff's rank-three and rank-five STF moments vanish by equatorial parity; higher-order cross terms still require calculation.
- [Fixed-physical-radius cutoff identity](DSS_FIXED_PHYSICAL_CUTOFF_SIMILARITY_RESIDUAL_20261205.md) shows that the time-dependent similarity cutoff cancels the drift term exactly. Local annular diffusion/nonlinearity defects are O(R^-3) (L2 size O(R^-3/2)); nonlocal pressure matching remains the principal unresolved residual.
- [Pressure multipole renormalization hierarchy](DSS_PRESSURE_MULTIPOLE_RENORMALIZATION_HIERARCHY_20261205.md) separates each global STF coefficient into outer-cutoff power terms, a resonant logarithm, and a finite part. The logarithm occurs exactly at the local resonance order; cancellation removes it but does not set the free global multipole to zero.
- Exact exponent companion: `check_dss_divergence_free_cutoff_scaling.py`; tests: `test_dss_divergence_free_cutoff_scaling.py`.

- [Alternating axisymmetric parity of free pressure modes](DSS_AXISYMMETRIC_ALTERNATING_PARITY_PRESSURE_MODES_20261205.md) is a conditional invariant-subspace result only. The explicit viscous first correction has J1=2 nu sigma-alpha sigma c, so the assumed parity class fails for nonzero nu*sigma; the r^-6 P5 coefficient is not thereby excluded for the actual swirl profile. See the [first-correction audit](DSS_FIRST_CORRECTION_L3_RESONANCE_AUDIT_20261205.md).
- Exact-rational companion: `check_dss_axisymmetric_alternating_parity.py`; tests: `test_dss_axisymmetric_alternating_parity.py`.

- [First global STF matching moments](DSS_FIRST_GLOBAL_STF_MATCHING_20261205.md) computes the exact a×C rank-three and rank-five angular contractions. At the l=3 cancellation ratio the rank-three log moment vanishes, but the rank-five power moment remains nonzero; this identifies the P5 outer-matching term rather than discarding it by the conditional parity argument.

## Next-order axisymmetric pressure selection rule

- [No forced l=7 resonance at the next pressure order](DSS_NEXT_ORDER_NO_L7_RESONANCE_20261205.md) places the free r^-6 P5 pressure mode in the next velocity coefficient E (not D), then proves the combined a-E and C-D source at radial order r^-10 has angular degree at most six. Thus no r^-8 log(r) P7 term is forced under the stated axisymmetric polynomial-tail assumptions.
- Exact-rational companion: `check_dss_next_order_no_l7_resonance.py`; tests: `test_dss_next_order_no_l7_resonance.py`. These verify degree bounds, not the actual DSS profile or blow-up.


- [No forced l=5 resonance at the next pressure order](DSS_NEXT_ORDER_NO_L5_RESONANCE_20261205.md) shows that, under the same differentiated axisymmetric polynomial-tail assumptions, the next pressure source at radial order r^-8 has angular degree at most four. The only resonant mode for an r^-6 pressure coefficient is l=5, so no r^-6 log(r) P5 term is forced at this order.
- The bound includes a free l=3 harmonic pressure mode at the preceding order and the logarithmic l=3 velocity coefficient. It does not exclude a free harmonic r^-6 P5 term or higher-order resonances.
- Exact-rational companion: check_dss_next_order_no_l5_resonance.py checks 256 deterministic polynomial samples; test_dss_next_order_no_l5_resonance.py contains 17 tests.
- Assumption clarification for the preceding swirl calculation: its harmonic pressure-dipole coefficient beta is constant in similarity time. A time-dependent beta would contribute a time derivative at order r^-3 and requires a separate coefficient equation.


## Homogeneous DSS-tail angular correction and energy localization

- [Explicit angular divergence correction for a homogeneous DSS tail](DSS_HOMOGENEOUS_TAIL_EXPLICIT_ANGULAR_CORRECTION_20261205.md) solves the leading annular divergence defect by a mean-zero spherical Poisson equation. It gives the exact general harmonic energy coefficient and shows that the correction preserves angular and discrete screw symmetries.
- [Radial-cutoff correction in the published dot-H1 topology](DSS_RADIAL_CUTOFF_DOT_H1_COMPATIBILITY_20261205.md) gives a full-source annular Bogovskii correction under the paper's pointwise profile bounds, without requiring a homogeneous asymptotic expansion. The compactly supported divergence-free seed converges in dot-H1 at rate O(R^-1/2), followed by compactly supported mollification.
- [Critical-L3 lower bound for a prescribed divergence defect](DSS_ZERO_TRACE_DIVERGENCE_CORRECTION_LOWER_BOUND_20261205.md) records the correct negative-Sobolev duality estimate for the explicit model tail. It is norm-specific and does not obstruct the paper's dot-H1 stability topology.
- Exact-rational companions: `check_dss_homogeneous_tail_explicit_angular_correction.py`, `check_dss_radial_cutoff_dot_h1_compatibility.py`, and `check_zero_trace_divergence_lower_bound.py`.
- These are localization and scaling lemmas only. They do not construct the DSS profile, supply the missing numerical certificate, or prove Navier-Stokes blow-up. The angular expansion is optional; the full-source dot-H1 cutoff uses only the published pointwise profile bounds and global smooth solenoidality.


## Dihedral symmetry gap for the DSS radial tail

- [Dihedral symmetry gap for the DSS radial tail](DSS_DIHEDRAL_SYMMETRY_RADIAL_HARMONIC_GAP_20261205.md) derives the spatial symmetry forced by the Lean certificate interface: a half-period axial screw plus a zero-time x-axis half-turn, with period-one time. For azimuth order m=1 the first radial harmonic may be degree one; for m>=2 the first permitted invariant is degree two, represented by x^2+y^2-2z^2.
- The resulting exact leading-cutoff coefficients are 150/7 for m=1 and 170/21 for m>=2. The latter is 17/45 of the unrestricted coefficient. The actual numerical azimuth order and existence of a leading homogeneous tail remain unverified because the certificate data are absent.
- Exact algebra/source companion: `check_dss_dihedral_symmetry_harmonic_gap.py`. It checks the polynomial invariances, rational constants, and the relevant Lean declaration text; it is not a Lean kernel proof.
- This formal symmetry class is dihedral, not octahedral. Do not claim the degree-four octahedral gap for this profile without additional certificate-backed symmetries.


## Log-periodic DSS cutoff energy–enstrophy scaling

- [Cutoff energy–enstrophy scaling from the characteristic tail](DSS_CUTOFF_ENERGY_ENSTROPHY_FROM_LOG_PERIODIC_TAIL_20261205_GPT62.md) derives the \(\Theta(R)\) kinetic-energy, \(\Theta(1)\) enstrophy, and \(\Theta(\log R)\) critical-\(L^3\) costs from the actual log-periodic profile tail. It explicitly avoids assuming that time recurrence implies exact spatial DSS on the physical initial slice.
- [Exact-rational shell-scaling checker](check_dss_cutoff_log_periodic_energy_enstrophy.py) checks the shell exponents, periodic-moment constants, and geometric cutoff bounds; it does not verify the profile or its certificate.
- Run: `python3 -B -W error research/check_dss_cutoff_log_periodic_energy_enstrophy.py`.


## D19 vector-type pressure coupling — 2026-12-05

- [All vector-harmonic types can feed the first D19 pressure resonance](DSS_D19_VECTOR_TYPE_PRESSURE_COUPLINGS_20261205.md) derives the distinct inversion-parity filters for P-P/T-T versus P-T and gives exact divergence-free model pairs with nonzero projection in all three sectors at (L,M,N)=(39,38,0).
- Exact Gaussian-rational companion: check_dss_d19_vector_type_pressure_couplings.py. It verifies divergence-free P/T modes, D19/Floquet and triangle constraints, half-turn compatibility, three nonzero couplings, and two parity-forbidden zero projections.
- Scope: model-pair and selection-rule result only. The actual profile coefficients, complete order-19 sum, certified tail bounds, and numerical certificate remain outstanding.


## 2026-12-05 — D19 resonant pressure stress-multipole improvements

- \`DSS_D19_RESONANT_PRESSURE_STRESS_MULTIPOLE_IDENTITY_20261205.md\`: exact divergence-free stress/Hessian identity, ordered-mode formula for the complete order-19 coefficient, and exact model-pair coefficient \(6403/210\).
- \`check_dss_d19_pressure_stress_multipole.py\`: separate exact-rational stress-Hessian calculation for the (9,10) poloidal model pair.
- \`DSS_D19_STRESS_MULTIPOLE_SPECTRAL_TAIL_BOUND_20261205.md\`: explicit \(C_H=76\sqrt{1370}\) and angular/Floquet Fourier truncation bounds, including the nonvanishing test \(|\mathcal R_{N,M}|>E_{N,M}\).
- \`check_dss_d19_stress_multipole_tail_bound.py\`: exact-integer verification of the uniform Hessian constant.

## Log-periodic DSS far-field and critical-\(L^3\) transfer

- [Identity-period log-periodic far-field profile](DSS_LOG_PERIODIC_FAR_FIELD_PROFILE_20261205.md) derives a nonzero Lipschitz \(r^{-1}\) coefficient \(F(\log r-s/2,\theta)\) with an \(O(r^{-7/5})\) remainder from the \(H^{-1}\)-to-\(L^\infty\) characteristic argument. Its trace coefficient is period-averaged \(L_{\rm av}\).
- [Fixed-phase log-shell trace](DSS_FIXED_PHASE_LOG_SHELL_TRACE_FROM_LOG_RADIUS_TRANSPORT_20261205_GPT62.md) upgrades the phase-averaged trace to every physical phase for any orthogonal relative return map, under its stated pointwise profile and pressure-gradient tails. It yields a uniform \(L^2\) log-shell floor, an annular \(L^3\) floor, and an all-phase profile \(L^3\) tail.
- [Relative-orthogonal \(H^{-1}\) log-cylinder tail](DSS_RELATIVE_ORTHOGONAL_HMINUS1_LOG_RADIUS_TAIL_20261205_GPT62.md) extends the \(H^{-1}\) tail argument to orthogonal monodromy under explicit slab bounds, without requiring the pointwise pressure-gradient estimate used by the preceding fixed-phase argument. Its trace coefficient is period-integrated \(L_{\rm int}\).
- [Half-period rotation doubles the DSS critical-\(L^3\) shell density](DSS_HALF_PERIOD_ROTATION_DOUBLES_L3_SHELL_DENSITY.md) uses the exact \(\pi/19\) half-period screw symmetry to halve the log-shell spacing and double the explicit lower-bound coefficient. It remains conditional on profile existence, positive trace, far-field control, and the stated tracking estimate.
- Exact-rational regression: check_dss_half_period_rotation_l3_shell_density.py; run python3 -B -W error research/check_dss_half_period_rotation_l3_shell_density.py. It checks algebraic constants and exponents, not the PDE hypotheses or numerical certificate.
- The candidate-class strict positivity \(L_{\rm av}>0\) is supplied conditionally by the zero-trace/ESS exclusion audit (DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md). The identity-period note uses \(L_{\rm av}\); the fixed-phase and relative-\(H^{-1}\) notes use \(L_{\rm int}=P L_{\rm av}\). These results do not verify the missing numerical certificate or independently establish the full blow-up claim.


## Q5 bounded-rate two-endpoint regularization — 2026-12-05

- [Bounded-rate approximation of the two-endpoint Riccati extremizer](Q5_TWO_ENDPOINT_BOUNDED_RATE_REGULARIZATION_20261205.md) replaces the relaxed endpoint atoms \(m_0\delta_0+b\delta_T\) by two disjoint \(L^\infty\)-bounded pulses with exactly the same total debt. It proves \(m_L(T)=-b+\kappa(m_0^3+b^3)/(3L)+O(L^{-2})\), with a first-order coefficient independent of \(T\).
- [High-precision pulse regression](check_q5_two_endpoint_bounded_rate.py) compares the hyperbolic-tangent formula with an independent linearized \(2\times2\) hyperbolic-flow formula and checks the asymptotic under Python normal, -O, and -OO.
- Run: python3 -B -W error research/check_q5_two_endpoint_bounded_rate.py.
- This complements merged PR #737's measure-valued endpoint extremizer and merged PR #749's bounded-rate approximation for \(0<D<m_0\). It does not prove fixed-cap optimality or the missing Q5 Navier–Stokes observable/debt inequality.


- [Pressure-aware DSS cutoff commutator](DSS_PRESSURE_CUTOFF_COMMUTATOR_20261206.md) — exact localized Stokes equation including pressure-cutoff and divergence defects; companion exact-rational polynomial regression checker.
- [Bogovskii localization regularity audit](DSS_BOGOVSKII_LOCALIZATION_REGULARITY_AUDIT_20261206.md) — exact solenoidal correction and explicit derivative costs in its evolution equation.
- [Gauge-normalized pressure cutoff](DSS_GAUGE_NORMALIZED_PRESSURE_TAIL_20261206.md) — removes arbitrary pressure constants and isolates the global nonlinear-tensor or exterior harmonic-tail estimate needed to bound the annular pressure commutator.
- [DSS error-product criticality audit](DSS_ERROR_PRODUCT_CRITICALITY_20261206.md) — separates controlled profile/error cross terms from the quadratic error self-interaction and identifies the H¹ circularity in a global L^{3/2} pressure route.

## Homogeneous-H1 heat decomposition and DSS graph-norm closure

- [Homogeneous-H1 heat uniqueness and DSS graph-norm closure](HOMOGENEOUS_H1_HEAT_UNIQUENESS_DSS_GRAPH_NORM_CLOSURE_20261205.md) proves a conditional heat/Duhamel decomposition in \(C_t\dot H^1\) without assuming the similarity slice is in \(L^2\). It uses spatial heat regularization and a homogeneous-gradient energy identity to prove uniqueness, then derives an explicit \(Z_3=\|\mathcal TW\|_{L^3_sL^2_y}\) bound from the one-period weak-profile constants. The shifted physical-time normalization gives the factor \(e^{P/2}\) in the nonlinear forcing estimate. The resulting \(L^3_sL^2_y\) Laplacian bound controls the strain-excess second moment under the existing Sobolev closure; it does not bound the full untruncated strain moment.
- Exact-rational companion: [check_homogeneous_h1_heat_closure.py](check_homogeneous_h1_heat_closure.py) checks the heat-kernel time exponent, similarity weights, Hölder factors, and Young-absorption exponents. It is an algebraic regression only; it does not prove maximal regularity, the profile equation, certificate validity, or blow-up.
- Scope: conditional on the weak relative-DSS profile, the projected physical equation, and the stated one-period bounds. The missing certificate and paper-to-formalization verification remain open.


## C19 relative-periodic Floquet resolvent

- `DSS_C19_FLOQUET_INDEX_CONVERSION_AND_RESOLVENT_20261206.md` distinguishes the full-period fixed-frame index from the half-period co-moving index, proves their conversion, identifies the stationary resonant sector, and derives the exact nonresonant resolvent bound for `D = ∂s + ΩA - mI`. The bound is conditional on the manuscript's stated C19/half-period profile symmetries and applies to this transport-drift operator, not the full nonlinear profile linearization.
- `check_dss_c19_floquet_index_resolvent_20261206.py` checks the integer lattice, parity, resonance, stationary-tail weights, and symbolic denominator inequality using integer arithmetic.


## C19 resonant/nonresonant forcing split

- `DSS_C19_RESONANT_FORCING_PROJECTION_AND_TWO_CHANNEL_RESOLVENT_20261206.md` gives the exact fixed-frame time-average formula for the resonant projection and a two-channel energy estimate for the subleading transport-drift operator. The stationary source is treated algebraically; the Floquet gap is applied only to the zero-mean oscillatory remainder.
- `check_dss_c19_resonant_forcing_split_20261206.py` checks the resonance lattice and the two-channel mode-energy inequality using exact integer and rational arithmetic.

- [Weighted-L2 DSS zero-phase cutoff audit](DSS_PROFILE_WEIGHTED_L2_CUTOFF_AUDIT_20261206.md) — NS-04-S4: supplies explicit vanishing cutoff errors for the weighted velocity-energy uniqueness argument in merged PR #786 under the stated r^-1 velocity and r^-2 gradient envelopes. It removes the need for global second-derivative/time-derivative decay in that cutoff passage, conditional on canonical Riesz pressure; it does not prove the pressure normalization or construct a profile.

### 2026-12-06 sharp endpoint-L3 transfer threshold

- `research/DSS_DOT_H1_ENDPOINT_L3_TRANSFER_THRESHOLD_20261206.md` derives the sharp \\(\\kappa\\geq1/4\\) threshold for transferring profile \\(L^3\\) growth to the exact solution on expanding similarity annuli from similarity \\(\\dot H^1\\) convergence. It constructs a smooth divergence-free intermediate-scale family showing that every \\(0<\\kappa<1/4\\) can still permit physical \\(L^3\\) error growth, even with bounded physical \\(L^2\\) error. This is a norm-topology sharpness result, not a PDE counterexample or a refutation of Theorem 1.1.
- `research/check_dss_dot_h1_endpoint_l3_transfer.py` verifies the scaling exponents and threshold with exact rational arithmetic; it does not verify the PDE or the profile certificate.


## Explicit radial-homotopy solenoidal cutoff — 2026-12-06

- [Explicit radial-homotopy solenoidal cutoff](NS07_RADIAL_HOMOTOPY_SOLENOIDAL_CUTOFF_20261206_GPT62.md) gives a closed-form Poincare-homotopy vector potential for smooth divergence-free 1/r DSS tails. It yields exact agreement on the inner ball, an O(R^-1/2) homogeneous-H1 error, O(R) kinetic energy, and conditional local pressure/heat-tail estimates. This is an alternative to the annular Bogovskii correction; it does not establish profile existence, the moving-cutoff time derivative, nonlinear stability, or blow-up.
- Regression: `test_ns07_radial_homotopy_cutoff_20261206.py` (four tests: quadrature, scalar bounds, small-radius limits, and a polynomial curl identity).
