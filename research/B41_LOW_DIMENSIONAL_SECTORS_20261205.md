# B.41 exact scalar and planar sector certificates (2026-12-05)

Conditional finite-dimensional lemma. Extends
[B41_SIGN_PRODUCT_CORNERS_20261205.md](B41_SIGN_PRODUCT_CORNERS_20261205.md).
It does not establish the upstream numerical certificate or any PDE theorem.

For q(x)>=x^T D x-||Y^T x||^2, D positive diagonal, Y=C+Delta,
|Delta_ij|<=R_ij independently, fix a rational n-by-k matrix K.
Write k_i for row i of K and b_j=K^T C_j. For eta>=0 set
G=K^T D K-eta I. The exact worst-case lower-form margin is

    F(z)=z^T G z - sum_j (|b_j^T z|+sum_i R_ij |k_i z|)^2.

By the sign-product maximization lemma, strict F(z)>0 for all
z!=0 is equivalent to uniform strict positivity of the lower form
minus eta||z||^2 on the fixed basis over the independent box.
It is sufficient (not necessary) for the unknown actual q.

## k=1

F is homogeneous of degree two and even. A single scalar check
F(1)>0 is necessary and sufficient; no vertex enumeration.

## k=2

Partition the upper half-plane into closed sectors using the rays
orthogonal to each nonzero k_i and b_j, plus the two coordinate
axes. Each line gives one ray in [0,pi); append (-1,0).
Central symmetry F(-z)=F(z) handles the lower half-plane.
There are at most n+m+2 sectors, each of angular width <= pi/2.
Rational perpendicular vectors, positive rescaling and exact
cross-product comparisons suffice; no angles or floating arithmetic.

For adjacent boundary rays u,v, choose w=u+v in the interior.
Set s_i=sign(k_i w), t_j=sign(b_j^T w), with sign(0)=1.
Throughout that closed sector,

    F(z)=z^T H z,
    H=G-sum_j a_j a_j^T,
    a_j=t_j b_j+sum_i R_ij s_i k_i^T.

The signs remain valid on the boundary because any changing
linear form is zero there. Every sector vector is a*u+b*v
with a,b>=0. Let A=u^T H u, B=u^T H v, C=v^T H v.
Strict positivity on that sector except at zero is equivalent to

    A>0, C>0, and (B>=0 or B^2<A C).

Indeed, necessity of A,C follows from the rays. For B<0,
completing the square or testing a/b=-B/A proves the last
strict condition. This condition allows an indefinite H that
is positive on the cone; an SPD test on all R^2 would be stronger
than necessary. Zero boundary or interior margin is rejected.

Hence the exact full independent-box test has only O(n+m) sectors
in dimension two, with O(n*m) arithmetic per sector plus sorting.
This is polynomial in n,m in the rational-operation model,
rather than exponential in uncertain entries or row/column signs.
The implementation has a conservative work cap; bit complexity
and runtime still depend on rational input sizes.

## Validation

    python3 -B research/test_b41_low_dimensional_sectors.py

The tests compare against the exhaustive full-box oracle on
96 deterministic small rational problems including both accepts
and rejects. A dense 12-by-12 interval example on a rank-two
trial subspace is certified despite exceeding the compressed
vertex cap. Tests include strict scalar and cone boundaries,
a case positive on axes but negative inside a cone, dependent
bases, malformed inputs and degenerate uncertainty.

Scope: k<=2 only. A B.41 instance requiring higher positive
index needs a higher-dimensional certificate; no reduction of
that obligation is assumed. Certified actual input enclosures,
normalized local-to-global correspondence and the unforced
Navier-Stokes existence/breakdown chain remain unresolved.
