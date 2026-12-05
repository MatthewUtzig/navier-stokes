# Moana X24 role-enforcement correction

**Date:** 2026-12-05  
**Status:** corrective policy hardening; dispatch remains disabled.

## Correction

The preceding canonical-ID allowlist change in PR #283 listed four identities as eligible compute workers. That was too broad relative to the authoritative X48 roster. The current pinned roles are:

| Logical identity | Pinned role | Compute eligibility |
|---|---|---|
| x24-01 | conditional compute | only after full admission |
| x24-02 | observer-only | no |
| x24-i8g | repository observer | no |
| x24-original | control-plane witness | no |

The x24-coordinator-compute label is not the current canonical roster identity. The original x24 registration is the control-plane witness, not an additional compute worker. Lanai2 is auxiliary and is not a fourth x24.

## Implementation

The policy now uses a role-aware `worker_roster` mapping. Admission requires an exact canonical identity and exact signed role match. Any role other than `compute` is denied compute admission, even if a larger parallel cap is configured. An arbitrary IP alias is also denied.

The example policy keeps dispatch disabled, operator approval false, initial/active parallel cap two, and absolute cap four. Those caps do not override role restrictions. Under the pinned roster, at most x24-01 can be a compute candidate until the authoritative fleet owner changes the roster.

## Validation

New tests cover:
- malformed roster rejection;
- worker role mismatch;
- observer-only and repository-observer denial;
- control-plane-witness denial;
- parallel cap increase not overriding pinned roles.

No physical endpoint is mapped to a canonical identity by hostname or IP inference. The Kūkülü worker configuration remains absent on the observed candidate with the wrapper, so no dispatch or worker substitution is enabled.

## Deployment boundary

This is a software policy correction only. It does not enroll workers, attest VPC/AZ routes, provision scratch, or release the active X48 reservation. All current remote workers remain observation-only until the authorized control plane supplies signed identity and route attestations and the active reservation is explicitly released.
