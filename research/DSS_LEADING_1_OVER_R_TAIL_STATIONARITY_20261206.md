## 7. Divergence-free constraint on the angular coefficient

Write (A=A_r	heta+A_T), where (A_T) is tangent to (S^2). The leading term of (
ablacdot W=0) is

[
A_r+operatorname{div}_{S^2}A_T=0.
]

Integrating over the sphere gives

[
int_{S^2}A_r(	heta),d	heta=0,
]

because the integral of a surface divergence vanishes. Thus a continuous radial coefficient (A_r) cannot be strictly positive or strictly negative unless it is identically zero. In the Hodge decomposition on (S^2),

[
A_T=
abla_{S^2}phi+	heta	imes
abla_{S^2}psi,
]

the divergence condition becomes (A_r=-Delta_{S^2}phi); the toroidal component (psi) is unconstrained by divergence alone.

For a rotation (Q) about the (z)-axis through angle (alpha), equivariance restricts the azimuthal Fourier modes of (A). In the vector-spherical-harmonic basis, a mode (m) can occur only if

[
e^{imalpha}=1.
]

For a rotation of order (k), only (min kmathbb Z) modes survive. If (alpha/(2pi)) is irrational, continuity and density of the generated subgroup leave only axisymmetric modes. These constraints provide additional checks for a numerical far-field certificate.

## 8. A sufficient pressure-decay condition from the Poisson equation

The explicit (q_0(s,	heta)) expansion above can be replaced by a more concrete sufficient condition. From the divergence equation,

[
Delta q=f,qquad f(s,y)=-partial_iW_j,partial_jW_i.
]

The derivative bound (
abla W=O(r^{-2})) gives (f=O(r^{-4})). If (W) is smooth in the core, then (fin L^1(mathbb R^3)). In the standard decaying pressure gauge, take (q) to be the Newtonian potential of (f), with no added non-decaying harmonic pressure component.

For (r=|x|) large, split the Newtonian representation for (
abla q(x)) into (|y|le r/2), (r/2<|y|<2r), and (|y|ge2r). The first region is bounded by (Cr^{-2}|f|_1). In the middle region, (f(y)=O(r^{-4})) and

[
int_{|x-y|le3r}|x-y|^{-2},dy=O(r),
]

giving (O(r^{-3})). The far region is bounded by

[
Cint_{2r}^{infty}ho^2ho^{-4}ho^{-2},dho
=O(r^{-3}).
]

Hence

[

abla q(x)=O(r^{-2})=o(r^{-1}).
]

This is sufficient for the leading-tail stationarity argument: no pressure term survives after multiplying the profile equation by (r) and taking (r	oinfty). It avoids assuming a nonconstant order-one angular pressure term and makes explicit the pressure-gauge condition needed for the estimate.

## 9. Kinematic example of a nonzero admissible (1/r) tail

For a fixed nonzero vector (ainmathbb R^3), set

[
A(	heta)=a	imes	heta,qquad
W_{mathrm{tail}}(y)=rac{a	imes y}{|y|^2}
=rac1{|y|}A!left(rac{y}{|y|}ight).
]

This field is divergence-free because (
abla(|y|^{-2})) is radial and orthogonal to (a	imes y), while (
ablacdot(a	imes y)=0). Its angular coefficient is tangential, surface-divergence-free, and equivariant under rotations about the axis (a). Also,

[
int_{S^2}|A(	heta)|^3,d	heta>0.
]

Thus the kinematic constraints derived above are compatible with a nonzero (1/r) tail and the logarithmic (L^3) signature. This is only a far-field model: it is not asserted to solve the full DSS profile equation or the Navier–Stokes equations.

