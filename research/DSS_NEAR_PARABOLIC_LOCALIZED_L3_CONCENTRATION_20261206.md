# Near-parabolic spatial localization of DSS critical-L3 blowup

**Date:** 2026-12-06
**Status:** conditional analytic refinement of the existing positive-measure DSS-to-physical-L3 transfer.

## 1. Hypotheses and statement

Let \(u\) be a smooth finite-energy Navier–Stokes solution on \([0,T)\), and set
\[
\tau=T-t,\quad s=\log(T/\tau),\quad y=(x-x_*)/\sqrt{\tau},
\quad u(t,x)=\tau^{-1/2}U(s,y).
\]
Let \(W\) be a backward DSS profile of period \(P>0\), with
\[
W(s+P,y)=QW(s,Q^{-1}y),\quad Q\in O(3).
\]
For some \(R_*>0\), define
\[
A_n=\{R_*<|y|<R_*e^n\},\quad
g_n(\theta)=n^{-1}\int_{A_n}|W(\theta,y)|^3\,dy.
\]
Assume, for every real \(n\ge1\),
\[
0\le g_n(\theta)\le C_U,\qquad
P^{-1}\int_0^P g_n(\theta)\,d\theta\ge b_3>0,
\tag{1.1}
\]
and the global tracking estimate
\[
\|\nabla(U(s)-W(s))\|_2\le C_{\rm stab}e^{-\kappa s},
\qquad 0<\kappa<1/4.
\tag{1.2}
\]
Sobolev and Hölder yield
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_{\rm ann}e^{n/2-\kappa s}.
\tag{1.3}
\]

Fix \(0<\alpha<b_3\) and let
\[
\delta_\alpha=(b_3-\alpha)/(C_U-\alpha)>0.
\]
The elementary phase selector gives, for every \(n\ge1\),
\[
E_{\alpha,n}=\{\theta\in[0,P):g_n(\theta)>\alpha\},
\qquad |E_{\alpha,n}|\ge\delta_\alpha P.
\tag{1.4}
\]

**Theorem.** Let \(\ell_k\ge1\) be any real sequence with
\[
\ell_k\to\infty,\qquad \ell_k=o(kP).
\tag{1.5}
\]
For all sufficiently large \(k\), there is a physical-time set \(\mathcal T_k\subset J_k\), where
\[
J_k=[T(1-e^{-kP}),T(1-e^{-(k+1)P})),
\]
such that
\[
\frac{|\mathcal T_k|}{|J_k|}
\ge\frac{\delta_\alpha P}{e^P-1}>0,
\tag{1.6}
\]
and, for every \(t\in\mathcal T_k\),
\[
\boxed{\int_{B_{R_k}(x_*)}|u(t,x)|^3\,dx
\ge\frac{\alpha\ell_k}{8},\qquad
R_k=R_*\sqrt T\,e^{-kP/2+\ell_k}.}
\tag{1.7}
\]
Here \(R_k\to0\), and
\[
R_k\le R_*e^{P/2}\sqrt{T-t}\,e^{\ell_k}.
\tag{1.8}
\]
Thus the critical \(L^3\) mass diverges in shrinking balls whose radius is the parabolic scale multiplied by an arbitrary subexponential factor \(e^{\ell_k}\), on a fixed positive fraction of every sufficiently late logarithmic-time period.

## 2. Proof

Set \(G_k=kP+E_{\alpha,\ell_k}\subset[kP,(k+1)P)\). Then \(|G_k|\ge\delta_\alpha P\). For \(s=\theta+kP\in G_k\), the phase selector gives
\[
\|W(\theta)\|_{L^3(A_{\ell_k})}^3>\alpha\ell_k.
\]
Orthogonal DSS recurrence preserves the radial annulus and its \(L^3\) norm, so
\[
\|W(s)\|_{L^3(A_{\ell_k})}>(\alpha\ell_k)^{1/3}.
\tag{2.1}
\]
By (1.3) and \(s\ge kP\),
\[
\|U(s)-W(s)\|_{L^3(A_{\ell_k})}
\le C_{\rm ann}e^{\ell_k/2-\kappa kP}\to0,
\tag{2.2}
\]
because \(\ell_k=o(kP)\). Since \(\ell_k\to\infty\), the profile norm in (2.1) diverges. For sufficiently large \(k\), the error in (2.2) is at most \((\alpha\ell_k)^{1/3}/2\). Hence
\[
\int_{A_{\ell_k}}|U(s,y)|^3\,dy
\ge\frac{\alpha\ell_k}{8}.
\tag{2.3}
\]
Critical Navier–Stokes scaling preserves the cubic integral:
\[
\int_{x_*+\sqrt{\tau}A_{\ell_k}}|u(t,x)|^3\,dx
=\int_{A_{\ell_k}}|U(s,y)|^3\,dy.
\tag{2.4}
\]
For \(s\in[kP,(k+1)P)\), the physical annulus in (2.4) is contained in \(B_{R_k}(x_*)\), with \(R_k\) as in (1.7). This proves the mass lower bound.

Since \(\ell_k=o(kP)\), \(-kP/2+\ell_k\to-\infty\), so \(R_k\to0\). Also
\[
R_k/(\sqrt{T-t}\,e^{\ell_k})
=R_*e^{(s-kP)/2}\le R_*e^{P/2},
\]
proving (1.8).

Finally, under \(t(s)=T(1-e^{-s})\), \(dt/ds=Te^{-s}\). Therefore
\[
|\mathcal T_k|=\int_{G_k}Te^{-s}\,ds
\ge T e^{-(k+1)P}\delta_\alpha P.
\]
Since \(|J_k|=Te^{-kP}(1-e^{-P})\), division gives (1.6).

## 3. Choices and consequences

Any diverging sublinear sequence is admissible. For example:
- \(\ell_k=\lfloor k^{1/3}\rfloor\) gives radius factor \(e^{k^{1/3}+O(1)}\) and mass of order \(k^{1/3}\).
- \(\ell_k=\log\log(k+e^e)\) gives radius factor comparable to \(\log k\) and mass of order \(\log\log k\).
- Slower choices give tighter parabolic localization with correspondingly slower mass divergence.

For every \(3\le q\le\infty\), Hölder also gives
\[
\|u(t)\|_{L^q(B_{R_k})}
\ge |B_{R_k}|^{1/q-1/3}
\left(\frac{\alpha\ell_k}{8}\right)^{1/3},
\qquad t\in\mathcal T_k,
\]
with the usual interpretation for \(q=\infty\).

## 4. Significance and evidence boundary

This is a spatial-localization refinement of the existing positive-measure-time DSS transfer. Letting the annular logarithmic width diverge more slowly than similarity time makes the profile mass diverge while the global-\(\dot H^1\) tracking error still tends to zero.

The result does not construct the profile, verify the missing numerical certificate, or prove the finite-codimension stability theorem. It is conditional on the exact DSS profile, the phase-averaged annular lower bound, recurrence, and global tracking. It does not independently establish Navier–Stokes blowup.

The transfer argument does not require an additional D19 symmetry, pressure-dipole cancellation, or separate finite-energy tracking-rate lower bound. Any dependencies needed to establish the input tail bound (1.1) remain dependencies of that separate profile estimate.

The companion exact-rational checker tests only scalar phase-measure, scale, error-exponent, shrinking-radius, cubic-transfer, and time-measure algebra. It does not verify PDE hypotheses or the profile certificate.
