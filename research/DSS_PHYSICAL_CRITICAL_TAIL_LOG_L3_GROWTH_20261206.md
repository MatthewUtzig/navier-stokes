# Physical critical-tail matching forces logarithmic strong-L3 growth

**Date:** 2026-12-06
**Branch:** `research/dss-physical-l3-log-growth-20261206`
**Status:** conditional physical-space lower-bound lemma; not a profile construction or blow-up theorem.

## 1. Hypothesis

Let \(\tau=T-t\), \(y=x/\sqrt\tau\), and
\[
u(x,t)=\tau^{-1/2}U(x/\sqrt\tau,s).
\]
Assume that for a fixed angular patch \(\Gamma\subset S^2\) with area \(m>0\), constants \(a,R_0,R_1>0\), and all sufficiently late times,
\[
|U(y,s)|\ge a|y|^{-1}
\]
on \(R_0\le |y|\le R_1/\sqrt\tau\), \(y/|y|\in\Gamma\). The constants and patch are independent of time.

The similarity transform gives the physical lower bound
\[
|u(r\theta,t)|\ge a/r
\]
on \(R_0\sqrt\tau\le r\le R_1\), \(\theta\in\Gamma\).

## 2. Strong-L3 norm diverges logarithmically

Spherical coordinates give
\[
\begin{aligned}
\|u(t)\|_3^3
&\ge a^3m\int_{R_0\sqrt\tau}^{R_1}r^{-3}r^2\,dr\\
&=a^3m\log\left(\frac{R_1}{R_0\sqrt\tau}\right).
\end{aligned}
\]
Thus the physical strong-L3 norm cannot remain uniformly bounded as \(t\uparrow T\); its cube has at least logarithmic growth in \((T-t)^{-1}\).

This is exactly compatible with the ESS endpoint criterion: a solution satisfying this lower-tail hypothesis does not satisfy the criterion's bounded strong-L3 hypothesis near \(T\). It is not a contradiction to ESS and does not itself prove blow-up.

## 3. Simultaneous kinetic-energy behavior

On the same annulus,
\[
\frac12\int_{\Gamma}\int_{R_0\sqrt\tau}^{R_1}
|u(r\theta,t)|^2r^2\,dr\,d\sigma
\ge \frac{a^2m}{2}(R_1-R_0\sqrt\tau).
\]
This lower bound stays finite and tends to \(a^2mR_1/2\). Therefore the same critical tail can have bounded kinetic energy on the matched physical annulus while forcing unbounded strong-L3 norm.

The two conclusions are not in tension: the radial integrands are respectively constant (for kinetic energy) and \(1/r\) (for the cubic norm).

## 4. A rational lower bound growing with the annulus ratio

Put \(Q=R_1/(R_0\sqrt\tau)>1\). For every integer \(n\ge1\) with \(Q\ge2^n\),
\[
\log Q\ge n\log2\ge \frac{2n}{3},
\]
where \(\log2\ge 2(2-1)/(2+1)=2/3\). Hence
\[
\|u(t)\|_3^3\ge \frac{2n}{3}a^3m.
\]
Unlike the elementary bound \(\log Q\ge2(Q-1)/(Q+1)\), this dyadic bound grows without bound as the annulus ratio crosses successive powers of two.

## 5. Proof boundary

This is conditional on a uniform lower bound for the full physical annulus. A Navier–Stokes application must still prove:
1. Existence and smoothness of the profile solving the unforced profile PDE.
2. Uniformity of the angular-patch lower bound over the growing similarity annuli.
3. A divergence-free physical matching construction.
4. Pressure and nonlinear cutoff-error control.
5. Tracking of a genuine finite-energy solution up to \(T\).

No blow-up theorem is claimed. The result quantifies a necessary observable consequence of a critical-tail tracking theorem: bounded energy can coexist with logarithmically divergent strong-L3 norm.

## 6. Reproducibility

Run `python3 -B -W error research/check_dss_physical_l3_log_growth.py`. The checker uses exact rational arithmetic for dyadic lower bounds and the kinetic-energy radial primitive.
