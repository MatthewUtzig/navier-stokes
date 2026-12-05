# Period-integrated enstrophy floor from peak persistence

**Date:** 2026-12-05  
**Status:** conditional analytic estimate for a smooth unforced similarity profile.  
**Purpose:** obtain a valid period-integrated enstrophy lower bound without the invalid unweighted time-Hölder step audited in BETCHOV_TIME_HOLDER_OBSTRUCTION.md.

## 1. Profile hypotheses

Let \(W(s,y)\) be a smooth divergence-free unforced Navier–Stokes similarity profile, recurrent up to an orthogonal isometry with period \(P\). Assume the gradient-enstrophy identity
\[
\tfrac12G'(s)+\nu Y(s)^2+N(s)+\tfrac14G(s)=0,
\]
where
\[
G(s)=X(s)^2,\quad X(s)=\|\nabla W(s)\|_2,\quad
Y(s)=\|\Delta W(s)\|_2,
\]
and
\[
N(s)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]
Assume the pointwise Betchov–Talenti estimate
\[
|N(s)|\le C_0 X(s)^{3/2}Y(s)^{3/2},
\qquad C_0=\frac{2}{3^{9/4}\pi}.
\]

Assume also uniform spatial decay constants \(C_1,C_2\):
\[
\|DW(s,y)\|_{\rm op}\le C_1(1+|y|)^{-2},
\qquad
\|D^2W(s,y)\|_{\rm op}\le C_2(1+|y|)^{-3}.
\]
These are supplied by the smooth-profile regularity/decay upgrade (the formal profile predicate in lean/Challenge.lean records the corresponding \(j=1,2\) bounds).

## 2. Uniform spatial bounds

The Frobenius norm of a \(3\times3\) matrix is at most \(\sqrt3\) times its operator norm, and
\[
\int_{\mathbb R^3}(1+|y|)^{-4}\,dy=\frac{4\pi}{3}.
\]
Therefore
\[
X(s)\le X_C:=2\sqrt\pi\,C_1.
\]
Also \(|\Delta W|\le3\|D^2W\|_{\rm op}\), while
\[
\int_{\mathbb R^3}(1+|y|)^{-6}\,dy=\frac{2\pi}{15}.
\]
Hence
\[
Y(s)\le Y_C:=3\sqrt{\frac{2\pi}{15}}\,C_2.
\]

## 3. A uniform Lipschitz bound for enstrophy

Rearranging the pointwise identity,
\[
G'=-2\nu Y^2-2N-\tfrac12G.
\]
The spatial bounds and Betchov–Talenti estimate imply
\[
|G'(s)|\le M_C,
\]
where
\[
M_C:=2\nu Y_C^2+2C_0X_C^{3/2}Y_C^{3/2}
+\tfrac12X_C^2.
\]
This is finite and explicit in \(\nu,C_1,C_2\).

## 4. Peak floor

Let \(s_*\) be a point where the periodic function \(G\) attains its maximum, and write \(X_*=\sqrt{G(s_*)}\). Then \(G'(s_*)=0\), so
\[
\nu Y(s_*)^2+\tfrac14X_*^2
=-N(s_*)\le C_0X_*^{3/2}Y(s_*)^{3/2}.
\]
With \(z=Y(s_*)^2/X_*^2>0\),
\[
X_*\ge C_0^{-1}(\nu z+\tfrac14)z^{-3/4}.
\]
Weighted AM–GM gives
\[
(\nu z+\tfrac14)z^{-3/4}
\ge(4/3)^{3/4}\nu^{3/4}.
\]
Using the displayed \(C_0\),
\[
X_*\ge3\sqrt6\,\pi\,\nu^{3/4},
\qquad
G(s_*)\ge g_0:=54\pi^2\nu^{3/2}.
\]
A sharper peak constant from the fractional-Betchov residual estimate in PR #230 may be substituted for \(3\sqrt6\pi\); the bound here is self-contained with the stated \(C_0\).

## 5. Peak persistence gives a period-integrated floor

Let \(d_P\) be circular distance on the similarity-time period and choose
\[
\delta=\min\left\{\frac P2,\frac{g_0}{2M_C}\right\}.
\]
The derivative bound implies that whenever \(d_P(s,s_*)\le\delta\),
\[
G(s)\ge G(s_*)-M_C\delta\ge\frac{g_0}{2}.
\]
The corresponding arc has measure \(2\delta\) (or is the whole period when \(\delta=P/2\)). Consequently
\[
\boxed{\displaystyle
E:=\int_0^P X(s)^2\,ds
\ge g_0\delta
=\min\left\{\frac{Pg_0}{2},\frac{g_0^2}{2M_C}\right\}.}
\]
Equivalently, the period-average enstrophy obeys
\[
\boxed{\displaystyle
\frac EP\ge
\min\left\{\frac{g_0}{2},\frac{g_0^2}{2M_CP}\right\}.}
\]
This is a valid temporal concentration control: the peak cannot be arbitrarily narrow because the profile equation and uniform spatial decay bound \(G'\).

## 6. Scope

- This does not use or validate the false inequality \(\int X^{3/2}Y^{3/2}\le E^{3/4}A^{3/4}\).
- The result depends on the quantitative uniform decay constants \(C_1,C_2\) and period \(P\); it is not a universal \(E\ge c\nu^{3/2}\) estimate independent of profile bounds.
- The estimate is only as useful as the explicit constants supplied by the profile regularity theorem or certificate.
- It is a necessary profile consistency condition, not a profile construction or a finite-time blow-up proof.

## 7. Reproduction

Run python3 -B research/check_betchov_peak_to_period_enstrophy_floor.py. The checker verifies the exact scalar coefficients and the peak-persistence algebra; the PDE identities and profile decay hypotheses remain analytic proof obligations.
