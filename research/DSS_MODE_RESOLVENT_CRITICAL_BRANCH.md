# Mode-resolved DSS monodromy: the critical alpha=1 branch

**Date:** 2026-12-05
**Status:** spectral refinement of approximate-DSS vorticity stability.
**Scope:** controls non-invariant rotational modes even at the critical exponent; the invariant component remains a separate Liouville problem.

## 1. Hilbert-space decomposition

Let \(\mathcal H=H^{-1}(A;\mathbb R^3)\) on the rotation-invariant annulus \(A=\{1<|z|<2\}\). Let \(T_Q\) be the unitary curl action
\[
(T_Qf)(z)=\det(Q)Qf(Q^{-1}z).
\]
Let \(P\) be the orthogonal projection onto the fixed subspace
\[
\mathcal H^Q=\ker(T_Q-I),\qquad P^\perp=I-P.
\]
Because \(T_Q\) is unitary, \(P\) commutes with \(T_Q\), and the decomposition
\(\mathcal H=\mathcal H^Q\oplus(\mathcal H^Q)^\perp\) is orthogonal.

Assume the reduced vorticity equation and one-period defect are
\[
\partial_s\Omega+\lambda\Omega=g,\qquad
d(s)=\Omega(s+S)-T_Q\Omega(s),\qquad
\lambda=\frac{1-\alpha}{2}.
\]
Set \(a=e^{-\lambda S}>0\) and
\[
I_g(s)=\int_s^{s+S}e^{-\lambda(s+S-\tau)}g(\tau)\,d\tau.
\]
Variation of constants gives the exact monodromy identity
\[
(T_Q-aI)\Omega(s)=I_g(s)-d(s).
\tag{1}
\]

## 2. Projected monodromy estimates

Projecting (1) onto the fixed and non-fixed subspaces gives
\[
(1-a)P\Omega=P(I_g-d),
\qquad
(T_Q-aI)P^\perp\Omega=P^\perp(I_g-d).
\]
For \(\lambda\ne0\), define
\[
\gamma_Q(a)=
\operatorname{dist}\!\left(a,\sigma(T_Q|_{(\mathcal H^Q)^\perp})\right).
\]
Whenever \(\gamma_Q(a)>0\),
\[
\|P\Omega(s)\|
\le \frac{\|P I_g(s)\|+\|P d(s)\|}{|1-a|},
\]
\[
\|P^\perp\Omega(s)\|
\le \frac{\|P^\perp I_g(s)\|+\|P^\perp d(s)\|}{\gamma_Q(a)}.
\]
If \(G_\infty=\|g\|_{L^\infty(s,s+S;\mathcal H)}\) and
\(D_\infty=\|d(s)\|_{\mathcal H}\), then
\[
\|P\Omega(s)\|
\le \frac{G_\infty}{|\lambda|}
+\frac{D_\infty}{|1-a|},
\qquad
\|P^\perp\Omega(s)\|
\le \frac{G_\infty |1-a|/|\lambda|+D_\infty}{\gamma_Q(a)}.
\tag{2}
\]

At the critical exponent \(\alpha=1\), \(\lambda=0\) and \(a=1\). The fixed component has no coercive bound; instead it satisfies the compatibility condition
\[
P\left(\int_s^{s+S}g(\tau)\,d\tau-d(s)\right)=0.
\]
The non-fixed component remains controlled whenever
\(\gamma_Q(1)>0\):
\[
\boxed{
\|P^\perp\Omega(s)\|
\le
\frac{S G_\infty+D_\infty}{\gamma_Q(1)}.
}
\tag{3}
\]
Thus the critical degeneracy is confined to the \(Q\)-invariant vorticity modes. For an exact DSS profile with \(g=d=0\), all non-invariant modes vanish, while the invariant component is left for the separate critical Liouville analysis.

## 3. Finite-order orthogonal actions

If \(Q\) has finite order \(m\ge2\), then \(T_Q^m=I\). Its spectrum is contained in the \(m\)-th roots of unity, and the non-fixed spectrum excludes \(1\). Therefore
\[
\gamma_Q(a)\ge \gamma_m(a)
:=\min_{1\le j\le m-1}|e^{2\pi i j/m}-a|
=\sqrt{1+a^2-2a\cos(2\pi/m)}.
\]
In particular,
\[
\gamma_Q(1)\ge 2\sin(\pi/m)>0.
\]
Examples at \(\alpha=1\):
- order \(m=2\): \(\gamma_Q(1)\ge2\);
- order \(m=3\): \(\gamma_Q(1)\ge\sqrt3\);
- order \(m=4\): \(\gamma_Q(1)\ge\sqrt2\);
- order \(m=6\): \(\gamma_Q(1)\ge1\).

For an infinite-order rotation, the full angular spectrum can accumulate at \(1\), so no positive gap is guaranteed on the entire non-fixed space. On a verified invariant finite-mode subspace whose \(T_Q\)-spectrum is contained in the modes \(e^{ik\theta}\), \(1\le |k|\le M\), use the explicitly computed gap
\[
\gamma_{\theta,M}(a)=
\min_{1\le |k|\le M}|e^{ik\theta}-a|.
\]

## 4. Interpretation and use

For a finite-order orthogonal closure, the \(\alpha=1\) obstruction is now localized to the \(Q\)-invariant vorticity component. The non-invariant component has a quantitative spectral gap and remains stable under small profile residual and closure error. This is useful when the candidate profile closes only approximately after one similarity period.

The estimate does not control the \(Q\)-invariant critical component; that component must still be analyzed by the log-periodic transport/Liouville argument. For infinite-order rotations, exact DSS closure still forces exact invariance when \(g=d=0\), but an approximate-error bound on the full non-fixed space requires a positive spectral gap, for example after a verified finite-mode truncation.
