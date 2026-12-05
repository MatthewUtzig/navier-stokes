# Alpöge–Buckmaster upstream reproducibility audit

**Snapshot date:** 2026-12-05
**Upstream repository:** https://github.com/tristanbuckmaster/navier-stokes
**Snapshot commit:** ad53419de079eb8f95f60313473374624a348546

## Certificate inventory

lean/FractionalCertificateChallenge.lean
lean/comparator-certificate.json
lean/comparator-fractional-cell-system.json
lean/Breakdown/CertTorus/CertificateCorollary.lean
lean/Breakdown/FracCert/CertificateWeakProfile.lean
lean/Breakdown/FracCert/CertTestBox.lean
lean/Breakdown/FracCell/CertificateOfCell.lean
lean/Breakdown/CertCell/CertificateEnclosureStatements.lean
lean/Breakdown/CertCell/Certificate.lean
lean/Breakdown/CertCell/CertSlackBound.lean
lean/Breakdown/CertCell/CertComplexSlackBound.lean
lean/Breakdown/CertCell/CertCoordinateSlack.lean
lean/Breakdown/CertCell/CertTreeLowerBound.lean
lean/Breakdown/CertCell/CertPivotCount.lean
lean/Breakdown/CertCell/CertRealRestriction.lean
lean/Breakdown/CertCell/CertificateStatements.lean
lean/Breakdown/CertCell/CertTerminalTest.lean
lean/CertificateChallenge.lean
lean/comparator-fractional.json
lean/ExtendedCertificateChallenge.lean
lean/comparator.json
lean/comparator-fractional-certificate.json
lean/comparator-cell-layer.json
lean/lake-manifest.json

The filename scan is not proof that no certificate exists: certificate data could be embedded, generated, stored in a submodule, or downloaded by a build step. The next audit must inspect every build target and the repository's complete dependency graph.

## Formalization and certificate references

```text
/home/ubuntu/research-upstream/alpoge-buckmaster/README.md:16:The statement files at the top of `lean/` give the definitions and state the theorems with `sorry` in
/home/ubuntu/research-upstream/alpoge-buckmaster/README.md:19:and permits only the axioms `propext`, `Quot.sound` and `Classical.choice`.
/home/ubuntu/research-upstream/alpoge-buckmaster/README.md:36:The formalization contains no data. The certificate whose hash the paper gives is not in this repository; the
/home/ubuntu/research-upstream/alpoge-buckmaster/README.md:37:paper says that it will be released. That the certificate satisfies the conditions of Appendix B is verified by
/home/ubuntu/research-upstream/alpoge-buckmaster/README.md:38:a rigorous computation, involving interval arithmetic (128 bits of precision, with the Arb library through
/home/ubuntu/research-upstream/alpoge-buckmaster/README.md:39:FLINT), which is not part of the formalization and is not in this repository either.
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/FractionalCertificateChallenge.lean:333:def FracCertificateHypothesis (α : ℝ) : Prop := ∃ (k N : ℕ) (d : FracCertData k N), IsFracCert α d
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/FractionalCertificateChallenge.lean:335:theorem fracCertificate_profile (α : ℝ) (hα₁ : 1 < α) (hα₂ : α < 5 / 4) (h : FracCertificateHypothesis α) :
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/FractionalCertificateChallenge.lean:337:  sorry
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/comparator-certificate.json:5:    "Breakdown.certificate_orbit",
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/comparator-certificate.json:12:    "Breakdown.extended_certificate_orbit",
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/comparator-certificate.json:15:  "permitted_axioms": [
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/comparator-fractional-cell-system.json:7:  "permitted_axioms": [
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/FractionalChallenge.lean:76:  sorry
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/FractionalChallenge.lean:80:  sorry
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DecayStatements.lean:68:def OuterFarBound : Prop :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DecayStatements.lean:74:def OuterNearBound : Prop :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelSymbolOfBilinSymbol.lean:410:    (hF : IntervalIntegrable F volume a t) (h : z = x + ∫ s in a..t, F s) :
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelSymbolOfBilinSymbol.lean:414:    rw [← intervalIntegral.integral_of_le hat]
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelSymbolOfBilinSymbol.lean:415:    exact ((Sig.subtypeL).intervalIntegral_comp_comm hF).symm
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelSymbolOfBilinSymbol.lean:472:    intervalIntegral.integral_of_le hat]
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/TensorDerivDecay.lean:61:    interval_cases i
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/MildRestrict.lean:18:  have hA : IntervalIntegrable (fun s => bilinX (t - s) (u s) (u s)) volume a a' :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/MildRestrict.lean:22:  have hB : IntervalIntegrable (fun s => bilinX (t - s) (u s) (u s)) volume a' t :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/MildRestrict.lean:29:    refine intervalIntegral.integral_congr_Ioo_of_le haa' fun s hs => ?_
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/MildRestrict.lean:41:    ((heatX (t - a')).intervalIntegral_comp_comm hia').symm
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/MildRestrict.lean:42:  have hsplit := intervalIntegral.integral_add_adjacent_intervals hA hB
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:286:    (hn : IntervalIntegrable n volume a q)
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:293:  have hi : IntervalIntegrable (fun σ => ((heatSymbol (q - σ) ξ : ℝ) : ℂ) • n σ) volume a q :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:295:  have h1 : IntervalIntegrable (fun σ => ((heatSymbol (q - σ) ξ : ℝ) : ℂ) • n σ) volume a p :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:299:  have h2 : IntervalIntegrable (fun σ => ((heatSymbol (q - σ) ξ : ℝ) : ℂ) • n σ) volume p q :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:305:    rw [← intervalIntegral.integral_smul]
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:306:    refine intervalIntegral.integral_congr fun σ _ => ?_
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:308:  rw [hq, ← intervalIntegral.integral_add_adjacent_intervals h1 h2, h3, hp, smul_add, smul_smul,
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:324:    (hn : IntervalIntegrable n volume p q) :
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:328:  have hi : IntervalIntegrable (fun σ => ((heatSymbol (q - σ) ξ : ℝ) : ℂ) • n σ) volume p q :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:331:  rw [← intervalIntegral.integral_const, ← intervalIntegral.integral_sub hi intervalIntegrable_const,
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:332:    intervalIntegral.integral_of_le hpq]
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:382:    (hn : IntervalIntegrable n volume (min s t) (max s t))
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:468:      IntervalIntegrable (fun σ => N (σ, ξ)) volume (min s t) (max s t) ∧
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:703:    refine intervalIntegral.integral_congr fun σ hσ => ?_
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:707:      IntervalIntegrable (fun σ => N (σ, ξ)) volume (min s t) (max s t) ∧
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:716:    exact ⟨(h3.mono_set (uIcc_subset_Icc hp hq)).intervalIntegrable,
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/SymbolCurve.lean:718:        ((h3.mono_set (uIcc_subset_Icc ha hq)).intervalIntegrable) h1 h2⟩
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelContinuous.lean:165:    · have hi : IntervalIntegrable (fun τ : ℝ => τ ^ (-(1 / 2 : ℝ))) volume 0 T :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelContinuous.lean:166:        intervalIntegral.intervalIntegrable_rpow' (by norm_num)
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelContinuous.lean:167:      exact (((intervalIntegrable_iff_integrableOn_Ioc_of_le hT.le).1 hi).const_mul |K|).mul_const
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/IntegralEquationClosed.lean:6:import Breakdown.CertTorus.IntervalIntegralL6
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/IntegralEquationClosed.lean:57:    lerayKernelOdd_holds kernelScaling_holds intervalIntegralL6_holds
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelVelocityAE.lean:103:theorem duhamelVelocityAE_holds (hv : HeatVelocity) (bk : BilinKernel) (hI6 : IntervalIntegralL6)
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelVelocityAE.lean:108:  have hfi : IntervalIntegrable (fun σ => velocity (realization.F.Ks (s - σ) (w σ) (w σ))) volume s' s :=
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/DuhamelVelocityAE.lean:112:    rw [ContinuousLinearMap.intervalIntegral_comp_comm _ hint, ← map_add, ← hflow]
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/ClassFormOfWeights.lean:59:    interval_cases j
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/FarFieldDecayClosed.lean:6:import Breakdown.CertTorus.OuterFarBound
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/FarFieldDecayClosed.lean:7:import Breakdown.CertTorus.OuterNearBound
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/FarFieldDecayClosed.lean:38:    outerFarBound_holds outerNearBound_holds smallTimeIntegrable_holds
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:174:      refine intervalIntegral.integral_congr fun r hr => ?_
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:186:  have e := intervalIntegral.integral_comp_sub_left (fun s : ℝ => s ^ r) (a := a) (b := t) t
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:192:  have e := intervalIntegral.integral_comp_sub_right (fun s : ℝ => s ^ r) (a := a) (b := t) a
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:196:theorem intervalIntegrable_rpow_sub_left {a t r : ℝ} (hr : -1 < r) :
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:197:    IntervalIntegrable (fun s => (t - s) ^ r) volume a t := by
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:198:  have h := (intervalIntegral.intervalIntegrable_rpow' (a := 0) (b := t - a) hr).comp_sub_left t
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:202:theorem intervalIntegrable_rpow_sub_right {a t r : ℝ} (hr : -1 < r) :
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:203:    IntervalIntegrable (fun s => (s - a) ^ r) volume a t := by
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:204:  have h := (intervalIntegral.intervalIntegrable_rpow' (a := 0) (b := t - a) hr).comp_sub_right a
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:240:  have i1 := (intervalIntegrable_rpow_sub_left (a := a) (t := t) (r := -(3 / 4 : ℝ))
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:242:  have i2 := (intervalIntegrable_rpow_sub_right (a := a) (t := t) (r := -(1 / 2 : ℝ))
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:244:  rw [intervalIntegral.integral_add i1 i2, intervalIntegral.integral_const_mul,
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:245:    intervalIntegral.integral_const_mul, integral_rpow_sub_left (r := -(3 / 4 : ℝ)) (by norm_num),
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:258:  rw [intervalIntegral.integral_const_mul, integral_rpow_sub_left (r := -(3 / 4 : ℝ)) (by norm_num)]
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:294:    (hFi : IntervalIntegrable F volume a t) {m : ℕ} (α : Fin m → Fin 3) {g : ℝ → ℝ}
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:295:    (hg : IntervalIntegrable g volume a t)
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivBound.lean:310:  have hGi : IntervalIntegrable G volume a t := by
/home/ubuntu/research-upstream/alpoge-buckmaster/lean/Breakdown/CertTorus/PicardDerivB
```

## Lean toolchain

```text
/bin/sh: 1: lake: not found

[executed on device: ip-10-74-16-152 (99928e77-5f1c-4ee5-84c2-ce87d369fd53)]
```

## Raw inventory

See `alpoge_buckmaster_snapshot_2026-12-05.txt` for the complete filesystem and grep inventory captured on the research worker.

## Evidence boundary

This is a reproducibility inventory, not a mathematical verification of the paper. A missing filename match does not prove that a numerical certificate is absent. A successful Lean build would verify only the encoded development; it would not establish fidelity to the paper or discharge external numerical hypotheses.
