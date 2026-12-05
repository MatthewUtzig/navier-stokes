# Betchov–fractional Sobolev enstrophy bound

**Date:** 2026-12-05
**Status:** analytical improvement with exact-rational coefficient regression.
**Scope:** conditional necessary estimate for smooth, decaying, divergence-free whole-space fields and smooth similarity-periodic profiles. It is not a profile construction or a blow-up theorem.

## 1. Main result

Let \(u:\mathbb R^3\to\mathbb R^3\) be smooth, divergence-free, and sufficiently decaying for the Betchov integration identity. Write
\[
A=\nabla u,\qquad S=\tfrac12(A+A^{\mathsf T}),\qquad
K=\tfrac12(A-A^{\mathsf T}),\qquad \omega=\nabla\times u,
\]
and set
\[
X=\|\nabla u\|_2,\qquad Y=\|\Delta u\|_2.
\]
For
\[
N_{\rm adv}(u)=\int_{\mathbb R^3}(u\cdot\nabla)u\cdot(-\Delta u)\,dx,
\]
the integrated Betchov identity and the sharp trace-free matrix inequality give
\[
|N_{\rm adv}(u)|\le \frac4{3\sqrt6}\int |S|_F^3\,dx.
\tag{1}
\]

The existing estimate bounded the cubic strain integral using the order-one Talenti inequality followed by \(L^2\)-\(L^6\) interpolation. A sharper explicit route uses the sharp order-one-half fractional Sobolev inequality:
\[
\boxed{
|N_{\rm adv}(u)|
\le \frac{1}{3\sqrt6\,\pi}\,
X^{3/2}Y^{3/2}.
}
\tag{2}
\]
This replaces the previous coefficient \(2/(3^{9/4}\pi)\) by a factor
\[
\frac{C_{\rm new}}{C_{\rm old}}
=\frac{3^{3/4}}{2\sqrt2}
\approx 0.806.
\]
Thus the cubic coefficient is about \(19.4\%\) smaller. The composite constant is an explicit valid bound; it is not claimed to be the optimal strain Gagliardo–Nirenberg constant.

## 2. Sharp fractional Sobolev input

For scalar \(g\in\dot H^{1/2}(\mathbb R^3)\), the sharp fractional Sobolev inequality is
\[
\|g\|_3\le C_{1/2}\|(-\Delta)^{1/4}g\|_2,
\qquad
C_{1/2}=2^{-1/6}\pi^{-1/3}.
\tag{3}
\]
This is the \(d=3,s=1/2\) sharp Hardy–Littlewood–Sobolev / fractional Sobolev inequality (Lieb, *Annals of Mathematics* 118 (1983), 349–374).

The extremizer can be taken as \(g_0(x)=(1+|x|^2)^{-1}\). The fractional Laplacian identity
\[
(-\Delta)^{1/2}g_0=2(1+|x|^2)^{-2}
\]
and the beta-integral evaluations
\[
\int_{\mathbb R^3}g_0^3\,dx=\frac{\pi^2}{4},
\qquad
\int_{\mathbb R^3}g_0(-\Delta)^{1/2}g_0\,dx=\frac{\pi^2}{2}
\]
give \(C_{1/2}^6\pi^2=1/2\), equivalently the constant in (3). The sharpness assertion in (3) is the classical fractional Sobolev theorem; the displayed extremizer verifies its normalization.

## 3. Interpolation and Kato

For \(g\in H^1(\mathbb R^3)\), Fourier Cauchy–Schwarz gives
\[
\begin{aligned}
\|g\|_{\dot H^{1/2}}^2
&=\int_{\mathbb R^3}|\xi|\,|\widehat g(\xi)|^2\,d\xi\\
&\le
\left(\int|\widehat g|^2\right)^{1/2}
\left(\int|\xi|^2|\widehat g|^2\right)^{1/2}\\
&=\|g\|_2\|\nabla g\|_2.
\end{aligned}
\tag{4}
\]
Take \(g=|S|_F\). The matrix Kato inequality gives
\[
|\nabla |S|_F|\le|\nabla S|_F
\quad\text{a.e.}
\]
Therefore (3)–(4) imply
\[
\begin{aligned}
\int |S|_F^3\,dx
&=\|\,|S|_F\,\|_3^3\\
&\le C_{1/2}^3
\|S\|_2^{3/2}\|\nabla S\|_2^{3/2}\\
&=\frac1{\sqrt2\,\pi}
\|S\|_2^{3/2}\|\nabla S\|_2^{3/2}.
\end{aligned}
\tag{5}
\]
Here \(C_{1/2}^3=1/(\sqrt2\,\pi)\).

## 4. Exact symmetric-gradient norm conversion

For divergence-free \(u\), the Fourier symbol of the symmetric gradient is
\[
\widehat S(\xi)=\frac i2
\bigl(\xi\otimes\widehat u+\widehat u\otimes\xi\bigr),
\qquad \xi\cdot\widehat u=0.
\]
Consequently
\[
|\widehat S(\xi)|_F^2
=\frac12|\xi|^2|\widehat u(\xi)|^2.
\]
Integrating, and then multiplying the symbol identity by \(|\xi|^2\), yields
\[
\boxed{
\|S\|_2^2=\tfrac12X^2,\qquad
\|\nabla S\|_2^2=\tfrac12Y^2.
}
\tag{6}
\]
Substitution in (5) gives
\[
\int |S|_F^3
\le \frac1{\sqrt2\pi}\,2^{-3/2}X^{3/2}Y^{3/2}
=\frac1{4\pi}X^{3/2}Y^{3/2}.
\]
Combining with (1) proves (2).

The fractional Sobolev constant (3) is sharp, but neither the Fourier interpolation (4) nor the full chain is asserted to be attained by a nonzero symmetric gradient. This is a strict improvement over the previous explicit bound, not a claim of optimality.

## 5. Improved exact-profile peak-enstrophy floor

Assume a smooth, decaying, similarity-periodic unforced profile satisfies the profile enstrophy identity
\[
\tfrac12G'(s)+\nu Y(s)^2+N_{\rm adv}(s)+\tfrac14G(s)=0,
\quad
G(s)=X(s)^2.
\]
At a nonzero full-period maximum \(s_*\), \(G'(s_*)=0\), so
\[
\nu Y_*^2+\tfrac14X_*^2
=-N_{\rm adv}(s_*)
\le \frac{1}{3\sqrt6\pi}X_*^{3/2}Y_*^{3/2}.
\]
Writing \(z=(Y_*/X_*)^2>0\), this implies
\[
X_*\ge 3\sqrt6\pi\,
\frac{\nu z+1/4}{z^{3/4}}.
\]
The minimum occurs at \(z=3/(4\nu)\). Thus
\[
\boxed{
\max_s\|\nabla W(s)\|_2
\ge \frac{12}{3^{1/4}}\pi\nu^{3/4}.
}
\tag{7}
\]
Equivalently,
\[
\boxed{
\max_s\|\nabla W(s)\|_2^2
\ge 48\sqrt3\,\pi^2\nu^{3/2}.
}
\tag{8}
\]
The previous Betchov–Talenti floor was \(3\sqrt6\pi\nu^{3/4}\), with squared coefficient \(54\pi^2\). The new amplitude floor is larger by \(2\sqrt2/3^{3/4}\), and its squared coefficient is larger by \(8\sqrt3/9\).

## 6. Residual-aware extension

Suppose instead
\[
\mathcal L(W,q)=\mathcal R,\qquad \nabla\cdot W=0,
\]
with the same profile regularity, decay and orthogonal-periodicity assumptions as the residual-aware enstrophy identity. Define
\[
e(s)=\langle\nabla\times\mathcal R(s),\Omega(s)\rangle
=\langle\mathcal R(s),-\Delta W(s)\rangle,
\quad
\Omega=\nabla\times W.
\]
Assume the genuinely uniform-in-s condition
\[
|e(s)|\le\theta X(s)^2,\qquad 0\le\theta<\tfrac14.
\tag{9}
\]
At a full-period maximum of \(G=X^2\), the residual enstrophy identity gives
\[
\nu Y_*^2+\bigl(\tfrac14-\theta\bigr)X_*^2
\le |N_{\rm adv}(s_*)|.
\]
Using (2), and minimizing over \(z=(Y_*/X_*)^2\), gives
\[
\boxed{
\max_s\|\nabla W(s)\|_2
\ge
\frac{12\sqrt2}{3^{1/4}}\,
\pi\nu^{3/4}
\bigl(\tfrac14-\theta\bigr)^{1/4}.
}
\tag{10}
\]
Equivalently,
\[
\boxed{
\max_s\|\nabla W(s)\|_2^4
\ge
27648\,\pi^4\nu^3
\bigl(\tfrac14-\theta\bigr).
}
\tag{11}
\]
At \(\theta=0\), (10) reduces to (7). The previous residual-aware fourth-power coefficient was \(11664\); the new coefficient \(27648\) is larger by \(64/27\).

The uniform pairing condition (9) is not implied by an integrated space-time residual norm or finitely many time samples. It must be independently certified over the full similarity period, including interpolation and spatial-tail errors.

## 7. Scope and limitations

- The estimate is for \(\mathbb R^3\) with the whole-space fractional Sobolev constant. A torus requires a separate periodic, mean-zero fractional Sobolev constant.
- The Betchov identity and profile enstrophy identity retain their own smoothness, decay, pressure and boundary-flux hypotheses. The fractional estimate does not supply those hypotheses.
- The residual extension requires (9) uniformly in similarity time; it is not a consequence of a period-integrated residual budget.
- This is a necessary profile-amplitude bound. It does not construct a DSS profile, validate the Alpöge–Buckmaster certificate, prove perturbative stability, construct smooth finite-energy initial data, or establish finite-time blow-up.
- The composite constant in (2) is not claimed optimal. A sharper matrix-valued Gagliardo–Nirenberg inequality may still improve it.

## 8. Reproducibility

Run from the repository root:

\`\`\`sh
python3 -B -W error research/check_betchov_fractional_sobolev_enstrophy_floor.py
python3 -B -O -W error research/check_betchov_fractional_sobolev_enstrophy_floor.py
python3 -B -OO -W error research/check_betchov_fractional_sobolev_enstrophy_floor.py
\`\`\`

The companion checks exact algebraic constants, extremizer normalization, Kato/Cauchy regressions, Fourier norm conversions, and residual-aware AM–GM optimization. It does not replace the analytic fractional Sobolev theorem or certify a Navier–Stokes profile.
