# Signed residual-square Neumann certificate

Date: 2026-12-05. Classification: exact finite-dimensional conditional lemma
and opt-in regression checker. No Appendix B numerical artifact or profile
existence theorem has been independently verified by this result.

## Cancellation-preserving extension

For each square real V in a certified interval box, fix a rational matrix B.
Take either R=I-VB (right) or R=I-BV (left). Enclose the signed matrix P=R^2
by interval products and sums before taking entrywise absolute values. For
a repeated diagonal factor R_ii^2, use the exact scalar interval square.
Let M>=0 majorize |P| entrywise. It suffices to find rational w>0 with Mw<w.

With D=diag(w), q=max_i (Mw)_i/w_i<1, so the weighted infinity norm of P
is at most q. The Neumann series for I-P converges, and
|(I-P)^(-1)| <= (I-M)^(-1) entrywise. Since
(I-R)(I+R)=I-P, invertibility of I-P implies invertibility of I-R,
and thus of V and B. In particular

    V^(-1) = B(I+R)(I-P)^(-1)  (right residual),
    V^(-1) = (I-P)^(-1)(I+R)B  (left residual).

Enclose the signed numerator B(I+R) or (I+R)B by interval multiplication;
let H be its entrywise absolute upper bound. The two exact formulas give
the respective entrywise majorants H(I-M)^(-1) and (I-M)^(-1)H.

For a nonnegative vector b set d=w-Mw>0, alpha=max_i b_i/d_i,
x_0=alpha*w, and x_(j+1)=b+Mx_j. Then x_0>=b+Mx_0, and monotonicity
gives x_j>=b+Mx_j>=0 for every j. Multiplication by the nonnegative
inverse (I-M)^(-1) proves x_j >= (I-M)^(-1)b. For the right case choose
b=1 and bound the ordinary inverse infinity norm by max_i(H x_j)_i;
for the left choose b=H 1 and bound by max_i(x_j)_i.

The opt-in checker uses two supersolution refinements, both orientations,
all-ones and supplied positive weights, and retains the successful baseline
first-power bound if tighter. Interval dependency can widen the enclosure
but cannot make a sound bound underestimate the true absolute value.

## Strict improvement example

Take V=[[0,-1],[1,2]] and B=I. Then R=[[1,1],[-1,-1]], R^2=0.
The ordinary residual infinity norm is 2, and for every positive weight
vector (w1,w2), max((w1+w2)/w1,(w1+w2)/w2)>=2. Neither first-power
orientation can certify this point. The new squared test certifies q=0
and returns the exact inverse infinity norm 3.

The checker also tests a box of radius 1/100 around V, all 81 exact rational
corner/midpoint combinations, singular points and strict q=1 rejection,
interval squares crossing zero, malformed weights and baseline retention.
These finite samples are regression tests; uniform certification follows
from the interval proof above, not from the samples.

## Limits and reproduction

Run from the fork root:
    python3 -B research/check_neumann_signed_square.py --self-test

This is an independent opt-in extension of the existing interval Neumann
v1 input format, not a modification of the accepted production pack.
The base parser is reused; the checker does not verify how the interval box
was obtained, evidence hashes, any required paper theorem correspondence,
nor a true numerical blow-up certificate. Failure is inconclusive.
The arithmetic cost is cubic in the bounded matrix dimension; no numerical
optimization, floating point, or distributed worker execution is needed.

## Follow-up: exact entrywise hull of the squared residual

The original independent-product enclosure can be sharpened without any
extra matrix products. For i != j, group the shared variable R_ij:

    (R^2)_ij = R_ij (R_ii + R_jj) + sum_(k != i,j) R_ik R_kj.

For i=j, use

    (R^2)_ii = R_ii^2 + sum_(k != i) R_ik R_ki.

For each fixed output entry the displayed groups involve disjoint sets of
independent input entries. Each group has an exact interval range: ordinary
interval sum and product for distinct factors, scalar square for repeated
factors. Since the groups are independent, their ranges add exactly.
Therefore these formulas give the tight entrywise interval hull over the
independent residual-entry box. They need not be tight over the original
V-box, whose residual entries can be correlated, and simultaneous extrema
of different output entries need not be attainable.

Grouping is never worse than expanding the k=i and k=j products and
adding independent intervals, by interval inclusion. In the radius-1/100
nilpotent example, the absolute diagonal square bounds are 1/25 and
the off-diagonal bounds are 101/5000. The contraction drops from 2/25 to
301/5000. The previous 81 sample checks remain, and an additional 3x3
exact-rational test enumerates 1728 endpoint/diagonal-zero choices to
verify all nine predicted extrema. This improves the same certificate
without changing its hypotheses or adding fleet computation.
