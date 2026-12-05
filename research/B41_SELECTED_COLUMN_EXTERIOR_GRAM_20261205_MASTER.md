# B.41 selected-column exterior-Gram bound (2026-12-05)
Evidence: conditional finite-dimensional theorem and synthetic exact-rational
reference regressions. No actual upstream numerical certificate, Lean replay,
or PDE blow-up theorem verified. Extends the exterior moment and quotient
methods (PR #559); the selected-column construction is separate from the
rational trial compression witness.

## Theorem
Assume H >= D-YY^T, D=diag(d_i)>0 exact, with rational entrywise interval
enclosures of the real n-by-m matrix Y. Let A=D^(-1/2)Y. Select an ordered
list J of b distinct columns, 0<=b<n, and let K be the complement.
If K is empty the rank bound is immediate. Otherwise put
g=det(A_J^T A_J). Suppose an exact rational lower bound g0>0 is known.
For k in K define v_k=a_j1 wedge ... wedge a_jb wedge a_k, and
M_kl=<v_k,v_l>. Let P project orthogonally onto span(A_J)^perp.

The mixed Gram determinant (or an orthonormal basis of span(A_J)) gives
M_kl=g a_k^T P a_l: subtract the components along the anchor columns
inside each wedge product; the remaining vectors are orthogonal to all
anchors. Thus M/g is the Gram matrix of the projected residual columns.
Its positive spectrum equals that of P A A^T P on range(P).
If lambda_max(M)<tau g for rational 0<tau<=1, then for nonzero z in
range(P), z^T(I-AA^T)z>(1-tau)||z||^2. Pull back via z=D^(1/2)x.
H >= D-YY^T yields an (n-b)-dimensional strict D-metric margin subspace.

## Exact interval receipt
For each b-row subset I, the squared A_J minor equals det(Y_IJ)^2 /
prod_{i in I}d_i. Sum lower square bounds for g0 by Cauchy-Binet.
For each (b+1)-row subset I and k in K enclose det(Y_{I,J+k}) with a
consistent anchor order. Mixed Cauchy-Binet yields
M_kl=sum_I det(Y_{I,J+k})det(Y_{I,J+l}) / prod_{i in I}d_i.
Use exact rational interval products and additions. For diagonal
entries use interval square bounds rather than independent products.
For any positive rational weights w_k a Gershgorin upper bound is
U=max_k(M_kk^upper + sum_{l != k} max(|M_kl^lower|,|M_kl^upper|)
w_l/w_k). This is ordinary Gershgorin on diag(w)^(-1) M diag(w),
similar to M, whose eigenvalues are real. Therefore U<tau g0
certifies the theorem. Zero anchor lower bound and equality reject.
An empty anchor uses g=1. All inputs are bounded; failure is inconclusive.

## Strict comparison
For D=I, Y=diag(1,4/5,4/5), b=1, tau=1, select column 0.
g=1 and M=diag(16/25,16/25), so U=16/25<1.
The previous exterior moment e2=1056/625 exceeds 1; even a perfect
leading-product lower bound L<=1 cannot pass e2<tau L, and
2e2=2112/625 exceeds e1=57/25. Thus all three quotient tests fail,
while the selected-column test succeeds. A residual trace-only test
also fails (32/25>1). This is a strict improvement on that example,
not universal dominance of existing certificates.

The positive subspace may vary with Y; this is not a common basis
or a state-terminal margin certificate. The actual B.39/B.40 root
normalization, interval provenance, budget, and mapping to B.41 remain
uninstantiated. Authentic upstream certificate bytes are still needed.
The verifier imports the existing bounded determinant routine.
Reproduce: python3 -B research/check_b41_selected_column_gram.py
Eight focused tests include strict comparison, weights, metric, singular
and equality rejection, rank, nonorthogonal anchors, malformed inputs,
and 128 exact vertex checks of an independently computed residual Gram.
Vertex regressions do not replace the full interval proof.
No dispatch, native build, policy change, or cross-instance transfer.
