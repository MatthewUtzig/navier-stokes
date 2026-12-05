# B.41 univariate rank-event sign counts without root isolation (2026-12-05)

Classification: conditional finite-dimensional algorithm and bounded exact
rational reference checker. Extends PR #627 (merge
5ed2d51df25b3bd415712696538054a896e9b52f). No authentic Appendix B
certificate, Lean replay or unforced PDE blow-up verified.

## Only endpoints and rank events are required

Keep PR #627's notation: symmetric polynomial C(t), c_i characteristic
coefficients, r the largest index with c_r not identically zero, and
P the square-free monic part of c_r. On every component of {P!=0},
rank and positive index are constant. Positive index is lower
semicontinuous: each strictly positive eigenvalue persists locally.
Hence if both interval endpoints and every interior root of P have
positive index at least k, every open rank cell also has index >=k.
Indeed its closure contains a checked endpoint or rank event, and
positivity there persists into the cell, where the index is constant.
This is necessary as well as sufficient, and eliminates open-cell
sampling. It is essential to check strict index at rank events.

## Exact Tarski query

For square-free P, rational polynomial q, and rational l<h, define

    TaQ(q;P) = sum_{alpha in (l,h), P(alpha)=0} sign(q(alpha)).

Reduce R=P' q modulo P. If R=0 the query is zero. Otherwise cancel
g=gcd(P,R), A=P/g, B=R/g. Then A,B are coprime and deg B<deg A.
Build their negative-remainder Euclidean sequence (positive rescaling
of terms is allowed). At an interior zero of a noninitial sequence
term, the adjacent terms have opposite signs by the remainder relation,
so the sign variation does not jump. At a simple root alpha of A,
the change from left variation to right variation equals
sign(B(alpha)/A'(alpha))=sign(q(alpha)). Roots canceled by g have
q(alpha)=0 and contribute nothing. Consequently the difference of
variations at l+ and h- equals the exact Tarski query. One-sided
polynomial signs are obtained by the first nonzero Taylor derivative,
so endpoint roots are excluded correctly. No approximation or root
separation is needed.

## Recover every coefficient sign class

Reduce each characteristic coefficient modulo P. Constant remainders
have fixed signs. Proportional nonconstant remainders share a sign slot
with the appropriate sign multiplier. Let q_1,...,q_m be the distinct
normalized nonconstant remainders. For e in {0,1,2}^m compute the
Tarski query of product q_j^e_j, using modular polynomial multiplication.
Use 0^0=1 for the exponent-zero slot. If T_0,T_1,T_2 are the three
moments along one sign axis, the inverse transform is

    N_- = (T_2-T_1)/2,
    N_0 = T_0-T_2,
    N_+ = (T_2+T_1)/2.

Applying this tensor transform along every axis gives exact counts of
each simultaneous sign pattern at distinct real roots in (l,h).
This follows directly by writing the moment equations for signs
-1,0,+1; the other axes merely multiply the same signed weights.
All final counts are nonnegative integers and sum to the Sturm root
count of P. At each nonempty class compute the positive index by
Descartes sign variation (exact for a real-rooted characteristic
polynomial, as proved in PR #627). Reject any class with index<k.
At most 3^(r-1) queries are needed since c_0 is constant, c_r
vanishes on events and all later coefficients are identically zero.
The implementation caches repeated normalized query polynomials.

A negative result can give a rational failing endpoint or a sign class
with a strictly positive number of algebraic event roots. The latter
is an exact existential witness (P, interval, coefficient signs,
count, index), not an isolating interval for one specified root.
The earlier isolation checker can independently isolate a witness
when its own resource budgets allow. Neither failure type refutes H.

## Strict resource separation on a genuine Gram family

Take D=I_3, tau=1, b=2, epsilon=2^-110, t in [0,1], and

    Y(t)=diag(0,t+2/3,t+2/3-epsilon).

The first direction is always strictly positive. Rank events are at
1/3 and 1/3+epsilon, both non-dyadic. They remain in the same dyadic
cell through the previous checker's depth limit of 96. The old bounded
root isolation raises OverflowError; the sign-count algorithm certifies
the required index without isolating them. This is a separation between
the capped reference algorithms, not between their underlying theorems.
The isolated irrational equality Gram example of PR #627 is still
rejected exactly, with one failing event root in its sign class.

## Validation and limits

    python3 -B research/check_b41_tarski_rank_sign_classes.py

X48 scratch: 60 independent direct sign-distribution comparisons on
explicitly factored rational polynomials, 120 random affine-matrix
comparisons with the previous isolation oracle (39 accepted, 81 declined),
98 distinct random Tarski queries. Explicit tests cover endpoint exclusion,
common-factor cancellation, repeated roots, permanent kernel, close-root
separation, isolated irrational failure and repaired strict margin.
Reference caps: n<=5, entry degree<=4, affine columns<=8, at most 81
queries, inherited degree and rational bit caps. Modular multiplication
avoids doubled polynomial degrees. Bit growth can still exceed caps;
such exceptions are inconclusive. No performance superiority is claimed
for well-separated roots, and no Zig/ARM64 port was made.

The original normalized H>=D-YY^T hypothesis, real B.39/B.40 data,
certificate provenance, terminal gauge, formal theorem and full PDE
reconstruction remain external. No live Moana or X24 worker dispatch.
