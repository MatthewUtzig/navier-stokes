# Mellin filters and core multipoles for all DSS pressure harmonics

**Date:** 2026-12-05

**Status:** exact radial Green-function decomposition for periodic \(r^{-4}\) pressure sources; extends the degree-one resonance result to all spherical degrees.

## 1. Radial operator and its Mellin symbol

For a pressure coefficient \(q_{\ell m}(r)Y_{\ell m}(\theta)\), the Poisson equation
\(\Delta q=S\) reduces to
\[
q_{\ell m}''+\frac2r q_{\ell m}'
-\frac{\ell(\ell+1)}{r^2}q_{\ell m}=S_{\ell m}(r).
\tag{1}
\]
Set \(q_{\ell m}=r^{-2}P_{\ell m}(\xi)\), \(\xi=\log r\), and suppose
\[
S_{\ell m}(r)=r^{-4}f_{\ell m}(\log r)
\]
in the tail. Then
\[
P_{\ell m}''-3P_{\ell m}'
+\left(2-\ell(\ell+1)\right)P_{\ell m}=f_{\ell m}.
\tag{2}
\]
At a Fourier/Floquet frequency \(k\), the Mellin symbol is
\[
\mathscr L_\ell(k)
=(ik)^2-3ik+2-\ell(\ell+1)
=-(\ell-1+ik)(\ell+2-ik).
\tag{3}
\]
For real \(k\), this symbol vanishes exactly when \(\ell=1\) and \(k=0\). This is the unique periodic resonance at the \(r^{-2}\) pressure scale.

## 2. Global Green representation

For \(\ell\ge1\), regularity at the origin and the global \(L^3\) pressure condition give
\[
q_{\ell m}(r)
=-\frac1{2\ell+1}\left[
r^{-\ell-1}\int_0^r s^{\ell+2}S_{\ell m}(s)\,ds
+r^\ell\int_r^\infty s^{1-\ell}S_{\ell m}(s)\,ds
\right].
\tag{4}
\]
Fix \(r_0\) in the tail and set \(\xi_0=\log r_0\). Multiplying (4) by \(r^2\) gives
\[
\begin{aligned}
P_{\ell m}(\xi)=-\frac1{2\ell+1}\bigg[
&r^{1-\ell}A_{\ell m}(r_0)
+\int_0^{\xi-\xi_0}e^{-(\ell-1)t}
 f_{\ell m}(\xi-t)\,dt\\
&+\int_0^\infty e^{-(\ell+2)t}
 f_{\ell m}(\xi+t)\,dt
\bigg],
\end{aligned}
\tag{5}
\]
where \(A_{\ell m}(r_0)=\int_0^{r_0}s^{\ell+2}S_{\ell m}(s)\,ds\).
## 3. Higher harmonics: unique periodic Mellin filters

For \(\ell\ge2\), both filters in (5) are integrable. The core term and the missing tail of the first filter are \(O(e^{-(\ell-1)(\xi-\xi_0)})\). Hence
\[
P_{\ell m}(\xi)=P_{\ell m}^{\rm per}(\xi)
+O(e^{-(\ell-1)(\xi-\xi_0)}),
\tag{6}
\]
with
\[
\boxed{
P_{\ell m}^{\rm per}(\xi)
=-\frac1{2\ell+1}\left[
\int_0^\infty e^{-(\ell-1)t}f_{\ell m}(\xi-t)\,dt
+\int_0^\infty e^{-(\ell+2)t}f_{\ell m}(\xi+t)\,dt
\right].
}
\tag{7}
\]
For \(f_{\ell m}=f_k e^{ik\xi}\), the two integrals combine exactly:
\[
-\frac1{2\ell+1}\left[
\frac1{\ell-1+ik}+\frac1{\ell+2-ik}
\right]
=-\frac1{(\ell-1+ik)(\ell+2-ik)}.
\tag{8}
\]
Thus every higher-harmonic periodic source has a unique periodic pressure response. The core contributes only a faster-decaying harmonic multipole \(q_{\ell m}^{\rm core}=O(r^{-\ell-1})\).

## 4. Degree one: persistent dipole resonance

For \(\ell=1\), the first filter in (5) loses exponential decay. In the nonlinear flux setting,
\[
f_{1,k}(\xi)=-a_k(\xi),\qquad
a_k(\xi)=\frac{3}{4\pi}H_k'(\xi),
\]
so its mean is zero and the finite first integral is a periodic primitive plus a core constant. The latter is exactly the renormalized moment
\[
\mathfrak m_k
=\int_0^r s^3(\Delta q)_{1,k}(s)\,ds
+\frac{3}{4\pi}H_k(\log r).
\]
The global pressure coefficient is then
\[
p_k(\xi)
=-\frac13\mathfrak m_k
+\frac{3}{4\pi}\int_0^\infty e^{-3t}H_k(\xi+t)\,dt.
\tag{9}
\]
This is the unique channel in which the core multipole remains at the leading \(r^{-2}\) pressure order. It is the global matching result in DSS_LOG_PERIODIC_GLOBAL_PRESSURE_DIPOLE_MATCHING.md.
## 5. Degree zero: monopole compatibility

For \(\ell=0\), the local symbol in (3) is nonzero for every real \(k\), so there is no periodic Mellin resonance. The global radial Green formula is
\[
q_{00}(r)
=-r^{-1}\int_0^r s^2S_{00}(s)\,ds
-\int_r^\infty sS_{00}(s)\,ds.
\tag{10}
\]
A nonzero total source mass \(\int_0^\infty s^2S_{00}(s)\,ds\) produces an \(r^{-1}\) pressure monopole, which is not in \(L^3(\mathbb R^3)\). The global Riesz pressure therefore imposes the zero-mass compatibility
\[
\int_0^\infty s^2S_{00}(s)\,ds=0.
\tag{11}
\]
After this cancellation, the remaining \(r^{-2}\) periodic coefficient is uniquely determined by the local Mellin symbol. The additive constant pressure gauge is separate and is fixed by the chosen global \(L^3\) representative.

## 6. Consequences for profile verification

The pressure audit can now be split into three disjoint tasks:

1. **Degree zero:** verify the global zero-mass compatibility and pressure gauge.
2. **Degree one:** compute the renormalized core dipole moment and use (9).
3. **Degrees two and higher:** apply the unique Mellin filters (7); core multipoles decay at least as \(r^{-3}\).

This prevents a local periodic pressure calculation from silently dropping a global harmonic contribution. It also gives explicit Fourier multipliers for every nonresonant spherical mode.

**Scope:** this is a pressure Green-function and Mellin-resolvent result. It does not construct a Navier–Stokes profile or prove blow-up.
