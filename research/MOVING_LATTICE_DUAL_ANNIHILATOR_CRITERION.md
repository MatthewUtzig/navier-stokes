# Dual-lattice annihilator criterion for moving-period rigidity

**Date:** 2026-12-05
**Status:** exact harmonic-analysis theorem; not a Navier–Stokes profile-existence or blow-up theorem.

## 1. Two full-rank period lattices

Let \(A,B\in GL_d(\mathbb R)\), and suppose a continuous field
\(F:\mathbb R^d\to\mathbb C^m\) has both period lattices
\[
A\mathbb Z^d,\qquad B\mathbb Z^d.
\]
Its generated additive period group is
\[
H=A\mathbb Z^d+B\mathbb Z^d.
\]
Set \(M=A^{-1}B\), and define the integer dual-resonance lattice
\[
K_M=\{k\in\mathbb Z^d:M^{\mathsf T}k\in\mathbb Z^d\}.
\]
The set \(K_M\) records exactly which torus characters survive both
period constraints.

## 2. Exact closure theorem

**Theorem.** The closure of the generated period group is
\[
\boxed{
\overline H
=A\left\{x\in\mathbb R^d:
k\cdot x\in\mathbb Z\text{ for every }k\in K_M\right\}.
}
\tag{1}
\]
In particular,
\[
\boxed{
H\text{ is dense in }\mathbb R^d
\quad\Longleftrightarrow\quad K_M=\{0\}.
}
\tag{2}
\]
Consequently, every continuous \(H\)-periodic field is constant
whenever \(K_M=\{0\}\).

**Proof.** Apply \(A^{-1}\) to the group:
\[
A^{-1}H=\mathbb Z^d+M\mathbb Z^d=:G.
\]
A character of \(\mathbb R^d\) is
\(\chi_\xi(x)=e^{2\pi i\xi\cdot x}\). It is identically one on
\(\mathbb Z^d\) exactly when \(\xi\in\mathbb Z^d\), and identically
one on \(M\mathbb Z^d\) exactly when
\(M^{\mathsf T}\xi\in\mathbb Z^d\). Thus the annihilator of \(G\) is
precisely \(K_M\). The double-annihilator theorem for closed subgroups
of \(\mathbb R^d\) gives
\[
\overline G
=\{x:k\cdot x\in\mathbb Z\text{ for every }k\in K_M\}.
\]
Multiplying by \(A\) proves (1). The closure is all of \(\mathbb R^d\)
exactly when its annihilator is trivial, proving (2). A continuous
field invariant under a dense translation group is invariant under
every translation, hence constant. \(\square.

### Exact finite computation for rational deformations

If (M) is rational, choose the least common denominator (q) so that
(P=qM) has integer entries. Then
[
K_M={kinmathbb Z^d:P^{mathsf T}kequiv0pmod q}.
]
Membership depends only on (kmod q). Thus the residue classes of
(K_M) are exactly the kernel of the finite-group map
(P^{mathsf T}:(mathbb Z/qmathbb Z)^d	o(mathbb Z/qmathbb Z)^d).
For small (q^d), exhaustive residue enumeration is exact; for larger
instances, an integer Smith-normal-form computation gives a more
scalable certificate. The companion checker uses exact Fraction
arithmetic and residue enumeration, never floating-point tests.

## 3. What happens when a resonance survives?

If \(K_M\ne\{0\}\), the two lattices do not force every continuous
periodic field to be constant. For any nonzero \(k\in K_M\),
\[
F(y)=e^{2\pi i k\cdot A^{-1}y}
\]
is a nonconstant continuous \(H\)-periodic scalar field. The same
character can be placed in any fixed vector component.

Formula (1) is stronger than a yes/no density test: it identifies the
exact closed translation group that the two lattices force. For
example, if \(M=\operatorname{diag}(\sqrt2,1,1)\), then
\[
K_M=\{0\}\times\mathbb Z\times\mathbb Z,\qquad
\overline H=\mathbb R\times\mathbb Z\times\mathbb Z
\]
when \(A=I\). The irrational first coordinate creates density in only
one direction; it does not create density in all of \(\mathbb R^3\).

## 4. Scalar scale ratios

For \(B=\alpha A\), \(M=\alpha I\).

- If \(\alpha=p/q\) in lowest terms, then
  \(K_M=q\mathbb Z^d\) and
  \(\overline H=A(q^{-1}\mathbb Z^d)\). The generated group is a
  discrete superlattice.
- If \(\alpha\notin\mathbb Q\), then \(K_M=\{0\}\), so
  \(A\mathbb Z^d+\alpha A\mathbb Z^d\) is dense in \(\mathbb R^d\).

The irrational case can be seen without a numerical approximation.
For \(d=1\), define Pell pairs by
\[
p_1=q_1=1,\qquad
p_{n+1}=p_n+2q_n,\quad q_{n+1}=p_n+q_n.
\]
Then \(p_n^2-2q_n^2=(-1)^n\), and
\[
p_n-q_n\sqrt2
=\frac{(-1)^n}{p_n+q_n\sqrt2}\longrightarrow0.
\]
These are nonzero elements of \(\mathbb Z+\sqrt2\mathbb Z\).
An additive subgroup of \(\mathbb R\) containing nonzero elements
arbitrarily close to zero is dense: integer multiples of such an
element approximate any prescribed real number. Therefore
\(\mathbb Z+\sqrt2\mathbb Z\) is dense, and its \(d\)-fold product
\(\mathbb Z^d+\sqrt2\mathbb Z^d\) is dense in \(\mathbb R^d\).
## 5. Exact examples checked by the companion script

1. **Rational rotation-scale.** Let
   \[
   M=\frac32
   \begin{pmatrix}
   0&-1&0\\1&0&0\\0&0&1
   \end{pmatrix}.
   \]
   The rotation is a signed permutation of \(\mathbb Z^3\), so
   \(H=\mathbb Z^3+M\mathbb Z^3=\tfrac12\mathbb Z^3\) and
   \(K_M=2\mathbb Z^3\). The group is discrete.

2. **One irrational direction.** For
   \(M=\operatorname{diag}(\sqrt2,1,1)\), the closure is
   \(\mathbb R\times\mathbb Z\times\mathbb Z\), not all of
   \(\mathbb R^3\).

3. **All directions irrational.** For \(M=\sqrt2 I\), the Pell
   sequence gives density in each coordinate, hence in
   \(\mathbb R^3\).

These examples guard against the incorrect inference that one
irrational matrix entry automatically makes a full-rank period group
dense.

## 6. Application to a moving-lattice profile

Suppose a *single time-independent* spatial profile \(F(y)\) is
required to be periodic at two similarity times \(s_1,s_2\), with
full-rank lattices \(L(s_1)\mathbb Z^d\) and
\(L(s_2)\mathbb Z^d\). Put
\[
A=L(s_1),\qquad B=L(s_2),\qquad M=L(s_1)^{-1}L(s_2).
\]
If \(K_M=\{0\}\), the two period lattices already force \(F\) to be
spatially constant. No continuum of times is needed.

For the isotropically expanding similarity lattice
\(L(s)=e^{s/2}L_0\), the relative matrix is
\[
M=e^{(s_2-s_1)/2}I.
\]
Thus two slices with an irrational scale ratio suffice for rigidity.
A rational ratio is a genuine finite-step exception: it leaves a
discrete superlattice of periods. If the profile is periodic for every
similarity time in an interval, the continuous-lattice argument is
stronger and does not need an irrationality test.

For a rotating or sheared lattice, use the full matrix criterion (2);
inspect integer dual resonances rather than only the determinant or
individual matrix entries.

## 7. Scope and limitations

- The theorem is a statement about one continuous spatial field that
  has both lattices as periods. A genuinely time-dependent field
  \(U(s,y)\) does not have both time-slice lattices as periods of the
  same function; the theorem cannot be applied by suppressing its
  similarity-time dependence.
- It is a kinematic compatibility result. It does not use the
  Navier–Stokes equation, establish a profile, or prove blow-up.
- It does not replace the stronger full-line, two-sided moving-torus
  theorem in MOVING_TORUS_TWO_SIDED_DSS_RIGIDITY.md.
- Exact density is qualitative. Near-resonance at finite numerical
  precision gives approximate invariance only; it is not a proof of
  exact density.
- The dual-lattice condition must be checked for the exact relative
  lattice matrix. A floating-point search over finitely many integer
  vectors cannot prove \(K_M=\{0\}\).

**Research use.** This criterion is a preflight test for stationary
periodic-profile ansätze under lattice deformation. It identifies
precisely when two lattice snapshots force spatial constancy and
which Fourier characters can survive when they do not.
