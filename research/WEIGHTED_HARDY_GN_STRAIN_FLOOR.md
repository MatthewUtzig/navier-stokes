# Radial-divergence weighted Gagliardo–Nirenberg inequality and strain floor

**Date:** 2026-12-05
**Status:** exact conditional functional estimate; not a profile-existence or blow-up theorem.
**Scope:** smooth, decaying, similarity-time-periodic unforced 3D profiles with the enstrophy identity in `VORTICITY_PROFILE_ENSTROPHY_BALANCE.md`.

## 1. A general radial weighted interpolation lemma

Let (w=w(r)\geq0) be radial on (\mathbb R^3), and define
\[
F_w(r)=\frac1{r^2}\int_0^r s^2w(s)\,ds,
\qquad M_w=\sup_{r>0}F_w(r).
\]
If (M_w<\infty), the radial vector field (X(y)=F_w(|y|)y/|y|) satisfies
\[
\nabla\cdot X=w(|y|),\qquad \|X\|_\infty=M_w.
\]
For compactly supported smooth scalar (f), integration by parts gives
\[
\int w|f|^2
=-2\int fX\cdot\nabla f
\leq2M_w\|f\|_2\|\nabla f\|_2.
\]
Density extends this to (f\in H^1(\mathbb R^3)). Summing components and applying Cauchy–Schwarz gives the same estimate for vector-valued (f\):
\[
\boxed{\int_{\mathbb R^3}w|f|^2
\leq2M_w\|f\|_2\|\nabla f\|_2.}
\tag{1}
\]
This is a scale-breaking weighted interpolation inequality obtained by solving a radial divergence equation. It is not the usual scale-invariant Hardy inequality.
## 2. An explicit constant for (w(r)=(1+r)^{-2})

For this weight,
\[
J(r)=\int_0^r\frac{s^2}{(1+s)^2}\,ds
=r-2\log(1+r)+1-\frac1{1+r},
\qquad F_w(r)=\frac{J(r)}{r^2}.
\]
We prove the rational bound (F_w(r)\leq3/25). Set
\[
h(r)=\frac{3r^2}{25}-J(r).
\]
Then
\[
h'(r)=\frac{6r}{25}-\frac{r^2}{(1+r)^2}
=\frac{r(3r-2)(2r-3)}{25(1+r)^2}.
\]
Thus (h) increases on ([0,2/3]), decreases on ([2/3,3/2]), and increases on ([3/2,\infty)). Its only possible global minima are (r=0) and (r=3/2). We have (h(0)=0), while
\[
h(3/2)=2\log(5/2)-\frac{183}{100}>0.
\]
For the last strict inequality, use the positive atanh series with (a=3/7):
\[
\log(5/2)=2\sum_{k=0}^{\infty}
\frac{a^{2k+1}}{2k+1}
>2\left(\frac37+\frac9{343}+\frac{243}{84035}\right)
=\frac{76926}{84035}.
\]
Consequently (2\log(5/2)>153852/84035>183/100), so (h(r)\geq0) for all (r\geq0). Therefore
\[
\boxed{M_w\leq\frac3{25},\qquad
\int\frac{|f(y)|^2}{(1+|y|)^2}\,dy
\leq\frac6{25}\|f\|_2\|\nabla f\|_2.}
\tag{2}
\]
## 3. Consequence for periodic self-similar vorticity

Let (W(s,y)) be a smooth divergence-free profile, (\Omega=\nabla\times W), and (S=(\nabla W+\nabla W^{\mathsf T})/2). Assume similarity-time periodicity and the spatial decay/regularity needed for the vorticity enstrophy identity. Define
\[
A=\|\Omega\|_{L^2_{s,y}},\qquad
B=\|\nabla\Omega\|_{L^2_{s,y}},\qquad
I=\int_0^P\int_{\mathbb R^3}
\frac{|\Omega|^2}{(1+|y|)^2}\,dy\,ds.
\]
Applying (2) at each (s), then Cauchy–Schwarz in (s), yields
\[
I\leq\frac6{25}\int_0^P
\|\Omega(s)\|_2\|\nabla\Omega(s)\|_2\,ds
\leq\frac6{25}AB.
\tag{3}
\]
The curl of the similarity drift contributes an additional (+\Omega/2): explicitly,
\[
\nabla\times((y\cdot\nabla)W)
=(y\cdot\nabla)\Omega+\Omega.
\]
Together with the separate (+W/2) term, the correct vorticity profile equation has (+\Omega), as recorded in `VORTICITY_PROFILE_ENSTROPHY_BALANCE.md). Its period-averaged identity is
\[
\mathcal T:=
\int_0^P\int\Omega\cdot S\Omega
=\nu B^2+\frac14A^2.
\tag{4}
\]
Define the weighted principal-strain envelope
\[
\Lambda_{\rm pr}
=\operatorname*{ess,sup}_{s,y}
(1+|y|)^2\lambda_{\max}(S(s,y)).
\]
Since (S) is symmetric and trace-free, (\lambda_{\max}(S)\geq0), and
\[
\Omega\cdot S\Omega
\leq\lambda_{\max}(S)|\Omega|^2
\leq\Lambda_{\rm pr}(1+|y|)^{-2}|\Omega|^2.
\]
Combining (3) and (4),
\[
\nu B^2+\frac14A^2
\leq\frac6{25}\Lambda_{\rm pr}AB.
\]
For a nontrivial profile (A,B>0), so
\[
\begin{aligned}
\Lambda_{\rm pr}
&\geq\frac{25}{6}
\left(\frac{A}{4B}+\nu\frac{B}{A}\right)\\
&\geq\boxed{\frac{25}{6}\sqrt{\nu}}.
\end{aligned}
\tag{5}
\]
The same lower bound holds with (\lambda_{\max}(S)) replaced by (\|S\|_F). In the normalized-viscosity convention (\nu=1), every such profile must satisfy (\Lambda_{\rm pr}\geq25/6\), improving the earlier Hardy-based (1/2) floor by a factor of (25/3).

Because (F_w(r)<3/25) for every (r>0), while (F_w\) is continuous and tends to zero at both endpoints (0) and (\infty), in fact (M_w<3/25). The exact (M_w) therefore gives a strictly stronger but not yet explicitly quantified floor (\sqrt{\nu}/(2M_w)>25\sqrt{\nu}/6).

## 4. Scope and verification obligations

- This is a necessary condition for a smooth, spatially decaying, similarity-time-periodic profile. It does not construct a profile or prove that the Alpöge–Buckmaster certificate satisfies the hypotheses.
- The enstrophy identity and period closure are separate hypotheses; the weighted interpolation inequality alone does not imply them.
- A certified upper bound on (\Lambda_{\rm pr}) below (25/6\) for (\nu=1\) would rule out that candidate profile under these assumptions. Passing the bound does not prove existence, stability, smooth-data matching, or blow-up.
- The explicit (3/25) constant is rigorous but not optimal. A sharper certified one-dimensional bound on (M_w) is a possible follow-up.
- The exact-rational checker verifies the derivative factorization, logarithmic lower bound, and AM–GM minimization. It is a regression check, not a substitute for the analytic proof above.

## 5. Alignment-defect refinement

The principal-strain estimate can retain the nonnegative vorticity/strain misalignment defect used in `ENSTROPHY_WEIGHTED_TIME_STRAIN_BOUNDS.md`. Define
\[
D_{\rm align}=\int_0^P\int_{\mathbb R^3}
\left(\lambda_{\max}(S)|\Omega|^2-\Omega\cdot S\Omega\right)\,dy\,ds\geq0.
\]
Then the period identity (4) gives
\[
\int_0^P\int\lambda_{\max}(S)|\Omega|^2
=\nu B^2+\frac14A^2+D_{\rm align}.
\]
The weighted envelope and (3) therefore imply the sharper necessary condition
\[
\boxed{
\Lambda_{\rm pr}\geq\frac{25}{6}
\left(\frac{A}{4B}+\nu\frac{B}{A}
+\frac{D_{\rm align}}{AB}\right)
\geq\frac{25}{6}\sqrt{\nu}
+\frac{25}{6}\frac{D_{\rm align}}{AB}.
}
\]
This refinement is useful when a candidate profile supplies a certified lower bound on the integrated alignment defect. No universal positive lower bound for (D_{\rm align}) is asserted; it may vanish. The result remains a conditional necessary profile constraint.

## 6. Sharper rational bound for the radial constant

The (3/25) estimate above is simple, but the same one-dimensional argument gives a tighter rational bound. Set (c=119/1000) and
\[
h_c(r)=cr^2-J(r),\qquad
h_c'(r)=\frac{r(119r^2-262r+119)}{500(1+r)^2}.
\]
Let (r_+) be the larger root of (q(r)=119r^2-262r+119). Direct rational evaluation gives
\[
q(39/25)=-76/625<0,\qquad
q(781/500)=24359/250000>0.
\]
Since (q'(r)=238r-262>0) on this interval, (r_+\in(39/25,781/500)). Put (r_0=39/25). Then
\[
h_c'(r_0)=-\frac{741}{12800000}.
\]
Moreover,
\[
h_c''(r)=\frac{119}{500}-\frac{2r}{(1+r)^3}
\geq\frac{119}{500}-\frac{2r_0}{(1+r_0)^3}
=\frac{852517}{16384000}>0
\]
for (r\in[r_0,r_+]), since (2r/(1+r)^3) decreases for (r>1/2). Thus (h_c') increases from its negative value at (r_0) to zero at (r_+), and
\[
h_c(r_+)\geq h_c(r_0)
-\frac{741}{12800000}\frac1{500}.
\]
At (r_0), (1+r_0=64/25) and
\[
\log(64/25)=2\operatorname{atanh}(39/89)
=2\sum_{k=0}^{\infty}\frac{(39/89)^{2k+1}}{2k+1}.
\]
The first five positive terms give an exact rational lower bound; substitution into (h_c(r_0)) yields (h_c(r_0)>1/10000). Also
\[
\frac{741}{6400000000}<\frac1{8000000},
\]
so (h_c(r_+)>1/10000-1/8000000>0). The derivative changes sign from positive to negative to positive at the two roots of (q), hence the only possible global minima of (h_c) are (0) and (r_+). Both are nonnegative. Therefore
\[
\boxed{M_w\leq\frac{119}{1000},\qquad
\int\frac{|f|^2}{(1+|y|)^2}\,dy
\leq\frac{119}{500}\|f\|_2\|\nabla f\|_2.}
\tag{6}
\]
This sharpens (2). Repeating the profile argument with (6) gives
\[
\boxed{\Lambda_{\rm pr}\geq\frac{500}{119}\sqrt{\nu}
\approx4.20168067\sqrt{\nu}.}
\]
The alignment-defect refinement in Section 5 sharpens correspondingly to
\[
\Lambda_{\rm pr}\geq\frac{500}{119}
\left(\frac{A}{4B}+\nu\frac BA+
\frac{D_{\rm align}}{AB}\right).
\]
The constant is still not optimal: the exact radial supremum is a one-dimensional maximization problem. The displayed rational bound is the certified result; no floating-point estimate is used in its proof.

## 7. Coarse rational enclosure by monotonicity and interval series

The radial constant can be enclosed much more tightly without floating-point arithmetic. Let
\[
G(r)=2J(r)-\frac{r^3}{(1+r)^2}.
\]
Then
\[
F_w'(r)=-\frac{G(r)}{r^3},\qquad
G'(r)=\frac{r^2(r-1)}{(1+r)^3}.
\]
Also (G(0)=0), (G(1)=11/4-4\log2<0), and (G(r)\to\infty). The strict inequality follows from
\[
\log2=2\sum_{k=0}^{\infty}\frac{(1/3)^{2k+1}}{2k+1}
>2\left(\frac13+\frac1{81}\right)=\frac{56}{81}>\frac{11}{16}.
\]
Since (G') is negative on ((0,1)) and positive on ((1,\infty)), (G) has exactly one positive zero (r_*>1). Thus (F_w) has a unique global maximum at (r_*).

Set
\[
r_L=15669/10000,\qquad r_U=1567/1000.
\]
For rational (r>0), put (a=r/(r+2)). The atanh expansion and its geometric tail give the exact enclosure
\[
L_{12}(r)\leq\log(1+r)\leq
L_{12}(r)+\frac{2a^{25}}{25(1-a^2)},\quad
L_{12}(r)=2\sum_{k=0}^{11}\frac{a^{2k+1}}{2k+1}.
\]
Substitution into (G=2r+2-2/(1+r)-r^3/(1+r)^2-4\log(1+r)) yields
\[
-\frac1{500000}<G(r_L)<-\frac1{1000000},
\qquad
\frac6{1000000}<G(r_U)<\frac7{1000000}.
\]
Hence (r_*\in(r_L,r_U)), and monotonicity gives (|G(r)|<7/1000000) throughout this interval. Since (r>r_L>3/2),
\[
|F_w'(r)|=\frac{|G(r)|}{r^3}
<\frac{7/1000000}{(3/2)^3}
<\frac1{400000}.
\]
The same rational logarithm enclosure gives
\[
F_w(r_L)<\frac{1189028}{10000000}.
\]
As (r_U-r_L=1/10000), the mean-value estimate gives
\[
M_w=F_w(r_*)<
\frac{1189028}{10000000}+\frac1{4000000000}
<\frac{118903}{1000000}.
]
Therefore the strongest explicit rational floor established in this session is
\[
\boxed{
\Lambda_{\rm pr}\geq
\frac{500000}{118903}\sqrt{\nu}
\approx4.2051\sqrt{\nu}.
}
\tag{7}
\]
The coarse and tight exact-rational interval computations are in `check_weighted_hardy_gn_tight_interval.py`. This is a validated one-dimensional constant estimate, not a numerical Navier–Stokes blow-up simulation or a profile-existence proof.

## 8. Corrected near-optimal certified interval for the radial constant

A first version of this enclosure used a misplaced upper endpoint for the zero of (G). Its claimed upper bound for (M_w) was therefore not established and must not be used in the certificate gate. The corrected bracket below uses 20 terms of the rational atanh series.

Set
\[
r_L=156692416/10^8,\qquad r_U=156692417/10^8.
\]
The 20-term logarithm enclosure is
\[
L_{20}(r)\leq\log(1+r)\leq
L_{20}(r)+\frac{2a^{41}}{41(1-a^2)},\quad
L_{20}(r)=2\sum_{k=0}^{19}\frac{a^{2k+1}}{2k+1},\quad a=\frac r{r+2}.
\]
Exact rational substitution into (G) gives
\[
-\frac8{10^{10}}<G(r_L)<-\frac7{10^{10}},
\qquad
\frac7{10^{11}}<G(r_U)<\frac9{10^{11}}.
\]
Since (G) is strictly increasing for (r>1), the unique zero (r_*) lies in this bracket. Throughout it, (|G|<8/10^{10}); since (r>3/2),
\[
|F_w'(r)|=\frac{|G(r)|}{r^3}
<\frac{8/10^{10}}{(3/2)^3}
<\frac1{4\cdot10^9}.
\]
The same 20-term rational logarithm enclosure at (r_L) gives
\[
F_w(r_L)>\frac{11890275173055}{10^{14}}.
\]
The upper enclosure at (r_L), plus the derivative bound over the interval of width (10^{-8}), gives
\[
M_w=F_w(r_*)<F_w(r_L)+\frac{10^{-8}}{4\cdot10^9}
<\frac{11890275173056}{10^{14}}.
\]
Therefore the corrected two-sided certificate is
\[
\boxed{
\frac{11890275173055}{10^{14}}<M_w<
\frac{11890275173056}{10^{14}}.
}
\tag{8}
\]
In particular, the profile strain envelope satisfies
\[
\boxed{
\Lambda_{\rm pr}>
\frac{50000000000000}{11890275173056}\sqrt{\nu}.
}
\tag{9}
\]
The reciprocal uses the upper endpoint in (8), because it is decreasing. All endpoints are rational and checked by `check_weighted_hardy_gn_tight_interval.py`.

## 9. Finite-interval and approximate-recurrence version

Exact similarity-time periodicity is not needed for the underlying estimate. Let ([s_0,s_1]) be any interval on which the vorticity profile is smooth and the integrations by parts are justified. Put
\[
A=\|\Omega\|_{L^2([s_0,s_1]\times\mathbb R^3)},\quad
B=\|\nabla\Omega\|_{L^2([s_0,s_1]\times\mathbb R^3)},\quad
\Delta E=\|\Omega(s_1)\|_2^2-\|\Omega(s_0)\|_2^2.
\]
The enstrophy identity gives the exact finite-interval relation
\[
\int_{s_0}^{s_1}\int\Omega\cdot S\Omega
=\frac12\Delta E+\nu B^2+\frac14A^2.
\]
The radial interpolation estimate is interval-independent, so
\[
\int_{s_0}^{s_1}\int w|\Omega|^2
\leq2M_w AB
<\frac{11890275173056}{50000000000000}AB.
\]
Consequently, whenever the numerator is positive,
\[
\boxed{
\Lambda_{\rm pr}>
\frac{50000000000000}{11890275173056}
\left(\frac{A}{4B}+\nu\frac BA+
\frac{\Delta E}{2AB}\right).
}
\tag{10}
\]
For an exactly relative-periodic profile, the endpoint norms agree because rotations preserve (L^2), so (Delta E=0) and (9) is recovered. For an approximate recurrence with a certified mismatch (|\Delta E|\leq\epsilon AB), one obtains
\[
\Lambda_{\rm pr}>
\frac{50000000000000}{11890275173056}
\left(\sqrt\nu-\frac\epsilon2\right),
\]
provided (epsilon<2\sqrt\nu). This version is suitable for validating approximate numerical profile periods: the endpoint mismatch must be enclosed rigorously rather than silently set to zero.

## 10. Residual-stable certificate condition for approximate profiles

For a numerically represented profile, define its vorticity-equation residual by
\[
R=\partial_s\Omega+\frac12(y\cdot\nabla)\Omega+\Omega
+(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W-\nu\Delta\Omega.
\]
The exact enstrophy calculation, without setting (R=0), gives
\[
\int_{s_0}^{s_1}\int\Omega\cdot S\Omega
=\frac12\Delta E+\nu B^2+\frac14A^2
-\mathcal R,\qquad
\mathcal R=\int_{s_0}^{s_1}\int\Omega\cdot R.
\]
If a validated computation supplies
\[
|\Delta E|\leq\epsilon AB,\qquad
|\mathcal R|\leq\eta AB,
\]
then
\[
\boxed{
\Lambda_{\rm pr}>
\frac{50000000000000}{11890275173056}
\left(\sqrt\nu-\frac\epsilon2-\eta\right),
}
\]
provided the bracket is positive. This follows from
(A/(4B)+\nu B/A\geq\sqrt\nu) and the near-optimal weighted interpolation constant.

This gives a concrete audit contract for an approximate profile certificate: report rigorous enclosures for (A), (B), the weighted principal-strain envelope, the endpoint enstrophy mismatch (Delta E), and the vorticity residual pairing (mathcal R). A small pointwise PDE residual alone is not enough unless its pairing with (Omega) is also rigorously bounded. For an exact relative-periodic solution, both correction terms vanish.

## 11. Machine-checkable profile-certificate gate

`weighted_strain_certificate_gate.py` consumes rational interval enclosures for (A^2), (B^2), (Delta E), the residual pairing, and the weighted principal-strain envelope. It uses the certified interval for (2M_w), computes square-root enclosures with integer arithmetic, and returns one of three outcomes:

- `REJECTED`: every value in the supplied intervals violates the necessary inequality.
- `NECESSARY_CONDITION_PASSED`: the inequality holds throughout the intervals; this is not an existence or blow-up proof.
- `INCONCLUSIVE`: the intervals overlap the boundary and need tightening.

The unit tests in `test_weighted_strain_certificate_gate.py` pass. This gate is intended for the eventual recovery/reconstruction of the Alpöge–Buckmaster numerical profile certificate; it does not fabricate missing certificate data.

The gate also accepts endpoint enstrophy intervals `E0` and `E1` in place of a direct `deltaE` interval, and can derive a conservative residual-pairing interval from an `L2` residual bound using Cauchy–Schwarz.
