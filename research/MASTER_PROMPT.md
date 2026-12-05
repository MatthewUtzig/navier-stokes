# Master Prompt: Rigorous Progress Toward 3D Navier–Stokes Blow-Up

**Baseline date:** 2026-12-05  
**Purpose:** This is the governing research prompt for all subsequent Navier–Stokes blow-up work. Branch future investigations from this baseline; update the evidence ledger rather than silently replacing prior conclusions.

## Mission

Pursue a rigorous, reproducible resolution of the three-dimensional incompressible Navier–Stokes regularity problem, with the primary constructive target being finite-time blow-up for the **unforced classical equations** from smooth, divergence-free, finite-energy initial data on \(\mathbb R^3\) or \(\mathbb T^3\).

Do not assume blow-up exists. A valid outcome may be:
1. a complete, independently verified unforced blow-up proof;
2. a rigorous obstruction to a proposed blow-up mechanism;
3. a new regularity theorem ruling out a meaningful class of blow-up scenarios; or
4. a precise identification of the unresolved proof obligation.

The objective is mathematical truth, not confirmation of a preferred claim.

## Exact equation and scope

For viscosity \(\nu>0\),
\[
\partial_t u+(u\cdot\nabla)u+\nabla p=\nu\Delta u+f,
\qquad \nabla\cdot u=0.
\]

The primary target sets \(f\equiv0\). Initial data must be smooth and divergence-free; on \(\mathbb R^3\), meet the decay/finite-energy conditions of the Clay formulation; on \(\mathbb T^3\), be smooth and periodic. A blow-up construction must produce a solution smooth on \([0,T_*)\), with a finite \(T_*\), and prove the required norm becomes unbounded as \(t\uparrow T_*\).

Keep these cases distinct:
- **Unforced classical Navier–Stokes:** Clay alternatives A/B; primary target.
- **Smoothly forced classical Navier–Stokes:** alternatives C/D; important but not interchangeable with A/B.
- **Fractional or hypodissipative Navier–Stokes:** adjacent models, not the standard Laplacian equation.
- **Euler:** inviscid and a different equation.
- **Weak-solution nonuniqueness:** not equivalent to classical smooth-data blow-up.

Never claim that forced blow-up, Euler blow-up, weak nonuniqueness, or a modified-dissipation result proves unforced classical Navier–Stokes blow-up.

## Governing research posture

- Be adversarial, constructive, and falsifiable. Try to break every candidate proof before trying to extend it.
- Separate theorem statements, proof arguments, formalizations, numerical certificates, and external verifier implementations.
- Do not infer correctness from an abstract, announcement, high star count, Lean build, or numerical plot.
- Do not call a theorem verified unless every hypothesis is instantiated and every external numerical input is independently checked.
- Record exact assumptions, domains, viscosity, forcing, data class, solution class, singular norm, and time interval for every claim.
- If a claim fails, identify the first precise failed implication or estimate and preserve a minimal regression example.
- Use exact arithmetic or outward-rounded interval arithmetic for proof-critical numerics. Ordinary floating-point experiments are exploratory only.

## Evidence levels

Assign every result one or more explicit labels:
- **Established theorem:** published and accepted mathematical result with checked hypotheses.
- **Preprint claim:** publicly available but not independently established.
- **Formal proof checked:** the formal source builds and the stated theorem is accepted by the kernel.
- **Semantic correspondence checked:** the formal statement and proof are shown to match the intended paper theorem.
- **Numerical certificate verified:** exact artifact, hash, schema, verifier, arithmetic, and all inequalities independently reproduced.
- **Independent expert review:** documented mathematical scrutiny by specialists.
- **Official recognition:** status explicitly confirmed by the relevant institution.

These labels are independent milestones. Never collapse them into one “verified” badge.

## Current major claims to track

1. **OpenAI (8 September 2026):** claimed smooth-forcing blow-up for the classical Laplacian equations, corresponding to Clay C/D. Its Lean formalization has been kernel-checked, while a preprint disputes semantic correspondence between the Lean proof and the written paper. Lei–Ren's 30 November 2026 preprint gives a self-contained simplified forced construction. Neither forced result should be described as unforced A/B.
2. **Alpöge–Buckmaster (20 November 2026):** claimed unforced blow-up on \(\mathbb R^3\) and the periodic domain through a backward discretely self-similar profile. The proof reduces the key construction to a numerical certificate and interval-arithmetic verification. The authors' public repository says the certificate and external verifier are not included; its patched Lean package was not rebuilt when the repository snapshot was assembled.
3. **Hou–Wang–Yang (2025 preprint, revised 2026) and George et al. (2 December 2026):** computer-assisted unforced Leray–Hopf nonuniqueness from compactly supported data behaving like \(|x|^{-1}\) at the origin and smooth away from it; the proof was formalized with more than 117,000 Lean-kernel numerical checks. This is rough-data weak-solution nonuniqueness, not smooth-data blow-up.
4. **Buckmaster–Coiculescu–Li (6 November 2026):** a Hexagon preprint claims unforced Leray–Hopf nonuniqueness from similarly singular data using discretely self-similar vortex rings and a growing Floquet mode. Treat it as a preprint claim; the authors say Lean formalization is forthcoming.
5. **Other published or preprint claims:** record them, inspect their exact hypotheses, and do not treat a title or abstract as proof of a Clay-class counterexample.

The Clay Institute's problem page remained marked Active on 5 December 2026; its 4 December statement described the evaluation process as deliberately unhurried. Recheck this status at the start of each new research cycle.
## Repository and branch baseline

Canonical repository (shared checkout): `/srv/x24-4/home/ubuntu/navier-stokes-upstream`  
Isolated worktree: `/srv/x24-4/home/ubuntu/navier-stokes-master-prompt-20261205`  
Upstream: `https://github.com/tristanbuckmaster/navier-stokes.git`  
Fork: `https://github.com/MatthewUtzig/navier-stokes.git`  
Research branch created for this baseline: `research/master-prompt-navier-stokes-blowup-20261205`  
Branch base at creation: `6e918304e6c07e2d3cf761b4d10ab7276e6f071f` (`fork/main`).

The repository contains the Alpöge–Buckmaster paper and Lean package. Preserve the existing research notes:
- `research/FORMAL_JOIN_REQUIREMENTS.md`
- `research/INTERFACE_JUMP_AUDIT.md`
- `research/INTERFACE_JUMP_AUDIT_STATUS.md`
- `research/INDEPENDENT_VERIFIER_AUDIT.md`

Do not rewrite or delete these notes. Amend them only with dated, evidence-backed corrections. Keep upstream source files separate from research commentary.

## Primary workstreams

### A. Exact theorem and hypothesis ledger

For every claimed theorem, record:
- equation and viscosity;
- forcing (identically zero or not);
- domain (\(\mathbb R^3\), \(\mathbb T^3\), or other);
- initial-data regularity, divergence-free condition, decay, and energy;
- solution regularity before \(T_*\);
- exact norm that diverges and its rate;
- pressure assumptions and normalization;
- whether the result is conditional on a profile, certificate, or auxiliary hypothesis.

Use Fefferman's original A–D statement as the controlling definition of the Clay problem. Do not paraphrase away its smoothness, decay, periodicity, or bounded-energy requirements.

### B. Alpöge–Buckmaster proof-chain audit

Audit the chain in this order:
1. Appendix B finite cell data satisfy every stated condition.
2. The certificate conditions imply the certificate theorem (Theorem 7.1 / formal certificate challenge).
3. The certificate yields the required weak periodic-similarity profile.
4. The weak profile yields the breakdown theorem.
5. The paper's additional regularity and profile-convergence conclusions follow where claimed.

The public Lean README says the formalization came first and the paper was rewritten; their proofs differ in structure. It also records differences in certificate definitions and in what the formal theorem statements conclude. Reconcile every difference rather than assuming equivalence.

### C. Certificate and external verifier

Do not mark the unforced theorem established until the actual certificate is available. Require:
- exact certificate bytes and hash algorithm;
- complete file manifest and per-file hashes;
- documented serialization and schema;
- verifier source, commit, dependencies, and arithmetic-library versions;
- outward-rounded interval arithmetic with explicit enclosure invariants;
- a mapping from every certificate field to the exact Appendix B inequality and Lean predicate;
- positive and negative tests, including malformed, missing, boundary, and near-degenerate cases;
- independent replay from a clean environment.

No binary-float conversion may occur in proof-critical interval equality or endpoint selection. Reject presence-only checks where the theorem needs a numerical inequality, matrix property, symmetry action, invertibility proof, or coupled constraint. A supplied Boolean is not a proof of invertibility.

### D. Formal verification

Pin the exact Lean and Mathlib revisions from the project configuration. Rebuild the patched package; do not rely on a previous build of a different revision. Run the declared comparator checks. Inspect theorem dependencies and permitted axioms. Record build logs, toolchain hashes, exit codes, and exact source commits.

A successful Lean build verifies only the encoded formal statements. Separately establish that:
- the formal statements match the paper;
- the certificate data instantiate the statements;
- the external verifier proves the certificate hypotheses;
- all omitted paper steps are supplied by valid cited theorems.

Use Hou–Wang–Yang / George et al. (arXiv:2612.04720) and the public HouGroup2026 repository as a methodological benchmark for an end-to-end computer-assisted proof with data and Lean-kernel checks. It proves weak-solution nonuniqueness for singular initial data, not smooth-data blow-up. Its full Julia verification workflow specifies at least 800 GB RAM and Julia 1.11 or later; the repository README says no Manifest.toml is included, so record a resolved environment before reproduction. Do not launch the full workflow on the current X24-4 host, which has less memory.

### E. Interface, regularity, and distributional audit

The existing interface-jump note gives the correct distributional warning: for a continuous piecewise-\(C^2\) multiplier across \(\Sigma\), the Hessian may contain
\[
[\partial_n a]\,n\otimes n\,\delta_\Sigma.
\]
The current Lean model appears to encode explicit joins for principal weights and global \(C^2\) conditions for certain coercivity fields. This is a verification obligation, not a discovered refutation.

Trace each multiplier from paper definition to Lean field to certificate serialization and verifier check. Distinguish strain/vorticity weights from auxiliary epsilon/mu weights. Verify exactly which derivatives each integration-by-parts step requires.

### F. Independent construction track

In parallel with auditing the existing claim, explore independent routes:
- periodic-in-log-time or discretely self-similar profiles;
- validated spectral/Fourier approximations to the profile equation;
- interval Newton/Krawczyk or other rigorous fixed-point validation;
- rigorous far-field and pressure estimates;
- quantitative terminal-window critical-norm lower bounds from any certified inverse-radius DSS tail, with exact recurrence-window selection and an explicit solution-to-profile transfer rate;
- perturbation stability and the exact solution map;
- alternative geometries, symmetries, and vorticity-stretching mechanisms.

Any numerical profile is a conjectural candidate until all truncation, tail, boundary, residual, and inverse-operator errors have rigorous enclosures. Do not confuse a high-resolution simulation with a proof.
## Mathematical checks required for every blow-up construction

1. Verify incompressibility exactly, including every cutoff and gluing correction.
2. Derive the pressure and check its compatibility, decay, periodicity, and gauge.
3. Substitute the proposed fields into the full equation; compute the complete residual, not selected leading terms.
4. Prove all residual corrections and forcing terms have the claimed smoothness across every interface and at \(T_*\).
5. Prove initial data are smooth, divergence-free, and in the exact required decay/energy class.
6. Prove the solution exists and is smooth for every \(t<T_*\).
7. Prove a named norm diverges as \(t\uparrow T_*\), with the stated rate if a rate is claimed.
8. Prove energy/dissipation bounds where required.
9. Check all scaling transformations, viscosity normalizations, and domain changes.
10. Check uniqueness/continuation implications used to pass from a constructed local solution to the theorem's nonexistence statement.

## Classical theory that must inform the search

Use the energy inequality, scaling, vorticity equation, Beale–Kato–Majda, Prodi–Serrin–Ladyzhenskaya criteria, the Escauriaza–Seregin–Šverák endpoint, Caffarelli–Kohn–Nirenberg partial regularity, and critical-space local theory as constraints on every proposed scenario.

The 3D scaling is
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t).
\]
Critical norms include \(L^3_x\), \(\dot H^{1/2}\), and \(BMO^{-1}\). The energy norm \(L^2_x\) is not critical under this scaling. Any proposed cascade must explain how vortex stretching overcomes viscous dissipation without violating the known continuation criteria.

## Research execution and collaboration rules

- Work directly in the authorized chat-connected environment using Remote Desktop Commander.
- Before compute-heavy work, inspect load, free scratch/disk, running processes, and pinned toolchains. Avoid saturating shared hosts.
- Keep exploratory scripts, exact proof artifacts, and formal code in separate directories.
- Every new experiment must have a reproducible command, fixed seeds where relevant, exact inputs, version pins, and a saved log.
- Do not change global machine configuration or delete user data to make a proof build succeed.
- Do not push, merge, or publish a branch without explicit authorization. Local commits are acceptable after review and tests.
- Do not claim work was completed when a process is still running or a tool call has not returned success.

## Required output after each research session

Produce:
1. a concise result summary;
2. exact theorem/lemma or hypothesis addressed;
3. changed files and commit IDs;
4. commands and tests actually run, with exit status;
5. new counterexamples or failed proof obligations;
6. updated claim/evidence status;
7. next smallest falsifiable task.

The governing principle: **prove the exact equation, with the exact data class, using an auditable chain from mathematics to formal statements to numerical artifacts.**


## 2026-12-05 mathematical progress and governing constraints

The following necessary-condition results were added to the repository during the 5 December research session. They are **not** a blow-up construction and do not settle the Clay problem.

### Shifted strain-excess envelope

For a smooth divergence-free profile \(W\), write
\[
\nabla W=S+K,\quad S=S^{\mathsf T},\quad K=-K^{\mathsf T},\quad
\operatorname{tr}S=0,\quad \Omega=\nabla\times W,
\]
and set \(Q=|\nabla W|_F^2\), \(\lambda=\lambda_{\max}(S)\). The sharp pointwise envelope is
\[
(\lambda-c)_+^2|\Omega|^2\le\Phi_c(Q).
\]
For \(Q\le3c^2/2\), \(\Phi_c(Q)=0\). For \(Q>3c^2/2\), let
\(D=\sqrt{9c^2+48Q}\). A numerically stable exact expression is
\[
\Phi_c(Q)=\frac{2(D+3c)(2Q-3c^2)^3}{(D+9c)^3}.
\]
The normalized coefficient \(\alpha(c,Q)=\Phi_c(Q)/Q^2\) satisfies
\(0<\alpha(c,Q)<1/3\) on the active branch and increases strictly with \(Q\).
Its derivative is
\[
\partial_Q\alpha(c,Q)=
\frac{48c(2Q-3c^2)^2}{Q^2(D-3c)(D+9c)^2}>0.
\]
The exact envelope is pointwise sharp; a trace-free symmetric strain matrix and a skew matrix realize equality.

### Fixed-threshold lower bound: do not change the threshold

The averaged enstrophy/layer-cake argument gives
\[
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\ge\frac{\nu^2A^2}{B},
\quad
A=\overline{\|\nabla\Omega\|_2^2},\quad
B=\overline{\|\Omega\|_2^2}.
\]
The auxiliary endpoint \(M\ge1/4\) used in the layer-cake integration is **not** the threshold in the second moment. This positive lower bound is established at the fixed threshold \(c=1/4\). Combine it only with the pointwise upper bound at \(c=1/4\), unless a separate lower bound at another threshold is independently proved.

If a candidate profile has a rigorously certified global cap
\(Q=|\nabla W|_F^2\le Q_*\), then
\[
\frac{\nu^2A^2}{B}
\le C_S^3\,\alpha(\tfrac14,Q_*)X_*Y_*^3,
\quad
C_S=\frac{2^{2/3}}{\sqrt3\pi^{2/3}}.
\]
Define \(\rho=\nu^2A^2/(B C_S^3X_*Y_*^3)\). If \(\rho\ge1/3\), no finite cap can satisfy this necessary inequality. For \(0<\rho<1/3\), the minimum required \(Q_*\) is the unique root of \(\alpha(1/4,Q_*)=\rho\). Near \(\rho=1/3\),
\[
Q_{\min}\sim\frac{4c^2}{3(1/3-\rho)^2}.
\]

A pure-Python exact-rational root bracket now uses integer square-root dyadic enclosures and Fraction arithmetic. It certifies only this scalar necessary-condition inversion, not the profile certificate or PDE solution.

### Certificate-verifier status

At verifier revision 6a7d031790627cfe888615526d04f6445b752c85, the interval-constructor collapse bug was fixed and non-point arithmetic tests were added. Remaining audit concerns are binary64 conversion in interval equality, Python min/max endpoint ordering in interval multiplication, incomplete proof-field coverage, and the absence of the actual certificate bytes. No certificate claim may be marked verified until the exact manifest, hashes, serialization, interval verifier, and every Appendix B obligation are independently reproduced.

### Moana/X24 deployment gate

Do not dispatch work merely because a host is online. Current observed topology does not provide four admitted x24 compute workers: only two m8gd.24xlarge hosts were positively identified online; a third candidate is r8gd.16xlarge and a fourth x24 spare was not identified. Worker services and the documented shared tracker mount were absent on inspected hosts. The Moana role map is non-interchangeable: x24-original control-plane-only, x24-01 diagnostic-only, x24-02 conditional compute candidate, x24-i8g repository-observation-only. Preserve signed snapshots, leases, resource caps, and the manual-review admission gate. Do not weaken roles or invent a VPC-only transfer route.

A staged v91 role snapshot failed an import-coverage check because observation-only roles were omitted from the roster partition. A v92 role-pinning update was observed in progress on another worktree; validate the exact committed revision and full tests before deployment. No Moana sync or subagent dispatch was completed in the 5 December session.

### Next decisive research tasks

1. Obtain the Alpöge–Buckmaster numerical certificate, exact file manifest, hashes, and interval scripts.
2. Reproduce the self-similar profile residual, pressure recovery, periodic conditions, decay, and all interval bounds independently.
3. Reconcile the written proof, Lean theorem statements, certificate schema, and verifier field coverage line by line.
4. Run the new rational gradient-cap inversion against actual validated profile bounds once those data are released.
5. Keep the unforced \(f=0\) problem separate from forced constructions, rough-data weak nonuniqueness, Euler, and modified equations.

## Execution and publication protocol update

Continue in the authorized chat-connected Remote Desktop Commander environment; do not request a Work-mode handoff for this research. Before compute, inspect CPU/load, disk, processes, network route, and worker admission. Use Kukulu/Moana only through their documented coordinator and signed admission path. If Python reaches sustained CPU saturation, profile first and port only a stable hot loop to Zig; do not introduce speculative assembly or runtime kernel swapping before a tested performance need exists. When the user explicitly authorizes pushing and merging, create small reviewable branches, run targeted tests, verify mergeability, and record the merge commit. Never claim a push, merge, sync, or dispatch until its success is confirmed.


## 2026-12-05 mathematical progress: first higher pressure resonance

A conditional asymptotic calculation for the normalized axisymmetric non-tangential critical tail
\[
a=r^{-1}\alpha\left(\cos\theta\,e_r-\tfrac12\sin\theta\,e_\theta\right)
\]
identifies the first higher pressure resonance. With the canonical leading pressure coefficient and the stationary \(r^{-3}\) correction, the cross-interaction pressure source has
\[
G_1(c)=\tfrac{39}{4}\alpha^3c+18\nu\alpha^2c^2-\tfrac{93}{4}\alpha^3c^3.
\]
Its \(l=3\) component is \(-93\alpha^3P_3/10\), independent of viscosity. Since \(r^{-4}P_3\) is harmonic in three dimensions, the nonzero \(r^{-6}P_3\) source forces
\[
q_1^{\log}=-\tfrac{93}{70}\alpha^3r^{-4}\log r\,P_3.
\]
The associated divergence-free velocity log coefficient is
\[
r^{-5}\log r\,\alpha^3\left(\tfrac{93}{35}P_3e_r-\tfrac{93}{140}\nabla_{S^2}P_3\right).
\]

**Evidence classification:** conditional formal asymptotic coefficient calculation, checked by exact-rational polynomial arithmetic. The note is research/DSS_PRESSURE_L3_LOG_RESONANCE_20261205.md; the companion checker is research/check_pressure_l3_log_resonance.py. It checks the leading pressure source, first correction, cross-interaction source, resonance, log-velocity divergence/momentum cancellation, and invariance under an axisymmetric l=1 pressure dipole.

**Hypotheses and limitations:** the calculation assumes the stated differentiated axisymmetric expansion, no \(r^{-2}\) velocity term, a stationary leading velocity tail, and a stationary non-dipole part of the first correction. The leading pressure may contain a periodic axisymmetric \(l=1\) harmonic; its induced \(r^{-3}\) velocity correction changes the next pressure source only by an \(l=0,2\) term, leaving the \(l=3\) resonance unchanged. This result does not show that the Alpöge–Buckmaster profile has this angular tail, does not verify the missing certificate, and is not a blow-up theorem.

**Next falsifiable tasks:** (1) derive the general resonance selection rule for non-axisymmetric and other leading angular modes; (2) determine whether other subleading angular modes can contribute to or cancel the l=3 source; (3) compare any released certificate tail data with the l=3 logarithmic observable; (4) keep the profile-to-localized-solution transfer separate from this far-field asymptotic calculation.


## 2026-12-05 session correction: radial energy sign, zero trace, and fleet gate

This section supersedes earlier repository notes wherever they assert that the radial finite-part identity alone forces a strictly positive trace for every nonzero profile.

### Correct radial energy identity

For the smooth periodic backward profile
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
+(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0,
\]
with the stated pressure normalization and orthogonal period matching, integration against W on [0,P]×B_R gives
\[
\boxed{E(R)-4\nu G(R)=R E'(R)+\mathcal R(R),}
\]
not E(R)+4νG(R)=R E'(R)+Remainder. The sign follows from
\[
\nu\int_{B_R}\Delta W\cdot W
=-\nu\int_{B_R}|\nabla W|^2
+\nu\int_{\partial B_R}W\cdot\partial_nW.
\]
If G(R) tends to G_infty and Remainder(R)=O(R^-1), then
\[
\boxed{E(R)=LR+4\nu G_\infty+O(R^{-1}),\qquad L\ge0.}
\]
In particular, L=0 gives E(R)→4νG_infty and is compatible with G_infty>0. The radial identity alone does not prove L>0 for nonzero profiles.

The corrected every-sphere law is
\[
S(R)=E'(R)=L+O(R^{-2}).
\]
If L>0 is independently established, this yields a positive spherical trace lower bound. If L=0, it gives S(R)=O(R^-2).

### Conditional zero-trace route

The anisotropic phase-interpolation/Kato route is retained as a separate conditional argument. Under its six explicit gates (uniform H^-1 time-Lipschitz control, H^1 slice bounds, spatial Lipschitz control, pressure-tail control, exact profile-to-physical solution correspondence, and applicable mild-L3 continuation class), S(R)=O(R^-2) improves the angular peak estimate to
\[
|R W(s,R\theta)|=O(R^{-2/9}),\qquad
|W(s,R\theta)|=O(R^{-11/9}),
\]
so the radial L3 tail has integrand O(R^-5/3), which is integrable. This can contradict a genuine singular solution only after all six gates are independently verified. It is not an unconditional proof that L>0.

### Finite-radius coefficient enclosure

The corrected finite-radius bounds are
\[
L_-(R)=\max\left\{0,
\frac{E(R)-4\nu G(R)-(4\nu C_G+C_{\rm FP})/R}{R}\right\},
\]
\[
L_+(R)=\frac{E(R)-4\nu G(R)+C_{\rm FP}/R}{R},
\qquad C_{\rm FP}=2\nu C_G+C_{\mathcal R}/2.
\]
A positive certified lower endpoint proves L>0. A zero lower endpoint leaves the zero-trace branch open. The updated exact-rational checker includes a synthetic L=0, G_infty>0 regression so that the earlier false positivity inference cannot silently return.

### Independent cutoff improvements

The repository also contains three separate conditional analytical improvements:
1. A finite-annulus Bogovskii cutoff has interior pressure defect O(R^-2) and pressure-gradient defect O(R^-3) under inverse-radius velocity and L2 correction bounds.
2. The moving-cutoff similarity-time derivative has L2 size O((A+B)(R_s/R)R^1/2); for R=R0 exp(2κs), its unweighted similarity-L2 bound grows like exp(κs).
3. Pulling the Bogovskii correction to one fixed reference annulus proves a C1 dilation-family estimate under |W|≤A0/r and |∇W|≤A1/r^2.

These are cutoff/estimate results, not an unforced blow-up construction.

### GitHub merges from this session

- PR #358: Bogovskii pressure-tail estimate and Moana X24 admission recheck; merge bad3335214bd79c4c2c8cf4e6656313cd78b9089.
- PR #359: moving-cutoff similarity-time derivative budget; merge 793be8b723ce0b25569889d8cf8c76ed899e9fb4.
- PR #360: fixed-annulus C1 Bogovskii dilation bound; merge af603c4ce7f0f61172e6e49ba6fca9306be4bda0.
- PR #368: radial-energy sign correction, finite-radius enclosure, corrected checkers, and dependent conditionality updates; merge 59d7be42ac82c7e5e9e600cd756547b6c5187e01.

Targeted exact-rational and exponent checkers passed for the corrected spherical trace law, finite-radius coefficient enclosure, anisotropic phase interpolation, critical-L3 lower bound under L>0, and period-averaged Lp transition. These tests verify algebra and exponents only, not a PDE profile or blow-up theorem.

### Moana / X24 deployment status

The logical roster remains x24-01, x24-02, x24-i8g, and lanai2; the original sparking-x24-spares alias is control-plane only. Current connected IP endpoints are not cryptographically mapped to those canonical identities. The four candidates lack complete signed worker configuration/heartbeat evidence; persistent scratch and private VPC routes have not been verified. The role-roster conflict between the logical allowlist and legacy policy remains unresolved by the canonical coordinator board. Dispatch remains disabled. No subagent-spawn endpoint is exposed by the current tool surface, so do not claim delegation. The Moana Kernel remains a user-space modular research runtime, not a self-modifying OS kernel.

**Next smallest falsifiable tasks:** independently verify the six zero-trace/Kato gates; review every downstream use of L>0; obtain and independently verify the Alpöge–Buckmaster numerical certificate; resolve the canonical Moana role roster from the coordinator board; restore signed worker admission and private-route attestations before dispatch.


## 2026-12-05 late-session update: candidate D19 symmetry and four-X24 admission

This update supersedes the earlier candidate-specific use of the unrestricted axisymmetric \(l=1\), \(L=3\) pressure-resonance calculation and supersedes the earlier Moana logical roster that treated lanai2 as an interchangeable X24 candidate.

### D19 / half-period screw selection

The Alpöge–Buckmaster candidate's exact profile inherits the reported \(C_{19}\) spatial rotation, the perpendicular half-turn \(H=R_x(\pi)\), and the half-period screw law with \(Q=R_z(\pi/19)\). The pure spatial group is \(D_{19}\), not \(C_{38}\). In logarithmic radius \(\eta=\log r-s/2\), with period \(\tau=S/2\), the screw law imposes
\[
m=19j,\qquad n\equiv j\pmod2
\]
on azimuthal and \(\eta\)-Fourier indices.

For the pressure resonance hierarchy \(\ell=2k+1\), the zero-frequency invariant dimension is
\[
d_{2k+1}^{(0)}=\left\lfloor\frac{2k+1}{38}\right\rfloor.
\]
Thus the zero-frequency odd pressure resonance is absent for \(k=0,\ldots,18\). The first possible mean resonance is \(k=19,\ell=39,|m|=38,n=0\). The generic \(L=3\) log-resonance calculation remains valid for its unrestricted \(l=1\) ansatz, but that ansatz is incompatible with the candidate's half-turn symmetry. The exact derivation and checker are in DSS_D19_SPATIOTEMPORAL_PRESSURE_RESONANCE_GAP_20261205.md and check_dss_d19_spatiotemporal_pressure_resonance.py.

This is a symmetry/Floquet selection result, not a profile-existence theorem and not a blow-up proof. The complete order-\(k=19\) pressure-source projection remains to be computed.

### Four-X24 fleet policy supersession

The latest user instruction for this programme explicitly requests four X24 worker instances. The policy now uses logical slots x24-01 through x24-04 and requires architecture aarch64 plus an instance-type suffix .24xlarge. The example remains dispatch-disabled and operator approval remains false.

Read-only IMDSv2 observations identify the designated X48 hub as gary-i8g48, instance type i8g.48xlarge, 192 vCPUs, VPC A. Two connected endpoints are m8gd.24xlarge (96 vCPUs each, VPC B). The other connected candidates are r8gd.16xlarge, i4g.16xlarge, and m7i.4xlarge; they are not X24s under this programme. Only two physical X24s are currently identified, and neither is yet bound to a canonical worker ID by signed enrollment.

The earlier statement that the 64-vCPU i4g.16xlarge endpoint at 10.75.48.125 was X48 was incorrect; it is a separate candidate. X48 remains gary-i8g48. X48 and the two confirmed X24 endpoints are in different VPCs; no private route or transfer-cost receipt is verified. No inter-VPC bulk transfer or worker dispatch is authorized.

The research module research/moana_admission.py now requires policy-pinned worker architecture and instance-size suffix in addition to signed-roster identity. Tests reject smaller instance types and wrong architecture even when a stale roster is changed to match. The Moana example policy remains closed until all four X24 identities, signed worker configs, fresh heartbeats, scratch, resource envelopes, private route, coordinator, and operator approval are verified.

The current mathematical branch is being developed on the r8gd.16xlarge host as a low-footprint local development endpoint; it is not being treated as an X24 worker. The X48 hub has many pre-existing long-running sessions and is not receiving new heavy jobs.



### First nonzero vector coupling in the first allowed resonant channel

A follow-on exact model calculation now tests the vector pressure-source contraction, not only scalar Gaunt selection. The lowest symmetry-compatible divergence-free poloidal pair has radial orders \(a=9,b=10\), radial powers \(\lambda=19,21\), angular modes \((\ell,m)=(19,19),(20,19)\), and logarithmic frequencies \(n=1,-1\). Its cross pressure-source term has radial power \(r^{-42}\) and a nonzero exact projection onto the resonant pressure mode \((\ell,m,n)=(39,38,0)\), with pressure radial power \(r^{-40}\).

The corrected exact angular source for the unnormalized model harmonics is
\[
\frac{6403}{210}c(1-c^2)^2\sin^{34}\theta\,e^{i38\phi}
=\frac{6403}{210}c\sin^{38}\theta\,e^{i38\phi}.
\]
The unnormalized polar projection is
\[
J=\frac{6403}{210}\int_{-1}^{1}c^2(1-c^2)^{38}dc
=\frac{60474625179628676606590976}{550302524703764553262917375}>0.
\]
The full spherical inner product is \(2\pi J\). The standard-library checker reconstructs the spherical-gradient matrices over Gaussian rationals, verifies both divergence constraints, D19 phases, screw parity, the exact source polynomial, and the positive beta integral. This replaces an earlier stale polynomial transcription; the corrected source is also recorded in DSS_D19_FIRST_ALLOWED_VECTOR_PRESSURE_COUPLING_20261205.md.

This proves that D19 symmetry and incompressibility alone do not eliminate the first possible resonant source for this model pair. It does not show that the exact profile has nonzero amplitudes in these modes, nor that the complete order-19 source sum is nonzero after all other pairs and corrections are included. The next decisive task is to extract the actual \(a=9,10\) coefficients from the profile certificate and compute the complete order-19 projection.

## Master-chat coordination

Before beginning work, read research/MASTER_STATUS.md and research/PROOF_DEPENDENCIES.json. These are the shared master-chat status and proof-dependency ledger; refresh origin/main because other branch chats may update them.

Claim one unique NS-XX workstream from the ledger. Do not duplicate another branch's active task. After a verified improvement, update the relevant dependency status through a reviewed PR and report the commit SHA, PR number, merge SHA, validation evidence and remaining hypotheses to the master chat.
