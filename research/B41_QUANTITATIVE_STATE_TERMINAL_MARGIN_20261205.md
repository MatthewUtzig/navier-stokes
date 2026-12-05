# B.41 quantitative state-terminal bridge

2026-12-05. Conditional exact finite-dimensional lemma; supplement only,
not an upstream Lean edit or a verified numerical blow-up certificate.
Connects the positive-subspace tests in
[B41_SIGNED_PROJECTED_MARGIN_20261205.md](B41_SIGNED_PROJECTED_MARGIN_20261205.md)
to the state-terminal interface.

## Semantic correspondence with existing definitions

At the inspected fork baseline dc3df0b7dcd60eb3cb8536ef796cd10427d5436c,
lean/Breakdown/CertCell/CertificateStatements.lean defines SignedTree.rootForm
as the root front plus the sum of diagonal pivot gains minus the sum of
real column outer products. Thus its quadratic form H satisfies the
normalization H >= D - YY^T if the root front is PSD and each positive
D_i is a lower bound for the aggregate pivot slack at coordinate i.
Multiplicities and complex realification must match the actual tree.
SignedTreeLowerBound transfers this bound to T.totalForm for IsSignedTree T.

The same source defines IsState by z0(v0)=0 and, for every v and free u,

    q_H(z0(v)+L u, u) <= Q(v).

Here H may be T.rootForm after applying SignedTreeLowerBound.
StateTerminalTest uses a positive subspace and a possible independence set E.
The following applies with E empty; it replaces the column-count route,
not the local tree inequalities.

## Quantitative terminal theorem

Let A=R^a and B=R^b. Let H be a real symmetric form satisfying the state
inequality above, z0(v0)=0, Q(v0)<=0. Suppose a candidate basis N of
a positive subspace has k>=a columns, and a symmetric positive definite
matrix M satisfies N^T H N >= M. Define J=[I_a,-L].

Then necessarily k=a and K=J N is invertible. For every state v,

    Q(v) >= z0(v)^T K^{-T} M K^{-1} z0(v).

Proof: at v0 the state inequality implies q_H <= 0 on the b-dimensional
subspace W=ker J={(Lu,u):u in B}. Positive definiteness of M makes N
injective and q_H strictly positive on im N away from zero. Hence
im N intersects W only at zero. JN is injective, so k<=a; equality
follows from k>=a. Thus K is an isomorphism. For any v, take
p=N K^{-1} z0(v). Then Jp=z0(v), so p=(z0(v)+L p_B,p_B) is an
admissible vector in the state inequality. Substitution gives the
asserted congruence bound. This also implies Q(v0)=0.

If k>a or K is singular, the hypothesized strict positivity and
base-state inequality cannot both hold. A failed numerical check,
without independently established hypotheses, does not disprove
existence of a certificate.

If H >= D-YY^T and M is the verified signed-center projected
margin, the above inference is uniform over all admissible Y for
which the same state inequality holds. The congruence C=K^{-T}MK^{-1}
is SPD and retains anisotropic information. It gives a lower bound
in slaved coordinates, not coercivity on the entire PDE state unless
a separate norm estimate for z0 is available.

## Exact example

a=b=1, L=1/2, N=(2,1)^T, M=3/4. Then K=3/2 and
C=(3/4)/(3/2)^2=1/3. The result is tight for H=J^T C J and
Q(v)=C z0(v)^2. No arbitrary norm estimate for L is necessary.

Run:

    python3 -B research/check_b41_terminal_margin.py

This reference checker validates dimensions, symmetry, positive LDL
pivots, invertibility and exact congruence identity. It assumes
N^T H N >= M and the state inequality are independently established.
The Lean sources were inspected, not rebuilt or modified. The
existing SignedCertificateTerminal theorem still takes PassesPivotCount;
a formal sibling accepting a positive-subspace witness is the next
Lean obligation. No actual upstream certificate mapping is claimed.
