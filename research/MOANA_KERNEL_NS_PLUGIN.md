# Moana Kernel: Navier–Stokes research plugin contract

**Date:** 2026-12-05  
**Status:** design extension only; not a deployed scheduler or worker enrollment.  
**Primary task:** NS-U03, drift-shifted joint strain–vorticity envelope and profile-certificate observable.

## 1. Architectural boundary

Moana Kernel is a domain-neutral, user-space research runtime. It is not a replacement operating-system kernel and must not perform self-modifying host-kernel operations. Its job is to coordinate versioned research plugins, validated computations, proof artifacts, resource budgets, and reproducible branch handoffs.

The Navier–Stokes plugin is one domain module. Future modules may use the same task, artifact, validation, and scheduling contracts for other areas of mathematics and physics. Kernel engineering must remain subordinate to the primary blow-up research objective.

## 2. NS-U03 plugin objective

Use the exact shifted envelope in JOINT_SHIFTED_STRAIN_VORTICITY_ENVELOPE.md to constrain smooth, decaying, similarity-periodic profile candidates:
\[
\frac{(\nu A)^m}{B^{m-1}}
\le \overline{\int \mathcal E_{m,1/4}(|\nabla W|_F)\,dy},
\qquad m\ge1.
\]
The plugin must keep three evidence levels distinct:

1. **Analytic theorem:** the fixed-gradient matrix envelope and the conditional Jensen/enstrophy implication.
2. **Validated profile diagnostic:** an outward-rounded integral bound with spatial-tail and similarity-time quadrature errors.
3. **Blow-up theorem:** requires the separate profile-existence, localization, tracking, and exact-solution arguments. NS-U03 alone does not establish it.

## 3. Input contract

A task manifest must pin:

- profile identity, source commit, and SHA-256 of every immutable input;
- domain and boundary/mean-mode convention;
- viscosity and similarity-time period;
- the selected moment order \(m\) and shift \(\alpha=1/4\);
- the spatial representation and the norm convention for the Frobenius gradient;
- time-resolved enclosures for \(g=|\nabla W|_F\), or an equivalent certified representation;
- finite-domain quadrature bounds and explicit exterior-tail estimates;
- toolchain versions, precision, rounding mode, and reproducible command.

Do not infer global tail bounds from a truncated grid or sampled maxima.
## 4. Output contract

Produce an immutable result bundle containing:

- evaluated lower moment \((\nu A)^m/B^{m-1}\);
- outward-rounded upper enclosure for the shifted-envelope integral;
- if a global gradient cap is supplied, its lower-bound sanity check and the general-moment cap factor used in the Sobolev closure;
- separate spatial truncation, tail, time-quadrature, and arithmetic error budgets;
- a feasibility comparison with a strict pass/fail/undetermined outcome;
- input/output hashes, environment versions, exit status, and exact reproduction command;
- a short mathematical interpretation with the evidence level and remaining hypotheses.

An interval that overlaps the lower bound is **undetermined**, not a pass. A numerical candidate that violates a necessary inequality may exclude that candidate or hypothesis class only after all enclosure assumptions are verified.

## 5. Execution and admission policy

The canonical control plane is X48. The pinned worker roles remain distinct:

- x24-01: conditional compute, only after authenticated admission;
- x24-02: observer and independent review;
- x24-i8g: repository observation, read-only;
- x24-original: control-plane witness, not a compute substitute.

A device IP or hostname is not proof of a canonical worker identity. Before any compute or build, require exact IMDSv2 identity, authenticated Moana worker configuration, a fresh Kūkülü admission/lease, current resource sample below policy limits, and the shared serialized build coordinator when compilation is required.

Keep dispatch disabled while any gate is unresolved. Do not synthesize, copy, or expose worker credentials. Do not bypass Moana/Kūkülü with direct shell builds or ad-hoc subagent processes.

## 6. Private artifact synchronization

The hub and workers must use a verified private route before transferring profile data or repository deltas. Confirm the actual route-table target (VPC peering, Transit Gateway, or other approved private path); an RFC1918 destination or a successful route lookup alone is insufficient evidence.

Transfer only content-addressed, immutable artifacts and manifests. Record source/destination worker identities, byte counts, checksums, and sync method. Do not use public GitHub as an inter-node data plane, and do not move credentials with research artifacts.

## 7. Python, Zig, and runtime modules

Python remains the reference implementation for the envelope and interval-validation logic. A Zig implementation is justified only after profiling identifies a stable hot loop that actually saturates a CPU. Require differential tests against the Python reference, deterministic input/output hashes, and an explicit numerical error analysis before promotion.

A future Zig runtime may load versioned, signed plugin artifacts through a narrow ABI with resource limits, validation, rollback, and unload support. Do not introduce custom assembly or runtime code replacement until measurements demonstrate a material benefit and the safe module lifecycle is implemented.

## 8. NS-U04: local \(L^p\) tracking-to-breakdown audit

Use LP_TRACKING_TO_SMOOTH_BREAKDOWN.md to audit the exact perturbation theorem in the unforced blow-up construction. The key inputs are a repeated DSS profile-gradient norm \(c_W>0\) on a rotation-invariant compact ball and a tracking-error bound \(e_E<c_W\) in local \(L^p\). The \(p=2\) output is a physical gradient lower bound \(c\tau^{-1/4}\) on a shrinking ball.

The profile norm can be lower-bounded quantitatively from the period-averaged enstrophy \(B\) and a certified uniform vorticity tail \(|\omega|\le C_\omega(1+|y|)^{-2}\): choose \(R\ge\max\{0,8\pi C_\omega^2/B-1\}\), giving \(c_W=\|\nabla W(s_0)\|_{L^2(B_R)}\ge\sqrt B/2\). The tracking gate is therefore \(\limsup\|\nabla E(s_n)\|_{L^2(B_R)}<\sqrt B/2\).

The plugin must not infer this tracking bound from a uniform \(H^1\) bound unless the bound is quantitatively smaller than \(c_W\). A decaying \(H^1\) error is sufficient. The output must quote the exact paper theorem, norm, domain, constants, time sequence, and dependence on the numerical profile certificate. The exact-rational regressions check the scaling and tail algebra only; they do not verify the PDE perturbation estimate.

## 9. Current readiness

This document does not enable dispatch. The live fleet audit has not established authenticated canonical worker identities, Kūkülü admission, or a verified private route-table path. No subagent-spawn endpoint is exposed in the current tool session. Keep NS-U03 queued for the Moana scheduler; continue analytic work and low-cost local regression only until admission is restored.
