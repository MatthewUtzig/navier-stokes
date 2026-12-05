# Session continuation — 2026-12-05 09:00 UTC

## Scope
Continue from the master research prompt, with the primary target remaining finite-time blow-up for the original unforced 3D incompressible Navier–Stokes equations. Work stayed in ChatGPT with Remote Desktop Commander; no Work-mode handoff.

## Fleet / Moana / Kukulu status
- Confirmed x48 research hub: `ip-10-75-48-125`, ARM64, 64 CPUs, checkout `/home/ubuntu/navier-stokes`.
- Three X24 candidates online: `ip-10-74-16-123` (64 CPUs), `ip-10-74-16-152` (96 CPUs), `ip-10-74-16-24` (96 CPUs). The fourth pinned X24 role is not confirmed online.
- The pinned Moana policy explicitly says x24-01 is conditional compute only after fresh admission; x24-02 observer-only; x24-i8g repository observation only; x24-original control-plane witness only. Hostname/IP is not a valid role mapping.
- Prior and current readiness notes report missing approved Kukulu worker config and no authenticated coordinator route on these candidates. No signed role/lease/queue/telemetry evidence was available in this session.
- Therefore no X24 compute, Moana dispatch, Kukulu compilation, subagent fan-out, direct SSH/rsync, or inter-host transfer was launched. This preserves the private-VPC/no-egress requirement and avoids bypassing the canonical board.
- The x48 load average was about 45 with multiple Git fetch/credential processes active. Avoided large builds and simulations. No Python research process was found pinned at 100% CPU, so Zig/assembly conversion was not justified.
- The user requested the Moana Kernel. No runtime code replacement or framework policy edits were made; first priority is restore authenticated fleet admission and establish a versioned, allowlisted kernel plugin ABI under Moana's pinned identity/lease/receipt controls.

## Mathematical improvements
1. Added `research/PROFILE_ENERGY_RAYLEIGH_LAPLACIAN_GAP.md`.
   - From the 3D similarity-profile energy balance `nu B = C/4`, with `C=avg ||W||_2^2`, `B=avg ||grad W||_2^2`, and space-time Cauchy `B^2 <= C A`, prove `A/B >= 1/(4 nu)`, where `A=avg ||Delta W||_2^2`.
   - Combining with the existing Sobolev strain-moment closure and its monotonicity on this range gives `Y_*^2 >= (9 sqrt(3) pi^2/8) sqrt(nu)`.
   - This is a necessary bound under smoothness, periodicity, decay, pressure and integrability hypotheses. It is not a profile construction or blow-up theorem.
2. Added `research/PROFILE_ENERGY_RAYLEIGH_GAP_SHARPNESS.md`.
   - Fourier-moment representation shows the lower constant `1/(4 nu)` is sharp for the relaxed divergence-free L2 fields satisfying the energy balance alone, by concentration in a narrow Fourier annulus.
   - Equality is not attained by a nonzero L2 field on R3; no stronger uniform bound follows from the energy balance plus Cauchy/Plancherel alone. Additional profile-PDE structure is needed.
3. Added `research/check_profile_energy_rayleigh_gap.py`; it passed:
   `PASS: profile energy identity consequence and endpoint algebra`.
   `git diff --check` passed.

## Git publication
- Created clean worktree `/home/ubuntu/worktrees/ns-profile-energy-rayleigh-laplacian-20261205` on branch `research/profile-energy-rayleigh-laplacian-20261205`, leaving concurrent dirty files in the main checkout untouched.
- Commit `b0257f1`: `research: derive profile energy Laplacian spectral gap`.
- Commit `187bae2`: `research: delimit sharpness of profile energy spectral gap`.
- Both commits pushed to `origin` on the fork `MatthewUtzig/navier-stokes`.
- No upstream merge was attempted; existing PR review/merge gates remain in force.

## Next research task
Derive a profile-equation estimate stronger than the relaxed Fourier annulus bound, likely using the drift/nonlinearity/pressure terms to control radial spectral variance or exclude near-shell concentration. In parallel, restore approved Moana/Kukulu identity and admission on the canonical X24 coordinator path before distributed work.
