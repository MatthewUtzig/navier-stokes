# B.41 joint parametric root-form and terminal receipt

2026-12-05. Conditional exact reference pipeline following
the symbolic gauge identity Moana pack and the quantitative terminal bridge.
It checks three algebraic steps against one normalized shared-parameter model.

## Theorem

Let the symmetric signed-tree root form H(theta)=G(theta)-Y(theta)Y(theta)^T
be given by exact rational coefficients, where Y is affine and G quadratic
in p parameters theta in [0,1]^p. Other finite parameter boxes may first be
mapped affinely to this cube, with the coefficient transformation verified
separately. The model provenance and local signed-tree inequalities remain
external assumptions.

Verify that every polynomial coefficient in all rows indexed by the
slaved independence set E is zero. Let N be a candidate basis with
k=a-|E| columns. Project the actual signed polynomial H to
S(theta)=N^T H(theta) N; retain all cancellations rather than estimating
Y columns independently.

Represent S in the tensor Bernstein basis of degree two in each parameter:

    S(theta)=sum_alpha B_alpha prod_j binom(2,alpha_j)
                    theta_j^alpha_j (1-theta_j)^(2-alpha_j).

The monomial theta_j^e has Bernstein coefficient
binom(alpha_j,e)/binom(2,e), with binom(alpha_j,e)=0 if alpha_j<e.
For e=0,1,2 these are 1, alpha_j/2, and 1_{alpha_j=2}.
Thus B_alpha are exactly computable with rational arithmetic.

If a rational symmetric M is strictly positive definite and every
B_alpha-M is positive semidefinite, then S(theta)>=M uniformly on
the cube: the Bernstein weights are nonnegative and sum to one.
The test is sufficient, not necessary. No numerical eigensolver is
required; exact Schur pivots verify PSD, with a zero pivot permitted
only when its remaining row and column vanish.

Combining the already verified gauge independence with the exact state
assumptions from IsState and the base inequality, the quotient terminal
map K' is invertible and

    Q(v) >= z0'(v)^T (K')^{-T} M (K')^{-1} z0'(v)

uniformly on the cube, if the same L and N apply throughout. For the full
gauge case k=0 the bound is Q(v)>=0. The state inequality, local B.39/B.40
bounds, actual certificate mapping and upstream Lean build are not verified.

## Regression example

Let a=2, b=1, E={second slaved coordinate}, J'=(1,0,-1/2),
H(theta)=(1+theta-theta^2) J'^T J', and Y(theta) a nonconstant affine
column with nonzero gauge entries. Define G=H+YY^T using exact
coefficients, so gauge independence relies on correlated cancellations.
For N=(2,100,1)^T and L=(1/2,9)^T, K'=3/2. The projected Bernstein
coefficients are 9/4, 27/8, 9/4; M=9/4 works and the slaved margin is 1.
Endpoint-only checks would miss the negative interior of
1-8 theta+8 theta^2, which this receipt rejects.

Run python3 -B research/check_b41_joint_parametric_terminal.py.
The small reference caps are n<=8, m<=12, p<=3, and the script uses
the existing Moana gauge pack and quotient terminal checker. It does not
modify production or experimental pack admission, launch jobs, or assert
any result for the unavailable upstream certificate.
