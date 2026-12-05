# Dihedral symmetry gap for the DSS radial tail

**Date:** 2026-12-05
**Parent:** `DSS_HOMOGENEOUS_TAIL_EXPLICIT_ANGULAR_CORRECTION_20261205.md`
**Status:** exact conditional representation-theoretic result, read directly from the Lean certificate interface. Not a profile-specific coefficient computation.

## 1. Formal symmetry data

For the Appendix-B cell-layer certificate path, the relevant Lean interface supplies the following facts. The conclusion below is conditional on this path and its `IsModeClass` hypothesis; the published numerical certificate is not present to confirm its data.

- `lean/CertificateChallenge.lean:34` defines period-one time periodicity:
  \(f(\sigma+1,y)=f(\sigma,y)\).
- `CertificateChallenge.lean:166,170` requires the profile to be period one and equivariant under every \(\gamma\in d.symmetries\):
  \(W(\sigma+\gamma.2,\gamma.1\,y)=\gamma.1\,W(\sigma,y)\).
- `lean/CellLayerChallenge.lean:1971-1974`, through `Bridge.IsModeClass`, supplies two elements of the symmetry set:
  \((R_z(\pi/m),1/2)\) and \((F_x,0)\), where \(m=D.azimuthOrder\geq1\).
- `CellLayerChallenge.lean:1730` defines
  \(F_x(x,y,z)=(x,-y,-z)\), the half-turn about the x-axis.
- `CellLayerChallenge.lean:2572-2575` restricts the listed symmetries to the generated axial-rotation/flip class; the cell-layer condition invokes `IsModeClass` at lines 5202 and 5432.

Here \(R_z(\theta)\) is rotation by \(\theta\) around the z-axis. The parameter \(m\) is positive, but the formal interface does **not** assert \(m\geq2\).

## 2. The pure spatial symmetry

Let \(Q=R_z(\pi/m)\) and \(F=F_x=\operatorname{diag}(1,-1,-1)\). Profile equivariance gives
\[
W(\sigma+1/2,Qy)=QW(\sigma,y),\qquad W(\sigma,Fy)=FW(\sigma,y).
\]
Apply the first identity twice:
\[
W(\sigma+1,Q^2y)=Q^2W(\sigma,y).
\]
Period-one time periodicity removes the unit time shift, so
\[
W(\sigma,R_z(2\pi/m)y)=R_z(2\pi/m)W(\sigma,y).
\]
Thus, at each fixed \(\sigma\), the profile is equivariant under \(F_x\) and \(R_z(2\pi/m)\).

If a degree-\(-1\) leading tail exists,
\[
W(\sigma,r\omega)=r^{-1}A(\sigma,\omega)+o(r^{-1}),
\]
the same equivariance passes to \(A\). Its scalar radial component
\[
A_r(\sigma,\omega)=A(\sigma,\omega)\cdot\omega
\]
is invariant under both rotations, because the transformations are orthogonal:
\[
A_r(\sigma,R_z(2\pi/m)\omega)=A_r(\sigma,\omega),\qquad
A_r(\sigma,F_x\omega)=A_r(\sigma,\omega).
\]
For \(m\geq2\), the subgroup forced by these two generators is the rotational dihedral group \(D_m\). Additional independently established profile symmetries could impose a still larger gap.

## 3. First permitted scalar spherical harmonic

The constant mode \(\ell=0\) is absent because the divergence-free homogeneous tail has
\[
\int_{S^2}A_r\,d\omega=0.
\]

### Case \(m=1\)

Then \(R_z(2\pi)=I\). The remaining guaranteed pure spatial symmetry is \(F_x\), which fixes the degree-one harmonic \(x\). Thus degree one is not excluded by the guaranteed subgroup, and the safe guaranteed lower support degree is
\[
L_1=1.
\]

### Case \(m\geq2\)

A degree-one spherical harmonic is a linear function \(ax+by+cz\). Invariance under the nontrivial axial rotation forces its coefficient vector to lie on the z-axis. The half-turn \(F_x\) reverses the z-axis, so the only degree-one invariant is zero.

The degree-two polynomial
\[
H_2(x,y,z)=x^2+y^2-2z^2
\]
is harmonic (\(\Delta H_2=2+2-4=0\)) and invariant under every axial rotation and under \(F_x\). Therefore the safe guaranteed lower support degree is
\[
L_m=2\qquad(m\geq2).
\]
Degree two is permitted by this subgroup, since a nonzero multiple of \(H_2|_{S^2}\) is invariant. Additional profile symmetries could remove it, but are not established by the listed assumptions.

**Correction to a tempting but unsupported shortcut:** the formal symmetry interface gives a dihedral group, not the rotational octahedral group. An octahedral \(L=4\) gap cannot be imported into this certificate without additional verified symmetries.

## 4. Consequence for the exact cutoff-energy envelope

The parent angular-correction result gives, for a radial coefficient whose harmonic support starts at degree \(L\),
\[
\|\nabla z_R^{\mathrm{lead}}\|_2^2
\leq \frac1R\left(\frac{10}{7}+\frac{40}{L(L+1)}\right)
\|A_r\|_{L^2(S^2)}^2.
\]
Substituting the first permitted degree yields
\[
\boxed{
\|\nabla z_R^{\mathrm{lead}}\|_2^2
\leq
\begin{cases}
\displaystyle \frac{150}{7R}\|A_r\|_2^2,&m=1,\\[4pt]
\displaystyle \frac{170}{21R}\|A_r\|_2^2,&m\geq2.
\end{cases}}
\]
For \(m\geq2\), the coefficient is
\[
\frac{170/21}{150/7}=\frac{17}{45}
\]
of the unrestricted \(L=1\) envelope. At fixed profile coefficient norm and stability threshold, the sufficient leading-cutoff radius is reduced by the same factor. The faster-decaying remainder and the profile truncation terms still have to be added.

## 5. What remains unknown

1. The formal interface only proves \(m\geq1\). The numerical value of `D.azimuthOrder` is part of the missing certificate data and is not supplied by the Lean package.
2. The profile's pointwise \(O(r^{-1})\) bound does not by itself prove existence of the leading homogeneous limit \(A(\sigma,\omega)\). The harmonic-gap conclusion is conditional on such a tail coefficient existing with the required equivariance.
3. The actual coefficients \(a_{\ell m}(\sigma)\), their period norms, and the remainder constants have not been obtained.
4. No interval certificate, profile existence theorem, or Navier–Stokes blow-up theorem is verified by this calculation.

The next decisive input is the released certificate (or a source proving its actual azimuth order and leading-tail expansion). If it verifies \(m\geq2\), the \(L=2\) envelope is available; otherwise retain the \(L=1\) bound.

## 6. Reproducibility

Run:
```sh
python3 -B -W error research/check_dss_dihedral_symmetry_harmonic_gap.py
```
The checker verifies the exact polynomial identities, the rational cutoff coefficients, and that the cited Lean source declarations still expose the assumptions used here. It is a source/algebra regression check, not a Lean kernel proof or a profile certificate.
