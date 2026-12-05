# Appendix B exact rational box-preordering positivity certificates

Classification: exact sufficient reference certificate for the normalized
real-rational spline subset, not upstream certificate replay.

## Mathematical result

Let a<b and c<d be rational and K=[a,b] x [c,d]. Define four
nonnegative linear polynomials g=(t-a,b-t,x-c,d-x).
For rational polynomials Q_j(t,x), positive rational lambda_j and
masks M_j contained in {0,1,2,3}, the exact coefficient identity

    P = sum_j lambda_j Q_j^2 product_{i in M_j} g_i

implies P>=0 on K. This follows term by term from nonnegativity of the
four factors and real squares, including at all boundary points.
Equality is checked by exact sparse multiplication and coefficient
comparison over Q, not point samples, floats or interval equality.
An empty sum is allowed only for the zero polynomial.

This strictly extends the *finite dyadic subdivision* method in PR #488
as a mixed certificate: a leaf can use either method. For
P=(3t-1)^2 on [0,1]^2, its degree-two Bernstein coefficients on a
time interval [a,b] are ((3a-1)^2,(3a-1)(3b-1),(3b-1)^2).
Whenever a<1/3<b the middle coefficient is negative. At every finite
midpoint depth there remains a time interval containing 1/3 strictly
inside, because 1/3 is not dyadic. Thus the ordinary degree-two
Bernstein subdivision cannot certify this square at any finite depth.
The one-term identity Q=3t-1, lambda=1, mask=0 certifies it immediately.
This is an incompleteness example, not an unsoundness example.
The epsilon-weight chart with both halves equal to P has decay 1,
constant origin trace 1 and matching order-zero joins. Hence this
example also passes the full normalized weight predicate checks.

## Composition and interface

The verifier uses the existing PR #488 field-specific shape, decay, mesh,
join and origin/core validation. The only extension is a trusted internal
Python callback for cell positivity; the original JSON verifier still uses
the original Bernstein function by default. The new JSON wrapper provides
no arbitrary code execution or caller-selected Python function.

Schema navier_stokes.spline_weight_box_sos.v1:
- weight: exact existing normalized weight schema from PR #488.
- upper_witnesses, lower_witnesses: arrays aligned exactly with the
  respective chart t rows and x columns.
- each cell witness: {"method":"bernstein"} or
  {"method":"sos","terms":[[lambda,mask,Q],...]}.
  lambda is a positive canonical rational string; mask is an integer
  0..15 with bit order t-a,b-t,x-c,d-x; Q is an array of distinct
  [t exponent,x exponent,canonical rational coefficient] monomials in
  global chart coordinates, not cell-local coordinates.
- for example the non-dyadic square uses
  {"method":"sos","terms":[["1",0,[[0,0,"-1"],[1,0,"3"]]]]}.

Every cell on both halves is visited using the original complete tensor
mesh enumeration. Witness array dimensions and consumption are checked.
All SOS coefficients are reconstructed from the exact cell boundaries;
the witness cannot change the box or supply precomputed factors.
A successful SOS check returns the conservative lower bound zero.
The combined report records method counts and still explicitly sets
upstream_mapping_verified=false and full_certificate_verified=false.

## Validation and resource scope

    python3 -B -m unittest discover -s research -p 'test_spline_*audit.py' -v
    python3 -B research/spline_box_sos_audit.py normalized-sos-weight.json

Bounded inputs use the existing 1 MiB and chart budgets, at most 32 square
terms per cell, 512 across the weight, 16 monomials per square and square
degree <=8 in each coordinate. Bernstein retains its existing budget.
Failure to find a witness or exceeding a budget is not a mathematical
counterexample. No claim is made that every nonnegative polynomial has
such a bounded rational preordering certificate; no actual upstream
certificate, complex/algebraic mapping, full coercivity or blow-up theorem
is verified. This is a constructive extra path for HasNonnegValues and
does not resolve the missing concrete data.
