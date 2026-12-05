# Quadratic block radii boxes with independent contraction weights

Date: 2026-12-05. Classification: abstract a posteriori existence theorem
and exact-rational arithmetic checker. This is not the Alpoge--Buckmaster
certificate, an instantiated DSS profile or a Navier--Stokes blow-up proof.

## 1. Setting and operator obligations

Let X=product_{i=1}^m X_i be a finite product of real Banach spaces;
blocks may themselves be infinite dimensional. Let Y be a real Banach
space and F:X->Y have the exact quadratic expansion on the proposed box

    F(x0+h)=F(x0)+L h+Q(h,h),

where L:X->Y is bounded linear and Q:X x X->Y is bounded bilinear.
An appropriate pressure elimination, gauge fixing, time/space boundary
conditions and symmetry constraints must already be incorporated into X,
Y and F. For a profile PDE involving unbounded derivatives, this
assumption is about the chosen graph norms or preconditioned spaces;
it does not follow from the formal PDE alone.

Let A:Y->X be bounded linear and injective. For components/projections
P_i and inclusions J_j, require rigorous nonnegative numbers

    y_i >= ||P_i A F(x0)||,
    M_ij >= ||P_i (I_X-A L) J_j||,
    C_ijk >= ||P_i A Q(J_j .,J_k .)||.

The last norm is the bilinear norm in the selected block spaces. Q
need not be symmetric. No independence of the bounds is assumed.

The injectivity of A is essential to infer F=0 from AF=0. For instance,
it can be supplied by an independently established right-residual
bound ||I_Y-LA||<1: LA is invertible by Neumann, hence A is injective.
In finite square dimensions it also follows from invertibility of AL.
For general Banach spaces the latter alone does not imply injectivity
of A; an unchecked finite truncation cannot replace this hypothesis.

## 2. Invariance and contraction use different vectors

Let r_i>0 be rational enclosure radii and
B_r={h in X: ||h_i||<=r_i for every i}. Define

    S_i = y_i + sum_j M_ij r_j + sum_{j,k} C_ijk r_j r_k,
    D_ij(r)= M_ij + sum_k (C_ijk + C_ikj) r_k.

Suppose the certificate verifies

    S_i <= r_i                                 for every i,   (1)
    sum_j D_ij(r) w_j < w_i                     for every i,   (2)

for some strictly positive rational weights w_i, not necessarily r_i.
Then F has exactly one zero in x0+B_r.

Proof. The fixed-point map T(h)=h-A F(x0+h) equals
-AF(x0)+(I_X-AL)h-AQ(h,h). For h in B_r, the triangle inequality
bounds ||T_i(h)|| by S_i, so (1) gives invariance of the closed box.
For h,k in B_r,

    Q(h,h)-Q(k,k)=Q(h-k,h)+Q(k,h-k).

Consequently ||T_i(h)-T_i(k)||<=sum_j D_ij(r)||h_j-k_j||.
Use the equivalent complete product norm ||v||_w=max_i ||v_i||/w_i.
Condition (2) makes T a contraction of B_r with constant

    q=max_i (sum_j D_ij(r)w_j)/w_i < 1.

Banach's fixed point theorem gives a unique h in the box with
T(h)=h. Injectivity of A gives F(x0+h)=0; conversely every zero in
the box is a fixed point. Equality in (1) is allowed; strictness is
required only in (2). A fixed point is not guaranteed by a
nonstrict contraction bound. End proof.

The residual test is genuinely stronger than requiring contraction
in the box-radius norm: a valid enclosing box can fail for w=r
while passing for a different w. The latter changes the metric,
not the set in which existence and uniqueness are concluded.

For a bounded real linear functional ell on X, if a certified
number a<=|ell(x0)| and numbers l_i>=||ell J_i|| satisfy

    a > sum_i l_i r_i,

then |ell(x0+h)|>=a-sum_i l_i r_i>0. This supplies an optional
nontriviality witness for the exact root. If this test fails, existence
may still be certified, but nontriviality is not established.

## 3. Exact triangular example separating the vectors

Take X=Y=R^2, A=I and x0=0. Define the fixed-point map

    T(h)=(1/4+3 h_2^2/4, 1/2),  F(h)=h-T(h).

The nonnegative receipts are y=(1/4,1/2), M=0 and only C_122=3/4.
The enclosure r=(1,1) passes (1), with S=(1,1/2).
The derivative majorant has D_12=3/2 and all other entries zero.
The radius norm fails: q_r=3/2. But w=(2,1) gives q_w=3/4.
The certificate proves a unique zero, indeed h=(7/16,1/2).

## 4. Why injectivity cannot be omitted in infinite dimension

On X=Y=ell^2(N), let L be the right shift
L(x_0,x_1,...)=(0,x_0,x_1,...) and A the left shift.
Then AL=I_X, but A e_0=0. Set F(h)=Lh+e_0.
The fixed-point map T(h)=0 is a contraction on every box,
yet F(h) has first coordinate 1 and has no zero. In particular
a left preconditioned residual bound alone does not establish
an actual profile equation. A separate proof of A injectivity
or an appropriate right-inverse residual is indispensable.

## 5. Use in a Navier--Stokes profile certificate

The quadratic nonlinearity of the similarity equation suggests
partitioning the chosen space into cell/low-mode blocks and a
rigorously controlled tail block. To instantiate this theorem,
one must independently specify the spaces, the exact operator F,
the approximate profile x0, the preconditioner A (and its
injectivity), the full bounds y,M,C including the tail, and an
actual nonzero functional. In the case of a DSS orbit, one must
additionally handle phase and any symmetry/gauge degeneracies,
and verify all regularity, decay, pressure and reconstruction
hypotheses required by the unforced blow-up theorem.

The arithmetic checker verifies (1), (2) and an optional nonzero
witness on supplied canonical exact rationals. It does not derive
operator bounds, authenticate any data, or prove injectivity of A;
it therefore never claims an unconditional zero of the PDE.
The original Appendix B certificate remains unavailable to this
audit. No global dynamics or smooth-data blow-up is inferred.

Run:
    python3 -B research/check_quadratic_block_radii_box.py --self-test
    python3 -B research/check_quadratic_block_radii_box.py certificate.json
