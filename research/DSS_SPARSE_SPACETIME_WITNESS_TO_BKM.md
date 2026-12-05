# Sparse spacetime distributional tracking implies BKM and finite Serrin-ray divergence

Date: 2026-12-05. Classification: conditional transfer lemma, not profile
existence or unforced blow-up. Extends DSS_LOCAL_PERIOD_ERROR_TO_BKM_TRANSFER.md,
DISTRIBUTIONAL_DSS_TRACKING_NO_NORM_BOUND.md and LOCAL_DSS_FULL_SERRIN_RAY_FROM_L2.md.

## 1. Setup and single-test criterion

Let u be a classical divergence-free solution on R^3 up to T<infinity, with
tau=T-t=e^{-s}, y=x/sqrt(tau), U(s,y)=sqrt(tau)u(t,x).
Take P>0, s0 sufficiently large, Q orthogonal, and disjoint intervals
I_n=(s0+nP,s0+(n+1)P). Define on C=(0,P) x R^3

    V_n(sigma,y)=Q^{-n} U(s0+nP+sigma,Q^n y).

For any real vector test psi in C_c^infty(C), put

    c_n = integral_C V_n dot curl_y psi,
    K = sup_sigma ||psi(sigma)||_{L^1_y}.

Assume psi is nonzero, so K>0. If sum_n |c_n|=infinity, then the
physical-time BKM integral is infinite. In fact, for every finite set F
of nonnegative integer block indices,

    integral_{union_{n in F} physical(I_n)} ||omega(t)||_infty dt
        >= (sum_{n in F} |c_n|)/K.                     (1)

Proof: Spatial integration by parts gives c_n = <curl_y V_n,psi>.
For orthogonal A, curl[A^T U(Ay)]=det(A) A^T curl U(Ay);
its magnitude and L^infty norm are invariant. Thus
|c_n| <= K integral_{I_n} ||curl U(s)||_infty ds.
Since omega=tau^{-1} curl U and dt=tau ds, summing over disjoint
blocks proves (1). No pointwise or uniform local norm of V_n-W is used.

## 2. Weak limits: sparse subsequences suffice

Suppose a reference profile W is a nonzero element of
L^1_loc((0,P);L^6(R^3)), divergence-free in distributions. There is a
compactly supported smooth vector test psi on C with a=<W,curl psi>>0
(after changing its sign if necessary). Indeed, if curl W=0 in
distributions on C, the spatial identity
Delta W=grad div W - curl curl W gives Delta_y W=0. Testing in time,
Fubini and a countable dense family of spatial tests give harmonic
components for almost every sigma. An entire harmonic L^6 function is
zero by the mean value property and Holder: its value at any point
is bounded by |B_r|^{-1/6}||W(sigma)||_6 -> 0 as r -> infinity.
This contradicts nontriviality on the cylinder.

If V_{n_j}->W in D'(C) for any infinite increasing subsequence n_j,
then c_{n_j}->a, so eventually c_{n_j}>=a/2. Equation (1) proves
BKM divergence even if the subsequence has zero density. No phase-slice
convergence, enstrophy cap, L^2 curl error, uniform L^1 velocity-error
bound, or quantified convergence rate is required. Relative periodicity
W(s+P,y)=QW(s,Q^{-1}y) supplies a natural reference for this untwisting
but is not itself necessary for the implication. A nonzero distributional
limit on a fixed finite cylinder with nonzero curl is enough, even without
global L^6. For an arbitrary harmonic local limit the conclusion about
curl need not hold; global L^6 is used only to rule out that case.

More quantitatively, if a>=a0>0 and |c_n-a|<=d_n with d_n>=0,
then |c_n| >= (a0-d_n)_+, and (1) yields

    BKM mass over F >= sum_{n in F} (a0-d_n)_+ / K.      (2)

Thus divergent cumulative positive witness budgets suffice, with no
eventual uniform error bound. If d_n tends to zero along a sparse
subsequence, each sufficiently late selected block pays a fixed amount.
No claim of linear growth in all blocks follows from sparse tracking.

Conversely finite physical BKM mass implies c_n->0 for every psi and
every choice of Q; every distributional cluster point of V_n is curl-free.
If such a limit is divergence-free and belongs to the above L^1_loc L^6
class, it vanishes. In fact sum |c_n| is finite for each fixed psi.

## 3. Entire finite critical velocity and vorticity mixed-norm rays

For p>3 (including infinity), q=2/(1-3/p), p' and q' conjugate exponents,
let L=||curl psi||_{L^{q'}_sigma L^{p'}_y}. The witness a>0 implies L>0.
Mixed Holder, invariance of the ball under Q, and exact critical scaling give

    integral_{physical(I_n)}
        ||u(t)||_{L^p(B_{R sqrt(tau)})}^q dt
      = integral_{I_n} ||U(s)||_{L^p(B_R)}^q ds
      >= (|c_n|/L)^q,

where B_R contains the spatial support of psi. Indeed the physical
velocity norm scales as tau^{-(1-3/p)/2}, and dt=tau ds.
If V_{n_j}->W as above, the sum over selected blocks diverges
for each finite q. This proves every finite critical velocity Serrin pair,
including L^2_t L^infty_x. On the finite physical interval it also
implies divergence of larger time exponents for the same spatial p
by Holder. The endpoint p=3,q=infinity has only a positive lower bound,
not a divergence conclusion.

Similarly for p>3/2 (including infinity) and q=2/(2-3/p), use
L_omega=||psi||_{L^{q'} L^{p'}}; the vorticity scales as tau^{-1},
so the same bound holds with omega and L_omega, with q=1,p=infinity
giving (1). The endpoint p=3/2,q=infinity is not claimed.
For quantitative nonuniform deficits, divergence of
sum_n (a0-d_n)_+^q suffices for the corresponding ray, rather than
merely the first-power sum. A constant positive subsequence supplies
all finite q simultaneously.

## 4. Scope and verification

The proof is kinematic and uses neither the nonlinear PDE nor forcing
to derive tracking. For the usual smooth Sobolev-class unforced NS
solution from admissible initial data, infinite BKM mass precludes
smooth bounded-Sobolev continuation through T. The exact unforced
solution, data class, profile construction/certificate and actual
distributional subsequence are still to be established. This transfer
does not certify the Alpoge--Buckmaster numerical input or prove blow-up.

The next dynamical task is to produce just one nonvanishing compact
solenoidal test correlation on infinitely many disjoint similarity-time
blocks, rather than prove full strong tracking. An actual PDE argument
must supply the witness and the error receipts; the following rational
checker only checks finite arithmetic and scaling identities.

Run: python3 -B research/check_dss_sparse_spacetime_witness.py
