# Sharpness of the (r^{-1})-tail divergence-free cutoff rate

**Date:** 2026-12-05
**Status:** analytic lemma; independent of the existence of an Alpöge–Buckmaster profile.

## Result

The Bogovskii-corrected radial localization in `DSS_RADIAL_CUTOFF_DOT_H1_COMPATIBILITY_20261205.md` gives an (O(R^{-1/2})) error in (dot H^1(mathbb R^3)). If the profile has a nonzero homogeneous (r^{-1}) leading tail, this rate is optimal among all approximants supported in (B_{2R}). The obstruction is the unmodified tail outside the support radius; it is not a defect of the Bogovskii correction.

## Tail hypothesis

Assume (W:mathbb R^3	omathbb R^3) is smooth outside a ball and, uniformly in (omegain S^2),
[
W(romega)=r^{-1}A(omega)+E(r,omega),
]
where (Ain C^1(S^2;mathbb R^3)) and, for some (delta>0),
[
|E(r,omega)|le C r^{-1-delta},qquad
|
abla E(r,omega)|le C r^{-2-delta}.
]
Define the ambient spherical derivative (
abla_{S^2}A) by differentiating the map (A:S^2	omathbb R^3) along an orthonormal tangent frame, without projecting the output onto the tangent plane. Set
[
K(A)=int_{S^2}igl(|A|^2+|
abla_{S^2}A|^2igr),domega.
]

## Exact tail asymptotic

The radial/tangential decomposition of the Euclidean gradient gives
[
|
abla W(romega)|^2
=|partial_r W|^2+r^{-2}|
abla_{S^2}W|^2
=r^{-4}igl(|A|^2+|
abla_{S^2}A|^2igr)
+O(r^{-4-delta}).
]
Consequently,
[
oxed{int_{|x|>R}|
abla W(x)|^2,dx
=rac{K(A)}{R}+O(R^{-1-delta}).}
]
In particular, (K(A)>0) whenever (A
otequiv0).

Now let (V_Rindot H^1(mathbb R^3)) be any field supported in (overline B_{2R}). On (|x|>2R), (V_R=0), so
[
egin{aligned}
|W-V_R|_{dot H^1}^2
&ge int_{|x|>2R}|
abla W|^2,dx\
&=rac{K(A)}{2R}+O(R^{-1-delta}).
end{aligned}
]
Thus
[
oxed{liminf_{R	oinfty}R|W-V_R|_{dot H^1}^2
ge rac{K(A)}2.}
]
This lower bound does not use divergence-freeness of (V_R); it applies to every approximation whose support is contained in (B_{2R}).

Combining this with the existing Bogovskii construction's upper bound (O(R^{-1/2})) proves that the compact-support localization rate is exactly
[
|W-V_R|_{dot H^1}=Theta(R^{-1/2})
]
whenever the leading (r^{-1}) tail is nonzero. If (A=0), this argument gives no positive lower bound and faster rates may be possible.

## Explicit smooth divergence-free example

For (ainmathbb R^3setminus{0}), set
[
W_a(x)=rac{a	imes x}{1+|x|^2}.
]
This field is smooth and divergence-free because (
abla(1+|x|^2)^{-1}) is radial and orthogonal to (a	imes x), while (
ablacdot(a	imes x)=0). Its leading tail is
[
A(omega)=a	imesomega.
]
Direct spherical integration gives
[
int_{S^2}|A|^2,domega=rac{8pi}{3}|a|^2,qquad
int_{S^2}|
abla_{S^2}A|^2,domega=rac{16pi}{3}|a|^2,
]
so (K(A)=8pi|a|^2). Hence
[
int_{|x|>R}|
abla W_a|^2,dx
=rac{8pi|a|^2}{R}+O(R^{-3}).
]
The velocity itself is not in (L^2): its squared spherical integral is asymptotic to ((8pi/3)|a|^2r^{-2}), and the volume integral therefore has a nonintegrable constant radial tail. Nevertheless (W_ain L^6) and (
abla W_ain L^2), matching the relevant finite-(dot H^1), (L^6) tail class.

For a direct check, the exact spherical gradient integral is
[
int_{S^2}|
abla W_a(romega)|^2,domega
=|a|^2left(
rac{8pi}{(1+r^2)^2}
-rac{32pi r^2}{3(1+r^2)^4}
ight).
]
Using (1-2r^{-2}le(1+r^{-2})^{-2}le1) and (0le(1+r^{-2})^{-4}le1) for (r>0) yields the explicit enclosure
[
rac{8pi|a|^2}{R}-rac{80pi|a|^2}{9R^3}
le
int_{|x|>R}|
abla W_a|^2,dx
le
rac{8pi|a|^2}{R}.
]

## Consequences for the blow-up construction

1. A nonzero (r^{-1}) tail forces a truncation radius (Rgtrsim epsilon^{-2}) to achieve (dot H^1) error at most (epsilon).
2. A three-dimensional uniform-grid volume then scales at least like (R^3simepsilon^{-6}). Blindly increasing the computational box is therefore an intrinsically expensive way to improve the profile-to-data approximation.
3. The Bogovskii correction is already rate-optimal in (dot H^1); further optimization of that correction alone cannot beat the tail lower bound.
4. To improve practical certificate cost, preserve the leading angular tail analytically (or in a noncompact basis) and certify only the localized remainder. This changes the approximation class; it does not contradict the compact-support lower bound.

## Scope and open condition

This is a conditional localization theorem, not evidence that the Alpöge–Buckmaster profile exists or that its leading tail coefficient is nonzero. The paper/certificate must supply an asymptotic expansion with a nonzero (A) before the sharp lower bound can be instantiated for that candidate. The result does, however, explain the best possible compact-support (dot H^1) convergence rate under that tail hypothesis.
