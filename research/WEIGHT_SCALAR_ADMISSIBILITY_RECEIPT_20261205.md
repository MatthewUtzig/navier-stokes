# Scalar admissibility, decay and finite-mode frame ratio receipts

**Dependencies:** #503 physical derivative bounds, #522 complete normalized
weight bundle, #484/#488/#499 scalar verification; formal predicates in
lean/ExtendedCoerciveChallenge.lean and lean/CoerciveChallenge.lean,
upstream ad53419de079eb8f95f60313473374624a348546.

This is a reference-only constructive specialization of the scalar/finite
mode obligations of IsAdmissibleWeak. It is NOT the entire predicate.

## 1. Rational auxiliary bounds

With t=r/(r+L), W=(1-t)^d P(t,eta), the physical receipt gives
|P|<=M and |grad W| <= K(1-t)^(d+1), d=1 for epsilon, 2 for mu.
Take K to be a rational upper bound on the square-root coefficient from
#503. The checker rounds upward with integer isqrt at denominator 2^16;
K^2 >= the exact input rational and the excess is less than 2^-16.

The same pointwise gradient bound holds at differentiable interface points:
integrate the nearby a.e. gradient bound on short generic line segments,
take continuity limits, then use differentiability. If differentiability
fails, Lean fderiv is the zero map, so wtGrad remains bounded there.
At the origin global Lipschitz gives the t=0 estimate. Thus the following
are valid for every physical point, not just almost everywhere:

    epsSup = sum_e M_e,
    epsGradSup = sum_e K_e,
    B_eps = max_e L M_e,
    B_mu = max_mu max(M_mu, L^2 M_mu, (4/27) L K_mu).

Indeed r W_e <= L M_e t; r^2 W_mu <= L^2 M_mu t^2; and
r wtGrad_mu <= L K_mu t(1-t)^2 <= (4/27)L K_mu, with the sharp
one-variable maximum at t=1/3. These establish eps_sum_le,
eps_grad_sum_le, eps_decay and mu_decay for the normalized fields.
Nonnegativity and Lipschitz are supplied by the preceding validators.

For constant-core fields d=0, #503 gives |grad W|<=G(1-t),
||Hess W||<=H(1-t)^2. With G rounded upward rationally, take

    B_D = max_classes max(M, L G, L^2 H),
    B_Z = max_classes max(M, A G, A^2 H), A=max(1,L).

This covers convD_decay and convZ_decay through derivative order two,
since r(1-t)=Lt<=L and (1+r)(1-t)=1-t+Lt<=A.
The fields are C2 by #503; all scalar chart functions are axisymmetric
since they depend only on r and eta. Positive step fields are Borel
measurable and axisymmetric by finite cell selection and composition,
and stay positive because 1-t>0 for every finite physical point even
for signed integer decay. At y=0 use the total Lean heightRatio value 0.
Class-even and individual nonnegativity/positive step predicates follow
from #522. Empty auxiliary types have zero aggregate bounds.

## 2. Exact one-sided frequencies and mirror frames

For period P0>0 rational and normalized rational frames f_beta, define
the actual real frame as a_beta=(2*pi/P0) f_beta. This is a deliberate
restricted parameterization of CoerciveChallenge.frameFreq, giving

    frameFreq(P0,a_beta,(n,k))=(2*pi/P0)(n+f_beta*k).

The sign is exactly the sign of a rational. On each supplied finite mode
set require n+f_beta*k>0. A rational lower frequency is
(6/P0)(n+f_beta*k), using pi>3. Its finite minimum is a strictly positive
witness for eps_oneSided or mu_oneSided; empty sets are vacuous with
witness 1. Reflection flips the second label and changes f_beta's sign,
which preserves the frequency. The checker requires frame mirror sign
equality under the already verified finite permutations.

This does not prove uniform frame relations over the full upstream
parameter family q. It checks the specified period and frames only.

## 3. Mu ratio from exact overlap aggregation

For a label iota let J(iota) contain precisely the mu pieces whose mode
sets contain iota or -iota. This equals the support of absolute sgn
in the Lean definition. Write w_j>=0, omega_j=|frameFreq_j|>0. Then

    (sum_J w_j)^2 <= (sum_J w_j/omega_j) (sum_J omega_j w_j)

by Cauchy-Schwarz, using sqrt(w_j/omega_j) and sqrt(w_j omega_j).
Since w_j<=M_j and omega_j>=lower_j=(6/P0)|n+f_j*k|,

    ratio = max_iota sum_{j in J(iota)} M_j/lower_j

is a nonnegative rational sufficient bound for mu_ratio. Only the finite
union of mode sets and their negatives matters; outside it both sums
vanish. The algorithm aggregates the exact per-label contributions,
counting each piece once even if a label is encountered from both signs.
This is sharper than using a single global minimum frequency and sum of
all piece weight bounds; only simultaneously active pieces contribute.

## 4. Reproduction and evidence boundary

    python3 -B research/weight_admissibility_receipt.py input.json
    python3 -B -m unittest discover -s research -p test_weight_admissibility_receipt.py -v

Schema: navier_stokes.weight_admissibility_receipt.v1; keys bundle
(#522 normalized bundle), period (canonical positive rational string),
eps_frames, mu_frames (normalized rational frame arrays). All dependent
validators are run on the supplied data. Results include rational
epsSup/epsGradSup, decay bounds, frequency lower bounds and mu ratio.

Not covered: actual certificate provenance and counts, parameter-wide
piece/frame/speed mapping, harmonic expansion and amplitudes of W,
speed/vorticity enclosures, conv_le and shareHat, w0/weight hypotheses,
full coercivity or profile existence. These are distinct proof gates.
No Lean proof term was constructed; the report explicitly denies
full_IsAdmissibleWeak_verified and full_certificate_verified.
