# B.41 interval-robust positive-subspace certificate (2026-12-05)

Status: exact conditional linear-algebra lemma with standalone rational checker.
Extends B41_RANK_BOUND_GENERALIZATION_20261205.md. This does not verify
the unpublished upstream certificate, the local B.39/B.40 inequalities,
or any Navier–Stokes blow-up theorem.

## Problem

Assume the local-to-global B.41 quadratic estimate has already been proved,
and the root-front contribution is nonnegative, so the global symmetric
quadratic form q on R^n obeys

    q(x) >= x^T D x - ||Y^T x||_2^2,

where n=|A|+|B|, D=diag(d_i) with d_i>0 (certified pivot slack lower
bounds), and each entry of the n-by-m realified column matrix Y is
enclosed in a closed rational interval [l_ij,u_ij]. All actual columns,
including multiplicities and real and imaginary parts, must be covered.
The preceding reduction is an assumption; its normalization, including
any column-penalty coefficients, must be established independently.

The exact-rank test rank(Y)<=|B| gives dim ker(Y^T)>=|A|, but a rank
computed at interval midpoints need not persist. We can instead certify
a positive subspace even when rank(Y)>|B|.

## Robust sufficient test

Choose a rational n-by-k matrix K, k>=|A|, 1<=k<=n, and positive rational
weights w_a. For each column j and basis index a, bound the component
(Y^T K)_ja by interval arithmetic:

    L_ja = sum_i min(l_ij K_ia, u_ij K_ia)
    U_ja = sum_i max(l_ij K_ia, u_ij K_ia)
    R_ja = max(|L_ja|, |U_ja|).

This is valid even for correlated uncertain entries. Put G=K^T D K,
B=R^T R, and rho_a=(B w)_a/w_a. Compute

    H = G - diag(rho).

If H is positive definite then, uniformly for every admissible Y,
q is strictly positive on a k-dimensional subspace, namely im K.

Proof: write x=K z. Componentwise absolute values satisfy
|Y^T K z| <= R |z|. Because B is symmetric and entrywise nonnegative,
weighted Young's inequality

    2|z_a z_b| <= (w_b/w_a) z_a^2 + (w_a/w_b) z_b^2

gives |z|^T B |z| <= sum_a rho_a z_a^2. Therefore

    q(K z) >= z^T G z - |z|^T B |z| >= z^T H z.

If H is SPD, this is strictly positive for every nonzero z. In
particular K is injective: otherwise a nonzero z with K z=0 would
contradict the inequality (or G positive definite). Thus the positive
index of q is at least k>=|A| by the finite-dimensional min-max principle.
For a genuine B.41 application the required inequality and all global
hypotheses must be checked separately. QED.

## Exact verification and examples

Unpivoted symmetric Schur elimination of H with strictly positive
rational pivots proves H is SPD (equivalently a positive LDL^T
factorization). No floating-point eigenvalue or midpoint-rank claim is
needed. Failure is inconclusive, not a counterexample to positivity.

Example: n=2, |A|=|B|=1, D=I, K=(0,1)^T, Y=diag(1,t),
t in [1/3,1/2]. Every admissible Y has rank two, so the previous
rank condition fails. Here H=1-1/4=3/4>0, certifying the desired
one-dimensional positive subspace.

If exact rational Y has rank<=|B|, a rational basis K of its kernel
of dimension |A| yields R=0 and H=K^T D K SPD. Thus the sufficient
test recovers the exact-rank route in this setting. More generally,
the strict margin of the exact-kernel test persists for sufficiently
small interval widths about an exact rational Y by continuity, with
the same fixed K and weights. This is an existence observation;
actual widths and pivots must be verified.

Weights matter: D=diag(1,100), K=I, R=(3/5,6). Unit weights fail
the diagonal majorant test, but w=(1,1/10) gives
rho=(18/25,72) and H=diag(7/25,28), both positive.

Run the standalone checker and regression:
    python3 -B research/check_b41_interval_positive_subspace.py
    python3 -B research/test_b41_interval_positive_subspace.py

These checks cover synthetic exact rational instances, not the actual
Alpöge–Buckmaster data. No Lean theorem or external mapping is claimed.
The remaining obligation is to establish the local bound with the
correct upstream normalization, then supply the actual certified
intervals, slack lower bounds and a positive-subspace witness.
