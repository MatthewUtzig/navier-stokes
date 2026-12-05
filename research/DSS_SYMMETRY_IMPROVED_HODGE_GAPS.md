# Symmetry-improved logarithmic-cylinder Hodge gaps

**Date:** 2026-12-05  
**Status:** Sharp conditional spectral inequalities for symmetric DSS tangents.

## 1. Mode ratios

Use the logarithmic-cylinder decomposition and notation of
\`DSS_CYLINDER_HODGE_GAP_VORTICITY_TRACE.md\`. For \(A_l=l(l+1)\), the poloidal and toroidal squared curl-to-velocity ratios at Fourier/quasi-frequency \(k\) are
\[
R_{l,k}=\frac{(A_l+k^2)^2+k^2}{A_l+1+k^2},
\qquad
T_{l,k}=A_l+k^2.
\]
Both are minimized at \(k=0\):
\[
R_{l,k}\ge\frac{A_l^2}{A_l+1},
\qquad
T_{l,k}\ge A_l.
\]
Indeed, with \(x=k^2\),
\[
R_{l,k}-\frac{A_l^2}{A_l+1}
=\frac{(A_l^2+3A_l+1)x+(A_l+1)x^2}
{(A_l+1)(A_l+1+x)}\ge0.
\]

The first values are
\[
\begin{array}{c|cc}
l & \text{poloidal minimum} & \text{toroidal minimum}\\
\hline
1 & 4/3 & 2\\
2 & 36/7 & 6\\
3 & 144/13 & 12
\end{array}
\]

## 2. Antipodal parity

For a Cartesian vector field on the sphere, the poloidal \(l\)-th vector spherical harmonics have antipodal parity \((-1)^{l+1}\), while toroidal modes have parity \((-1)^l\).

Therefore an odd tangent, \(F(\eta,-\theta)=-F(\eta,\theta)\), contains:
- poloidal modes only for even \(l\);
- toroidal modes only for odd \(l\).

The lowest allowed poloidal degree is \(l=2\), with gap \(36/7\). The lowest allowed toroidal degree is \(l=1\), with gap \(2\). Hence
\[
\boxed{\displaystyle
\|\mathcal C F\|_{L^2}^2\ge2\|F\|_{L^2}^2
\quad\text{for odd divergence-free tangents}.}
\]
The constant \(2\) is sharp, attained by the \(l=1\) toroidal zero-frequency mode.

## 3. Axisymmetric no-swirl improvement

If, in addition, \(F\) is axisymmetric and has no toroidal component (no swirl), only poloidal modes remain. Odd parity then forces \(l\ge2\). Thus
\[
\boxed{\displaystyle
\|\mathcal C F\|_{L^2}^2
\ge\frac{36}{7}\|F\|_{L^2}^2
\quad\text{for odd, axisymmetric, no-swirl tangents}.}
\]
This constant is sharp, attained by the \(l=2\), zero-frequency poloidal mode. A rotational monodromy about the symmetry axis leaves the \(m=0\) equality mode invariant, so the sharp mode is compatible with the DSS twist.

## 4. Vorticity-trace consequences

Under the \(C^1\) far-field tangent hypothesis, let \(\Lambda\) and \(\Gamma\) denote the limiting period-integrated velocity and vorticity traces as in the cylinder Hodge-gap note. The characteristic change of variables identifies them with twice the cylinder norms. Therefore:
\[
\Gamma\ge2\Lambda
\qquad\text{for odd tangents},
\]
and
\[
\Gamma\ge\frac{36}{7}\Lambda
\qquad\text{for odd, axisymmetric, no-swirl tangents}.
\]
Equivalently, the corresponding vorticity-tail asymptotic satisfies
\[
\lim_{R\to\infty}PR\,\mathcal E_\omega(R)
\ge2\Lambda
\]
or, in the odd axisymmetric no-swirl class,
\[
\lim_{R\to\infty}PR\,\mathcal E_\omega(R)
\ge\frac{36}{7}\Lambda.
\]

## 5. Scope

These are symmetry-conditioned improvements, not universal replacements for the \(4/3\) bound. They apply only when the actual far-field tangent inherits the stated symmetry. They do not prove existence of a tangent or a blowup profile. Their immediate use is to strengthen interval-certificate rejection tests once the symmetry class of a candidate is established.
