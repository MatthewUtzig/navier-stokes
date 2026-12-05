# Moana: require an explicitly pinned worker roster

**Date:** 2026-12-05  
**Status:** local admission-policy hardening; dispatch remains disabled.  
**Scope:** fail-closed validation only. This change does not enroll hosts, attest identities, create routes, launch jobs, or enable dispatch.

## Finding

The dispatch planner already required exactly four worker records and rejected duplicate worker IDs. However, the policy field `required_worker_ids` was optional: when omitted, the planner skipped the exact-ID comparison and could accept any four distinct IDs that passed the remaining checks.

The single-worker evaluator also defaulted a missing `required_worker_role` to `x24-compute`. That made an incomplete policy appear more specific than it actually was.

These defaults are unsafe while the physical-to-logical worker mapping is unresolved.

## Change

`research/moana_admission.py` now requires:

1. `required_worker_role` to be an explicit, nonblank, whitespace-canonical string. Missing or malformed role policy fails with `worker_role_not_pinned` at plan level and `required_worker_role_not_pinned` at worker level.
2. `required_worker_ids` to be an explicit list or tuple containing exactly the required worker count of unique, nonblank, whitespace-canonical strings.
3. The live worker IDs to match the pinned policy IDs exactly as a set. Missing or malformed policy rosters fail with `worker_roster_not_pinned`; a valid but mismatched roster fails with `worker_roster_does_not_match_pinned_ids`.
4. The policy must also contain a \`required_worker_instances\` mapping whose keys exactly equal the pinned logical IDs. Every entry must explicitly pin \`instance_id\`, \`vpc_id\`, and \`availability_zone\`.
5. Each worker receipt must match its pinned physical EC2 identity and VPC exactly. Missing maps, incomplete maps, and identity mismatches fail closed; no partial dispatch is returned.

The policy example deliberately contains an empty \`required_worker_instances\` map. It is therefore non-dispatchable until an operator reconciles and pins the actual physical instances. Synthetic tests use fake but internally consistent instance maps.

## Regression coverage

The Moana admission suite passes **37 tests**. New tests cover:

- Missing required worker role.
- Missing pinned worker IDs.
- Malformed, empty, short, duplicate, whitespace-only and string-encoded rosters.
- A well-formed pinned roster that does not match the worker records.
- Missing, incomplete, or extra physical-instance mappings.
- Worker instance-ID and VPC mismatches against the pinned physical identity.

The tests run with:

```sh
python3 -B -m unittest discover -s research -p 'test_moana_admission.py'
```

## Deployment boundary

This change intentionally does not resolve the current physical/logical roster conflict. The policy example uses `x24-01` through `x24-04`, while the current canonical allowlist document describes a different role-aware roster. Neither set of labels is proof that a Desktop Commander endpoint is the corresponding EC2 instance.

Before any worker dispatch, the authenticated control plane must reconcile the canonical logical IDs with EC2 instance IDs, VPC IDs, availability zones, signed identity attestations, signed heartbeats, private application handshakes, and transfer-cost-path evidence.

The dispatch flag and operator approval remain false in the example policy. The four-worker parallel cap is not an authorization to dispatch.

## Decision

This is a small but material Moana safety improvement: an omitted roster can no longer silently degrade into “any four workers.” It makes the policy fail closed until the exact four identities and role are explicitly pinned and independently attested.
