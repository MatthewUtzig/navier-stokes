# Weighted-\(L^2\) pre-blow-up shadowing for solenoidal DSS cutoffs

**Task:** NS-07-S3 (localized-core stability)  
**Date:** 2026-12-06  
**Status:** conditional relative-energy estimate on compact subintervals before a candidate singular time. It does not transfer blow-up to finite-energy data.

## 1. Setup

Let \(u\) and \(v\) be smooth divergence-free Navier–Stokes solutions on \([0,T_*)\times\mathbb R^3\), with the same viscosity and canonical pressure normalization
\[
p[u]=R_iR_j(u_i u_j),\qquad p[v]=R_iR_j(v_i v_j).
\]
Set \(w=u-v\), \(\pi=p[u]-p[v]\), and use the fixed weight
\[
\rho(x)=(1+|x|^2)^{-1},\qquad
E(t)=\int_{\mathbb R^3}\rho|w|^2,\qquad
D(t)=\int_{\mathbb R^3}\rho|\nabla w|^2.
\]
Assume on each compact interval \([0,T']\subset[0,T_*)\) that the weighted energies are finite and
\[
M(t)=1+\|u(t)\|_\infty+\|v(t)\|_\infty+\|\nabla v(t)\|_\infty
\in L^1(0,T').
\tag{1.1}
\]
All integrations by parts below can first be performed with a spatial cutoff and then passed to the limit using the stated weighted integrability.

## 2. Difference equation

Subtracting the two equations and using \(u=v+w\) gives
\[
\partial_t w-\Delta w+(u\cdot\nabla)w+(w\cdot\nabla)v+\nabla\pi=0,
\qquad \nabla\cdot w=0.
\tag{2.1}
\]
The pressure difference is linear in the difference tensor:
\[
\pi=R_iR_j\big(w_i u_j+v_i w_j\big).
\tag{2.2}
\]

The weight satisfies
\[
|\nabla\log\rho|=\frac{2|x|}{1+|x|^2}\le1.
\tag{2.3}
\]
It is an \(A_2\) weight in \(\mathbb R^3\), so weighted Calderón–Zygmund theory gives
\[
\|\pi(t)\|_{L^2(\rho)}
\le C_\rho\big(\|u(t)\|_\infty+\|v(t)\|_\infty\big)E(t)^{1/2}.
\tag{2.4}
\]
Here \(\|f\|_{L^2(\rho)}^2=\int\rho|f|^2\).

## 3. Weighted relative-energy inequality

Pair (2.1) with \(\rho w\).

**Time derivative.**
\[
\int \rho w\cdot\partial_t w=\frac12E'(t).
\]

**Diffusion.** Integration by parts and (2.3) give
\[
\int \rho w\cdot(-\Delta w)
=\int\rho|\nabla w|^2+\int\rho\,w\cdot((\nabla\log\rho)\cdot\nabla w)
\ge \frac34D-E.
\tag{3.1}
\]
The numerical coefficient \(3/4\) follows from \(ab\le a^2/4+b^2\).

**Transport by \(u\).** Since \(\nabla\cdot u=0\),
\[
\int\rho w\cdot(u\cdot\nabla w)
=-\frac12\int\rho|w|^2u\cdot\nabla\log\rho,
\]
so its absolute value is at most \(\frac12\|u\|_\infty E\).

**Difference stretching.**
\[
\left|\int\rho w\cdot(w\cdot\nabla v)\right|
\le\|\nabla v\|_\infty E.
\tag{3.2}
\]

**Pressure.** Using \(\nabla\cdot w=0\),
\[
\begin{aligned}
\left|\int\rho w\cdot\nabla\pi\right|
&=\left|\int\rho\pi\,w\cdot\nabla\log\rho\right|\\
&\le\|\pi\|_{L^2(\rho)}E^{1/2}\\
&\le C_\rho(\|u\|_\infty+\|v\|_\infty)E.
\end{aligned}
\tag{3.3}
\]
Combining these estimates and absorbing harmless constants yields
\[
\boxed{
E'(t)+cD(t)\le C_\rho M(t)E(t)
}
\tag{3.4}
\]
for an absolute \(c>0\) and a constant depending only on the fixed weight and Riesz-transform normalization.

Gronwall gives
\[
\boxed{
E(t)\le E(0)\exp\!\left(C_\rho\int_0^tM(s)\,ds\right),
\quad 0\le t\le T'.
}
\tag{3.5}
\]

## 4. Initial error for the Bogovskii solenoidal truncations

Let \(u(0)=U\) satisfy
\[
|U(x)|\le C_0(1+|x|)^{-1},\qquad
|\nabla U(x)|\le C_1(1+|x|)^{-2},
\]
and let \(U_R=\chi_RU-b_R\) be the divergence-free Bogovskii cutoff from NS-07-S2. Put \(w(0)=U-U_R=(1-\chi_R)U+b_R\).

For the tail,
\[
\int_{|x|\ge R}\rho|(1-\chi_R)U|^2\,dx
\le C C_0^2\int_R^\infty r^{-2}\,dr
\le C C_0^2/R.
\tag{4.1}
\]
For the correction, \(\rho\le C R^{-2}\) on \(A_R\) and \(\|b_R\|_2^2\le C C_0^2R\), hence
\[
\int\rho|b_R|^2\le C C_0^2/R.
\tag{4.2}
\]
Therefore
\[
\boxed{E(0)\le C C_0^2/R.}
\tag{4.3}
\]
If the full profile solution \(u\) and finite-energy solution \(v_R\) both exist smoothly on \([0,T']\) and
\[
\sup_R\int_0^{T'}M_R(s)\,ds<\infty,
\tag{4.4}
\]
then
\[
\sup_{0\le t\le T'}\|u(t)-v_R(t)\|_{L^2(\rho)}
\le C(T')R^{-1/2}\longrightarrow0.
\tag{4.5}
\]
Thus the finite-energy solenoidal truncations shadow the comparison solution in weighted \(L^2\) on every compact pre-singular interval for which the uniform coefficient bound (4.4) holds.

## 5. What this does and does not close

This supplies a clean stability estimate for the *difference equation* and identifies the precise coefficient that must be controlled: the time integral of the two velocity sup norms and the approximating solution's Lipschitz norm.

It does **not** give a bound uniform as \(T'\uparrow T_*\). For a Type-I candidate, \(\|\nabla v_R(t)\|_\infty\) may behave like \((T_*-t)^{-1}\), making the Gronwall factor diverge. Consequently (4.5) alone cannot pass the limit to the singular time or prove that any finite-energy \(v_R\) blows up.

The remaining challenge is to replace (4.4) by a scale-adapted estimate whose growth is weaker than the candidate core's blow-up signal, or to prove a localized stability theorem with a shrinking-core weight and controlled exterior flux.

## 6. Relation to the DSS program

The positive-trace \(L^p\) results explain why a global DSS profile may not be finite-energy or uniformly critical-\(L^3\). NS-07-S2 supplies finite-energy divergence-free initial approximants with small weighted \(L^2\) error. This lemma then gives conditional convergence of their smooth evolutions before the candidate singular time. The still-missing step is a uniform-in-\(R\) stability mechanism up to the singular time.

No exact profile existence, external Appendix B certificate, finite-energy blow-up, or P=NP connection is established here.
