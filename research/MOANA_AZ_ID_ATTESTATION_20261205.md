# Moana admission v5: region and AWS Availability Zone ID attestation

**Date:** 2026-12-05
**Status:** implemented and regression-tested in an isolated branch. Dispatch remains disabled.

## Finding

The previous admission schema compared the coordinator and worker `availability_zone` strings. AWS Availability Zone names such as `us-east-2b` are account-relative labels; the same name in two AWS accounts is not a reliable assertion that both instances occupy the same physical Availability Zone. Conversely, the same physical zone can have different AZ names in different accounts.

This matters for the X48/X24 topology: cross-VPC private peering is only a candidate zero-data-transfer path when the actual route is active and the endpoints are in the same AZ ID. Comparing zone names alone is insufficient.

## Change

- Bump the Moana admission schema to `moana-admission-policy-v5`; v4 records fail closed.
- Extend the canonical four-worker roster with `region` and `availability_zone_id`, so both fields are covered by the pinned roster digest.
- Require region and AZ ID on both the X48 coordinator and each worker.
- Require exact region equality and exact AWS AZ ID equality. Keep the account-relative AZ name as identity/audit metadata only.
- Update the read-only AWS inventory summarizer to emit `Placement.AvailabilityZoneId` and the configured AWS query region. If either is unavailable, it remains null rather than being inferred.
- Keep the existing VPC, private application handshake, no-NAT/IGW, route evidence, transfer-cost approval, signed worker identity, heartbeat, scratch, ABI, kernel digest, and resource gates unchanged.
- Keep `dispatch_enabled=false` and `operator_approval=false` in the example policy. This change does not enroll workers or authorize dispatch.

## Regression cases

- A different AZ ID is rejected even if the account-relative AZ name matches.
- Different account-relative AZ names are accepted only when the pinned identity roster agrees and the region and AZ ID match.
- A region mismatch is rejected even if the AZ ID string matches.
- Missing AZ ID fails closed.
- A v4 policy fails closed.
- The read-only fleet summarizer preserves AZ ID and region and does not infer missing values.

## Scope boundary

The policy evaluator is pure. It checks normalized evidence supplied by trusted verifiers; it does not authenticate AWS credentials, verify signatures, inspect route tables, establish an active VPC peering connection, measure transfer billing, or enable worker dispatch. A same-AZ ID is necessary for the intended same-AZ peering design, but is not sufficient to prove that the route is active or free.

## Live fleet relevance

The current IMDSv2 refresh identifies two physical ARM64 `.24xlarge` candidates. The other connected ARM64 hosts are smaller `.16xlarge` types and must not be relabeled as X24 workers. No signed worker enrollment, canonical four-X24 roster, verified cross-VPC route/cost receipt, or current worker lease is available. Therefore all workers remain unadmitted and dispatch remains disabled.

## Validation record

- Full Moana regression suite: 134 tests passed under normal Python, `-O`, and `-OO`.
- `git diff --check`: passed.
- The example policy remains dispatch-disabled and operator-approval-disabled.
- No AWS route receipt, worker signature, lease, or transfer-cost claim was authenticated by these unit tests.
