# B.41 adaptive-cover quantitative margin and box expansion (2026-12-05)

Conditional finite-dimensional exact-rational result. Extends PR #585
(B41_ADAPTIVE_INDEX_COVER_20261205.md) and the basis-free terminal metric.
No actual upstream certificate or Navier-Stokes blow-up is verified.

## 1. Exact spectral floor from an accepted leaf

Keep the hypotheses H(Y)>=D-YY^T, D positive diagonal, and a verified
complete cover of the Y entry box for C(Y)=tau D-YY^T (0<tau<=1).
Each leaf has a rational Loewner lower matrix L with at least k=n-b>0
strictly positive eigenvalues. Let A=D^-1 L, similar to the real
symmetric D^-1/2 L D^-1/2. Its rank r equals rank(L). Choose q>0 as
the common denominator of the entries of A and put B=||q A||_inf.
The integer matrix q A has real eigenvalues, with r nonzero ones,
each of absolute value at most B. Its characteristic polynomial is
monic integral. The product of the r nonzero eigenvalues is, up to
sign, a nonzero integer coefficient, so has modulus at least one.
It follows that every nonzero eigenvalue of A has modulus at least
1/(q B^(r-1)). Here B>=1 as r>0. Zero directions need not be excluded.

Thus eta_L=1/(2 q B^(r-1)) is a positive normalized strict margin:
L-eta_L D still has at least k positive eigenvalues. Take the minimum
over all leaves. This is an explicit rational proof, not a numerical
eigenvalue calculation. A tighter rational eta can be certified by
exact inertia of every L-eta D, using bisection with an upper bound
min_L ||D^-1 L||_inf. Positive-index acceptance is monotone in eta.
An equality eigenvalue at the threshold is not counted as positive.
The bounded implementation may return zero if resource caps prevent
verification; zero is inconclusive, not a counterexample.

For each Y, use its covering leaf to conclude that H(Y)>(1-tau+eta)D
on some k-dimensional subspace, with strictness for nonzero vectors.
Under the separately verified state and gauge hypotheses of
B41_BASIS_FREE_TERMINAL_METRIC_20261205.md, the same proof yields
Q(v)>(1-tau+eta) z0(v)^T M z0(v) for nonzero retained state, where
M=(J D_R^-1 J^T)^-1 on the reduced gauge-free coordinates; apply this
result to those coordinates with D=D_R. Neither gauge independence
nor the actual state inequality is established by the margin checker.

## 2. Certificate reuse under entry-box expansion

For each Y'_ij in the old interval [l_ij,u_ij] widened on both sides
by e_ij>=0, clamp Y' entrywise to an admissible old Y. Then Y'=Y+E
with |E_ij|<=e_ij. Put a_ij=max(|l_ij|,|u_ij|). The Gram difference
Y'Y'^T-YY^T=Y E^T+E Y^T+E E^T has entry absolute upper bound
R_ij=sum_l(a_il e_jl+e_il a_jl+e_il e_jl). R is symmetric and
entrywise nonnegative. Its row sums give a diagonal Loewner bound by
the same weighted Young argument as PR #585. In particular
    epsilon=max_i (sum_j R_ij)/d_i
implies -epsilon D <= Y'Y'^T-YY^T <= epsilon D.
If H'(Y')>=D-Y'Y'^T, the old positive subspace for its clamped Y
has H'(Y')>(1-tau+eta-epsilon)D there for every nonzero vector.
For positive residual margin this certifies the required index on
the entire expanded box. No new subdivision or assumed common basis.
The expansion and normalization provenance remain external assumptions.

## 3. Synthetic separation and validation

The rotating-line example of PR #585 yields the exact floor 1/2560;
12 bisection refinements certify eta=712207/10485760. Widening every
entry by 1/1000 gives epsilon=3627/500000 by the exact row-sum formula.
The residual exact margin is 1987947803/32768000000.

    python3 -B research/test_b41_adaptive_cover_margin.py

Seven model-side tests pass, including 180 random known-inertia
congruences, threshold equality, singular directions, incomplete
cover and invalid expansion rejection, and 16 exact expanded-box
vertex checks. Vertex checks are regressions; the Loewner proof
covers the full widened box. The code inherits the dimension, search
and rational bit limits of PR #585, caps refinement at 32 steps, and
does not schedule workers or run native code. The actual Appendix B
data, normalization, Lean correspondence and PDE proof remain open.
