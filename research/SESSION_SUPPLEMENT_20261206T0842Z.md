# Master-prompt child-branch supplement — 2026-12-06 08:42 UTC

This supplement extends SESSION_HANDOFF_20261206T0833Z.md with the additional findings and merged changes completed afterward.

## Additional merged changes

- PR #957, merged as f04d54bd85fc39851cc508d25fa6a2d7cb936c75: exact audit of Alpöge–Buckmaster Theorem 1.1. The whole-space solution has strong gradient tracking
  [
  |\nabla(u-u_T^*)\|_2\le C(T-t)^{\kappa-1/4},
  ]
  while the profile gradient norm has uniform positive lower and finite upper bounds. The triangle inequality recovers the two-sided ((T-t)^{-1/4}) blow-up rate. The torus local H1 estimate on (B_{1/16}) similarly yields a lower bound on a shrinking physical ball.
- PR #959, merged as afc25537f60cb49682fd82f86509a38d91c5c8ac: Moana read-only VPC/subnet and peer-route observation. It records VPC relation and route class but does not claim a signed route attestation.
- PR #960, merged as 2d918f857a65bf55f6f18399d5ce13ff59dc465a: VPC separation audit and transfer gate.

## Network topology discovered

The three connected X24 nodes X24-24, X24-123 and X24-152 report the same VPC and subnet:
- VPC: vpc-0cab561576fe835b1
- Subnet: subnet-059654462e844468c
- CIDR: 10.74.16.0/24

X48 reports a different VPC and subnet:
- VPC: vpc-0b7cc71d868be429b
- Subnet: subnet-06edde6670e679177
- CIDR: 10.75.48.64/26

X24-to-X48 guest routes resolve via the X24 gateway 10.74.16.1; X48-to-X24 routes resolve via 10.75.48.65. These guest routes do not reveal the AWS route-table target, so they cannot distinguish peering/TGW from NAT or another route. No cross-VPC payload was transferred. Do not transfer research artifacts until route-table target and private-route properties are independently verified and signed.

## Current Moana state

The preflight and route-observation utilities are in this branch. Admission remains fail-closed because worker boot identity, signed lease/reservation, cgroup CPU quota/cpuset telemetry and private route attestation are missing. X24-152 has a full /home mount despite free root/tmp space. X24-24 had severe I/O PSI. X24-123's earlier disk snapshot was essentially full. No compute dispatch was enabled.

The 60-minute low-impact observer on X24-152 (PID 4174911) began at 08:26:09 UTC and remains in progress. At this supplement, 4 samples were present; the hour is not complete. It writes only to /tmp and performs no dispatch, build, transfer or Git write.

## Integrity

The fixed-cell DSS exclusion remains restricted to spatially periodic profiles. It does not apply to the whole-space decaying profile in Theorem 1.1. The certificate and external interval verifier remain unavailable in the authors' public repository; no certificate reproduction or independent proof verification is claimed.


## Additional proof and Moana work after 08:42 UTC

- PR #964 merged the exact Lean proof-chain scope audit. The upstream public source has wrappers from the extended certificate orbit to weak-profile breakdown on both R3 and the torus. The weak-profile chain proves qualitative breakdown; the patched Lean package was not rebuilt in the upstream repository, the numerical certificate and interval verifier remain absent, and the paper's quantitative Theorem 1.1 rates are not all formalized.
- PR #968 merged the Moana four-X24 admission/task-boundary plan. It specifies the fail-closed state machine, signed worker identities and leases, cgroup/mount/PSI gates, VPC route receipts, task manifests and plugin loading only between tasks.
- Lean, Lake and Zig executables were not found on X24-152, X24-24 or X48. No toolchain installation was attempted because the relevant /home and /dev/shm mounts are full or constrained; no stable CPU-bound research kernel was profiled.
- The full X24 peer route matrix was checked with ip route get: all six directed routes between the three X24 nodes are on-link in 10.74.16.0/24. X48 routes to X24 peers through its gateway; the AWS route-table target remains unknown. No X24-to-X48 payload was transferred.
- X48's later preflight found /home with only 634,880 bytes free and /dev/shm with zero free bytes, despite 32.6 GB free on root. This independently blocks X48 staging/build work.


## Additional mathematical result (after 08:42 UTC)

- PR #970 merged the quantitative recurrence-defect gap. For a smooth unforced fixed-cell profile with both spatial period lattices and recurrence defect E_s, the Fourier norm identity and integrated energy equality imply
  [
  \frac{\|E_s\|_2}{\|q(s)\|_2}
  \ge 1-\sqrt{e^{-T}-d_T}
  \ge 1-e^{-T/2},
  ]
  where d_T is the normalized weighted viscous dissipation. This is a useful negative filter for approximate spatially periodic DSS candidates; it does not apply to the whole-space decaying profile or localized/glued solutions without adding residual/interface terms.
- The exact formula's floating-point sanity checker passed 36 parameter checks on X24-152. The analytic proof is in DSS_APPROXIMATE_RECURRENCE_DEFECT_GAP_20261206.md.


## Additional mathematical results after the 08:42 supplement

- PR #970: exact quantitative recurrence-defect lower bound for the spatially periodic fixed-cell ansatz, including a PDE-residual budget. For nonzero q, the relative recurrence defect must be at least (1-e^{-T/2}) for an exact unforced profile, with a stronger dissipation-aware bound. This is a negative filter for approximate periodic candidates, not a whole-space obstruction.
- PR #972: conditional transfer of a nonzero (1/r) profile tail through the local H1 tracking estimate. On similarity balls with (R=\tau^{-\alpha}), (0<\alpha<\min(1/2,2\kappa)), the L3 tracking error is (O(\tau^{\kappa-\alpha/2})). If a uniform nonzero leading angular tail is independently established, the actual torus solution has a lower bound of order ((\log(1/\tau))^{1/3}) for its critical L3 norm. The paper's upper decay bound alone does not prove the required tail nonvanishing.
- Both small parameter checkers passed on X24-152: 36 recurrence-defect checks and 27 critical-L3 scaling checks. These validate formula arithmetic only, not the analytical hypotheses or the certificate.


## 09:13 UTC resource-guard checkpoint

The X24-152 observer (PID 4174911) was still running at elapsed 47 minutes, with 10 of 13 planned samples recorded. Every recorded sample reported dispatch_admissible=false and snapshot_complete=false. The 60-minute observation is not yet complete; do not claim it complete until the process exits after the final sample and its completion marker is verified.


## 09:21 UTC resource-guard checkpoint

The X24-152 low-impact observer (PID 4174911) reached 55 minutes with 12 of 13 planned samples recorded. All recorded samples remain dispatch_admissible=false. The final sample and process completion marker are still pending; the one-hour observation is not yet complete.


## 09:26 UTC one-hour boundary

The planned 60-minute observation window (started 08:26:09 UTC) has elapsed. The last visible process check was at 59 minutes with 13 planned samples in the log. A final completion-marker/exit-status confirmation was attempted, but the remote result was not available in this session. Accordingly, the observer is recorded as having reached its one-hour boundary, but its successful monitor_completed marker is not certified here. No worker dispatch was enabled.


## 09:10 UTC — endpoint Lorentz–Schatten monodromy improvement

- A new conditional functional-analytic estimate upgrades the fixed-p Schatten result from PR #885. The local restriction map satisfies \(s_n(J_R)\le C_J R n^{-1/3}\), hence lies in weak \(\mathfrak S_{3,\infty}\). The singular-value product inequality gives \(\mathfrak S_2\cdot\mathfrak S_{3,\infty}\subset\mathfrak S_{6/5,2}\); the truncated monodromy correction has an \(N^{-5/6}\) singular-value tail. Balancing the inherited \(R^{-1}\) and \(\varepsilon^{1/2}\) cutoff errors with \(R=N^{5/24}\), \(\varepsilon=N^{-5/12}\) yields a conditional rank-\(N\) error \(O(N^{-5/24})\).
- Full derivation: `DSS_MONODROMY_WEAK_SCHATTEN_ENDPOINT_20261206_GPT62.md`. Regression: `check_dss_monodromy_weak_schatten_endpoint_20261206.py`; exact-rational checks pass in normal, `-O`, and `-OO` modes.
- Scope remains conditional on the DSS profile bounds, Oseen Hilbert–Schmidt estimate, bounded linearized evolution, and inherited smooth-coefficient cutoff estimates. It does not construct the profile, validate the external interval certificate, prove a Floquet instability, or establish blow-up.
