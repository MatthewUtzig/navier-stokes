# B.41 basis-free quantitative terminal metric (2026-12-05)

Evidence: conditional finite-dimensional theorem and exact-rational
reference checks. Connects PRs #572 and #581 (possibly Y-dependent
positive subspaces) to the state-terminal argument of PRs #501/#506.
No actual B.39/B.40 root assembly, gauge independence, state inequality,
upstream certificate, Lean replay, or PDE theorem is verified.

## Theorem
Let slaved/free coordinates be x=(s,u) in R^a x R^b, n=a+b.
Let H be real symmetric, D=diag(d)>0, and assume the state inequality
q_H(z0(v)+Lu,u)<=Q(v) for all v,u, with z0(v0)=0, Q(v0)<=0.
Assume H is exactly independent of slaved gauge coordinates E
(zero rows/columns); set a'=a-|E|, retain the other slaved rows,
and denote them z0', L'. Define the surjective map
J x = s' - L' u, ignoring gauge coordinates.
Suppose for some mu>0 there is a subspace P, possibly dependent on H
and Y, of dimension at least a', such that q_H(x)>=mu*x^T D x
for all x in P.

Then dim P=a' and J|P is an isomorphism when a'>0, and for every v
    Q(v) >= mu*z0'(v)^T (J D^-1 J^T)^-1 z0'(v).
For a'=0, Q(v)>=0 follows by taking u=0 and exact gauge independence.

Proof: every x in ker J agrees with the base-state free graph
(Lu,u) up to gauge changes, so q_H(x)<=Q(v0)<=0. Thus P intersects
ker J trivially, and dimension gives bijectivity. For any v,
take x in P with Jx=z0'(v). It agrees with a state test vector up
to gauge changes, so Q(v)>=q_H(x)>=mu*x^T D x. The minimum of
x^T D x over all x satisfying Jx=z is z^T K^-1 z, where
K=J D^-1 J^T is SPD. Indeed x*=D^-1 J^T K^-1 z satisfies Jx*=z;
for any x=x*+h, Jh=0 gives x*^T D h=0 and the identity
x^T D x=z^T K^-1 z+h^T D h. This proves the assertion without
requiring a common basis for P or a uniform inverse of J|P.

In diagonal coordinates K=D_(retained slaved)^(-1)+
L' D_free^(-1) L'^T. The matrix mu*K^-1 is exact rational if D,L,mu
are rational. It is the sharp universal margin from the stated
metric hypothesis alone: H=mu J^T K^-1 J and
P=im(D^-1 J^T) achieve equality, with Q(v)=mu*z0'^T K^-1 z0'.
The non-strict metric inequality is sufficient since mu>0 and D>0.

## Composition and scope
For selected-column signed LDL, choose rational 0<mu<1 and
tau=1-mu; if the certificate accepts, its Y-dependent subspace has
strict D-metric margin mu. Require n-|selected|=a' for the
nontrivial consistent state case, then compute the terminal metric.
No shared trial basis is needed. The simpler weighted Gershgorin
receipt can also supply mu=1-U/g0>0 when U<g0; rank alone supplies
mu=1 on the appropriate complement.
For tau=1 a bare strict positivity statement is not a uniform
positive numerical mu; re-certify at tau<1 or prove explicit slack.

The metric need not dominate a sharper known fixed-basis congruence;
it removes the uniform-basis requirement and is valid for every
admissible realization under the state/gauge hypotheses. This is not
an instantiated B.41 certificate or a proof of the Navier-Stokes
existence/finite-time breakdown theorem.

The checker uses bounded exact Gauss-Jordan inversion, verifies SPD
and the exact identity KC=mu I, and composes the signed LDL checker.
Seven focused tests include 128 independent rational minimizer
and affine-constraint comparisons, gauge cases, strict dimension
and margin rejection, and the combined synthetic receipt.
Reproduce:
  python3 -B research/check_b41_basis_free_terminal_metric.py
No worker admission, native build, live policy change, or bulk transfer.
