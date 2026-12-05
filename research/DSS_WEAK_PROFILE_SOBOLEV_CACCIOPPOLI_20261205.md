# Sobolev absorption removes local \(L^\infty\) profile coefficients from DSS Caccioppoli

**Date:** 2026-12-05

**Status:** conditional analytic improvement; no local boundedness of \(W\) or \(\nabla W\) is assumed.

**Target:** weak-\(L^3\) DSS profile matched to an actual smooth unforced Navier–Stokes trajectory.

## 1. Result

The \(L^{3,2}\) pressure/Caccioppoli criterion can be closed without the local profile assumptions
\[
\Gamma_W=\mathop{\rm ess\,sup}_s\|\nabla W(s)\|_{L^\infty(B_{2R})}<\infty,
\qquad
M_W^{\rm loc}=\mathop{\rm ess\,sup}_s
\|W(s)\|_{L^\infty(\operatorname{supp}\nabla\phi)}<\infty.
\]
Instead use the weak-profile receipts already present in the profile predicate:
\[
\mathop{\rm ess\,sup}_s\|W(s)\|_{L^6(\mathbb R^3)}\le M_6,
\qquad
\mathop{\rm ess\,sup}_s
\int_{\mathbb R^3}|\nabla W(s,y)|_{\rm op}^2\,dy\le C_G.
\tag{1.1}
\]
The gradient term is handled by a compactly supported Sobolev estimate and Young absorption. The local velocity term is handled by finite-volume Hölder.

The resulting Caccioppoli bound still implies \(G_n\to0\) when the \(L^{3,2}\) tracking error \(e_n\to0\) and the profile residual satisfies \(e_n\rho_n\to0\). Thus the BKM transfer from the \(L^{3,2}\) criterion remains available without \(\Gamma_W\) or \(M_W^{\rm loc}\).

## 2. Setup and receipts

Let \(I_n\) be a similarity-time period of length \(P\), \(E=U-W\), and
\[
e_n=\mathop{\rm ess\,sup}_{s\in I_n}\|E(s)\|_{L^{3,2}(\mathbb R^3)}.
\]
Let \(0\le\phi\le1\) be smooth, supported in \(B_{2R}\), and equal to one on \(B_R\), where \(R\ge1\) is an integer. Put
\[
C_\phi=\|\nabla\phi\|_\infty,\qquad
D_\phi=\|y\cdot\nabla\phi\|_\infty,\qquad
G_n^2=\int_{I_n}\int_{\mathbb R^3}
 \phi^2|\nabla E|^2\,dy\,ds.
\tag{2.1}
\]
In particular, \(G_n\) controls \(\nabla E\) on \(B_R\). Let
\[
\rho_n=\int_{I_n}\|R_W(s)\|_{L^2(B_{2R})}\,ds,
\]
where \(R_W\) is the profile-equation residual and is zero for an exact profile.

Use the already established \(L^{3,2}\) pressure receipt
\[
\|\Pi E\|_1\le4C_{\mathcal T}M e_n^2,
\tag{2.2}
\]
where \(M\) is a uniform combined weak-\(L^3\) bound for \(U,W\), and \(C_{\mathcal T}\) is the tensor double-Riesz operator norm on \(L^{3/2,2}\). Fix the conservative Sobolev receipt \(S_3=1\) in
\[
\|F\|_{L^6(\mathbb R^3)}
 \le S_3\|\nabla F\|_{L^2(\mathbb R^3)}
\quad(F\in \dot H^1,\ \text{compactly supported}).
\tag{2.3}
\]
Indeed, the Aubin–Talenti sharp scalar constant is
\(S_3^*=2^{2/3}/(\sqrt3\,\pi^{2/3})<1\); Kato's inequality gives the same upper bound for vector fields. Thus \(S_3=1\) is a valid rational upper receipt. The tensor pressure norm \(C_{\mathcal T}\) remains an external analytic receipt.

The \(L^{3,2}\) embedding from the preceding criterion gives
\[
\|E(s)\|_3\le2e_n,\qquad
\|E(s)\|_{L^2(B_{2R})}
 \le2|B_{2R}|^{1/6}e_n.
\tag{2.4}
\]
If the formal profile predicate stores the sixth-power receipt
\(\int |W(s)|^6\le C_6\), take any certified rational
\(M_6\ge C_6^{1/6}\). If \(W\) also has a uniform weak-\(L^3\) receipt
\(M_W\) and \(e_n\) is uniformly bounded, then \(U=W+E\) has one as well:
\[
\|E(s)\|_{3,\infty}\le\|E(s)\|_3\le2e_n,\qquad
\|U(s)\|_{3,\infty}\le
2^{1/3}\big(M_W+2e_n\big).
\]
Thus the combined \(M\) in (2.2) follows from the profile weak-\(L^3\)
receipt and bounded \(L^{3,2}\) tracking.

## 3. Replace the local \(L^\infty\) velocity bound

The annular velocity term in the localized relative-energy identity is bounded by
\[
\begin{aligned}
I_{W,n}
&:=C_\phi\int_{I_n}\int_{\operatorname{supp}\nabla\phi}
 |W||E|^2\,dy\,ds\\
&\le C_\phi M_6
 \int_{I_n}\|E(s)\|_{L^{12/5}(B_{2R})}^2\,ds.
\end{aligned}
\]
Finite-volume Hölder, with \(1/(12/5)-1/3=1/12\), gives
\[
\|E\|_{L^{12/5}(B_{2R})}
 \le |B_{2R}|^{1/12}\|E\|_3
 \le2|B_{2R}|^{1/12}e_n.
\]
Therefore
\[
\boxed{I_{W,n}\le
4P C_\phi M_6|B_{2R}|^{1/6}e_n^2.}
\tag{3.1}
\]
Only the global \(L^6\) profile receipt \(M_6\) is used.

## 4. Replace the local \(L^\infty\) gradient bound by Sobolev absorption

The gradient term in the relative-energy identity is
\[
I_{\nabla W,n}
=\int_{I_n}\int_{\mathbb R^3}
 \phi^2|\nabla W||E|^2\,dy\,ds.
\]
For almost every \(s\), Hölder and interpolation give
\[
\begin{aligned}
\int \phi^2|\nabla W||E|^2
&\le\|\nabla W(s)\|_2\|\phi E(s)\|_4^2\\
&\le\|\nabla W(s)\|_2
 \|\phi E(s)\|_3\|\phi E(s)\|_6.
\end{aligned}
\]
Since \(0\le\phi\le1\), (2.3)–(2.4) imply
\[
\begin{aligned}
\|\phi E(s)\|_6
&\le S_3\|\nabla(\phi E)(s)\|_2\\
&\le S_3\left(
 \|\phi\nabla E(s)\|_2+
 C_\phi\|E(s)\|_{L^2(\operatorname{supp}\nabla\phi)}
 \right),\\
\|\phi E(s)\|_3&\le2e_n.
\end{aligned}
\]
Consequently,
\[
\begin{aligned}
I_{\nabla W,n}
\le{}&2S_3e_n
 \int_{I_n}\|\nabla W(s)\|_F
 \|\phi\nabla E(s)\|_2\,ds\\
&+4S_3C_\phi|B_{2R}|^{1/6}e_n^2
 \int_{I_n}\|\nabla W(s)\|_F\,ds.
\end{aligned}
\]
The matrix norm comparison \(|A|_F^2\le3|A|_{\rm op}^2\) and (1.1) give
\[
\int_{I_n}\|\nabla W(s)\|_F^2\,ds\le3PC_G,
\qquad
\int_{I_n}\|\nabla W(s)\|_F\,ds
 \le P\sqrt{3C_G}.
\]
Thus
\[
\boxed{
I_{\nabla W,n}\le
2S_3\sqrt{3PC_G}\,e_nG_n
+4S_3C_\phi|B_{2R}|^{1/6}P\sqrt{3C_G}\,e_n^2.
}
\tag{4.1}
\]
This is the key absorption: the first term is linear in \(G_n\) and is absorbed into the left-hand gradient energy by Young's inequality. No pointwise bound on \(\nabla W\) is needed.

## 5. Resulting Caccioppoli estimate

Use the localized relative-energy identity and cutoff convention in
DSS_LOCAL_RELATIVE_ENERGY_CACCIOPPOLI_BKM_20261205.md, together with (2.2), (3.1), and (4.1). Define the terms other than \(I_{\nabla W,n}\) by
\[
\begin{aligned}
B_{0,n}:={}&
4P|B_{2R}|^{1/3}
 \left(\frac14+2C_\phi^2+\frac12D_\phi\right)e_n^2\\
&+4P C_\phi M_6|B_{2R}|^{1/6}e_n^2
 +8P C_\phi e_n^3
 +8P C_\phi C_{\mathcal T}M e_n^2
 +2|B_{2R}|^{1/6}e_n\rho_n.
\end{aligned}
\tag{5.1}
\]
Let
\[
a=2S_3\sqrt{3PC_G},\qquad
b=4S_3C_\phi|B_{2R}|^{1/6}P\sqrt{3C_G}.
\]
The integrated identity gives
\[
\frac12\|\phi E(s_{n+1})\|_2^2+G_n^2
 \le\frac12\|\phi E(s_n)\|_2^2+B_{0,n}
 +a e_nG_n+b e_n^2.
\]
Dropping the nonnegative terminal term and applying
\(a e_nG_n\le\frac12G_n^2+\frac12a^2e_n^2\) yields
\[
G_n^2\le
4|B_{2R}|^{1/3}e_n^2
+2B_{0,n}
+\left(12S_3^2PC_G
 +8S_3C_\phi|B_{2R}|^{1/6}P\sqrt{3C_G}\right)e_n^2.
\tag{5.2}
\]

For integer \(R\ge1\), use
\[
|B_{2R}|^{1/3}<4R,\qquad |B_{2R}|^{1/6}<2R.
\]
A rationally checkable conservative form is
\[
\boxed{
G_n^2\le
\Lambda e_n^2
+16P C_\phi e_n^3
+8R e_n\rho_n,
}
\tag{5.3}
\]
where
\[
\begin{aligned}
\Lambda={}&16R
+32PR\left(\frac14+2C_\phi^2+\frac12D_\phi\right)
+16P C_\phi M_6R
+16P C_\phi C_{\mathcal T}M\\
&+12S_3^2PC_G
+16S_3C_\phi RP\sqrt{3C_G}.
\end{aligned}
\tag{5.4}
\]
For fixed finite receipts, \(e_n\to0\) and \(e_n\rho_n\to0\) imply \(G_n\to0\).

The local \(L^\infty\) coefficients \(\Gamma_W\) and \(M_W^{\rm loc}\) have disappeared. They are replaced by \(M_6\) and \(C_G\), which are already global weak-profile receipts, and the universal Sobolev constant \(S_3\).

## 6. BKM transfer

Because \(\phi=1\) on \(B_R\), the \(G_n\) in (5.3) controls the local gradient error used in the \(L^{3,2}\) BKM transfer. If the profile has positive periodwise enstrophy mass \(A_R\) on \(B_R\) and global gradient receipt \(C_G\), then
\[
\int_{I_n}\|\operatorname{curl}U(s)\|_{L^2(B_R)}\,ds
 \ge \frac{A_R}{\sqrt{3C_G}}-\sqrt{2P}\,G_n.
\]
Hence every sufficiently late period contributes a strictly positive amount to the similarity-time BKM integral. Under backward similarity scaling this is the physical-time integral of \(\|\omega(t)\|_\infty\). The conditional breakdown implication from the preceding \(L^{3,2}\) criterion therefore remains unchanged.

## 7. Remaining obligations

1. Establish \(L^{3,2}\) convergence of the actual smooth finite-energy trajectory to the candidate weak-\(L^3\) DSS profile.
2. Supply a numerical upper receipt for \(C_{\mathcal T}\) (the Sobolev receipt is fixed to \(S_3=1\)).
3. Verify the common whole-space Riesz pressure gauge, or control any nonconstant harmonic pressure remainder.
4. Verify the profile's weak-\(L^3\) receipt used in the pressure comparison.
5. Complete exact profile existence, finite-energy reconstruction, and actual trajectory/profile matching.

The weak-profile local energy equality and pressure reconstruction are treated in WEAK_DSS_TRACE_TO_SUITABLE_BREAKDOWN_20261205.md. The present argument uses those results and the localized identity; it does not independently establish a blow-up profile or a blow-up solution.

**Classification:** conditional improvement removing two local boundedness assumptions; not a finite-time blow-up proof.
