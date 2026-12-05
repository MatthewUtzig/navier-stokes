# B.41 robust positive-subspace certificate via a residual penalty

2026-12-05. Conditional finite-dimensional proof-audit result, extending
[B41_RANK_BOUND_GENERALIZATION_20261205.md](B41_RANK_BOUND_GENERALIZATION_20261205.md).
Not a verification of the unpublished certificate or a blow-up proof.

## Statement and proof

Let n=a+b>0. Suppose the global real symmetric quadratic form H satisfies
H >= D - Y Y^T in Loewner order, with D=diag(d_i), d_i>0. Here D
must be a certified lower bound on the aggregate positive pivot contribution;
a positive semidefinite root term may be dropped. Any penalty coefficients
must be included in Y (or bounded in the normalized inequality first).

Let Y=C+Delta with |Delta_ij|<=r_ij, and choose rational factors
U (n by k), V (k by m), k<=b. Put R_ij=|C_ij-(UV)_ij|+r_ij,
so |Y-UV|<=R entrywise. No rank condition on the unknown true Y is needed.

For any strictly positive rational vector w of length m, define
G=R^T D^{-1} R and rho=max_j (Gw)_j/w_j (rho=0 if m=0).
If rho<1, H has a positive subspace of dimension at least a;
on S=ker(U^T) one has x^T H x >= (1-rho) x^T D x.
In particular at least a eigenvalues of H are >=
(1-rho) min_i d_i, by the min-max principle.

Proof: dim S >= n-k >= a. For x in S, Y^T x=(Y-UV)^T x,
so its Euclidean norm is <= ||R^T |x|||_2. For real z of length m,
nonnegativity and symmetry of G, and
2|z_j z_l| <= z_j^2 w_l/w_j + z_l^2 w_j/w_l,
give z^T G z <= sum_j z_j^2 (Gw)_j/w_j <= rho ||z||_2^2.
Therefore ||D^{-1/2} R||_2^2 <= rho and
||R^T |x|||_2^2 <= rho x^T D x. Substitution gives the claim.
The same S works simultaneously for every Y in the given interval box
and every H satisfying the normalized inequality.

If r=0 and Y=UV exactly, rho=0: this recovers the earlier rank
argument. In contrast, small independent interval errors can make Y
full rank while leaving the new test valid. The condition is sufficient,
not necessary; failure of the test is not evidence of failure of H.

## Exact example and regression

Take n=3, a=2, b=1, D=I, C=diag(2,3/4,3/4),
U=(1,0,0)^T, V=(2,0,0), and r=diag(0,1/16,1/16).
Then R=diag(0,13/16,13/16). With w=(1,1,1), rho=169/256,
so H is positive on the fixed two-dimensional subspace x_1=0
with margin 87/256. All realizations of Y have rank three, and
the residual Frobenius bound is 169/128>1. Thus neither the exact rank
budget nor the simple trace sufficient condition certifies this example.

At rho=1 strict positivity is not implied: D=I_2, Y=diag(2,1),
U=e_1, V=(2,0) gives H=diag(-3,0) for H=D-YY^T.
The test must reject equality.

## Reproducibility and scope

Run from the research directory:

    python3 -B check_b41_robust_penalty.py

The standalone exact-rational checker evaluates Gw as
R^T (D^{-1}(Rw)) in O(nm) operations after constructing R; it does
not materialize the m-by-m Gram matrix. Factor construction costs
O(nmk) rational operations. The reference implementation is not an
interval-arithmetic replacement for B.39/B.40: it assumes sound input
radii, diagonal lower bounds, and the global Loewner inequality.
The test does not alter the current B.41 pack acceptance rules or
the Lean PassesPivotCount theorem. A separate semantic mapping,
formalization and concrete upstream certificate are still necessary.
