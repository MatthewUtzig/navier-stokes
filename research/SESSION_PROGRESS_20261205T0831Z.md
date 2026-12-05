# Research and fleet update — 2026-12-05 08:31 UTC onward

## Mathematical improvement pushed
- Branch: research/profile-gradient-nonvanishing-pr-20261205
- Commit: 189ea92 — research: derive spherical pressure Fredholm compatibility gate
- Added research/SPHERICAL_PRESSURE_FREDHOLM_COMPATIBILITY.md and research/check_spherical_pressure_fredholm.py.
- Derivation: for a homogeneous degree -1 divergence-free leading velocity a=r^-1 A(n), the degree -2 pressure q=r^-2 Q(n) must satisfy (Delta_S2+2)Q=tr(M_A^2), where M_A=-A tensor n+(D_S A)P. Since Delta_S2+2 has degree-one kernel, the three l=1 projections of tr(M_A^2) must vanish. Also recorded the degree -3 correction divergence condition div_S(C_*)_T-(C_*)_r=0.
- Validation: new exact spectral checker passed; periodic-gradient logical checker passed; git diff --check passed. A requested older checker path check_critical_log_finite_part.py was not present in this checkout, so that test was not run.
- Pushed feature branch to origin; push succeeded. No merge to main was attempted because this branch is based on an active PR branch and main is 145 commits ahead. Existing untracked SESSION_HANDOFF_20261205T0832Z.md was left untouched.

## Scope
This is a necessary pressure compatibility condition for a hypothesized homogeneous tail. It is not evaluated on the actual Alpöge–Buckmaster certificate/profile, and it is not a blow-up theorem or a contradiction to the claimed construction. Next decisive step is to derive A from the actual profile and compute its three degree-one pressure projections, then solve the gauge-fixed angular pressure equation and test the degree -3 correction divergence.

## Fleet / Moana / Kukulu audit
- Device inventory: online gary-i8g48 plus four current ip-10-* worker candidates; older registered X24 spare devices remain offline.
- Current x24 candidate identity mapping from the existing Moana migration note: x24-01=ip-10-74-16-152; x24-02=ip-10-75-48-125; x24-i8g=ip-10-74-16-123; x24-coordinator-compute=ip-10-74-16-24.
- Current candidate machine IDs differ from the stale IDs in the existing migration note. Do not reuse stale enrollment records.
- The prior migration candidate remains DISABLED. x24-01 has only coordinator-ca.crt and no worker.json; x24-i8g and x24-coordinator-compute have no worker.json and no verified /voltmp mount. x24-02's prior I/O PSI was 62.22%, above the existing 15% admission ceiling. Current low-level probes confirmed no Moana/Kukulu worker.json on x24-i8g and x24-coordinator-compute; scratch mount checks were not positive there.
- No authenticated x24-coordinator board endpoint or signed roster was found in the inspected paths. Do not claim official task ownership or post official board status until the canonical board is located and verified.
- No Moana dispatch, Kukulu compile, inter-instance copy, or worker enrollment was performed. Do not bypass Moana admission with direct parallel builds.
- Current available host labels and reported CPU counts are not enough to assert exact AWS instance sizes. gary-i8g48 reports 192 CPUs/aarch64; worker candidates report 96, 64, and 96 CPUs. Confirm cloud instance metadata from the hosts before assigning x48/x24 roles.
- No subagent-spawn interface is exposed in the connected tool set. No delegated agent work is claimed.
- No CPU-saturated Python workload was observed, so no Zig port or custom assembly/kernel optimization was justified. Keep the proposed Moana Kernel as a later, separately scoped runtime/plugin architecture; do not mix it into the blow-up proof work yet.

## Session duration
The requested one-hour execution window has not elapsed in this interaction. Do not report it complete. Work performed so far consists of host discovery, repository audit, one mathematical lemma/checker, tests, and a feature-branch push.
