# B.41 exact interval-box vertex positivity (2026-12-05)

Status: conditional finite-dimensional lemma and bounded exact-rational
reference checker. Companion to B41_INTERVAL_POSITIVE_SUBSPACE_20261205.md
(PR #487). Does not validate the unpublished certificate or the PDE theorem.

Assume q(x) >= x^T D x - ||Y^T x||^2 on R^n, with certified positive
diagonal D, and each Y_ij in [l_ij,u_ij]. As in the earlier lemma, the
normalized B.41 lower bound, root term and multiplicities remain assumptions.
Choose a fixed rational n-by-k trial basis K, with k >= |A|. Let
G=K^T D K and H(Y)=G-(Y^T K)^T(Y^T K).

## Exact robust criterion on the box

For any fixed rational eta>=0, H(Y)-eta I is strictly positive definite
for every Y in the full independent interval box if and only if it is
strictly positive definite at all box vertices (each uncertain entry
chosen at an endpoint). This remains sufficient for any correlated subset
of the box. Degenerate intervals need only one endpoint.

Proof: write Y=sum_v lambda_v Y_v as a convex combination of vertices
(lambda_v>=0, sum_v lambda_v=1), using the product barycentric weights of
the independent intervals. For Z_v=Y_v^T K and Z=Y^T K,

    sum_v lambda_v Z_v^T Z_v - Z^T Z
      = sum_v lambda_v (Z_v-Z)^T (Z_v-Z) >= 0.

Thus H(Y)-eta I >= sum_v lambda_v (H(Y_v)-eta I), which is SPD whenever
all vertex matrices are SPD. Necessity follows since the vertices belong
to the box. With eta>=0 this implies q(Kz)>eta ||z||^2 for z!=0.
K must be injective (otherwise Kz=0 contradicts strict positivity).
Consequently the positive index of q is at least k. In particular this
satisfies the dimension step of B.41 under its normalized hypotheses.

For eta>0 one also obtains q(x)>eta ||x||^2/||K||_F^2 on im(K), since
||Kz||^2 <= ||K||_F^2 ||z||^2. A certified positive lower bound on the
k-th largest eigenvalue follows by min-max. This is not a statement that
a particular unknown full quadratic form fails when the test rejects.

## Strict improvement over entrywise absolute-value majorization

Take D=K=I_2 and midpoint columns (3/5,3/5), (3/5,-3/5), each entry with
radius 1/100. The exact box has 16 vertices. The center matrix C satisfies
C C^T=(18/25)I. For all perturbations E in the box, ||E||_2<=||E||_F<=1/50.
Since sqrt(18/25)<17/20, ||Y||_2<87/100, so H(Y)>(2431/10000)I.
The checker certifies eta=6/25 for all 16 vertices. Every realization is full rank by the reverse triangle inequality,
since ||Cz||=sqrt(18/25)||z||>||Ez|| for nonzero z. The previous absolute-value majorant has
R_ja=61/100 for every entry. Its B=R^T R has spectral radius
4*(61/100)^2=3721/2500>1, so no positive Young weights yield both
rho_a<1 with G=I. Thus the sign-preserving vertex criterion certifies
a box where that sufficient test cannot.

## Reference implementation and limitations

Enumerate only vertices of nondegenerate intervals. Each strict test is
an exact rational symmetric Schur elimination; reject zero/nonpositive
pivots. The reported minimum pivot is only a diagnostic, not an
eigenvalue bound. A caller must supply the needed dimension k and eta.
The verifier rejects an excessive vertex count or estimated arithmetic
work rather than starting an unbounded search. This is exponential in
the number of uncertain entries; it is a small-block reference oracle,
not a scalable full-certificate validator. Failure of a budget is
inconclusive; a nonpositive pivot means the strict fixed-K vertex test
failed, not that the actual q fails.

    python3 -B research/test_b41_box_vertex_positivity.py

The remaining obligation is to obtain certified B.39/B.40 inputs and
instantiate the B.41 normalized inequality from the actual certificate.
No Lean proof, external mapping, or blow-up conclusion is claimed.
