# Quantitative finite-rank approximation of the DSS monodromy correction

**Date:** 2026-12-06  
**Status:** conditional functional-analytic lemma derived from the profile bounds; not a profile-existence result or blow-up proof.

## 1. Purpose

The profile-to-blowup argument of Alpöge–Buckmaster uses the monodromy decomposition
\[
\mathcal M=\mathcal F+\mathcal C,\qquad
\mathcal F=\rho_R^{-1}D_\lambda e^{t_1\Delta},
\]
where \(\mathcal C\) is compact and \(\|\mathcal F\|_{\dot H^1\to\dot H^1}\leq\lambda^{1/4}=e^{-S/4}\). Their Lemma 4.4 proves compactness by a weakly-null sequence argument. Their Lemma 5.1 gives a solenoidal vector-potential cutoff with \(O(r^{-1/2})\) error in \(\dot H^1\).

This note combines those two ingredients with the Hilbert–Schmidt kernel bound for the Oseen tensor. It gives an explicit three-parameter finite-rank approximation bound for \(\mathcal C\). The intended use is a future validated spectral calculation once an exact profile and its constants are available.

## 2. Setup and assumptions

Let \(X=\dot H^1_{\rm div}(\mathbb R^3)\), with \(\|f\|_X=\|\nabla f\|_2\), and let \(C_S\) be a Sobolev constant for \(X\hookrightarrow L^6\). Fix a profile with period \(S>0\), \(\lambda=e^{-S}\), \(t_1=1-\lambda\), and physical reference flow \(u^*\) on \([0,t_1]\).

Use the Oseen bilinear kernel
\[
K(\tau)(f,g)=-\tfrac12\nabla O_\tau*(f\otimes g+g\otimes f),
\]
and the linearized evolution operator \(H(t):X\to X\), defined by
\[
H(t)\chi=e^{t\Delta}\chi+
2\int_0^tK(t-t')(u^*(t'),H(t')\chi)\,dt'.
\]
Write \(U_* = \sup_{0\leq t\leq t_1}\|H(t)\|_{X\to X}<\infty\).

The profile bounds imply
\[
|u^*(t,x)|\lesssim (|x|+\sqrt{1-t})^{-1},\qquad
|\nabla u^*(t,x)|\lesssim (|x|+\sqrt{1-t})^{-2}.
\]
For \(R\geq1\), let \(u_R(t)=\operatorname{curl}(\eta(\cdot/R)A(t))\) be the vector-potential cutoff from Lemma 5.1 of the paper. There are constants \(C_{\rm cut},M_X\), independent of \(R\), such that
\[
\sup_t\|u_R(t)-u^*(t)\|_X\leq C_{\rm cut}R^{-1/2},\quad
\sup_t\|u_R(t)\|_2\leq C_{\rm cut}R^{1/2},\quad
\sup_t\|u_R(t)\|_X\leq M_X,
\]
and \(\operatorname{supp}u_R(t)\subset B_R\).

## 3. Effective compactness theorem

Let
\[
\mathcal C\chi
=2\rho_R^{-1}D_\lambda
\int_0^{t_1}K(t_1-t')(u^*(t'),H(t')\chi)\,dt'.
\]
For \(R\geq1\) and \(0<\varepsilon<t_1\), define
\[
\mathcal C_{R,\varepsilon}\chi
=2\rho_R^{-1}D_\lambda
\int_0^{t_1-\varepsilon}
K(t_1-t')(u_R(t'),H(t')\chi)\,dt'.
\]
Let \(C_K\) be the constant in
\[
\|K(\tau)(f,g)\|_X\leq C_K\tau^{-3/4}\|f\|_X\|g\|_X,
\]
and let \(C_O\) be a constant for the full tensor-kernel estimate
\[
\|\widetilde K_\tau(u,\cdot)\|_{\mathfrak S_2(L^2(B_R),X)}
\leq C_O\|u\|_2\tau^{-7/4}
\]
for every smooth \(u\) supported in \(B_R\). Here \(\widetilde K_\tau\) is the extension of the Oseen-kernel formula to arbitrary \(L^2(B_R)\) second inputs; on divergence-free inputs it agrees with \(K(\tau)\). The bound follows from \(\|\nabla^2O_\tau\|_2=\tau^{-7/4}\|\nabla^2O_1\|_2\), with the fixed tensor-component factors absorbed into \(C_O\).
Set \(C_{\rm loc}=|B_1|^{1/3}C_S\). Then there are constants, depending only on the profile, cutoff and kernel normalization, such that
\[
\|\mathcal C-\mathcal C_{R,\varepsilon}\|_{X\to X}
\leq
8C_K\lambda^{1/4}U_*
\left(C_{\rm cut}t_1^{1/4}R^{-1/2}
+M_X\varepsilon^{1/4}\right),
\tag{A}
\]
and
\[
\|\mathcal C_{R,\varepsilon}\|_{\mathfrak S_2(X)}
\leq
\frac83 C_O C_{\rm loc}C_{\rm cut}
\lambda^{1/4}U_* R^{3/2}\varepsilon^{-3/4}.
\tag{B}
\]
Consequently, for every integer \(N\geq0\), there is an operator \(G_N\) of rank at most \(N\) with
\[
\boxed{
\|\mathcal C-G_N\|_{X\to X}
\leq C_1R^{-1/2}+C_2\varepsilon^{1/4}
+C_3R^{3/2}\varepsilon^{-3/4}(N+1)^{-1/2}.}
\tag{C}
\]
One may take
\[
C_1=8C_K\lambda^{1/4}U_*C_{\rm cut}t_1^{1/4},\quad
C_2=8C_K\lambda^{1/4}U_*M_X,\quad
C_3=\tfrac83 C_OC_{\rm loc}C_{\rm cut}\lambda^{1/4}U_*.
\]

## 4. Proof

**Tail and short-lag errors.** The Oseen estimate gives
\[
\|K(\tau)(f,g)\|_X\leq C_K\tau^{-3/4}\|f\|_X\|g\|_X.
\]
The dilation has norm \(\lambda^{1/4}\), rotations are isometries, and \(\|H(t)\|\leq U_*\). Replacing \(u^*\) by \(u_R\) over the full time interval therefore costs at most
\[
2\lambda^{1/4}C_KU_*C_{\rm cut}R^{-1/2}
\int_0^{t_1}\tau^{-3/4}\,d\tau
=8\lambda^{1/4}C_KU_*C_{\rm cut}t_1^{1/4}R^{-1/2}.
\]
Deleting the remaining lag interval \(0<\tau<\varepsilon\) costs at most
\[
2\lambda^{1/4}C_KU_*M_X
\int_0^\varepsilon\tau^{-3/4}\,d\tau
=8\lambda^{1/4}C_KU_*M_X\varepsilon^{1/4}.
\]
This proves (A).

**Hilbert–Schmidt bound.** Since \(u_R\) is supported in \(B_R\), the second factor enters only through the restriction map
\[
J_R:X\to L^2(B_R),\qquad
\|J_R\|\leq |B_R|^{1/3}C_S=C_{\rm loc}R.
\]
For fixed \(\tau>0\) and time \(t'\), the extended kernel operator satisfies
\[
\|\widetilde K_\tau(u_R(t'),\cdot)\|_{\mathfrak S_2(L^2(B_R),X)}
\leq C_O\|u_R(t')\|_2\tau^{-7/4}
\leq C_OC_{\rm cut}R^{1/2}\tau^{-7/4}.
\]
Composing with \(J_RH(t')\), whose norm is at most \(C_{\rm loc}RU_*\), gives an \(\mathfrak S_2(X)\) integrand bounded by
\[
C_OC_{\rm loc}C_{\rm cut}U_*R^{3/2}\tau^{-7/4}.
\]
The scaling \(O_\tau(x)=\tau^{-3/2}O_1(x/\sqrt\tau)\) gives
\(\|\nabla^2O_\tau\|_2=\tau^{-7/4}\|\nabla^2O_1\|_2\). Integrating over \(\varepsilon\leq\tau\leq t_1\) uses
\[
\int_\varepsilon^{t_1}\tau^{-7/4}\,d\tau
\leq \frac43\varepsilon^{-3/4}.
\]
Including the factor \(2\lambda^{1/4}\) proves (B). On the truncated interval \(\tau\geq\varepsilon\), the kernel operator from \(L^2(B_R)\) to \(X\) varies continuously in Hilbert–Schmidt norm with \(\tau\) and \(u_R(t_1-\tau)\). Its composition with the fixed restriction \(J_R\) and the strongly continuous, uniformly bounded family \(H(t_1-\tau)\) is strongly measurable as an \(\mathfrak S_2(X)\)-valued map (by finite-rank approximation and separability). The displayed integrable bound therefore gives a Bochner integral in \(\mathfrak S_2(X)\).

**Finite rank.** For a Hilbert–Schmidt operator, the best rank-\(N\) truncation in operator norm has error equal to its \((N+1)\)-st singular value, which is at most its Hilbert–Schmidt norm divided by \(\sqrt{N+1}\). Apply this to \(\mathcal C_{R,\varepsilon}\) and combine with (A) to obtain (C).

## 5. Balanced truncation and spectral use

Balancing the three terms in (C) gives the asymptotic choices
\[
R=N^{1/7},\qquad \varepsilon=N^{-2/7},
\]
for sufficiently large \(N\) so that \(\varepsilon<t_1\). Each error term is then \(O(N^{-1/14})\). This rate is conservative; sharper local approximation-number or quadrature estimates may improve it.

The free return map \(\mathcal F=\rho_R^{-1}D_\lambda e^{t_1\Delta}\) is the explicit composition of the heat multiplier with a known dilation and rotation, and satisfies \(\|\mathcal F\|\leq\lambda^{1/4}\). For \( |z|>\lambda^{1/4}\), its resolvent is given by the Neumann series and satisfies \(\|(zI-\mathcal F)^{-1}\|\leq (|z|-\lambda^{1/4})^{-1}\). If a validated finite-rank \(G_N\) and an operator-norm error \(\delta_N\) are available, a contour \(\Gamma\) can be certified free of spectrum for \(\mathcal M\) whenever \(zI-(\mathcal F+G_N)\) is invertible on \(\Gamma\) and
\[
\delta_N\sup_{z\in\Gamma}
\|(zI-\mathcal F-G_N)^{-1}\|<1.
\]
The finite-rank perturbation \(G_N\) can be handled by a finite-dimensional Woodbury/resolvent calculation. This supplies a possible computer-assisted route to enclosing the finite-dimensional exterior Floquet subspace.

## 6. Limits and outstanding obligations

- This is conditional on the exact profile bounds and on the bounded linearized evolution already used in the profile-to-blowup theorem.
- It does not construct the profile, prove the certificate, or show that any unstable Floquet eigenvalue has a particular value.
- The constants \(C_{\rm cut},M_X,U_*,C_O\) must be bounded from the actual profile/certificate before (C) is numerically useful.
- A validated finite-rank representation of \(\mathcal C_{R,\varepsilon}\) still needs a rigorous spatial/time discretization and interval error analysis.
- The rate \(N^{-1/14}\) is an existence bound, not a claim that the optimal approximation rate is this slow.

## References

Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, version 20 November 2026: Sections 3.2–3.3, Lemma 4.4, Lemma 5.1. Upstream source: https://github.com/tristanbuckmaster/navier-stokes (commit ad53419de079eb8f95f60313473374624a348546).

**Research classification:** new conditional quantitative functional-analytic estimate; no certificate verification; no complete blow-up proof.
