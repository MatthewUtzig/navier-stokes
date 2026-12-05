# Moment-based weighted Korn–Betchov closure

**Date:** 2026-12-05  
**Status:** exact identities and a profile-certificate-ready necessary condition.  
**Parent:** WEIGHTED_BETCHOV_IDENTITY_TAIL_DEFECT.md and WEIGHTED_KORN_TAIL_REMAINDER_CLOSURE.md.

## 1. Why replace pointwise derivative tails?

The pointwise-tail version of the weighted Korn closure used
\[
|\nabla W|\le C_1(1+r^2)^{-1}.
\]
That is stronger than the natural finite-energy information and is not implied
by smoothness plus \(W=O(r^{-1})\). The weighted Korn identities actually
need only their integral correction terms. Retaining those terms directly
removes the pointwise derivative-tail constant.

Let
\[
A=\nabla W,\quad S=\tfrac12(A+A^T),\quad
\Omega=\nabla\times W,\quad
\phi_\alpha=(1+r^2)^{\alpha/2},\quad 0<\alpha<1.
\]
Assume \(W\) is smooth, divergence-free, periodic in similarity time up to
an orthogonal isometry, \(W=O(r^{-1})\), and has the finite weighted
enstrophy/dissipation and derivative regularity needed for the integrations
by parts. In particular, the profile class must provide
\(\nabla W\in L^2\) and \(\nabla^2W\in L^2\) (or equivalent decay).

## 2. Keep the exact weighted Korn corrections

The weighted Korn identities give
\[
\Sigma_\alpha-\frac12E_\alpha=K_{0,\alpha},\qquad
D_{S,\alpha}-\frac12D_\alpha=K_{1,\alpha},
\]
where
\[
E_\alpha=\int\phi_\alpha|\Omega|^2,\quad
D_\alpha=\int\phi_\alpha|\nabla\Omega|^2,
\]
\[
\Sigma_\alpha=\int\phi_\alpha|S|^2,\quad
D_{S,\alpha}=\int\phi_\alpha|\nabla S|^2,
\]
\[
K_{0,\alpha}=\int W\otimes W:\nabla^2\phi_\alpha,
\]
\[
K_{1,\alpha}=\sum_{k=1}^3\int
\partial_kW\otimes\partial_kW:\nabla^2\phi_\alpha.
\]
Since
\[
\|\nabla^2\phi_\alpha\|_{\rm op}
\le\frac{\alpha\phi_\alpha}{1+r^2},
\]
it is sufficient to certify direct moment bounds
\[
|K_{0,\alpha}|\le\kappa_0,\qquad
|K_{1,\alpha}|\le\kappa_1.
\tag{1}
\]
For example,
\[
\kappa_0\ge\alpha\int
\frac{\phi_\alpha|W|^2}{1+r^2},\qquad
\kappa_1\ge\alpha\int
\frac{\phi_\alpha|\nabla W|^2}{1+r^2}.
\tag{2}
\]
The second moment is finite whenever \(\nabla W\in L^2\), since
\(\phi_\alpha/(1+r^2)\le1\). The first is finite for the \(1/r\) velocity
tail when \(\alpha<1\).

## 3. Retain the exact weighted Betchov defect

Define
\[
J_\alpha=
\int\nabla\phi_\alpha\cdot
\left(\frac12W\operatorname{tr}(A^2)-A^2W\right),
\qquad \delta_\alpha\ge|J_\alpha|.
\tag{3}
\]
The exact weighted Betchov identity is
\[
\int\phi_\alpha\operatorname{tr}(S^3)
+\frac34\int\phi_\alpha\Omega\cdot S\Omega=J_\alpha.
\]
Therefore
\[
\frac34\int\phi_\alpha\Omega\cdot S\Omega
\le\frac1{\sqrt6}L_\alpha+\delta_\alpha,\qquad
L_\alpha=\int\phi_\alpha|S|^3.
\tag{4}
\]
No pointwise \(C_1\) bound is needed. The moment in (3) is finite under
\(W=O(r^{-1})\) and \(\nabla W\in L^2\), since
\[
|J_\alpha|
\le\frac32\int|\nabla\phi_\alpha||W||A|^2
\le\frac32\alpha C_W\int
\frac{\phi_\alpha|A|^2}{1+r^2}
\le\frac32\alpha C_W\|\nabla W\|_2^2.
\]

## 4. Use the exact weighted enstrophy drift term

For the approximate backward-profile equation
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla W+W)+\nabla q=\mathcal R,
\]
let
\[
r_\alpha(s)=\int\phi_\alpha(\nabla\times\mathcal R)\cdot\Omega
\]
and define the exact weight contribution
\[
\begin{aligned}
\Gamma_\alpha(s)={}&
\frac14\int(\phi_\alpha-y\cdot\nabla\phi_\alpha)|\Omega|^2\\
&-\frac{\nu}{2}\int\Delta\phi_\alpha|\Omega|^2
-\frac12\int(W\cdot\nabla\phi_\alpha)|\Omega|^2.
\end{aligned}
\tag{5}
\]
The weighted enstrophy identity is
\[
\frac12E_\alpha'(s)+\nu D_\alpha(s)+\Gamma_\alpha(s)
=\int\phi_\alpha\Omega\cdot S\Omega+r_\alpha(s).
\tag{6}
\]
At a maximum \(s_*\) of the periodic \(E_\alpha(s)\),
\[
\int\phi_\alpha\Omega\cdot S\Omega
=\nu D_\alpha+\Gamma_\alpha-r_\alpha.
\]
Thus, if certified enclosures give
\[
\Gamma_\alpha(s_*)\ge\Gamma_-,\qquad
|r_\alpha(s_*)|\le R_+,
\]
then
\[
\int\phi_\alpha\Omega\cdot S\Omega
\ge\nu D_\alpha+\Gamma_- -R_+.
\tag{7}
\]
This keeps the actual drift and diffusion corrections instead of replacing
them by a coarse coefficient involving a pointwise tail constant.

## 5. Moment-based Talenti closure

Let
\[
Z_\alpha=\int|\nabla(\sqrt{\phi_\alpha}S)|^2.
\]
Talenti's sharp Sobolev inequality and Kato's inequality give
\[
L_\alpha\le C_T^{3/2}\Sigma_\alpha^{3/4}Z_\alpha^{3/4},
\qquad C_T=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Also,
\[
Z_\alpha\le2D_{S,\alpha}+\frac{\alpha^2}{8}\Sigma_\alpha.
\]
Using the direct Korn corrections (1),
\[
\Sigma_\alpha\le\frac12E_\alpha+\kappa_0,\qquad
D_{S,\alpha}\le\frac12D_\alpha+\kappa_1.
\]
Consequently,
\[
\boxed{
L_\alpha\le C_T^{3/2}
\left(\frac12E_\alpha+\kappa_0\right)^{3/4}
\left(D_\alpha+2\kappa_1+\frac{\alpha^2}{16}E_\alpha
+\frac{\alpha^2}{8}\kappa_0\right)^{3/4}.
}\tag{8}
\]

Combining (4), (7), and (8) gives the profile-certificate-ready inequality
\[
\boxed{
\begin{aligned}
\frac34\left[\nu D_\alpha+\Gamma_- -R_+\right]
\le{}&
C_*
\left(\frac12E_\alpha+\kappa_0\right)^{3/4}\\
&\times
\left(D_\alpha+2\kappa_1+\frac{\alpha^2}{16}E_\alpha
+\frac{\alpha^2}{8}\kappa_0\right)^{3/4}
+\delta_\alpha,
\end{aligned}
}\tag{9}
\]
where
\[
C_*=\frac{C_T^{3/2}}{\sqrt6}
=\frac{\sqrt2}{3^{5/4}\pi}.
\]
Unlike the previous pointwise-tail closure, (9) requires no \(C_1\) and
does not replace the actual drift term by a coarse \(C_W\)-dependent
constant. The inputs \(\kappa_0,\kappa_1,\Gamma_-,R_+,\delta_\alpha\)
are direct weighted integral enclosures.

## 6. Eliminate weighted dissipation

Set
\[
A_0=\frac12E_\alpha+\kappa_0,\qquad
B_0=2\kappa_1+\frac{\alpha^2}{16}E_\alpha
+\frac{\alpha^2}{8}\kappa_0,
\]
\[
K=\delta_\alpha-\frac34(\Gamma_- -R_+).
\]
Then (9) requires
\[
F(D_\alpha):=
C_*A_0^{3/4}(D_\alpha+B_0)^{3/4}
-\frac34\nu D_\alpha+K\ge0.
\]
With
\[
Q=\frac{C_*^4A_0^3}{\nu^4}
=\frac{4A_0^3}{243\pi^4\nu^4},
\]
the maximum over \(D_\alpha\ge0\) is
\[
\boxed{
F_{\max}=
\begin{cases}
C_*A_0^{3/4}B_0^{3/4}+K,&Q\le B_0,\\[1mm]
\frac14\nu Q+\frac34\nu B_0+K,&Q>B_0.
\end{cases}
}\tag{10}
\]
A necessary condition is \(F_{\max}\ge0\). If an outward-rounded interval
upper bound for \(F_{\max}\) is negative, the candidate profile is excluded.

## 7. Why this is more applicable

The new closure replaces pointwise tail assumptions by directly certifiable
integral moments:
- \(\kappa_0,\kappa_1\): weighted Korn corrections;
- \(\delta_\alpha\): weighted Betchov defect;
- \(\Gamma_-\): exact weighted drift-diffusion contribution;
- \(R_+\): residual pairing;
- \(E_\alpha\): peak weighted enstrophy.

The profile's \(1/r\) velocity tail and finite \(\dot H^1,\dot H^2\) control
are sufficient for the correction moments to be finite. No claim is made
that the Alpöge–Buckmaster certificate supplies these numerical enclosures;
that remains to be checked against its actual profile data.

This is a necessary profile constraint and a route to certificate-based
exclusion, not a profile construction or a finite-time blow-up proof.
