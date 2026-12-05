# Moana development-overlay integrity audit

Date: 2026-12-05

## Scope

Read-only verification of the staged Moana development overlay's RELEASE_MANIFEST.json. No overlay files were modified.

## Result

The manifest lists 263 files. The verifier reports:

| Check | Result |
|---|---:|
| Listed files | 263 |
| SHA-256 matches | 239 |
| SHA-256 mismatches | 24 |
| Missing listed files | 0 |
| Invalid manifest paths | 0 |
| Unlisted files (non-strict inventory) | 0 |

Overall status: FAIL. The release must not be activated or used for worker dispatch.

The manifest records a release ID and source revision, but those labels do not establish integrity while listed file hashes disagree. One concrete mismatched entry is federation_coordinator.py. The verifier's local JSON report contains the exact expected and observed digests for reproducibility; they are not duplicated in this public research note.

The full mismatch list is intentionally emitted by the verifier at runtime rather than copied into this note.

## Consequence

The current overlay is not a hash-consistent release. Its runtime source may contain unrecorded edits or may have been copied from a different source revision. The manifest cannot be used as an integrity guarantee.

Do not apply runtime patches, enable workers, launch jobs, or treat this overlay as the canonical X48 coordinator until it is rebuilt from the pinned source and a new manifest is generated and signed.

## Reproduction

From the repository root:

    python3 -B tools/moana_x24_fleet/verify_release_manifest.py RELEASE_ROOT --json

The verifier is read-only and uses only the Python standard library.
