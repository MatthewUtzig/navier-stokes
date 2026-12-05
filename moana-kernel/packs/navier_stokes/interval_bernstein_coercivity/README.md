# Moana exact interval Bernstein coercivity reference pack

Status: unsigned-development, experimental, preflight only. No deployment,
remote dispatch, upstream Appendix B mapping or full certificate replay.

## Exact sign-pattern reduction

On [0,1]^2 let a symmetric matrix polynomial A have independent closed
rational intervals [l_ijpq,u_ijpq] for every upper-triangular monomial
coefficient. The lower triangle mirrors the upper; missing terms are zero.
For each sign vector s in {-1,+1}^n with s_0=+1, define a deterministic
endpoint polynomial E_s by taking l if s_i*s_j=+1 and u otherwise.
Diagonal terms always take the lower endpoint.

**Theorem:** every admissible coefficient realization A(x,y) satisfies
A(x,y) >= lambda I at every point iff every E_s(x,y) satisfies the same
bound. Necessity holds because each E_s is an admissible realization.
For sufficiency, fix any v in R^n, choose s matching the signs of v
(up to a global reversal, with zeros arbitrary). Since x^p y^q >= 0,
the chosen endpoints minimize every contribution v_i v_j a_ijpq x^p y^q
to the quadratic form. Hence v^T A v >= v^T E_s v >= lambda ||v||^2.
Global reversal leaves all endpoint choices unchanged. Only 2^(n-1)
polynomial checks are necessary, independent of the number of intervals.

Each E_s uses the exact rational Bernstein/Schur verifier from PRs #492
and #500. Its finite leaf cover is sufficient; a genuine negative
quadratic form at a dyadic point is a counterexample for the independent
coefficient box. All sign patterns must certify; a global cell budget
is shared across patterns. Inconclusive is never accepted.

If all admissible A have a uniform strict margin, each E_s inherits it,
and the finite-termination theorem of the matrix verifier applies
without resource caps. A counterexample for the independent interval box
does not refute a narrower correlated family or establish any actual
upstream field fails. Neither interval provenance nor normalization is
verified. Nonnegative normalized monomials and the symmetric mirroring
are essential; this is not a general coefficient-correlation solver.

## Run

    python3 -B moana-kernel/registry.py moana-kernel/packs/navier_stokes/interval_bernstein_coercivity
    python3 -B -m unittest moana-kernel/tests/test_interval_bernstein_coercivity.py -v
    python3 -B moana-kernel/packs/navier_stokes/interval_bernstein_coercivity/verify.py input.json

Example:
    {"schema":"navier_stokes.interval_bernstein_coercivity.v1","dimension":2,
     "terms":[[0,0,0,0,"2","3"],[1,1,0,0,"2","3"],[0,1,1,1,"-1","1"]],
     "threshold":"1","max_depth":4,"max_cells":128}

Each term is [row,column,x exponent,y exponent,lower,upper].
Only CERTIFIED exits 0; BOX_COUNTEREXAMPLE or INCONCLUSIVE exits 1;
malformed input exits 2. BOX_COUNTEREXAMPLE identifies an endpoint
realization through its sign_pattern, an exact point, vector and shifted
quadratic. The input digest identifies the parsed canonical input, not
the upstream source. Dimensions <=4, degree <=4, terms <=128, endpoint
strings <=48 chars, depth <=5, total cell visits <=128, 64 KiB input.

The pack includes byte-for-byte snapshots of the two reference modules
from the integrated research tree at PRs #492 and #500. Both supporting
artifacts are independently SHA-256 pinned in manifest.json, avoiding
undeclared imports outside the pack. Updating these snapshots requires
a new manifest/version and renewed differential tests. The Python
reference is the only enabled backend; Zig and ARM64 are not enabled.
The registry merely validates hashes and metadata; its resource profile
is declarative, not proof of OS-level sandboxing. No live scheduler,
signed trust, worker authorization or VPC route is claimed.
