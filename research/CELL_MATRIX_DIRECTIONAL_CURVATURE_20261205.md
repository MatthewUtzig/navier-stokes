# Directional matrix curvature certificate preserving null directions

Date: 2026-12-05. Conditional reference theorem, following PR #508.
No actual Appendix B data, formal theorem, or PDE blow-up is verified.

## Matrix upper curvature theorem

Let A be a symmetric C^2 matrix on R=[a,b] x [c,d]. Suppose constant
symmetric Hx,Hy (not necessarily PSD) satisfy A_xx <= Hx and A_yy <= Hy.
For any vector v the scalar chord argument of PR #508 applies with
v^T Hx v, even when that number is negative. Hence

    A(x,y) >= Lxy A(x,y) - alpha(x) Hx - beta(y) Hy,
    alpha(x)=(x-a)(b-x)/2, beta(y)=(y-c)(d-y)/2.

Let dx=(b-a)^2/8 and dy=(d-c)^2/8. The lower bound is >= lambda I
if, for each of the four actual corner matrices Q, the four matrices

    Q-lambda I-u Hx-v Hy, u in {0,dx}, v in {0,dy},

are PSD. Indeed each intermediate correction is a convex combination
of these four matrices, and bilinear interpolation combines the four
corners with nonnegative weights summing to one. There are at most
16 PSD tests per cell; Hx and Hy need not be definite. In particular,
simply subtracting dx Hx+dy Hy without the other endpoint checks
would not be sound for indefinite Hx or Hy.

## Rational matrix majorants for polynomial derivatives

For a symmetric rational C let D be diagonal with
D_rr=sum_s |C_rs|. Then -D <= C <= D by the elementary inequality
2|v_r v_s| <= v_r^2+v_s^2. Thus Cplus=(D+C)/2 and
Cminus=(D-C)/2 are PSD, and C=Cplus-Cminus.

For any scalar w in [l,u], irrespective of its sign,

    w C <= u Cplus - l Cminus
        = ((u+l) C+(u-l) D)/2.

For each derivative monomial on a nonnegative normalized rectangle,
take l,u as its values at the lower and upper corners. Multiply by
the nonnegative differentiation factor, sum the matrix majorants,
and use the preceding theorem. No floating point is required.
Constant derivative terms (l=u) are preserved exactly, including
their nullspace and all negative directions.

## Strict-margin completeness

The matrix upper bounds are uniformly bounded in the spectral norm
on all subrectangles by the sum of i(i-1)||D|| or j(j-1)||D||
over the respective polynomial terms. This follows from
||C||<=||D||, 0<=l<=u<=1 and the displayed midpoint-radius formula.
If A>= (lambda+mu)I, mu>0, then all 16 tests succeed at sufficiently
fine dyadic depth, since dx and dy shrink quadratically. In the
zero-margin case this certificate can be stronger than scalar
curvature: it need not charge curvature in a fixed null direction.
It is a sufficient condition, not an equivalence or a claim of
pointwise PSD for every failed test.

Example: A=I+((x-1/2)^2+1/16) J, where J is the 2x2 all-ones
matrix. A>=I, with a constant null direction of A-I. The scalar
curvature test cannot pay any positive isotropic margin; the
directional test verifies the entire root cell using Hx=2J, Hy=0.
The direction of J is retained exactly. An additional test uses
an indefinite Hx, so the four correction corners are essential.

## Reproduction

    python3 -B -m unittest discover -s research -p 'test_cell_matrix*curvature.py' -v
    python3 -B research/cell_matrix_directional_curvature.py input.json

Input is identical to PR #508 except schema
navier_stokes.cell_matrix_directional_curvature.v1. The same strict
resource caps apply; the checker returns a negative principal minor
only at an actual point. It otherwise returns CERTIFIED only after
all leaves pass, or INCONCLUSIVE. This is not a replay of unpublished
certificate data. Mapping, coverage and all other proof obligations
remain open.
