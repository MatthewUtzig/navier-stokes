# B.41 exterior-moment positive-index certificate

Status: conditional finite-dimensional certificate, not validation of an actual Appendix B certificate or proof of Navier–Stokes blow-up. Complements the rank and fixed-basis tests in B41_RANK_BOUND_GENERALIZATION_20261205.md and B41_LIFTED_SCHUR_MULTIPLIER_20261205.md.

## Theorem

Assume the normalized B.41 estimate H >= D-YY^T in Loewner order, with D=diag(d_i)>0, Y an n-by-m real matrix, and all entries enclosed in rational intervals. The required positive index is n-b, for an integer 0<=b<n. Put r=b+1 and choose rational 0<tau<=1. For each pair of r-element row and column sets I,J, let L_IJ,U_IJ enclose det(Y_IJ) throughout the interval box. Set

    E = sum_(I,J) max(L_IJ^2,U_IJ^2) / prod_(i in I) d_i.

If r>m the sum is zero. If E<tau^r, then H has positive index at least n-b. More strongly, for each actual Y there exists a subspace of dimension n-b on which x^T H x > (1-tau) x^T D x for all nonzero x. The subspace may depend on Y; this is not a common trial-basis or state-terminal margin certificate.

Proof: write A=D^(-1/2)Y and let lambda_1>=...>=lambda_n>=0 be the eigenvalues of AA^T. The r-th elementary symmetric function is the sum of all r-by-r principal minors of AA^T, by the characteristic polynomial. Cauchy-Binet identifies that sum with sum_(I,J) det(A_IJ)^2, bounded by E. Since it contains the nonnegative term lambda_1...lambda_r >= lambda_r^r, we have lambda_r<tau. On the orthogonal complement of the top b eigenvectors, I-AA^T is strictly greater than (1-tau)I in quadratic-form order. Pull back by D^(1/2) and use H>=D-YY^T. This yields the desired dimension and strict margin. No numerical square root or eigenvalue computation is used in the checker.

The interval determinant uses signed subset dynamic programming: when appending column j after a set S of previously selected columns, the permutation sign changes by (-1)^(number of elements of S greater than j). Ordinary interval addition and multiplication enclose all permutation terms by induction; dependency overestimation is allowed. At point intervals it gives the exact determinant. The outer sum is exact rational arithmetic. Failure is inconclusive, not a counterexample.

## Strict example and limitations

D=I_2, Y=diag(3,t), t in [1/5,1/4], b=1. Y always has full rank and its Gram trace exceeds 2, so rank<=b and the trace<2 counting test fail. E=9/16< (4/5)^2, so H has a positive direction with strict D-metric margin 1/5. At Y=diag(2,1/2) the exterior moment is exactly 1 and the strict test rejects, despite the actual second eigenvalue being below 1. Thus this sufficient test is not necessary, and cannot generally dominate a good fixed-basis certificate.

This checker caps dimensions, minor order, input rational bits, and estimated arithmetic work. It enumerates minors, not uncertainty-box vertices; it is useful for small rank budgets or small blocks, not a replacement for scalable actual B.41 verification. The input normalization, root contribution, all columns/multiplicities, and required dimension must be mapped from the actual B.39/B.40 data independently. No actual certificate data or Lean correspondence is supplied.

Run: python3 -B research/check_b41_exterior_moment.py

The exact regression covers strict boundary rejection, rank and weighted cases, 128 independent point determinant comparisons, and 1024 interval-vertex comparisons. No worker dispatch or production admission change is involved.
