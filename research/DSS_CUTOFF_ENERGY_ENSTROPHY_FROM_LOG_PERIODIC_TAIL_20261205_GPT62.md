# Corrected DSS cutoff energy–enstrophy scaling from the log-periodic tail

**Date:** 2026-12-05
**Status:** conditional consequence of the smooth profile and its characteristic tail; not a profile-existence or blow-up theorem.
**Purpose:** derive the cutoff-data scaling from the actual time-recurrent profile tail, without assuming that the physical initial slice is exactly spatially DSS.
**Source target:** Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, revision `ad53419`, profile bounds (1.3), Eulerian scaling (1.4), Remark 1.2, Proposition 2.1, Proposition 7.11 and Section 5.1 / Lemma 5.1; the zero-tail exclusion uses the Escauriaza–Seregin–Šverák endpoint theorem.

## 1. Profile hypotheses and the characteristic tail

Let \(W,q\) be a smooth, nonzero, relatively periodic solution of the backward profile equation
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W-\Delta W
 +(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3),\quad P>0.
\]
Assume the uniform far-field bounds
\[
|W|\lesssim r^{-1},\quad |\nabla W|\lesssim r^{-2},\quad
|D^2W|+|\nabla q|\lesssim r^{-3}.
\tag{1}
\]
The pressure gauge used below additionally has \(|q|\lesssim r^{-2}\) when the zero-tail case is tested by the Escauriaza–Seregin–Šverák endpoint theorem.

Put \(r=|y|\), \(\rho=\log r\), \(\theta=y/r\), and \(F(s,\rho,\theta)=rW(s,r\theta)\). The similarity drift cancels exactly:
\[
r\left(\frac12W+\frac12y\cdot\nabla W\right)
=\frac12\partial_\rho F.
\]
Multiplying the profile equation by \(r\) gives
\[
\left(\partial_s+\frac12\partial_\rho\right)F
=e^{-2\rho}\mathcal R(s,\rho,\theta),
\qquad |\mathcal R|\le C,
\tag{2}
\]
where the bound follows from (1). Along characteristics, define
\[
H(s,\eta,\theta)=F(s,\eta+s/2,\theta).
\]
Then \(|\partial_sH|\le Ce^{-2\eta-s}\), which is integrable as \(s\to\infty\). Hence the limit
\[
A(\eta,\theta)=\lim_{s\to\infty}F(s,\eta+s/2,\theta)
\]
exists uniformly in \(\theta\) and locally uniformly in \(\eta\), and
\[
\boxed{W(s,r\theta)=r^{-1}A(\log r-s/2,\theta)+O(r^{-3})}
\tag{3}
\]
uniformly in similarity phase and angle.

The recurrence of \(W\) implies
\[
A(\eta-P/2,\theta)=QA(\eta,Q^{-1}\theta).
\]
Thus each spherical moment
\[
a_p(\eta)=\int_{S^2}|A(\eta,\theta)|^p\,d\theta
\]
is periodic with period \(P/2\), even when the vector coefficient rotates. Define
\[
C_p=2\int_0^{P/2}a_p(\eta)\,d\eta.
\tag{4}
\]

## 2. Positivity of the leading tail

The cutoff scaling below needs \(C_2>0\), not merely the upper bound \(|W|\lesssim r^{-1}\). Under the pressure decay in (1), the zero-tail alternative is excluded as follows.

If \(C_2=0\), continuity and nonnegativity imply \(A\equiv0\), so (3) improves the velocity tail to \(W=O(r^{-3})\). The exact similarity field
\[
u^*(t,x)=(T-t)^{-1/2}
 W\!\left(\log\frac{T}{T-t},\frac{x}{\sqrt{T-t}}\right)
\]
then has finite kinetic energy, finite total dissipation, and strong terminal trace \(u^*(T)=0\) in \(L^2\). On compact time intervals below \(T\), its tails obey \(|u^*|\lesssim |x|^{-3}\), \(|\nabla u^*|\lesssim |x|^{-2}\), and \(|p^*|\lesssim |x|^{-2}\). A spatial cutoff in the local energy identity has convective, pressure, and viscous boundary fluxes of orders \(O(R^{-7})\), \(O(R^{-3})\), and \(O(R^{-3})\), respectively, so the suitable-solution energy inequality extends through \(T\). The pressure is locally \(L^{3/2}\) in space-time because its spatial integral grows at most logarithmically in \((T-t)^{-1}\). Also \(\|u^*(t)\|_3=\|W(s)\|_3\) is uniformly bounded, since the improved \(r^{-3}\) tail is in \(L^3\) and the profile is relatively periodic.

The endpoint regularity theorem of Escauriaza–Seregin–Šverák would therefore make \(u^*\) regular at \(T\). This contradicts nontriviality: some phase has nonzero gradient on a ball, relative periodicity repeats that positive local gradient norm, and similarity scaling gives
\[
\|\nabla u^*(t)\|_{L^2(B_{R\sqrt{T-t}})}
=(T-t)^{-1/4}\|\nabla W(s)\|_{L^2(B_R)},
\]
which diverges along repeated phase intervals. Consequently
\[
\boxed{C_2>0.}
\tag{5}
\]
This zero-tail exclusion is conditional on the stated pressure gauge and the suitable-solution justification; it is not a numerical-certificate verification.

Finite-measure Hölder on \([0,P/2]\times S^2\), with measure \(2\,d\eta\,d\theta\) of total mass \(4\pi P\), yields
\[
\boxed{C_3\ge(4\pi P)^{-1/2}C_2^{3/2}>0.}
\tag{6}
\]

## 3. The physical initial slice and geometric shells

At physical time zero, \(s=0\) and
\[
u^*(0,x)=T^{-1/2}W(0,x/\sqrt T).
\]
Equation (3) therefore gives
\[
\boxed{u^*(0,r\theta)=r^{-1}A(\log r-\tfrac12\log T,\theta)
 +O(T r^{-3}).}
\tag{7}
\]
The time recurrence of \(W\) relates different physical times; it does **not** imply an exact spatial-DSS identity for the fixed slice \(u^*(0,\cdot)\). The shell argument below uses only the log-periodic asymptotic tail (7).

Set \(\Lambda=e^{P/2}>1\). Choose \(r_*>0\) beyond the far-field threshold and define
\[
J_2=\int_{r_*}^{\Lambda r_*}a_2(\log r-\tfrac12\log T)\,dr,
\]
\[
J_3=\int_{r_*}^{\Lambda r_*}r^{-1}a_3(\log r-\tfrac12\log T)\,dr.
\]
Since \(a_2\) is nonnegative and periodic over the logarithmic interval of length \(P/2\),
\[
\boxed{J_2\ge r_*\,C_2/2>0.}
\tag{8}
\]
With \(d\eta=dr/r\), the same full-period identity gives
\[
\boxed{J_3=C_3/2>0.}
\tag{9}
\]
For \(A_k=\{\Lambda^k r_*<|x|<\Lambda^{k+1}r_*\}\), change variables \(r=\Lambda^k\rho\). The leading term in (7) has exactly the same spherical moment on every logarithmic period. The remainder in (7) contributes \(O(r^{-p-2})\) to \(|u^*|^p\), for \(p=2,3\). Consequently
\[
\boxed{
I_{p,k}:=\int_{A_k}|u^*(0,x)|^p\,dx
=\Lambda^{k(3-p)}J_p+O(\Lambda^{k(1-p)}),
\qquad p=2,3.
}
\tag{10}
\]
In particular,
\[
I_{2,k}=\Lambda^kJ_2+O(\Lambda^{-k}),
\qquad
I_{3,k}=J_3+O(\Lambda^{-2k}).
\tag{11}
\]
The relative shell error is \(O(\Lambda^{-2k})\). Thus, for all sufficiently large \(k\),
\[
I_{2,k}\ge\tfrac12J_2\Lambda^k,
\qquad
I_{3,k}=J_3+O(\Lambda^{-2k}).
\tag{12}
\]

## 4. Transfer to the smooth compactly supported cutoff data

Use the paper's divergence-free vector-potential cutoff
\[
\bar u_R(t)=\nabla\times(\eta(x/R)\mathcal A(t,x)),
\qquad
\nabla\times\mathcal A=u^*.
\]
It is smooth, compactly supported in \(B_R\), equals \(u^*\) on \(B_{R/2}\), and satisfies
\[
\|\bar u_R(0)-u^*(0)\|_{\dot H^1}\le K R^{-1/2},
\qquad \|\bar u_R(0)\|_2^2\le C R.
\tag{13}
\]
On the transition annulus, the explicit vector-potential estimate gives \(|\bar u_R(0,x)|\le (2+M_1)C_0/R\), so its \(L^3\)-cubed contribution is \(O(1)\); the core contributes \(O(\log R)\) by \(|u^*|\lesssim r^{-1}\). Let the finite-dimensional stability correction be \(\gamma_R\), supported in a fixed ball \(B_{R_E}\), with uniformly bounded \(L^2\), \(L^3\), and \(\dot H^1\) norms. Set
\[
u_0^{(R)}=\bar u_R(0)+\gamma_R.
\]
Choose \(r_*>R_E\), so every shell \(A_k\subset B_{R/2}\setminus B_{R_E}\) is unchanged by both the cutoff and the correction. Let
\[
K_R=\left\lfloor\log_\Lambda\frac{R}{2r_*}\right\rfloor-1,
\]
the largest index whose complete shell lies in \(B_{R/2}\).

For all sufficiently large \(R\), equations (8), (12), and \(\Lambda^{K_R}>R/(2\Lambda^2r_*)\) give
\[
\begin{aligned}
\|u_0^{(R)}\|_2^2
&\ge\sum_{k=k_0}^{K_R}I_{2,k}
\ge\frac{J_2}{2}\sum_{k=k_0}^{K_R}\Lambda^k\\
&\ge\frac{J_2}{2}\Lambda^{K_R}
>\frac{J_2}{4\Lambda^2r_*}R
\ge\frac{C_2}{8\Lambda^2}R.
\end{aligned}
\tag{14}
\]
For \(p=3\), the errors in (11) are summable, so the complete unchanged shells contribute
\[
\sum_{k=k_0}^{K_R}I_{3,k}
=J_3(K_R-k_0+1)+O(1)
=\frac{C_3}{P}\log R+O(1).
\tag{15}
\]
The fixed inner core, the incomplete outer shell, the cutoff transition annulus, and the fixed-support correction each contribute only \(O(1)\): for the incomplete shell use \(|u^*|\lesssim r^{-1}\), whose cubic radial integral over one logarithmic period is bounded. Therefore (15) is an equality for the full cutoff datum, not just a lower bound. Its coefficient is the same phase-averaged logarithmic coefficient as the characteristic-tail formula.

## 5. Enstrophy: upper and lower bounds

The profile gradient is square-integrable because \(|\nabla u^*(0,x)|\lesssim(1+|x|)^{-2}\). Combining this with (13) and the bounded finite-dimensional correction gives
\[
\|\nabla u_0^{(R)}\|_2=O(1).
\tag{16}
\]
For a lower bound, \(C_2>0\) means that the leading tail in (7) is nonzero on arbitrarily large logarithmic shells. If \(\nabla u^*(0,\cdot)\) vanished throughout the exterior of \(B_{R_E}\), then \(u^*(0,\cdot)\) would be constant there; its decay would force it to be zero, contradicting the nonzero tail. Hence there is a fixed annulus \(A_g\subset\mathbb R^3\setminus B_{R_E}\) with
\[
g_*:=\int_{A_g}|\nabla u^*(0,x)|^2\,dx>0.
\]
For all sufficiently large \(R\), this annulus lies in \(B_{R/2}\), where the cutoff equals the profile, and the correction vanishes. Thus
\[
\boxed{g_*\le\|\nabla u_0^{(R)}\|_2^2\le C.}
\tag{17}
\]
Since \(u_0^{(R)}\) is smooth, compactly supported and divergence-free,
\[
\|\omega_0^{(R)}\|_2^2
=\|\nabla\times u_0^{(R)}\|_2^2
=\|\nabla u_0^{(R)}\|_2^2.
\]

## 6. Combined conclusion and claim boundary

Under the profile-tail positivity, vector-potential cutoff, and bounded finite-dimensional correction hypotheses,
\[
\boxed{
\|u_0^{(R)}\|_2^2=\Theta(R),\qquad
\|u_0^{(R)}\|_3^3=\frac{C_3}{P}\log R+O(1),\qquad
\|\nabla u_0^{(R)}\|_2^2
=\|\omega_0^{(R)}\|_2^2=\Theta(1).
}
\tag{18}
\]
This quantifies the initial-data cost of the smooth cutoff family: kinetic energy grows linearly, critical \(L^3\) mass grows logarithmically, and initial enstrophy stays bounded above and below. It does **not** bound enstrophy at later times and does not establish the profile or its numerical certificate.

The proof uses the actual log-periodic asymptotic tail and its positive spherical trace. It does not assume the generally unavailable identity \(u^*(0,\Lambda x)=\Lambda^{-1}Q u^*(0,x)\) for a fixed physical initial slice. The characteristic expansion and \(C_2>0\) still depend on the second-derivative/pressure-tail hypotheses and the endpoint regularity argument; the unavailable certificate-to-profile computation remains the decisive external proof obligation.

**Classification:** conditional quantitative localization result, not an independent blow-up construction.
