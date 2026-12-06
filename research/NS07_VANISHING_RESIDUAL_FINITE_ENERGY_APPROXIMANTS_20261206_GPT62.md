# NS-07-S10: vanishing-residual sequence of smooth finite-energy DSS-core approximants

**Date:** 2026-12-06  
**Status:** conditional approximation corollary of NS-07-S6/S7/S8/S9; not an exact unforced solution.  
**Parent:** finite-energy localized-DSS-core reconstruction.

## 1. Construction

Assume the hypotheses of the radial-homotopy cutoff and complete projected-residual notes. For each physical cutoff radius \(R_p\ge r_0\), set
\[
R_{p}(s)=R_pe^{s/2},\qquad
W_{p}(s,y)=\nabla\times\left(\chi(|y|/R_p(s))A(s,y)\right).
\]
For every finite \(R_p\) and \(s\), \(W_p(s,\cdot)\) is smooth, divergence-free and compactly supported in \(B_{2R_p(s)}\). It agrees exactly with the candidate profile \(W\) on \(B_{R_p(s)}\).

The physical-time field associated with \(T=1\), \(\tau=1-t=e^{-s}\), is
\[
u_p(t,x)=\tau^{-1/2}W_p\left(s,\frac{x}{\sqrt\tau}\right).
\]
For each \(p\), this is a smooth finite-energy **approximate** unforced solution on every compact subinterval \(0\le t<1\), with the projected residual specified in NS-07-S9.

## 2. Exact local agreement and convergence

Fix \(S<\infty\) and a compact set \(K\subset\mathbb R^3\). If \(R_p>\sup_{0\le s\le S,\,y\in K}|y|\,e^{-s/2}\), then \(K\subset B_{R_p(s)}\) throughout \(0\le s\le S\). Therefore
\[
W_p(s,y)=W(s,y)\quad
\text{for every }(s,y)\in[0,S]\times K.
\]
All spatial derivatives also agree there. Thus the approximants converge locally in every spatial \(C^k\) topology, uniformly on compact similarity-time intervals; for sufficiently large \(R_p\), the agreement is exact rather than merely asymptotic.

## 3. Finite physical energy for each cutoff

The static homotopy estimate gives
\[
\|W_p(s)\|_2^2\le C_E R_p(s)=C_E R_pe^{s/2}.
\]
The similarity change of variables has
\[
\|u_p(t)\|_{L^2_x}^2
=\tau^{1/2}\|W_p(s)\|_{L^2_y}^2
=e^{-s/2}\|W_p(s)\|_2^2
\le C_E R_p.
\]
Hence each approximate field has finite physical kinetic energy, uniformly for \(0\le t<1\), with an energy bound proportional to \(R_p\).

Crucially, the available upper bound is \(O(R_p)\), not a uniform-in-\(R_p\) bound. The actual energy could be smaller; no cutoff-independent estimate has been established.

## 4. Vanishing projected residual

By NS-07-S9, write
\[
\|\mathcal R_{p}(s)\|_{\mathcal X}
\le B_{\rm all}R_p^{-1/2}e^{-s/4}
+D R_p^{-3/2}e^{-3s/4}(a_p+s/2),
\]
where \(a_p=1+\log(R_p/r_0)\) and
\(\mathcal X=L^2+\dot H^{-1}\). Consequently,
\[
\begin{aligned}
\|\mathcal R_p\|_{L^1_s\mathcal X}
&\le4B_{\rm all}R_p^{-1/2}
+D R_p^{-3/2}\left(\frac{4a_p}{3}+\frac89\right),\\
\|\mathcal R_p\|_{L^2_s\mathcal X}
&\le\sqrt2B_{\rm all}R_p^{-1/2}
+D R_p^{-3/2}
\sqrt{\frac{2a_p^2}{3}+\frac{4a_p}{9}+\frac4{27}}.
\end{aligned}
\]
Both bounds tend to zero as \(R_p\to\infty\). Thus the candidate DSS profile is the local limit of smooth, finite-energy, compactly supported, divergence-free approximate profiles whose complete projected profile-equation residual vanishes in the stated similarity-time mixed norms.

## 5. The compactness obstruction is explicit

This sequence does not by itself produce a finite-energy exact solution with blow-up. The physical energy bound is \(O(R_p)\), not uniform in \(p\). Therefore the standard energy-class compactness route cannot be invoked from these estimates alone to pass \(R_p\to\infty\) while retaining a finite-energy initial datum.

A successful continuation needs at least one of:
1. a uniform energy bound after a different localization or cancellation;
2. a nonlinear stability theorem for the DSS profile that tolerates the growing cutoff energy while controlling the relevant local topology;
3. a direct finite-energy gluing construction with a uniform energy budget.

The residual convergence is a forcing estimate, not a substitute for one of these compactness/stability mechanisms.

## 6. Exact conclusion

Under the stated conditional profile hypotheses, there exists a sequence of smooth compactly supported divergence-free approximate profiles with:
- exact local agreement with the candidate profile on expanding balls;
- finite physical energy for each cutoff;
- physical energy bounded uniformly in time for each fixed cutoff;
- complete projected similarity-profile residual tending to zero in \(L^1_s(L^2+\dot H^{-1})\) and \(L^2_s(L^2+\dot H^{-1})\).

No exact unforced Navier--Stokes solution, finite-energy limiting initial datum, or blow-up result is established.
