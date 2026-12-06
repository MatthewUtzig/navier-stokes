# General real-matrix DSS lattice norm identity

**Date:** 2026-12-06  
**Status:** conditional Fourier lemma; no blow-up or global-regularity theorem.  
**Generalizes:** `DSS_SPATIAL_LATTICE_DILATION_ENERGY_AUDIT_20261206.md` and `DSS_RATIONAL_MATRIX_LATTICE_RECURRENCE_20261206.md`.

## 1. Stronger statement

The rational-matrix hypothesis in the preceding note is unnecessary.

**Theorem.** Let \(A\in GL(3,\mathbb R)\), and let f be continuous and \(\mathbb Z^3\)-periodic. Suppose f is also periodic under \(A\mathbb Z^3\), i.e.

\[
f(z+n)=f(z),\qquad f(z+An)=f(z)
\quad(n\in\mathbb Z^3).
\]

Then

\[
\boxed{\int_{[0,1]^3}|f(Az)|^2\,dz
=\int_{[0,1]^3}|f(z)|^2\,dz.}
\]

No rationality or lattice-commensurability assumption on A is required. The same statement holds for vector- or matrix-valued f with the Euclidean/Frobenius norm, and left multiplication by an orthogonal matrix does not change the result.

## 2. Fourier-support proof

Write the Fourier coefficients of f on \(\mathbb T^3\) as \(\widehat f(k)\), \(k\in\mathbb Z^3\). Translation invariance by every \(An\) gives

\[
\widehat f(k)
=e^{2\pi i k\cdot An}\widehat f(k)
\quad\text{for all }n\in\mathbb Z^3.
\]

Therefore

\[
\widehat f(k)\ne0
\quad\Longrightarrow\quad
A^Tk\in\mathbb Z^3.
\]

Define the allowed frequency set

\[
\Lambda_A=\{k\in\mathbb Z^3:A^Tk\in\mathbb Z^3\}.
\]

The map \(k\mapsto A^Tk\) sends \(\Lambda_A\) into \(\mathbb Z^3\) and is injective because A is invertible.

For a trigonometric polynomial with Fourier support in \(\Lambda_A\), composition with A sends each frequency k to the distinct integer frequency \(A^Tk\). Orthogonality of torus characters and Parseval therefore give

\[
\|f(A\cdot)\|_{L^2(\mathbb T^3)}^2
=\sum_{k\in\Lambda_A}|\widehat f(k)|^2
=\|f\|_{L^2(\mathbb T^3)}^2.
\]

For continuous f, take its product Fejér means. They converge uniformly to f, retain only frequencies where \(\widehat f(k)\ne0\), and hence retain support in \(\Lambda_A\). Uniform convergence also holds after composition with A. Passing to the limit proves the identity.

The composition is well-defined on the unit torus because

\[
f(A(z+n))=f(Az+An)=f(Az).
\]

This completes the proof. \(\square\)

## 3. Application to relative DSS profiles

Suppose the backward similarity profile obeys

\[
W(s+T,y)=QW(s,Q^{-1}y),\qquad Q\in O(3),
\]

and its physical-periodic spatial lattice scales as \(\ell(s)\mathbb Z^3\), where \(\ell(s+T)=\alpha\ell(s)\), \(\alpha=e^{T/2}>1\). Define

\[
q(s,z)=W(s,\ell(s)z),\qquad A=\alpha Q^{-1}.
\]

The recurrence is

\[
q(s+T,z)=Qq(s,Az).
\]

The period lattices at phases s and s+T imply that q(s,.) is periodic under both \(\mathbb Z^3\) and \(A\mathbb Z^3\). The theorem, applied componentwise, gives

\[
\|q(s+T)\|_{L^2(\mathbb T^3)}
=\|q(s)\|_{L^2(\mathbb T^3)}.
\]

Combining with the exact fixed-cell equation

\[
q_s+\frac12q+\ell^{-1}(q\cdot\nabla)q
=-\ell^{-1}\nabla\pi+\nu\ell^{-2}\Delta q
\]

and its energy inequality

\[
\frac{d}{ds}\|q(s)\|_2^2+\|q(s)\|_2^2
=-2\nu\ell(s)^{-2}\|\nabla q(s)\|_2^2\le0
\]

forces q=0 for T>0.

Thus the conditional periodic-profile exclusion now holds for **every invertible real matrix A induced by the relative-DSS rotation and scale**, not only rational A.

## 4. Scalar and rational cases as corollaries

For \(A=\alpha I\), the allowed frequencies satisfy \(\alpha k\in\mathbb Z^3\). If alpha is irrational, only k=0 is allowed and f is constant. If \(\alpha=p/q\) in lowest terms, the allowed frequencies are \(q\mathbb Z^3\), which is the common-period argument in the scalar note.

For rational invertible A, \(\mathbb Z^3+A\mathbb Z^3\) is a lattice and the dual-lattice proof in the rational-matrix note is a geometric version of the same Fourier-support argument.

For irrational matrices the allowed frequency set \(\Lambda_A\) can be nontrivial but lower rank. For example, if A is a generic irrational rotation/dilation around an axis with rational action on the axis, nonzero allowed modes may remain along that axis. The norm identity still holds: distinct allowed frequencies remain distinct integer frequencies after composition.

## 5. Scope and limitations

- The result assumes exact spatial periods under both lattices, continuity (or sufficient Fourier/\(L^2\) regularity), and an invertible A.
- It is not a statement about a whole-space decaying profile on \(\mathbb R^3\). The Alpöge–Buckmaster candidate with a \(1/|y|\) tail is not periodic under these lattices and is outside the theorem.
- A torus solution obtained by localization, cutoff, gluing, or finite-dimensional correction need not itself be globally DSS-periodic on the scaled lattice.
- Boundary fluxes, weak recurrence defects, or failure of the exact fixed-cell equation require separate terms in the energy identity.
- The theorem excludes only the specified nonzero spatially periodic DSS ansatz. It does not establish arbitrary-data regularity and does not refute the whole-space blow-up claim.

## 6. Verification boundary

The accompanying checker tests exact Fourier-frequency injectivity and Parseval coefficient preservation for rational matrices and selected irrational diagonal/rotation examples with explicitly known allowed frequency sublattices. It is a finite algebraic regression, not a numerical proof of the theorem; the theorem is proved analytically above.
