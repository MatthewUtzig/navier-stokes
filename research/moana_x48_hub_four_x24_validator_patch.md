# Moana X48/four-X24 runtime patch status

Date: 2026-12-05

## Decision

Do not apply the earlier strict-admission patch to the staged development overlay.

The proposed patch was designed against a different policy-validator shape. The observed overlay already defines the X48/four-X24 worker-ID constant, but its current validate_policy implementation still requires exact equality with the legacy seven-key X24 policy object. The proposed template contains the expanded hub, enrollment, VPC, mTLS, lease, and roster fields. Applying only the original coordinator-ID hunk would therefore still leave the template rejected.

A read-only git apply --check also failed at the first hunk because the source context had already diverged.

## Release integrity blocker

The staged overlay's release manifest lists 263 files, of which 24 fail SHA-256 verification. The current federation_coordinator.py file does not match the hash recorded in the manifest. See MOANA_OVERLAY_INTEGRITY_AUDIT_20261205.md.

This means the current overlay is not a verified immutable release. No runtime patch should be applied to it, and no worker should be activated through it.

## Safe work completed

- Added a standard-library-only release manifest verifier.
- Added a strict standalone validator for the disabled X48 + four-X24 policy template.
- Added negative tests for wrong worker roster, X48-as-worker, enabled workers, excess job resources, public IP addresses, duplicate identities, cross-AZ workers, disabled security controls, unknown fields, and network access.
- Retained the v93 signed worker enrollment schema and receipt validator.
- Kept all worker slots disabled.

## Required next steps

1. Recover or rebuild the exact Moana source revision named by the release manifest.
2. Generate a new complete manifest and sign it.
3. Run the manifest verifier in strict-unlisted mode.
4. Adapt the runtime policy schema to accept exactly the X48 hub schema while preserving the legacy X24 schema.
5. Test both policy versions against the exact clean source release.
6. Verify coordinator mTLS, private VPC reachability, signed enrollment receipts, and fenced leases.
7. Only then enable one worker at a time under the two-job global cap.

The current repository changes are policy and verification improvements only. They do not claim that the runtime patch is deployed or that the fleet is admitted.
