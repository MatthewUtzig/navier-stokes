# Lorentz endpoint classification for a nonzero homogeneous DSS tail

**Date:** 2026-12-06 UTC
**Status:** proved conditional tail lemma; not a Navier–Stokes blow-up result.
**Scope:** distinguish strong critical (L^3) from weak (L^{3,\infty}) for a profile with a nonzero degree-(-1) far-field coefficient.

## 1. Hypotheses

Let (W:\mathbb R^3\setminus B_{R_*}\to\mathbb R^3) be measurable and suppose
[
W(r\omega)=r^{-1}A(\omega)+E(r,\omega),\qquad
|E(r,\omega)|\le C r^{-1-\delta},
]
for (r\ge R_*), with (delta>0), (A\in C(S^2;\mathbb R^3)), and (A\not\equiv0).

No Navier–Stokes equation is used in this lemma. The result is a tail classification only.

## 2. Strong (L^p) classification

Choose (a_0>0) such that
[
E_0=\{\omega\in S^2:|A(\omega)|\ge 2a_0\}
]
has positive surface measure. This is possible because (A) is continuous and nonzero. Choose
[
R_0\ge R_* ,\qquad C R_0^{-\delta}\le a_0.
]
Then for (r\ge R_0) and (\omega\in E_0),
[
|W(r\omega)|\ge r^{-1}|A(\omega)|-C r^{-1-\delta}
\ge a_0 r^{-1}.
]
Consequently, for (1\le p\le3),
[
\int_{|x|\ge R_0}|W(x)|^p\,dx
\ge |E_0|a_0^p\int_{R_0}^{\infty}r^{2-p}\,dr
=\infty.
]
For (p>3), the leading tail is integrable at infinity:
[
\int_{R_0}^{\infty}r^{2-p}\,dr
=\frac{R_0^{3-p}}{p-3}.
]
Thus the asymptotic term alone has the sharp threshold (p=3). The lower bound proves (W\notin L^p) for every (1\le p\le3), in particular strong (L^3).

## 3. Weak (L^3) upper bound

If additionally (|W(x)|\le C_1|x|^{-1}) for all sufficiently large (|x|), then for small (lambda>0),
[
\big|\{x:|x|\ge R_0,\ |W(x)|>\lambda\}\big|
\le \frac{4\pi}{3}\left(\frac{C_1}{\lambda}\right)^3.
]
Hence the exterior tail belongs to (L^{3,\infty}). This is compatible with failure of strong (L^3): the Lorentz endpoint is strictly weaker.

For a global weak-(L^3) conclusion one must separately control the bounded interior region (for example, local boundedness of (W)); the exterior estimate alone does not assert it.

## 4. Consequence for self-similar physical variables

For the standard three-dimensional scaling
[
u(x,t)=(T-t)^{-1/2}
W\!\left(\frac{x}{\sqrt{T-t}},s(t)\right),
]
the (L^3_x) norm is scale invariant:
[
\|u(\cdot,t)\|_3=\|W(\cdot,s(t))\|_3.
]
Therefore, if the nonzero-tail lower bound holds uniformly for the relevant similarity phases, then every such physical time slice fails to belong to strong (L^3(\mathbb R^3)), even though its exterior may be uniformly weak-(L^3).

This means the Escauriaza–Seregin–Šverák endpoint criterion cannot be invoked merely from a weak-(L^3) bound. It does **not** contradict that criterion, prove blow-up, or establish that a particular numerical DSS profile has this tail. The actual profile must be shown to satisfy the hypotheses.

## 5. Research use: a precise gate, not a verdict

For any proposed DSS certificate or analytic profile, record separately:

1. Is the leading coefficient (A(s,\omega)) nonzero on a positive-measure angular set?
2. Is the remainder estimate (O(r^{-1-\delta})) uniform in similarity phase?
3. Is the upper bound (O(r^{-1})) also uniform, to obtain weak-(L^3)?
4. Are the physical similarity variables exactly the scale-invariant ones above?
5. Is the profile locally regular enough to control the interior?

If items 1–2 hold, strong (L^3) fails. If items 2–3 and local boundedness hold, weak (L^3) may still hold. These are distinct statements and must not be conflated in an ESS audit.

**Conclusion.** A nonzero (r^{-1}) homogeneous tail with a faster-decaying remainder is exactly at the strong-(L^3) logarithmic divergence threshold, while remaining consistent with weak-(L^3). This clarifies why an (L^3)-endpoint regularity test and a weak-(L^3) tail estimate cannot be substituted for one another.
