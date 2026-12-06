# NS-07-S12: fixed-physical-support, uniformly energy-bounded vanishing-residual DSS-core approximants

**Date:** 2026-12-06  
**Status:** conditional scaling synthesis of NS-07-S9 and NS-07-S11; approximate fields only.  
**Parent:** finite-energy localized-DSS-core to non-DSS-tail gluing.

## 1. Rescale the blow-up horizon together with the similarity cutoff

Fix a physical outer radius \(L>0\) and let \(R_p\to\infty\). Choose the candidate blow-up horizon
\[
T_p=\left(\frac{L}{R_p}\right)^2.
\]
For \(0\le t<T_p\), put
\[
\tau=T_p-t,\qquad
s=-\log(\tau/T_p),\qquad
y=x/\sqrt\tau.
\]
Use the moving radial-homotopy cutoff
\[
R_p(s)=R_pe^{s/2},\qquad
W_p(s,y)=\nabla\times\left(\chi(|y|/R_p(s))A(s,y)\right).
\]
The physical field is
\[
u_p(t,x)=\tau^{-1/2}W_p\left(s,\frac{x}{\sqrt\tau}\right).
\]
The physical cutoff radius is exactly constant:
\[
\sqrt\tau R_p(s)
=\sqrt{T_pe^{-s}}R_pe^{s/2}
=\sqrt{T_p}R_p=L.
\]
Therefore each \(u_p(t,\cdot)\) is smooth, divergence-free and supported in the fixed ball \(B_{2L}\) for every \(t<T_p\). It agrees exactly with the candidate similarity field on \(B_L\):
\[
u_p(t,x)=\tau^{-1/2}W\left(s,\frac{x}{\sqrt\tau}\right),
\qquad |x|\le L.
\]
In particular the initial datum \(u_{0,p}=u_p(0,\cdot)\) is smooth, compactly supported in \(B_{2L}\), divergence-free and has finite kinetic energy for each p.

## 2. Uniform physical kinetic-energy bound

The static cutoff estimate gives
\[
\|W_p(s)\|_2^2\le C_E R_p(s)=C_E R_pe^{s/2},
\]
where \(C_E\) is independent of \(p,s\). Under the physical similarity scaling,
\[
\begin{aligned}
\|u_p(t)\|_{L^2_x}^2
&=\tau^{1/2}\|W_p(s)\|_{L^2_y}^2\\
&\le (T_pe^{-s})^{1/2}C_E R_pe^{s/2}\\
&=C_E\sqrt{T_p}R_p
=\boxed{C_E L}.
\end{aligned}
\]
Thus the physical kinetic energy is uniformly bounded in both time and cutoff index p. This removes the apparent \(O(R_p)\) similarity-space energy growth by choosing the physical blow-up horizon \(T_p=L^2/R_p^2\) consistently with the fixed outer radius.

The enstrophy is not uniformly bounded. The static estimate \(\|\nabla W_p(s)\|_2^2\le C_H\) gives
\[
\|\nabla_xu_p(t)\|_2^2
=\tau^{-1/2}\|\nabla_yW_p(s)\|_2^2
\le C_H\tau^{-1/2}.
\]
At \(t=0\), this upper bound is \(C_H/T_p^{1/2}=C_HR_p/L\). Each datum remains smooth, but its gradient norm may grow with p.

## 3. The complete projected residual still vanishes

The profile equation is autonomous in similarity time, so the constant shift from \(-\log\tau\) to \(-\log(\tau/T_p)\) does not change the NS-07-S9 residual estimate. With
\[
a_p=1+\log(R_p/r_0),
\]
the complete Leray-projected profile residual obeys
\[
\|\mathcal R_p(s)\|_{\mathcal X}
\le B_{\rm all}R_p^{-1/2}e^{-s/4}
+D R_p^{-3/2}e^{-3s/4}(a_p+s/2),
\qquad \mathcal X=L^2+\dot H^{-1}.
\]
Hence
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
Both tend to zero as \(p\to\infty\), while the physical support remains \(B_{2L}\) and the physical kinetic energy remains bounded by \(C_E L\).

This gives a sequence of smooth, compactly supported, uniformly energy-bounded **approximate** fields with a fixed-radius physical core that agrees exactly with the candidate DSS field and with vanishing projected residual in the stated similarity-time mixed norms.

## 4. What has and has not been removed

The rescaling removes the cutoff-energy obstruction for the *approximate sequence*: the physical energy no longer grows with \(R_p\). It does not remove the analytic gluing/stability problem.

In particular:
1. The conversion to a physical-time energy-forcing norm is supplied separately by NS07_PHYSICAL_TIME_ENERGY_FORCING_RESIDUAL_20261206_GPT62.md; this note alone only states the similarity-time residual.
2. No exact unforced solution is shown to remain close to \(u_p\).
3. The linearized evolution may have unstable modes, and no stable-manifold or nonlinear shadowing theorem in \(\mathcal X\) has been established.
4. The enstrophy upper bound grows like \(R_p/L\); smoothness for each p does not give uniform regularity.
5. The profile and its external numerical certificate remain unverified.

## 5. Precise conclusion

Conditional on the candidate profile, pressure tails, and static radial-homotopy estimates, for every fixed \(L>0\) there is a sequence \(T_p=L^2/R_p^2\downarrow0\) of smooth divergence-free initial data supported in \(B_{2L}\), whose approximate similarity evolutions:
- agree with the candidate profile in the physical core \(B_L\);
- have physical kinetic energy at most \(C_E L\) for all \(0\le t<T_p\);
- have complete projected profile residual tending to zero in \(L^1_s(L^2+\dot H^{-1})\) and \(L^2_s(L^2+\dot H^{-1})\).

This is a stronger finite-energy approximation statement than the fixed-\(T\) cutoff sequence. It is still not an exact Navier--Stokes blow-up construction. The next decisive theorem is nonlinear stability/gluing on the fixed physical core with the rescaled horizon \(T_p\downarrow0\).
