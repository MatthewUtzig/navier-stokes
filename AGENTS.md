# Navier–Stokes proof-audit fork instructions

Use this repository for supplementary proof audits assigned to
`MatthewUtzig/navier-stokes`. Keep its fork-owned research diagnostics
separate from changes to the upstream paper and Lean formalization. Preserve
upstream attribution and peer worktrees.

Apply any current hold to the project, resource, and operation
identified by its authoritative record. Continue independent Git work on this
fork when a fleet service or tracker is unavailable. Fleet jobs require
current authenticated worker admission, bounded resources, and a fenced lease.

When a user requests a merge, isolate the change, review and validate its
exact head, and finish through the ordinary GitHub path. For a ready PR to
`main`, use
`gh pr merge "$pr" --repo MatthewUtzig/navier-stokes --merge --match-head-commit "$head"`.
Confirm the merged state and that the merge commit is on `main`. If GitHub
reports that the base branch was modified, read the PR again. Retry with the
same head only while the PR is still open against the intended target.
Treat a queued merge as pending until GitHub reports it merged.
Keep the
exact PR and blocker when conflicts, head changes, review, or validation need
attention. Continue independent requested merges. Record the exact merge SHA
and scientific validation separately.
