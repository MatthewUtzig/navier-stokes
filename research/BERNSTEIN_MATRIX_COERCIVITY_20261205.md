# Exact tensor Bernstein coercivity certificate for rational matrix polynomials

Classification: conditional reference theorem/checker. Not an upstream
Appendix B schema mapping, certificate replay, or blow-up theorem.
Dependency: BERNSTEIN_CELL_POSITIVITY_20261205.md (PR #492).

## Theorem

Let A(x,y)=sum A_ij x^i y^j be a real symmetric d-by-d matrix polynomial
with rational coefficients on the unit square, and lambda be rational.
Convert every entry of A-lambda I to the same tensor Bernstein degrees.
If every coefficient matrix B_rs is positive semidefinite (PSD), then
A(x,y) >= lambda I in the Loewner order everywhere on the square.

Indeed for any real vector v, v^T(A-lambda I)v is a convex combination
of the nonnegative numbers v^T B_rs v. Dyadic subdivision is exact
entrywise; a finite leaf cover satisfying the condition proves the
global bound. A negative coefficient matrix alone is not a refutation:
only an actual point and negative quadratic-form witness refute the
claimed bound. Corner coefficient matrices are exact polynomial values.

## Exact PSD decision and witness

For a symmetric rational matrix partitioned as [[p,b^T],[b,C]],
if p>0, completing the square gives

    (s,w)^T A(s,w) = p(s+b^T w/p)^2 + w^T(C-bb^T/p)w.

Thus PSD is equivalent to PSD of the Schur complement. If the recursive
checker finds w with negative form, use s=-b^T w/p to lift the witness.
If p<0 the first coordinate vector already suffices. If p=0 and b_j
is nonzero, take w=e_j and s=-(|C_jj|+1)/(2 b_j). The form is then
C_jj-|C_jj|-1<0. If p=0 and b=0, reduce to C. Induction proves the
decision and witness algorithm, including singular PSD matrices. There
are no floating point comparisons, unverified eigenvalues, or divisions
by zero. A returned negative witness is independently recomputed using
the original shifted polynomial at its reported rational point.

## Strict-margin completeness

Write C_* = sum ||A_ij||_infty (2^(i+j)-1), using the induced maximum
absolute row-sum norm. For a cell of side h, the argument in PR #492
applied to matrix coefficients and the triangle inequality bounds every
Bernstein coefficient's difference from A(a,b)-lambda I by h C_* in
that norm. For symmetric matrices the spectral norm is bounded by the
maximum absolute row sum. Therefore if A >= (lambda+mu)I on the square
with mu>0, every local coefficient is PSD whenever h C_* <= mu.
Unbounded subdivision terminates under strict uniform coercivity.
Finite caps and the zero-margin case may produce INCONCLUSIVE; that
does not refute the matrix inequality.

## Input and reproduction

    python3 -B -m unittest discover -s research -p test_bernstein_matrix_bound.py -v
    python3 -B research/bernstein_matrix_bound.py input.json

Normalized example:
    {"schema":"navier_stokes.bernstein_matrix_bound.v1","dimension":2,
     "terms":[[0,0,0,0,"2"],[0,1,0,0,"1"],[1,1,0,0,"2"]],
     "threshold":"1","max_depth":4,"max_cells":256}

Each term is [row,column,x exponent,y exponent,canonical rational].
Only upper-triangle terms are accepted, mirrored exactly; missing terms
are zero. The checker certifies A >= threshold I. It bounds dimension
to 4, degrees to 6, depth to 6, cell visits to 256, and input bytes
to the scalar checker's 64 KiB. A larger or unresolved input is not
accepted. Only CERTIFIED exits 0. COUNTEREXAMPLE includes a rational
point, vector and strictly negative shifted quadratic; INCONCLUSIVE
exits 1 and malformed input exits 2.

## Relevance and limits

This extends scalar positivity to coupled local matrix inequalities,
which cannot in general be verified by checking just the diagonal.
It is a candidate independent reference component for Appendix B local
coercivity checks once their precise data and normalization are obtained.
It does not establish that any actual B.39/B.40 inequality is of the
stated polynomial form, that the cell fields are complete, that
denominators are positive, or that the full certificate holds. General
complex Hermitian, interval and transcendental entries need additional
mapping and arithmetic proofs. No fleet job or full Lean build is needed.
