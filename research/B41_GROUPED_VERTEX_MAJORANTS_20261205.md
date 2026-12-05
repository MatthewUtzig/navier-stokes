# B.41 grouped vertex majorants (2026-12-05)

Conditional mathematical improvement to PR #497, with a bounded exact
reference checker. No upstream certificate or unforced blow-up theorem
is verified here.

Assume the normalized inequality q(x)>=x^T D x-||Y^T x||^2 of PR #497,
and fix a rational n-by-k trial basis K. Split the m columns into
nonempty disjoint groups S_g covering every column exactly once.
Let Z_g=Y_{S_g}^T K and G=K^T D K. Supply rational symmetric k-by-k
majorants M_g. For every vertex v of the group's interval box, require

    M_g - Z_g(v)^T Z_g(v) >= 0   (positive semidefinite).

Require also G-sum_g M_g-eta I > 0 (strict positive definiteness),
where eta>=0 is rational. By the convex Gram identity in PR #497,
the first inequality holds throughout each group box, even when
different groups' uncertain entries are correlated. Summing gives

    q(Kz) >= z^T(G-sum_g M_g)z > eta ||z||^2    for z != 0.

Consequently K is injective and q has positive index at least k.
A caller must separately verify k>=|A| and the actual normalized B.41
lower bound, root term, slack and column coverage.

This trades completeness for scalable sufficient tests. If there are
u_g uncertain entries in group g, only sum_g 2^u_g group vertices are
required, rather than 2^(sum_g u_g) full vertices. A single group
recovers completeness in principle: if G-Z(v)^T Z(v)-eta I is SPD
at every full-box vertex, finitely many strict margins permit a
rational epsilon>0 and M=G-(eta+epsilon)I. Then M-Z(v)^T Z(v) is
PSD at every vertex and G-M-eta I=epsilon I. Such an M need not be
easy to discover, and a failed grouped test remains inconclusive.

## Concrete block example

Use D=K=I_8, with four independent 2-by-2 diagonal blocks, each having
the signed center C and uncertainty radius 1/100 from PR #497; all
off-block entries are identically zero. There are 16 uncertain entries
and 65,536 full vertices. Set M_g=(19/25)I on the group's two coordinates
and zero elsewhere. By the bound ||C+E||_2<87/100, each majorant is valid
since (87/100)^2<19/25. Then G-sum_g M_g=(6/25)I. The grouped checker
certifies eta=23/100 using only 64 group vertices. The exact full-box
oracle with its 4,096-vertex cap refuses this case before enumeration.

## Exact PSD verification

A symmetric rational Schur step with positive pivot preserves
semidefiniteness of the residual. A zero diagonal pivot in a PSD
matrix forces the entire corresponding row and column to be zero
(by the two-coordinate quadratic forms); a nonzero off-diagonal
entry at a zero pivot is therefore rejected. A negative pivot is
also rejected. This permits singular majorants, unlike a strict
positive-definiteness test. The final global matrix is tested with
strict positive pivots.

The bounded reference implementation is not a production interval
solver. Its work cap counts arithmetic operations approximately, not
rational bit complexity. It does not search for M_g or certify the
concrete numerical certificate.

    python3 -B research/test_b41_grouped_vertex_majorants.py
