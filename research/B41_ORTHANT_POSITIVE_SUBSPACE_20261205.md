# B.41 sign-orthant exact certificate for the symmetric projected interval box

Date: 2026-12-05. Conditional linear-algebra result. Parent:
B41_INTERVAL_POSITIVE_SUBSPACE_20261205.md (PR #487).
No actual upstream certificate, local B.39/B.40 estimate, formal theorem,
or PDE existence is verified.

## Exact criterion for the relaxation

Retain the hypotheses and notation of the parent: q(x) >= x^T D x -
||Y^T x||^2, rational trial basis K, G=K^T D K, and an entrywise
bound |Y^T K|<=R with R entrywise nonnegative. Set B=R^T R.

For each diagonal sign matrix S=diag(s_1,...,s_k), s_i in {-1,1},
define H_S=G-S B S.

**Theorem.** The following statements are equivalent:

1. z^T G z - |z|^T B |z| > 0 for every nonzero z in R^k.
2. H_S is strictly positive definite for every sign matrix S.
3. G - Z^T Z is strictly positive definite for every real matrix Z
   in the independent symmetric entrywise box |Z_ja|<=R_ja.

Consequently any of these conditions implies positivity of q on im K
with dimension k, for every admissible interval-valued Y, even if the
original intervals induce correlations in Y^T K.

Proof: for each z, sign(z) gives |z|=Sz, while for every other S,
z^T S B S z <= |z|^T B |z| since B is entrywise nonnegative.
This proves (1) iff (2). For any admissible Z,
||Zz||^2<=||R|z|||^2=|z|^T B |z|. Equality for that z is attained
by Z=R S with S=diag(sign(z)) (zero coordinates may take either sign).
Hence (1) iff (3). Since G=K^T D K, (1) implies K is injective;
apply the B.41 lower bound to x=Kz to obtain the positive-index
conclusion. QED.

The equivalence is for the enlarged symmetric projected box only,
not for the original Y uncertainty set: projection can correlate
entries and absolute-value bounds can enlarge asymmetric intervals.
Failure of an orthant check is inconclusive for the original q.

## Improvements over the weighted majorant

The parent uses rho_i=(Bw)_i/w_i and G-diag(rho) SPD.
Weighted Young proves diag(rho)-S B S PSD for every S; thus
the new orthant criterion accepts every certificate accepted by
the parent, with no requirement to select weights. It can accept
instances rejected by unit weights. It is not necessary for actual
B.41 positivity.

If G is diagonal, every H_S is congruent to G-B, so one exact
LDL test suffices, independent of k. For general G, build the
undirected graph on basis indices with edge i--j iff B_ij != 0,
i != j. Flipping all signs in any connected component leaves S B S
unchanged. With c components, only 2^(k-c) cases are required.
This count includes isolated vertices; it is one if B is diagonal.

The implementation caps the number of sign patterns (default 256).
A cap failure supplies no proof; use the cheaper weighted criterion,
change the rational trial subspace, or authorize a bounded larger
search. This avoids uncontrolled exponential work on X48.

Example illustrating why all-positive signs alone are insufficient:
G=[[2,1],[1,2]], R=[4/5,4/5]. G-B is SPD, but
G-diag(1,-1) B diag(1,-1) is not. An independent-box corner
Z=[4/5,-4/5] and z=(1,-1) give q_lower=-14/25.
The sign-orthant checker rejects.

## Reproducibility

    python3 -B research/test_b41_interval_positive_subspace.py
    python3 -B research/test_b41_orthant_subspace.py
    python3 -B research/check_b41_orthant_subspace.py

The minimum reported positive LDL pivot is an elimination receipt,
not a lower bound on the minimum eigenvalue. All arithmetic is exact.
The remaining work is upstream certificate mapping, actual rigorous
enclosures, and the complete local-to-global inequality.
