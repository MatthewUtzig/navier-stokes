# Sharp derivative operator norm for a Floquet-shifted periodic resolvent

**Date:** 2026-12-06
**Status:** exact coefficient-level lemma with a rigorous finite-mode enclosure; conditional on the finite-dimensional constant skew-Hermitian coefficient equation. Not a Navier–Stokes profile-existence or blow-up theorem.

## Setting

Let $S>0$, $\omega=2\pi/S$, $\lambda\in\mathbb R$, and let $K$ be a constant skew-Hermitian matrix on $\mathbb C^n$. Write its eigenvalues as $i\kappa_j$, with $\kappa_j\in\mathbb R$. For periodic functions satisfying

$$c'(s)+(\lambda I+K)c(s)=F(s),$$

Fourier transformation in $s$ and unitary diagonalization of $K$ give

$$c_{j,m}=\frac{F_{j,m}}{\lambda+i(m\omega+\kappa_j)}.$$

Assume the Floquet gap

$$\delta=\inf_{j,m}\sqrt{\lambda^2+(m\omega+\kappa_j)^2}>0.$$

The usual estimate $\|c'\|_{H^r}\le(1+\kappa_{\max}/\delta)\|F\|_{H^r}$ is valid but can be conservative.

## Exact derivative multiplier

Define

$$C_{\partial}=\sup_{j\in\{1,\ldots,n\},\,m\in\mathbb Z}
\frac{|m\omega|}{\sqrt{\lambda^2+(m\omega+\kappa_j)^2}}.$$

Then for every $r\ge0$,

$$\boxed{\|c'\|_{H^r_{\rm per}}\le C_{\partial}\|F\|_{H^r_{\rm per}}.}$$

Moreover, $C_{\partial}$ is the exact operator norm of $F\mapsto c'$ on $H^r_{\rm per}$: each Fourier/eigenmode is multiplied by the displayed scalar modulus, and a maximizing mode realizes the norm. A maximum exists: for each of finitely many $j$, the multiplier tends to $1$ as $|m|\to\infty$, so its supremum is either $1$ or attained among finitely many modes. In particular $C_{\partial}\ge1$.

This bound is independent of $r$ because the same Sobolev weight multiplies input and output Fourier coefficients.

## Certified finite-mode enclosure

Let $\kappa_{\max}=\max_j|\kappa_j|$ and choose integer $M\ge1$ with $M\omega>\kappa_{\max}$. Define

$$L_M=\max\left(1,\max_{j,\,|m|<M}
\frac{|m\omega|}{\sqrt{\lambda^2+(m\omega+\kappa_j)^2}}\right),$$

and

$$U_M=\max\left(L_M,\frac{M\omega}{M\omega-\kappa_{\max}}\right).$$

Then

$$\boxed{L_M\le C_{\partial}\le U_M.}$$

Indeed, for $|m|\ge M$,

$$\sqrt{\lambda^2+(m\omega+\kappa_j)^2}
\ge |m\omega+\kappa_j|
\ge |m|\omega-\kappa_{\max},$$

so the multiplier is at most $x/(x-\kappa_{\max})$ for $x=|m|\omega\ge M\omega$. This function decreases for $x>\kappa_{\max}$, giving the stated tail bound. Since $U_M\to\max(L_\infty,1)$ as $M\to\infty$, increasing $M$ yields a convergent rational/interval enclosure when $\lambda,\omega,\kappa_j$ are supplied with exact or outward-rounded bounds.

The enclosure can be used to replace the coarser $1+\kappa_{\max}/\delta$ estimate in a validated periodic coefficient audit. If $\omega$ or $\kappa_j$ is interval-valued, all denominator lower bounds and the tail inequality must be evaluated with outward rounding and a strictly positive certified denominator.

## Evidence boundary

This is an exact finite-dimensional Fourier multiplier statement. It does not establish that a Navier–Stokes DSS profile exists, that a formal asymptotic expansion converges, that the pressure hierarchy closes, or that the coefficient equation accurately captures a PDE profile. Those remain separate obligations.
