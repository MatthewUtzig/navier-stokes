# Navier–Stokes research session checkpoint — 2026-12-06 12:20 UTC

## Governing objective

Primary target remains the classical unforced three-dimensional incompressible Navier–Stokes problem with smooth, divergence-free, finite-energy initial data. Forced constructions, weak-solution nonuniqueness, Euler dynamics, and modified equations remain separate categories. No blow-up theorem is claimed by this checkpoint.

## Merged improvements

All five changes below were merged into MatthewUtzig/navier-stokes:

| PR | Result | Verification |
|---|---|---|
| #1010 | Finite-q Lorentz shell accumulation versus the weak-L3 endpoint | 5/5 exact-rational tests |
| #1012 | Reverse-Fatou fixed-positive-measure phase set with subsequential DSS L3 growth | 5/5 exact-rational tests |
| #1013 | Full phase-measure/growth tradeoff; balanced threshold theta=1/2 maximizes the product objective | 4/4 exact-rational tests |
| #1014 | Moana kernel host-side input/output buffer limits | 11/11 Python tests |
| #1015 | Physical-time logarithmic critical-L3 lower rate along phase-dependent subsequences | 3/3 exact-rational tests |

The five suites total 28 passing tests. Python compilation checks also passed where applicable.

## Mathematical results and proof boundaries

### 1. Lorentz endpoint distinction

For disjoint shells with V_(k-1)/V_k <= rho < 1, |W| >= a_k on each shell, and a_k V_k^(1/3) >= c > 0, every finite q > 0 has the lower bound

||W||_(L^{3,q})^q >= N c^q min(1,3/q)(1-rho).

The weak endpoint only yields ||W||_(L^{3,infinity}) >= c, independent of shell count. Thus these lower-shell assumptions alone do not contradict weak-L3.

### 2. Fixed-phase subsequence result

Under a period-averaged profile-tail lower bound, a uniform |W| <= C_W/|y| upper tail, DSS recurrence, and exponential L6 tracking, reverse Fatou yields a fixed positive-measure set of similarity phases with logarithmic L3 profile mass along infinitely many expanding radii.

### 3. Quantitative phase/growth frontier

For every 0 < theta < 1, the phase set has measure at least (1-theta)K/M, while normalized subsequential physical L3 growth is at least (theta K a)^(1/3). The product of guaranteed measure and cubed growth is maximized at theta=1/2.

### 4. Physical-time lower rate

For each phase in that set, along a phase-dependent sequence t_j increasing to T,

limsup ||u(t_j)||_L3^3 / log(1/(T-t_j)) >= theta K a/P.

These are conditional deductions from profile and tracking hypotheses. They do not establish the existence of the DSS profile, validate the Alpoge-Buckmaster certificate, or independently prove finite-time blow-up. The certificate-to-profile and profile-to-classical-solution chains remain the decisive external proof obligations.

## Moana execution and kernel status

The repository's Moana admission planner is fail-closed. It requires four pinned X24 worker identities, attested VPC/AZ and private route evidence, no NAT/IGW data path, verified transfer-cost path, fresh telemetry, healthy CPU/I/O/memory/disk state, and explicit coordinator/operator approval. It caps the pool at two concurrent jobs and the coordinator at one control slot.

The current connected fleet does not satisfy the four-worker admission requirement. Only two X24-class hosts are online; the secondary X24 spares are offline. A separate reachable .123 machine is an R8-sized host, not an X24 worker. The .125 host is an auxiliary endpoint, not the X48 coordinator. The actual X48 coordinator's remote inspection timed out. OS route output through a gateway is not sufficient evidence of same-VPC routing, no public/NAT/IGW path, or zero transfer cost. No worker dispatch or subagent task was launched.

Resource constraints observed during the session:
- One X24 worker has a usable scratch volume but a nearly full root filesystem.
- The second X24 worker's root filesystem is full and I/O pressure is elevated.
- The R8-sized host and auxiliary endpoint also have full root filesystems.
- The true X48 coordinator could not be inspected reliably.

### Moana Kernel

The current runtime is a user-space, versioned ctypes/Zig plugin loader (ABI v1), not an operating-system kernel. It verifies a signed manifest through a caller-supplied verifier (default deny), checks ABI and self-test, atomically swaps kernels, and retains old handles while leases are in flight.

PR #1014 added a 64 MiB default and 256 MiB hard maximum for host-side input/output buffers. This is not a sandbox and does not constrain native plugin allocations or CPU use. The current X24-24 environment has no Zig compiler installed, and the lightweight Python proof checkers did not exhibit a CPU bottleneck; no untested Zig/assembly rewrite was attempted.

## Next work

1. Restore reliable X48 coordinator access and inspect its actual resource envelope before assigning any central workload.
2. Recover root-disk capacity on the X24 hosts; bring the two registered X24 spares online.
3. Re-attest the four exact worker instance identities, instance types, architecture, AZ, VPC, private route, no-NAT/IGW path, and transfer-cost evidence. Keep dispatch disabled until all checks pass.
4. Prioritize obtaining the actual Alpoge-Buckmaster certificate and independent interval verifier; reproduce the certificate hash and every certificate-to-profile inequality.
5. Apply the Lorentz, fixed-phase, and physical-time estimates to the actual candidate profile only after its asymptotic and tracking hypotheses are independently established.
6. Continue the independent unforced Q5 and recursive-vortex tracks without importing unsupported assumptions from the DSS certificate route.

No main worktree was reset or cleaned during this session. The new research branches were isolated, and the merged changes were limited to the five PRs listed above.