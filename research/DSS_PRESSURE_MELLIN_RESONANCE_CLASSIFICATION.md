# Mellin resonance classification for DSS pressure multipoles

**Date:** 2026-12-05

**Status:** exact spherical-mode classification for an \(r^{-4}\) pressure source; identifies the unique persistent harmonic kernel at the \(r^{-2}\) pressure scale.

## 1. Radial pressure operator

Let \(q\) solve \(\Delta q=S\) in \(\mathbb R^3\), with the global pressure selected by regularity at the origin and the appropriate \(L^3\) condition at infinity. Expand
\[
q(r,\theta)=\sum_{\ell,m}q_{\ell m}(r)Y_{\ell m}(\theta),
\qquad
S(r,\theta)=\sum_{\ell,m}S_{\ell m}(r)Y_{\ell m}(\theta),
\]
where \(-\Delta_{S^2}Y_{\ell m}=\lambda_\ell Y_{\ell m}\) and
\(\lambda_\ell=\ell(\ell+1)\).

The radial equation is
\[
q_{\ell m}''+\frac2r q_{\ell m}'
-\frac{\lambda_\ell}{r^2}q_{\ell m}=S_{\ell m}.
\tag{1}
\]
For the critical pressure scale write
\[
q_{\ell m}(r)=r^{-2}P_{\ell m}(\xi),\qquad \xi=\log r.
\]
Then
\[
P_{\ell m}''-3P_{\ell m}'
+(2-\lambda_\ell)P_{\ell m}
=r^4S_{\ell m}(r).
\tag{2}
\]
The characteristic roots of the homogeneous equation are
\[
\alpha_+=\ell+2,\qquad \alpha_-=1-\ell.
\tag{3}
\]
A periodic homogeneous coefficient exists only if one of these roots is zero. For integer \(\ell\ge0\), this happens exactly at \(\ell=1\), through \(\alpha_-=0\). Thus the degree-one pressure channel is the unique resonant spherical mode at the \(r^{-2}\) scale.
## 2. Global radial Green representation

For \(\ell\ge1\), the solution regular at the origin and with no growing harmonic component at infinity is
\[
q_{\ell m}(r)
=-\frac1{2\ell+1}\left[
r^{-\ell-1}\int_0^r s^{\ell+2}S_{\ell m}(s)\,ds
+r^\ell\int_r^\infty s^{1-\ell}S_{\ell m}(s)\,ds
\right].
\tag{4}
\]
The two homogeneous radial solutions are \(r^\ell\) and \(r^{-\ell-1}\). The first is excluded by the global \(L^3\) condition at infinity; the second is excluded at the origin by smoothness. Formula (4) is the corresponding Green solution.

Suppose for \(r\ge r_0\),
\[
S_{\ell m}(r)=r^{-4}f_{\ell m}(\log r),
\tag{5}
\]
with bounded periodic \(f_{\ell m}\). Multiplying (4) by \(r^2\), and setting \(\xi_0=\log r_0\), gives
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
\tag{6}
\]
where
\[
A_{\ell m}(r_0)=\int_0^{r_0}s^{\ell+2}S_{\ell m}(s)\,ds.
\]
## 3. Nonresonant modes: unique periodic pressure response

For \(\ell\ge2\), both exponential kernels in (6) are integrable. The core term and the missing tail of the first integral decay like \(e^{-(\ell-1)\xi}\). Consequently,
\[
P_{\ell m}(\xi)=P_{\ell m}^{\rm per}(\xi)
+O(e^{-(\ell-1)(\xi-\xi_0)}),
\tag{7}
\]
where the unique periodic particular solution is
\[
\boxed{
P_{\ell m}^{\rm per}(\xi)
=-\frac1{2\ell+1}\left[
\int_0^\infty e^{-(\ell-1)t}f_{\ell m}(\xi-t)\,dt
+\int_0^\infty e^{-(\ell+2)t}f_{\ell m}(\xi+t)\,dt
\right].
}
\tag{8}
\]
For a Fourier mode \(f_{\ell m}(\xi)=f_k e^{ik\xi}\), this gives
\[
P_k=-\frac{f_k}{(\ell-1+ik)(\ell+2-ik)}.
\tag{9}
\]
The denominator cannot vanish for \(\ell\ge2\) and real \(k\). Hence every periodic source mode has a unique periodic pressure response; core-generated harmonic multipoles are lower order by \(r^{1-\ell}\) in the coefficient \(P\).

The same local Fourier multiplier is valid for \(\ell=0\), since the symbol in (2) has no real-frequency zero. The global monopole channel must be treated separately: an \(r^{-1}\) harmonic pressure term is not in \(L^3\) at infinity, so the global source must satisfy the corresponding zero-mass compatibility. The additive constant pressure gauge is also separate from the \(r^{-2}P\) ansatz.
## 4. Resonant mode: the degree-one core dipole

For \(\ell=1\), the first kernel in (6) has no exponential decay. The local Fourier denominator in (9) becomes
\[
(ik)(3-ik),
\]
which vanishes at \(k=0\). Nonzero Floquet modes still have a unique pressure response; the zero mode carries a persistent core-dependent harmonic dipole.

In the log-periodic flux notation,
\[
f_{1,k}(\xi)=-a_k(\xi),\qquad
a_k(\xi)=\frac{3}{4\pi}H_k'(\xi).
\]
The renormalized moment
\[
\mathfrak m_k
=\int_0^r s^3(\Delta q)_{1,k}(s)\,ds
+\frac{3}{4\pi}H_k(\log r)
\]
is independent of \(r\) in the exact-tail region. The global pressure coefficient is
\[
p_k(\xi)
=-\frac13\mathfrak m_k
+\frac{3}{4\pi}\int_0^\infty e^{-3t}H_k(\xi+t)\,dt.
\tag{10}
\]
This is the global matching formula established in
DSS_LOG_PERIODIC_GLOBAL_PRESSURE_DIPOLE_MATCHING.md.

Thus \(\ell=1\) is not just one more spherical harmonic: it is the unique channel in which a core-generated harmonic multipole survives at the same \(r^{-2}\) order as the log-periodic pressure tail. Every \(\ell\ge2\) core multipole decays faster.
## 5. Proof status and use

The classification follows from the radial Laplacian, the standard spherical Green function, and the factorization
\[
(ik)^2-3ik+2-\ell(\ell+1)
=-(\ell-1+ik)(\ell+2-ik).
\tag{11}
\]
The factorization shows exactly one periodic resonance: \(\ell=1,k=0\). Equation (8) gives the nonresonant Mellin filters, while equation (10) supplies the globally normalized resonant mode.

This narrows the pressure audit for a candidate DSS profile:
- compute the degree-one renormalized core moment;
- use the unique Mellin multiplier for every \(\ell\ge2\) mode;
- separately enforce the degree-zero global mass compatibility and pressure gauge.

**Scope:** this is a pressure-side spectral classification. It does not construct a velocity profile, prove a nonzero tangent, or establish blow-up.
