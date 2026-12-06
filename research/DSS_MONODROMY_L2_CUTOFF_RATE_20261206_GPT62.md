# Sharper DSS monodromy approximation from smooth-coefficient L2 forcing

**Date:** 2026-12-06  
**Status:** conditional functional-analytic improvement; not a profile-existence result or blow-up proof.  
**Follow-up to:** DSS monodromy effective compactness note merged in PR #882.

## 1. Main improvement

The previous finite-rank estimate used only the generic \(X\times X\to X\) Oseen bound, producing an \(O(N^{-1/14})\) balanced approximation rate. The exact DSS profile has stronger pointwise coefficient bounds. Using the divergence-form identity for the bilinear term gives an \(L^2\)-source heat estimate with a \(\tau^{-1/2}\) singularity. The vector-potential cutoff error also has a stronger \(L^\infty\cap \dot W^{1,3}\) bound of order \(R^{-1}\).

Combining these facts improves the conditional finite-rank rate to
\[
\boxed{\|\mathcal C-G_N\|_{X\to X}=O(N^{-1/8}).}
\]
The improvement is conditional on the same exact profile and bounded linearized evolution as the profile-to-blowup theorem.

## 2. A stronger bilinear heat estimate

Let \(X=\dot H^1_{\rm div}(\mathbb R^3)\), \(\|h\|_X=\|\nabla h\|_2\), and let \(C_S\) satisfy \(\|h\|_6\leq C_S\|h\|_X\).

For divergence-free \(f,g\) with \(f\in L^\infty\cap \dot W^{1,3}\) and \(g\in X\), the Oseen identity gives
\[
K(\tau)(f,g)
=-\frac12 e^{\tau\Delta}\mathbb P
\left[(f\cdot\nabla)g+(g\cdot\nabla)f\right].
\]
The source is in \(L^2\), with
\[
\|(f\cdot\nabla)g+(g\cdot\nabla)f\|_2
\leq
\left(\|f\|_\infty+C_S\|\nabla f\|_3\right)\|g\|_X.
\]
Since the Fourier multiplier of \(\nabla e^{\tau\Delta}\mathbb P\) has norm
\[
\sup_{\xi}2\pi|\xi|e^{-4\pi^2\tau|\xi|^2}
=(2e\tau)^{-1/2},
\]
and \(\mathbb P\) is an \(L^2\) contraction, we obtain
\[
\boxed{
\|K(\tau)(f,g)\|_X
\leq C_{K,2}\tau^{-1/2}
\left(\|f\|_\infty+C_S\|\nabla f\|_3\right)\|g\|_X,
}
\tag{1}
\]
where one may take \(C_{K,2}=1/(2\sqrt{2e})\) with the paper's Fourier normalization.

Define
\[
B(f)=\|f\|_\infty+C_S\|\nabla f\|_3.
\]

## 3. Stronger spatial cutoff estimate

Let \(u^*\) be the physical DSS reference flow on \(0\leq t\leq t_1=1-\lambda\), with profile bounds
\[
|u^*(t,x)|\leq\frac{C_W}{|x|+\sqrt{1-t}},\qquad
|\nabla u^*(t,x)|\leq\frac{C_W}{(|x|+\sqrt{1-t})^2}.
\]
Let \(A\) be the vector potential from Lemma 5.1 of Alpöge–Buckmaster, satisfying
\[
|A(t,x)|\leq C_W,\qquad
|\nabla A(t,x)|\leq C_W/|x|.
\]
For a smooth cutoff \(\eta_R(x)=\eta(x/R)\), define
\[
u_R(t)=\operatorname{curl}(\eta_R A(t)),\qquad
g_R(t)=u^*(t)-u_R(t).
\]
The cutoff identity is
\[
g_R=(1-\eta_R)u^*-\nabla\eta_R\times A.
\]
For \(R\geq1\), all terms are supported in \(|x|\geq R/2\), except that the first term has its full exterior tail. The derivative bounds on \(\eta_R\) are \(O(R^{-1})\) and \(O(R^{-2})\). Consequently,
\[
\sup_{0\leq t\leq t_1}\|g_R(t)\|_\infty\leq C R^{-1}.
\]
For the exterior derivative term,
\[
\|(1-\eta_R)\nabla u^*(t)\|_3^3
\leq 4\pi C_W^3\int_{R/2}^{\infty}r^{-4}\,dr
=\frac{32\pi C_W^3}{3R^3}.
\]
Each of the three annular terms
\[
(\nabla\eta_R)u^*,\qquad
(\nabla^2\eta_R)A,\qquad
(\nabla\eta_R)\nabla A
\]
is pointwise \(O(R^{-2})\) on an annulus of volume \(O(R^3)\), hence has \(L^3\) norm \(O(R^{-1})\). Therefore
\[
\boxed{
\sup_{0\leq t\leq t_1}
\left(\|g_R(t)\|_\infty+C_S\|\nabla g_R(t)\|_3\right)
\leq C_{\rm tail}R^{-1}.
}
\tag{2}
\]
Here \(C_{\rm tail}\) depends on \(C_W\), the fixed cutoff and \(C_S\), but not on \(R\) or \(t\).

The profile itself has a finite coefficient bound. Since \(1-t\geq\lambda\),
\[
\sup_t\|u^*(t)\|_\infty\leq C_W\lambda^{-1/2},
\]
and
\[
\begin{aligned}
\|\nabla u^*(t)\|_3^3
&\leq 4\pi C_W^3
\int_0^\infty\frac{r^2}{(r+\sqrt{1-t})^6}\,dr\\
&=\frac{2\pi}{15}C_W^3(1-t)^{-3/2}.
\end{aligned}
\]
Thus
\[
\boxed{
B_*:=\sup_t B(u^*(t))
\leq C_W\lambda^{-1/2}
\left[1+C_S(2\pi/15)^{1/3}\right].
}
\tag{3}
\]

## 4. Improved monodromy truncation

Keep the notation of PR #882:
\[
\mathcal C\chi
=2\rho_R^{-1}D_\lambda
\int_0^{t_1}K(t_1-t')(u^*(t'),H(t')\chi)\,dt',
\]
where \(\sup_t\|H(t)\|_{X\to X}\leq U_*\). For \(R\geq1\) and \(0<\varepsilon<t_1\), define
\[
\mathcal C_{R,\varepsilon}\chi
=2\rho_R^{-1}D_\lambda
\int_0^{t_1-\varepsilon}
K(t_1-t')(u_R(t'),H(t')\chi)\,dt'.
\]

Split the difference into the spatial tail \(g_R=u^*-u_R\) over lags \(\varepsilon\leq\tau\leq t_1\), and the short-lag part of the original profile over \(0<\tau<\varepsilon\). Apply (1)–(3), together with \(\|D_\lambda\|_X=\lambda^{1/4}\), to obtain
\[
\boxed{
\|\mathcal C-\mathcal C_{R,\varepsilon}\|_{X\to X}
\leq
4C_{K,2}\lambda^{1/4}U_*
\left(C_{\rm tail}t_1^{1/2}R^{-1}
+B_*\varepsilon^{1/2}\right).
}
\tag{4}
\]
The factor \(4\) is \(2\) from the definition of \(\mathcal C\) times \(2\) from integrating \(\tau^{-1/2}\).

The Hilbert–Schmidt estimate from PR #882 is unchanged:
\[
\|\mathcal C_{R,\varepsilon}\|_{\mathfrak S_2(X)}
\leq
\frac83 C_OC_{\rm loc}C_{\rm cut}
\lambda^{1/4}U_*R^{3/2}\varepsilon^{-3/4}.
\tag{5}
\]
It uses the compact support of \(u_R\), \(\|u_R\|_2=O(R^{1/2})\), the local restriction bound \(X\to L^2(B_R)\) of size \(O(R)\), and the Oseen kernel scaling \(\|\nabla^2O_\tau\|_2=O(\tau^{-7/4})\).

Since a Hilbert–Schmidt operator has a rank-\(N\) approximation with operator-norm error at most its Hilbert–Schmidt norm divided by \(\sqrt{N+1}\), there is a rank-\(N\) operator \(G_N\) such that
\[
\boxed{
\|\mathcal C-G_N\|_{X\to X}
\leq C_1R^{-1}
+C_2\varepsilon^{1/2}
+C_3R^{3/2}\varepsilon^{-3/4}(N+1)^{-1/2},
}
\tag{6}
\]
with
\[
\begin{aligned}
C_1&=4C_{K,2}\lambda^{1/4}U_*C_{\rm tail}t_1^{1/2},\\
C_2&=4C_{K,2}\lambda^{1/4}U_*B_*,\\
C_3&=\tfrac83 C_OC_{\rm loc}C_{\rm cut}\lambda^{1/4}U_*.
\end{aligned}
\]

## 5. Balanced rate

Choose
\[
R=N^{1/8},\qquad \varepsilon=N^{-1/4},
\]
for sufficiently large \(N\) that \(\varepsilon<t_1\). Then
\[
R^{-1}=N^{-1/8},\qquad
\varepsilon^{1/2}=N^{-1/8},
\]
and
\[
R^{3/2}\varepsilon^{-3/4}N^{-1/2}
=N^{3/16+3/16-8/16}=N^{-1/8}.
\]
Therefore
\[
\boxed{\inf_{\operatorname{rank}G\leq N}\|\mathcal C-G\|_{X\to X}
=O(N^{-1/8}).}
\]
This improves the \(O(N^{-1/14})\) rate from the generic \(X\times X\) short-lag estimate.

## 6. Limits and verification obligations

- The argument is conditional on the exact DSS profile pointwise bounds, the vector-potential cutoff bounds, and the bounded linearized evolution.
- The \(L^\infty\cap\dot W^{1,3}\) cutoff estimate (2) is derived here from the pointwise profile bounds; it still needs independent line-by-line review before being treated as a certified lemma.
- The constants \(C_W,U_*,C_{\rm tail},B_*\) must be bounded from the actual profile/certificate.
- A validated finite-rank representation of \(\mathcal C_{R,\varepsilon}\) still needs rigorous spatial/time discretization and interval error analysis.
- This does not construct the DSS profile, verify the missing certificate, or prove blowup.

## References

Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, version 20 November 2026: equations (3.7), (3.10), Lemma 5.1 and the profile pointwise bounds. Upstream source: https://github.com/tristanbuckmaster/navier-stokes (commit ad53419de079eb8f95f60313473374624a348546).

**Research classification:** new conditional L2-source and cutoff estimate; stronger finite-rank modulus; no complete blow-up proof.
