# Critical \(L^{3,2}\) tracking for weak-\(L^3\) DSS pressure and BKM transfer

**Date:** 2026-12-05

**Status:** conditional analytic criterion; exact Lorentz product constants, with one unsupplied Calderón–Zygmund operator-norm receipt.

**Target:** unforced three-dimensional incompressible Navier–Stokes.

## 1. Result and relation to the \(L^{3,1}\) criterion

Let \(U,W\) be divergence-free fields on a similarity-time interval \(I_n\) of length \(P\), and put \(E=U-W\). Assume
\[
M:=\mathop{\rm ess\,sup}_{s\in I_n}
 \big(\|U(s)\|_{L^{3,\infty}}+\|W(s)\|_{L^{3,\infty}}\big)<\infty,
\qquad
e_n:=\mathop{\rm ess\,sup}_{s\in I_n}\|E(s)\|_{L^{3,2}}.
\]
The pressure difference is taken in the common whole-space Riesz gauge:
\[
\Pi=\mathcal T(E\otimes U+W\otimes E),\qquad
\mathcal T(F)=\sum_{i,j=1}^3R_iR_jF_{ij}.
\]
The main improvement is that the pressure-flux term is controlled directly by
\[
\boxed{\|\Pi E\|_{L^1(\mathbb R^3)}
 \le 4C_{\mathcal T}M e_n^2,}
\tag{1.1}
\]
where \(C_{\mathcal T}\) is the operator norm of
\(\mathcal T:L^{3/2,2}(\mathbb R^3;\mathbb R^{3\times3})
\to L^{3/2,2}(\mathbb R^3)\). This norm is finite by Calderón–Zygmund boundedness on Lorentz spaces, but a numerical upper receipt for it is not supplied here.

Thus \(L^{3,1}\) tracking can be weakened to \(L^{3,2}\) tracking. The inclusion \(L^{3,1}\subsetneq L^{3,2}\) is strict. The secondary Lorentz index \(2\) is the largest common index for which this direct pressure pairing is guaranteed to be in \(L^1\).

## 2. Lorentz convention and exact product estimates

For \(1\le q<\infty\), use
\[
\|f\|_{L^{p,q}}=
\left(\int_0^\infty[t^{1/p}f^*(t)]^q\,\frac{dt}{t}\right)^{1/q},
\qquad
\|f\|_{L^{p,\infty}}=\sup_{t>0}t^{1/p}f^*(t),
\]
where \(f^*\) is the decreasing rearrangement of \(|f|\). Tensor-valued functions use the pointwise Euclidean norm.

For measurable \(f,g\), the distribution-set union bound gives
\[
(fg)^*(2t)\le f^*(t)g^*(t),\qquad
(f+g)^*(2t)\le f^*(t)+g^*(t).
\]
Consequently,
\[
\|fg\|_{L^{3/2,2}}
 \le 2^{2/3}\|f\|_{L^{3,2}}\|g\|_{L^{3,\infty}},
\tag{2.1}
\]
and
\[
\|fg\|_{L^1}
 \le 2\|f\|_{L^{3/2,2}}\|g\|_{L^{3,2}}.
\tag{2.2}
\]
For (2.1), substitute \(s=2t\) in the \(L^{3/2,2}\) norm and take the weak-\(L^3\) factor outside the remaining integral. For (2.2), integrate the rearrangement inequality and apply Cauchy–Schwarz to
\([t^{2/3}f^*(t)][t^{1/3}g^*(t)]\) in \(dt/t\).

The weak-\(L^3\) sum estimate is
\[
\||U|+|W|\|_{L^{3,\infty}}
 \le 2^{1/3}
 \big(\|U\|_{L^{3,\infty}}+\|W\|_{L^{3,\infty}}\big).
\]
Using \(|E\otimes U+W\otimes E|\le |E|(|U|+|W|)\), (2.1) yields
\[
\|E\otimes U+W\otimes E\|_{L^{3/2,2}}
 \le 2e_nM.
\]
The pressure operator bound and (2.2) now give
\[
\|\Pi E\|_1
 \le 2\|\Pi\|_{L^{3/2,2}}\|E\|_{L^{3,2}}
 \le 4C_{\mathcal T}M e_n^2,
\]
which proves (1.1). No strong-\(L^3\) embedding is used in this pressure pairing.

## 3. The finite-volume \(L^3\) embedding needed by the other fluxes

The remaining local energy terms require \(E\in L^3\). Under the stated norm convention, \(L^{3,2}\hookrightarrow L^3\) with the explicit conservative bound
\[
\boxed{\|f\|_{L^3}\le 2\|f\|_{L^{3,2}}.}
\tag{3.1}
\]
Indeed, put \(g(t)=t^{1/3}f^*(t)\). Since \(f^*\) is decreasing, for \(s\in[t/2,t]\),
\(g(s)\ge2^{-1/3}g(t)\). Therefore
\[
\sup_t g(t)^2
 \le \frac{2^{2/3}}{\log 2}\int_0^\infty g(s)^2\,\frac{ds}{s}.
\]
Also \(\|f\|_3^3=\int g^3\,dt/t\le(\sup g)\int g^2\,dt/t\). Therefore
\[
\|f\|_3\le
 \left(\frac{2^{2/3}}{\log2}\right)^{1/6}\|f\|_{L^{3,2}}
 <2\|f\|_{L^{3,2}},
\]
because \(\log2=\int_{1/2}^1 ds/s>1/2\) and \(2^{2/3}<2\) make the sixth-root constant less than \(2\).

For any finite-measure set \(B\), (3.1) gives
\[
\|E\|_{L^2(B)}^2\le4|B|^{1/3}e_n^2,
\qquad
\|E\|_{L^3(B)}^3\le8e_n^3.
\tag{3.2}
\]
These are the same finite-volume estimates needed for the initial, cubic, and residual terms in the localized relative-energy identity.

## 4. Periodwise Caccioppoli budget

Fix an integer \(R\ge1\), a cutoff \(\phi\) supported in \(B_{2R}\) and equal to one on \(B_R\), and let
\[
C_\phi=\|\nabla\phi\|_\infty,\quad
D_\phi=\|y\cdot\nabla\phi\|_\infty,\quad
\Gamma_W=\mathop{\rm ess\,sup}_{n,s\in I_n}
 \|\nabla W(s)\|_{L^\infty(B_{2R})},
\]
\[
M_W^{\rm loc}=\mathop{\rm ess\,sup}_{n,s\in I_n}
 \|W(s)\|_{L^\infty(\operatorname{supp}\nabla\phi)},\quad
\rho_n=\int_{I_n}\|R_W(s)\|_{L^2(B_{2R})}\,ds.
\]
Here \(R_W\) is the profile-equation residual; \(\rho_n=0\) for an exact profile. These local coefficient bounds are additional hypotheses, not consequences of the weak-profile predicate alone. The base localized identity is derived for smooth fields; its extension to the stated weak-profile regularity must be justified by approximation before applying this budget to a weak \(W\).

Using the exact localized relative-energy identity (3.1) and budget structure (3.2) in DSS_LOCAL_RELATIVE_ENERGY_CACCIOPPOLI_BKM_20261205.md, with the same cutoff convention, (1.1)–(3.2) give the following conservative budget:
\[
\begin{aligned}
\mathcal B_n\le{}&
4P|B_{2R}|^{1/3}
 \left(\frac14+\Gamma_W+2C_\phi^2+
 C_\phi M_W^{\rm loc}+\frac12D_\phi\right)e_n^2\\
&+8PC_\phi e_n^3
 +8PC_\phi C_{\mathcal T}M e_n^2
 +2|B_{2R}|^{1/6}e_n\rho_n.
\end{aligned}
\tag{4.1}
\]
If
\(G_n^2=\int_{I_n}\int_{B_R}|\nabla E|^2\,dy\,ds\), then
\[
G_n^2\le4|B_{2R}|^{1/3}e_n^2+2\mathcal B_n.
\tag{4.2}
\]
For integer \(R\ge1\), the exact geometry receipts
\[
|B_{2R}|^{1/3}<4R,\qquad |B_{2R}|^{1/6}<2R
\]
may be used in a rational checker. Thus \(e_n\to0\) and \(e_n\rho_n\to0\), with fixed finite coefficient bounds, imply \(G_n\to0\).

The pressure contribution in (4.1) is \(8PC_\phi C_{\mathcal T}M e_n^2\); unlike the \(L^{3,1}\) route, it follows from the direct \(L^{3/2,2}\)-\(L^{3,2}\) pairing.

## 5. BKM transfer

Suppose a profile has, on every similarity period, a positive local enstrophy receipt
\[
A_R\le\int_{I_n}\|\operatorname{curl}W(s)\|_{L^2(B_R)}^2\,ds
\]
and a uniform gradient receipt
\[
\int_{\mathbb R^3}|\nabla W(s)|_{\rm op}^2\,dy\le C_G.
\]
The divergence-free homogeneous Hodge identity and
\(|A|_F^2\le3|A|_{\rm op}^2\) give
\(\|\operatorname{curl}W(s)\|_2^2\le3C_G\). Hence
\[
\int_{I_n}\|\operatorname{curl}W(s)\|_{L^2(B_R)}\,ds
 \ge \frac{A_R}{\sqrt{3C_G}}.
\]
Pointwise, \(|\operatorname{curl}E|^2\le2|\nabla E|^2\), so
\[
\int_{I_n}\|\operatorname{curl}E(s)\|_{L^2(B_R)}\,ds
 \le\sqrt{2P}\,G_n.
\]
The triangle inequality therefore gives
\[
\int_{I_n}\|\operatorname{curl}U(s)\|_{L^2(B_R)}\,ds
 \ge \frac{A_R}{\sqrt{3C_G}}-\sqrt{2P}\,G_n.
\]
Since \(\|f\|_{L^\infty(B_R)}\ge |B_R|^{-1/2}\|f\|_{L^2(B_R)}\), every sufficiently late period contributes at least
\[
\frac{1}{\sqrt{|B_R|}}
\left(\frac{A_R}{\sqrt{3C_G}}-\sqrt{2P}\,G_n\right)>0
\]
to the similarity-time BKM integral. Under the standard backward similarity scaling,
\(\|\omega(t)\|_\infty\,dt=\|\operatorname{curl}U(s)\|_\infty\,ds\).
Thus infinitely many such periods force
\(\int^{T}\|\omega(t)\|_\infty\,dt=\infty\), which is incompatible with smooth continuation through \(T\).

For a nonzero divergence-free \(L^6(\mathbb R^3)\) profile, some finite \(R\) has \(A_R>0\): otherwise \(\operatorname{curl}W=0\); together with \(\operatorname{div}W=0\), this makes each component harmonic, and an entire harmonic \(L^6\) function is zero. The weak-profile gradient receipt supplies \(C_G<\infty\). Periodicity then repeats the positive local enstrophy receipt. This observation supplies the nonzero-mass part of the BKM hypothesis when the profile regularity assumptions above hold.

## 6. Why the Lorentz index \(2\) is sharp for this pairing

For a common secondary index \(q\), the pressure difference has the Lorentz type \(L^{3/2,q}\), while \(E\) has type \(L^{3,q}\). For \(1\le q\le2\), the Lorentz inclusions into secondary index \(2\) and (2.2) give an \(L^1\) product. The endpoint \(q=2\) is the largest such index.

To see why \(q>2\) cannot guarantee the pressure pairing, choose
\(1/q<a<1/2\) and, for sufficiently small \(t>0\), take the rearrangements
\[
f^*(t)=t^{-2/3}\big(\log(e/t)\big)^{-a},\qquad
g^*(t)=t^{-1/3}\big(\log(e/t)\big)^{-a}.
\]
Choose a small interval on which these are decreasing and extend them monotonically and boundedly away from zero; only their behavior near zero matters. Then \(f\in L^{3/2,q}\) and \(g\in L^{3,q}\), because \(aq>1\), but
\[
\int_0^1 f^*(t)g^*(t)\,dt
 =\int_0^1\frac{dt}{t(\log(e/t))^{2a}}=\infty
\]
because \(2a<1\). At \(q=2\), Cauchy–Schwarz gives the \(L^1\) product bound (2.2). Also \(L^{3,1}\subsetneq L^{3,2}\): near zero, the rearrangement \(t^{-1/3}(\log(e/t))^{-3/4}\), with a monotone bounded extension away from zero, belongs to \(L^{3,2}\) but not \(L^{3,1}\).

## 7. Exact checker and remaining obligations

The checker file check_dss_lorentz_l32_pressure_bkm.py checks the rational Caccioppoli and BKM arithmetic, including outward square-root rounding. It accepts \(C_{\mathcal T}\) as an explicit rational upper receipt. It does **not** prove a numerical Calderón–Zygmund operator bound, the local relative-energy identity, or the convergence \(e_n\to0\).

The decisive remaining stability obligation is to establish
\[
\mathop{\rm ess\,sup}_{s\in I_n}
\|U(s)-W(s)\|_{L^{3,2}}\longrightarrow0
\]
for an actual smooth unforced Navier–Stokes trajectory and the candidate weak-\(L^3\) DSS profile. In addition, one must supply a numerical upper receipt for \(C_{\mathcal T}\), justify the common Riesz pressure gauge (or separately control any nonconstant harmonic pressure remainder), and pass the smooth localized identity to the weak profile class. The local \(L^\infty\) coefficient bounds in Section 4, the exact profile construction, finite-energy reconstruction, and the actual trajectory/profile matching remain independent proof obligations.

**Classification:** a conditional improvement of the critical-space stability criterion; not profile existence, not a construction of smooth finite-energy initial data, and not a blow-up proof.
