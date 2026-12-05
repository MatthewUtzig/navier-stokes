# Session handoff — 2026-12-05 09:30 UTC

## Current branch

- Repository: `MatthewUtzig/navier-stokes`
- Worktree: `/home/ubuntu/navier-stokes-master-prompt-20261205`
- Branch: `gpt62/similarity-transport-physical-time-identity-20261205`
- Parent research slice: `gpt62/dilation-defect-temporal-moment-closure-20261205`

## Mathematical progress, slice 1: temporal strain closure

`research/DILATION_DEFECT_TEMPORAL_MOMENT_CLOSURE.md` derives, from the projected profile equation,

[
Y(s)\le \frac2\nu\|\mathcal TW(s)\|_2
+\frac{C_S^3}{\nu^2}X(s)^3,
]

where (X=\|\nabla W\|_2), (Y=\|\Delta W\|_2), and
(\mathcal TW=\partial_sW+\frac12(y\cdot\nabla W+W)).

This closes the weighted strain second-moment upper bound conditionally on
(\mathcal TW\in L^3_sL^2_y). An annular divergence-free family shows that the paper's stated C1 decay and weak-profile energy norms alone do not control this norm. The family is not a profile solution; its profile residual grows like (R^{1/2}).

The exact-rational checker covers interpolation exponents, annular scaling, and Young's inequality.

## Mathematical progress, slice 2: physical interpretation

Added `research/SIMILARITY_TRANSPORT_PHYSICAL_TIME_IDENTITY.md`. Under
(t=T-e^{-s}), (y=e^{s/2}x), and
(u(x,t)=e^{s/2}W(s,e^{s/2}x)), the exact identity is

[
\mathcal TW=e^{-3s/2}\partial_tu.
]

The one-period norm therefore satisfies

[
\|\mathcal TW\|_{L^3_sL^2_y}^3
=\int_{t_0}^{t_1}(T-t)^{5/4}
\|\partial_tu(t)\|_2^3\,dt.
]

The far-field transport law makes the leading (r^{-1}) physical velocity tail stationary. This explains why the combined derivative, rather than its two terms separately, is the natural certificate target.

Added `research/check_similarity_transport_physical_time_identity.py` for exact exponent bookkeeping. The README index is updated.

## Validation status

- Exact-rational algebra/scaling checks were authored and run with low-priority Python.
- No Navier–Stokes simulation or Lean build was run for these analytic notes.
- The candidate's finite (Z_3) norm remains unverified; neither note claims profile existence or blow-up independently. Theorem 7.1 explicitly lists decay for (W), (
abla W), and (
abla q), while the displayed Appendix B Banach norm is weighted C1; neither explicitly supplies (Z_3) or a quantitative (Delta W) bound.

## Fleet status

The X48/four-X24 Moana policy hardening is on separate branch
`gpt62/moana-x48-four-x24-strict-admission-20261205`, pushed in draft PR #133.
Runtime tests remain pending. X48 had high I/O pressure, no active Moana coordinator configuration/CLI was found, only three X24 candidates were online, and the fourth identity plus private-VPC/TLS readiness remain unresolved. No worker or subagent job was dispatched and no x24-to-x48 bulk transfer was initiated.

## Next tasks

1. Inspect the certificate's Banach-space/graph-norm estimates for any control of (\mathcal TW), (\Delta W), or the weighted physical derivative norm.
2. Determine whether the profile's far-field expansion plus a quantitative remainder bound supplies (Z_3).
3. If neither does, derive a PDE estimate or a stronger counterexample showing exactly which additional certificate field is necessary.
4. Insert any verified (X_*,B_0,Z_3) bounds into the explicit (Q_P) estimate and compare against the existing necessary lower bounds.

Keep all claims conditional until the profile norm and certificate hypotheses are independently verified.
