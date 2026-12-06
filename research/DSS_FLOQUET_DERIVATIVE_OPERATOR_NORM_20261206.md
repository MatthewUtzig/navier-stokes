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

Moreover, $C_{\partial}$ is the exact operator norm of $F\mapsto c'$ on $H^r_{\rm per}$: each Fourier/eigenmode is multiplied by the displayed scalar modulus. The supremum is at least $1$, since each multiplier tends to $1$ as $|m|\to\infty$. If the supremum is strictly greater than $1$, it is attained at a finite Fourier/eigenmode; if it equals $1$, it need not be attained (for example, $K=0$ and $\lambda\ne0$ give multipliers strictly below $1$ at every finite mode).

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

## Exact discrete maximizer for scalar Floquet shifts

For a single shift $\kappa$ and $\lambda\ne0$, regard

$$R(x)^2=\frac{x^2}{\lambda^2+(x+\kappa)^2},\qquad x=m\omega.$$

Differentiation gives

$$\frac{d}{dx}R(x)^2=
\frac{2x(\lambda^2+\kappa x+\kappa^2)}
{[\lambda^2+(x+\kappa)^2]^2}.$$

If $\kappa\ne0$, the nonzero critical point is

$$x_*=-\frac{\lambda^2+\kappa^2}{\kappa}.$$

It is the unique maximum on the half-line having the sign opposite to $\kappa$; the other half-line has $R(x)<1$, and $R(x)\to1$ at infinity. Therefore the exact discrete supremum over $x=m\omega$ is the maximum of $1$ and the values at the two lattice points adjacent to $x_*$:

$$C_{\partial}(\lambda,\kappa)^2=
\max\left\{1, R(\omega\lfloor x_*/\omega\rfloor)^2,
R(\omega\lceil x_*/\omega\rceil)^2\right\}.$$

For $\kappa=0$, the exact supremum is $1$. For $\lambda=0$ and a positive gap (so $-\kappa/\omega\notin\mathbb Z$), the multiplier is $|m\omega|/|m\omega+\kappa|$. Its only potentially super-unit branch has a pole at $x=-\kappa$; monotonicity on either side shows that the maximum is attained at one of the two adjacent lattice points $m=\lfloor-\kappa/\omega\rfloor$ or $m=\lceil-\kappa/\omega\rceil$. Thus the exact scalar norm is obtained by checking those two modes and the limiting value $1$.

For a matrix $K$, take the maximum of these scalar constants over its finitely many eigen-shifts $\kappa_j$. This yields a finite exact-rational computation whenever $\lambda,\omega,\kappa_j$ are rational; interval inputs can use outward-rounded floor/ceil isolation and interval evaluation, with special care when an interval crosses an integer or the zero-gap resonance.
