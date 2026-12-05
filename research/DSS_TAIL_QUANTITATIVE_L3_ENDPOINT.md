# Quantitative \(1/r\) DSS tail implies logarithmic \(L^3\) mass

**Date:** 2026-12-05

**Status:** conditional quantitative lemma. It converts a nonzero leading characteristic-tail coefficient into an explicit lower bound for local \(L^3\) profile mass and an explicit radius for the local-L2/H1 endpoint argument. It does not prove the coefficient is nonzero for the Alpöge–Buckmaster profile.

## 1. Tail hypothesis

Let \(J=[s_0-\delta,s_0+\delta]\) be a phase interval with \(0<2\delta<P\), and let \(\Gamma\subset S^2\) be measurable with surface measure \(\sigma=|\Gamma|>0\). Assume the profile has the uniform expansion
\[
W(s,r\theta)=\frac{A(s,\theta)}{r}+R(s,r,\theta),
\qquad
|R(s,r,\theta)|\le \frac{C}{r^2}
\tag{1}
\]
for \(s\in J\), \(\theta\in\Gamma\), and \(r\ge R_0\). Assume \(A\) is continuous on \(J\times\Gamma\) and
\[
|A(s,\theta)|\ge a_0>0
\quad(s\in J,\ \theta\in\Gamma).
\tag{2}
\]
A nonzero value of a continuous \(A\) at one phase-angle point supplies such a smaller phase interval and an open spherical cap.

Define
\[
R_*=\max\left\{R_0,\frac{2C}{a_0}\right\}.
\tag{3}
\]
For \(r\ge R_*\), the remainder in (1) is at most \(a_0/(2r)\). The reverse triangle inequality therefore gives
\[
|W(s,r\theta)|\ge \frac{a_0}{2r}
\quad(s\in J,\ \theta\in\Gamma,\ r\ge R_*).
\tag{4}
\]

## 2. Explicit logarithmic lower bound

For every \(R\ge R_*\) and every \(s\in J\), integrate (4) in spherical coordinates:
\[
\begin{aligned}
\|W(s)\|_{L^3(B_R)}^3
&\ge \int_{\Gamma}\int_{R_*}^{R}
  \left(\frac{a_0}{2r}\right)^3 r^2\,dr\,d\theta\\
&=\frac{a_0^3\sigma}{8}\log\left(\frac{R}{R_*}\right).
\end{aligned}
\tag{5}
\]
Consequently
\[
\boxed{
\|W(s)\|_{L^3(B_R)}
\ge
\left[
\frac{a_0^3\sigma}{8}
\log\left(\frac{R}{R_*}\right)
\right]^{1/3}
\quad(s\in J).
}
\tag{6}
\]
In particular, \(W(s)\notin L^3(\mathbb R^3)\) for every \(s\in J\).

For any target \(M>0\), the explicit radius
\[
\boxed{
R_M=R_*\exp\left(\frac{64M^3}{a_0^3\sigma}\right)
}
\tag{7}
\]
satisfies
\[
\|W(s)\|_{L^3(B_{R_M})}\ge 2M
\quad(s\in J).
\tag{8}
\]
The phase width \(2\delta\) is independent of \(M\); only the spatial radius grows with the target.

## 3. Consequence for local-L2/H1 tracking

Assume the local tracking hypotheses of LOCAL_DSS_FULL_SERRIN_RAY_FROM_L2.md hold for every fixed finite radius \(R\), with a common \(q_0>3\) and constants \(B_R\) that may depend on \(R\):
\[
A_n(R)\to0,\qquad
\sup_n\int_{I_n}
\|U-W\|_{H^1(B_{2R})}^{q_0}\,ds\le B_R.
\tag{9}
\]
The local interpolation bridge then gives
\[
\int_{I_n}\|U-W\|_{L^3(B_R)}^3\,ds\longrightarrow0
\quad\text{for every fixed }R.
\tag{10}
\]

Fix \(M>0\), choose \(R=R_M\) from (7), and repeat the phase interval \(J\) through the relative-periodic orbit. Orthogonal rotation preserves the centered-ball \(L^3\) norm, so (8) holds on every corresponding phase window. By Chebyshev,
\[
\left|\left\{s\in J+nP:
\|U(s)-W(s)\|_{L^3(B_{R_M})}\ge M
\right\}\right|
\le M^{-3}\int_{J+nP}\|U-W\|_{L^3(B_{R_M})}^3\,ds.
\tag{11}
\]
For sufficiently large \(n=n(M)\), the right-hand side is at most \(\delta\). Since \(|J|=2\delta\), a good set of measure at least \(\delta\) remains. On that set,
\[
\|U(s)\|_{L^3(B_{R_M})}\ge 2M-M=M.
\tag{12}
\]
The physical \(L^3\) norm is invariant under backward Navier–Stokes similarity scaling. Each good set maps to a positive-measure physical-time set, and the periods approach \(T\). Since \(M>0\) was arbitrary,
\[
\boxed{
\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
}
\tag{13}
\]
This gives the \(L^\infty_tL^3_x\) endpoint obstruction from a quantitative nonzero \(1/r\) tail and all-radii local tracking.

## 4. Why the radius estimate matters

Equation (7) grows exponentially in \(M^3/(a_0^3\sigma)\). Thus a weak tail coefficient or a narrow angular cap can require extremely large radii before the profile has a prescribed \(L^3\) mass. This does not invalidate the conditional argument: for each fixed \(M\), \(R_M\) is finite and (9) is assumed at every fixed finite radius. It does make uniform-in-radius numerical certification and local tracking a serious practical obligation.

A certificate should therefore report a quantitative lower bound \(a_0\), a certified cap \(\Gamma\) with lower-bounded solid angle \(\sigma\), and a uniform \(O(r^{-2})\) remainder constant \(C\), not merely a plot showing a nonzero tail.

## 5. Tail-exponent check

More generally, if a lower tail behaves as \(c r^{-\beta}\) on a positive-solid-angle patch, then its cubic radial integral is proportional to
\[
\int^\infty r^{2-3\beta}\,dr.
\]
It diverges by a power for \(\beta<1\), logarithmically for \(\beta=1\), and converges at infinity for \(\beta>1\). The characteristic \(1/r\) profile is exactly the logarithmic borderline.

## 6. Scope and remaining obligations

- The characteristic-tail analysis in DSS_GLOBAL_CHARACTERISTIC_TAIL_PROFILE.md is the proposed source of expansion (1); its smoothness, derivative, and pressure hypotheses must still be established for the exact profile.
- This note assumes a nonzero coefficient on a positive phase-angle patch. It does not prove that the coefficient is nonzero.
- The local-L2 convergence and local-H1 time-moment assumptions in (9) are not consequences of this tail calculation.
- The numerical certificate and the exact profile-to-smooth-data theorem remain independent obligations.
- No finite-time blow-up theorem is proved here.

## 7. Reproducibility

Run from the repository root:

    python3 -B research/check_dss_tail_quantitative_l3_endpoint.py

The checker verifies the exact radial exponents, remainder threshold, and explicit logarithmic-radius constants. It does not verify (1), (2), (9), or any Navier–Stokes PDE estimate.
