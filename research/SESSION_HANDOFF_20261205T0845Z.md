# Navier–Stokes continuation handoff — 2026-12-05

## Scope
Continued the unforced 3D Navier–Stokes profile/far-field audit directly through Remote Desktop Commander. No Work-mode handoff was requested or used.

## Mathematical work pushed
Branch: `research/profile-gradient-nonvanishing-pr-20261205`  
Remote: `origin` = `MatthewUtzig/navier-stokes`  
Latest commit: `e2ba211` (pushed)

Commits in this continuation:
- `7e7212e`: first explicit axisymmetric pressure-tail calculation.
- `778f143`: intermediate correction/correction-divergence attempt; superseded by the next commits after an algebraic sign error was found.
- `5428a29`: corrected the contraction `tr(M_A^2)`, corrected pressure sign, and withdrew the false pressure and divergence obstructions.
- `e2ba211`: proved automatic cancellation of the degree-one pressure resonance for every smooth divergence-free homogeneous degree -1 leading velocity.

## Final mathematical conclusions (use these; ignore superseded claims)
1. For a smooth divergence-free homogeneous degree -1 field (a), with (T_{ij}=a_i a_j), one has
   [
   partial_i a_jpartial_j a_i=partial_ipartial_jT_{ij}.
   ]
   Testing on annuli against the linear harmonic (y_k), the inner and outer boundary fluxes cancel by homogeneity. Therefore
   [
   int_{S^2}G(n)n_k,dS=0,quad k=1,2,3.
   ]
   Thus the l=1 Fredholm compatibility for ((Delta_{S^2}+2)Q=-G) is automatic in this class, not an independent obstruction.
2. For (A=f(\theta)e_\phi), (f=\sin\theta(1+\alpha\cos\theta)), the correct source is
   [
   G(c)=2+6\alpha c+(4\alpha^2-4)c^2-10\alpha c^3-6\alpha^2c^4.
   ]
   Its l=1 projection vanishes. One pressure solution is
   [
   Q(c)=-c^2-\alpha c^3+\frac{3\alpha}{5}c-\frac{\alpha^2}{3}c^4,
   ]
   up to addition of a degree-one gauge term.
3. The forced next coefficient (C_*=(a\cdot\nabla)a+\nabla q-\Delta a) is divergence-free automatically when (a) is divergence-free and (-\Delta q=\partial_i a_j\partial_j a_i). The previously proposed independent degree -3 divergence gate is redundant.
4. These are leading-tail identities only. No actual Alpöge–Buckmaster profile has been evaluated; no profile existence, stability, certificate reproduction, or blow-up theorem is established.

## Validation
Passed:
- `research/check_spherical_pressure_swirl_family.py`
- `research/check_spherical_pressure_swirl_correction.py`
- `research/check_spherical_pressure_fredholm.py`
- `git diff --check`

All rational polynomial tests pass. The two swirl checkers currently check the same corrected pressure identity; one is retained for backwards path compatibility. The untracked older file `SESSION_HANDOFF_20261205T0832Z.md` was not modified.

## Fleet / execution status
- Online x24 candidates: ip-10-74-16-152, ip-10-74-16-123, ip-10-74-16-24; their current aliases are not sufficient proof of canonical worker enrollment.
- The x24 worker configs required by Moana/Kūkülü are absent. The canonical x24 control-plane board could not be authenticated; do not claim official task ownership or post official board status.
- x48 research hub: ip-10-75-48-125, repo `/home/ubuntu/navier-stokes-upstream`. The Moana/Kūkülü fleet runtime/configuration is not installed/available there.
- gary-i8g48 is online but is not substituted for the documented x48 hub.
- No scheduler dispatch, cross-host transfer, Kūkülü compilation, subagent spawning, or worker configuration/credential changes were performed. No direct builds were used to bypass the scheduler.
- The fourth canonical x24 worker is not identified among currently reachable devices. One mainpc intake host became unavailable for command execution during this check.
- No CPU-saturated Python workload was measured; no Zig rewrite or custom assembly/kernel swap was justified. Keep Moana Kernel as a future modular research-runtime design, subordinate to the blow-up objective.

## Repository / merge status
- The feature branch is pushed through `e2ba211`.
- It has **not** been merged into `main`: the canonical x24 task board/claim authority could not be authenticated, and the branch is an active PR research branch. Do not bypass this authority by merging locally.
- Existing unrelated worktrees and untracked files were preserved.

## Next decisive mathematical work
1. Move beyond the now-automatic leading pressure conditions and audit the non-divergence components of the next asymptotic profile equation.
2. Derive the actual leading angular coefficient from the paper's profile/certificate data and check the differentiated remainder assumptions needed to transfer the homogeneous identity to the actual profile.
3. Continue the end-to-end certificate → Appendix B → Lean predicates → profile → exact solution audit when the missing certificate and interval verifier are publicly available.
4. Restore authenticated Moana/Kūkülü worker enrollment and obtain a fresh admission snapshot before distributed compute.

## Duration
The one-hour request has **not** been completed in this interaction. No one-hour completion is claimed, and no unattended research compute was left running.
