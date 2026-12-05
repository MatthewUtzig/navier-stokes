# Weighted time-cell BKM witness certificates

Date: 2026-12-05. Classification: conditional mathematical reduction and
exact rational scalar checker, NOT a construction of an unforced PDE
trajectory or a proof of finite-time blow-up. Extends
DSS_OVERLAPPING_BKM_WITNESS_BUDGET_20261205.md and
DSS_BKM_TWO_SIDED_INTERVAL_CERTIFICATES_20261205.md.

## 1. Preserve the time-dependent witness envelope

On one actual smooth unforced 3D Navier–Stokes trajectory up to T, put
tau=T-t, s=-log(tau/T), U(s,y)=sqrt(tau) u(t,x_*+sqrt(tau)y).
Let g(s)=||curl_y U(s)||_infinity. Then the physical BKM integral over
a corresponding interval is exactly the similarity-time integral of g.

Fix a finite partition 0<=t_0<t_1<...<t_n in similarity time and let
x_j=integral over cell j of g(s) ds, so x_j>=0. The same reasoning
works directly in physical time with g=||curl_x u||_infinity.
All receipts must refer to the SAME trajectory, domain and clock.

For each compactly supported spacetime vector witness phi_i, assume an
independent rigorous enclosure L_i <= J_i <= H_i, where
J_i=integral U dot curl_y phi_i dy ds. Suppose the certified bound
||phi_i(s)||_1 <= A_ij holds almost everywhere in cell j, with A_ij>=0,
and the witness is supported in the union of the cells.
Spatial integration by parts and Holder give

    l_i := max(0,L_i,-H_i) <= |J_i| <= sum_j A_ij x_j.

The usual interval method replaces A_ij by one maximum on the entire
support, losing all information about variation of the envelope. Retain
the full nonnegative matrix A instead. Independently certified weighted
upper receipts Bx<=u, B>=0, u>=0, may also be included. A test pairing
does NOT automatically generate any upper receipt on g.

## 2. The exact scalar dual theorem

Given Ax>=l, Bx<=u and x>=0, select nonnegative rational multipliers
lambda, mu such that every coordinate of A^T lambda-B^T mu is <=1.
Then

    integral from t_0 to t_n of g >=
    max(0, lambda^T l - mu^T u).

Proof: multiply and sum the lower inequalities by lambda and the upper
inequalities by -mu. This bounds the objective by
(A^T lambda-B^T mu)^T x <= 1^T x because each x_j>=0.

If every coordinate instead is <=0 and lambda^T l-mu^T u>0, the
receipts are inconsistent. The same calculation would imply 0>0.
This is a contradiction among the stated receipt assumptions, not by
itself a disproof of the PDE or a proof of regularity.

The sharpest scalar lower bound is the finite linear program

    minimize 1^T x, subject to Ax>=l, Bx<=u, x>=0.

If feasible, its minimum is attained: restrict to the compact set
1^T x <= the objective of any feasible x. Every nonnegative feasible
x is realized in the abstract scalar model by the density x_j/(t_j-t_{j-1})
on cell j, zero outside. Finite-dimensional LP strong duality identifies
the minimum with the maximum dual objective above. For rational data,
rational optimal primal and dual solutions exist (standard rational LP
theory). Thus a feasible primal x and a dual of identical objective
provide an entirely exact optimality certificate, without trusting an LP
solver. Infeasibility has the displayed Farkas certificate. These claims
concern abstract scalar densities, not realizable PDE vorticities.

For interval indicator matrices this recovers the scalar optimum of the
previous interval graph theorem. General weighted rows need not have
the interval structure; the dual multipliers may be fractional.

## 3. Strict improvement on overlapping witnesses

Take two cells and lower receipts

    x_1 + x_2/4 >= 1,
    x_1/4 + x_2 >= 1.

The uniform envelope replacement gives two copies of x_1+x_2>=1,
hence only 1. Using lambda=(4/5,4/5), mu empty, gives coordinate loads
(1,1) and lower bound 8/5. The primal x=(4/5,4/5) attains it exactly.
This is a 60% improvement in this abstract example, independent of the
cell lengths. Repeating such certified disjoint blocks indefinitely,
with uniformly positive total dual objectives, forces the physical BKM
integral to diverge. By the standard continuation criterion, subject to
its classical-solution and data hypotheses, there is no smooth
continuation through T. A finite list of finite lower receipts does not
prove divergence.

More generally, on the same cells with weights (1,a) and (b,1),
0<=a,b<1, and common mass 1, the sharp optimum is
(2-a-b)/(1-ab). Primal x=((1-a)/(1-ab),(1-b)/(1-ab)) and dual
lambda=((1-b)/(1-ab),(1-a)/(1-ab)) are nonnegative and meet at the
same objective. For strictly positive a,b tending to zero, the bound
approaches 2 while the uniform-envelope bound remains 1. At a=b=0,
the supports can instead be split into disjoint cells. This is a family
of regression oracles, not evidence
that an actual trajectory supplies the proposed receipts.

## 4. Implementation and integration boundary

weighted_bkm_certificate.py checks exact rational scalar dual loads,
optional matching primal masses, and Farkas contradictions. It rejects
floating point, Boolean integers, malformed rational strings, negative
weights/multipliers, invalid partitions and dimensional mismatches.
Its size caps are deliberate for lightweight verification; it is not a
general-purpose LP solver. Run from research/:

    python3 -B -m unittest -v test_weighted_bkm_certificate

The existing moana_ns_bkm_receipts.py adapter binds constant interval
receipts to one physical trajectory and clock. Weighted receipts need
an analogous authenticated envelope schema with per-cell proof hashes
before this checker can be used as an admission or result gate. Do not
treat an arbitrary JSON envelope as verified. No runtime deployment,
worker admission, certificate replay or exact profile existence is
claimed here. The remaining mathematical obligation is to instantiate
divergent sound receipts on one actual smooth-data, unforced trajectory.
