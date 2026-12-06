# Explicit pointwise pressure-gradient tail for the DSS Bogovskii time residual

- **Task:** NS-07-S5
- **Date:** 2026-12-06
- **Classification:** R1 conditional analytic estimate; rational checker covers coefficient arithmetic and scaling only.
- **Parent:** NS-07 finite-energy localized-DSS-core reconstruction.
- **Related work:** NS-07-S4, `DSS_PROFILE_EQUATION_BOGOVSKII_TIME_DECAY_20261206.md`.

## 1. Result

This note makes the Calderon--Zygmund constant in the profile-equation Bogovskii time-residual estimate explicit. It does not weaken the regularity/tail assumptions in NS-07-S4 and does not construct a profile.

Let \(W=W(s,y)\) be divergence-free on \(\mathbb R^3\), \(C^1\) in \(s\), \(C^2\) in \(y\), and satisfy uniformly in \(s\), for \(r=|y|\ge r_0>0\),
\[
 |W|\le A_0r^{-1},\qquad
 |\nabla W|_F\le A_1r^{-2},\qquad
 |\nabla^2W|_F\le A_2r^{-3}.
\]
Set \(F=W\otimes W\) and assume
\[
 M_0=\sup_s\int_{B_{2r_0}}|\nabla F(s,y)|_F\,dy<\infty.
\]
Use the canonical pressure convention
\[
 P=\sum_{i,j=1}^3 R_iR_jF_{ij},
 \qquad \widehat{R_i f}(\xi)=i\xi_i|\xi|^{-1}\widehat f(\xi).
\]
The tail assumptions imply (F,g_{k,ij}\in L^2(\mathbb R^3)), so this canonical L2 Riesz-transform definition agrees with the distributional kernel representation used below. Define
\[
 G_0=2A_0A_1,\qquad G_1=2(A_1^2+A_0A_2).
\]

For every \(r=|x|\ge4r_0\), the explicit pointwise estimate is
\[
\boxed{
 |\nabla P(s,x)|
 \le \frac{\sqrt3}{r^3}
 \left[
 144G_1+\frac{36}{\pi}M_0+3079G_0
 +144G_0\log\!\left(\frac{r}{4r_0}\right)
 \right].
}
\tag{1.1}
\]
The constants are deliberately conservative. The point is that every coefficient is now accounted for, rather than hidden in an unspecified \(C_P\).

## 2. Kernel and differentiated stress

With the stated Riesz convention, the distribution kernel is
\[
 R_iR_j
 =\operatorname{p.v.}K_{ij}-\frac13\delta_{ij}\delta_0,
 \qquad
 K_{ij}(z)=\frac{3z_iz_j-|z|^2\delta_{ij}}{4\pi|z|^5}.
\]
For all \(i,j\),
\[
 |K_{ij}(z)|\le\frac1{2\pi}|z|^{-3},
 \qquad
 \int_{S^2}(3\theta_i\theta_j-\delta_{ij})\,d\theta=0.
\]
The first inequality follows from \(|3\theta_i^2-1|\le2\) on the diagonal and \(3|\theta_i\theta_j|\le3/2\) off the diagonal.

For \(g_{k,ij}=\partial_kF_{ij}\), the hypotheses give componentwise
\[
 |g_{k,ij}(y)|\le G_0|y|^{-3},\qquad
 |\nabla g_{k,ij}(y)|\le G_1|y|^{-4}
 \quad (|y|\ge r_0).
\tag{2.1}
\]
Also \(\int_{B_{2r_0}}|g_{k,ij}|\le M_0\). Since derivatives commute with Riesz transforms,
\[
 \partial_kP=\sum_{i,j}R_iR_jg_{k,ij}.
\]

## 3. Four-region singular-integral bound

Fix \(|x|=r\ge4r_0\). For each pair \((i,j)\), split the nonlocal principal-value integral into the following regions.

**Near ball: \(|x-y|<r/2\).** The kernel has zero spherical mean, so subtract \(g_{k,ij}(x)\). Along the segment from \(x\) to \(y\), the radius is at least \(r/2\), hence (2.1) gives
\[
 |g_{k,ij}(y)-g_{k,ij}(x)|
 \le16G_1r^{-4}|x-y|.
\]
Consequently
\[
 \frac1{2\pi}16G_1r^{-4}
 \int_{|z|<r/2}|z|^{-2}\,dz
 =16G_1r^{-3}.
\tag{3.1}
\]

**Inner complement: \(|y|\le r/2\).** Here \(|x-y|\ge r/2\), so the kernel is at most \(4/(\pi r^3)\). The core and tail integrals satisfy
\[
 \int_{|y|\le r/2}|g_{k,ij}(y)|\,dy
 \le M_0+4\pi G_0\log\!\left(\frac{r}{4r_0}\right).
\]
This region contributes at most
\[
 r^{-3}\left[\frac4\pi M_0+
 16G_0\log\!\left(\frac{r}{4r_0}\right)\right].
\tag{3.2}
\]

**Middle complement: \(r/2<|y|<2r\), \(|x-y|\ge r/2\).** The kernel is at most \(4/(\pi r^3)\), the stress derivative at most \(8G_0r^{-3}\), and the region's volume is at most \(32\pi r^3/3\). Its contribution is
\[
 \frac{1024}{3}G_0r^{-3}.
\tag{3.3}
\]

**Far tail: \(|y|\ge2r\).** Since \(|x-y|\ge|y|/2\), the kernel is at most \(4/(\pi|y|^3)\). Thus
\[
 \frac{4G_0}{\pi}\int_{|y|\ge2r}|y|^{-6}\,dy
 =\frac23G_0r^{-3}.
\tag{3.4}
\]

The distributional local term contributes at most
\[
 \frac13\sum_{i=1}^3|g_{k,ii}(x)|
 \le G_0r^{-3}.
\tag{3.5}
\]
Summing (3.1)--(3.4) over the nine ordered pairs \((i,j)\), then adding (3.5), gives
\[
 |\partial_kP|
 \le r^{-3}\left[
 144G_1+\frac{36}{\pi}M_0+3079G_0
 +144G_0\log\!\left(\frac{r}{4r_0}\right)
 \right].
\]
Taking the Euclidean norm over \(k=1,2,3\) proves (1.1).

## 4. Explicit profile-equation and Bogovskii constants

Use the similarity convention
\[
 \tau=T-t,\quad s=-\log\tau,\quad y=x/\sqrt\tau,\quad
 u(t,x)=\tau^{-1/2}W(s,y).
\]
The unforced profile equation is
\[
 \mathcal LW+(W\cdot\nabla)W+\nabla P=\nu\Delta W,
 \qquad
 \mathcal L=\partial_s+\tfrac12(1+y\cdot\nabla).
\]
Since \(|\Delta W|\le\sqrt3A_2r^{-3}\) and
\(|(W\cdot\nabla)W|\le A_0A_1r^{-3}\), define
\[
 C_0=\nu\sqrt3A_2+A_0A_1+
 \sqrt3\left(144G_1+\frac{36}{\pi}M_0+3079G_0\right),
 \qquad C_1=144\sqrt3G_0.
\]
Then
\[
 |\mathcal LW(s,y)|
 \le r^{-3}\left[C_0+C_1\log\!\left(\frac r{4r_0}\right)\right],
 \qquad r\ge4r_0.
\tag{4.1}
\]

For a fixed physical cutoff radius \(R_{\rm phys}\), let
\[
 R(s)=R_{\rm phys}e^{s/2},\quad
 A=\{z:1<|z|<2\},\quad
 \widetilde W_R(s,z)=R(s)W(s,R(s)z).
\]
At fixed \(z\), the exact moving-scale identity is
\[
 \partial_s\widetilde W_R
 =R\left[\partial_sW+\tfrac12(W+y\cdot\nabla W)\right]_{y=Rz}
 =R(\mathcal LW)(s,Rz).
\tag{4.2}
\]
For \(R\ge4r_0\), (4.1), \(1<|z|<2\), and
\(|A|=28\pi/3<36\) give
\[
 \boxed{
 \|\partial_s\widetilde W_R\|_{L^2(A)}
 \le6R^{-2}\left[C_0+C_1\log\!\left(\frac R{r_0}\right)\right].
 }
\tag{4.3}
\]

Let \(\chi\) be a fixed smooth radial cutoff equal to one on \(|z|\le1\) and zero on \(|z|\ge2\), so \(\nabla\chi\) is supported in \(A\). Set \(f_R=\nabla\chi\cdot\widetilde W_R\). Since \(\operatorname{div}_z\widetilde W_R=0\),
\[
 \int_A f_R=\int_{\mathbb R^3}\nabla\cdot(\chi\widetilde W_R)=0.
\]
Fix a bounded linear Bogovskii right inverse
\(\mathcal B:L^2_0(A)\to H^1_0(A)^3\), with operator norm \(C_{\mathcal B}\), and set
\[
 b_R=\mathcal B[-f_R],\quad
 B_R(s,y)=R^{-1}b_R(s,y/R).
\]
Linearity and the fixed-domain bound yield
\[
 \|\partial_sb_R\|_{H^1(A)}
 \le C_{\mathcal B}\|\nabla\chi\|_\infty
 \|\partial_s\widetilde W_R\|_{L^2(A)}.
\]
Because \(R_s/R=1/2\), the dilation terms cancel exactly:
\[
 \mathcal LB_R=R^{-1}(\partial_sb_R)(s,y/R).
\]
Therefore
\[
\boxed{
 \|\mathcal LB_R\|_{L^2_y}
 \le6C_{\mathcal B}\|\nabla\chi\|_\infty
 R^{-3/2}
 \left[C_0+C_1\log\!\left(\frac R{r_0}\right)\right].
}
\tag{4.4}
\]
This is the explicit-constant version of the \(O(R^{-3/2}\log R)\) correction estimate in NS-07-S4.

For rational certificate interfaces, the elementary bounds \(3<\pi<22/7\) and \(\sqrt3<7/4\) give
\[
 \overline C_0=
 \frac74\nu A_2+A_0A_1+
 \frac74(144G_1+12M_0+3079G_0),
 \qquad
 \overline C_1=252G_0,
\]
and \(\sqrt{|A|}<6\). Thus \(C_0\le\overline C_0\) and
\(C_1\le\overline C_1\).

## 5. Reproduction

Run:
\`\`\`sh
python3 -B -W error research/check_dss_pressure_gradient_explicit_tail.py
python3 -B -OO -W error research/check_dss_pressure_gradient_explicit_tail.py
git diff --check
\`\`\`

The checker verifies the rational region coefficients, the rational majorants, and the powers of \(R\). It does **not** prove the Calderon--Zygmund kernel formula, the profile tails, or the Bogovskii operator bound; those are analytic hypotheses/arguments above.

## 6. Limitations and next obligation

This is a conditional R1 estimate. It sharpens the pressure part of NS-07-S4 but does not prove that an actual nonzero DSS profile has the stated uniform \(C^2\) spatial tails or core bound. It also does not establish transition-annulus nonlinear matching, stable-manifold persistence, smooth finite-energy initial-data reconstruction, or finite-time breakdown. The next decisive step remains proving those hypotheses for an actual profile and closing the full perturbation/evolution argument.
