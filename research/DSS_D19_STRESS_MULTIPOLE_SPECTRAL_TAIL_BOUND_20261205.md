# D19 stress-multipole spectral truncation bounds

**Date:** 2026-12-05

**Classification:** rigorous conditional truncation bounds for the exact stress-multipole functional, with an explicit uniform Hessian constant for the unnormalized \((\ell,m)=(39,38)\) harmonic. The bounds require certified Sobolev norms of the exact profile coefficients; those norms are not currently available from the public certificate.

## 1. Uniform Hessian bound

Use the unnormalized solid harmonic
\[
H(x,y,z)=z(x+iy)^{38}=z\,w^{38},\qquad w=x+iy.
\]
Its nonzero Cartesian second derivatives are
\[
H_{xx}=1406\,z\,w^{36},\quad
H_{xy}=i1406\,z\,w^{36},\quad
H_{yy}=-1406\,z\,w^{36},
\]
\[
H_{xz}=38\,w^{37},\qquad
H_{yz}=i38\,w^{37},
\]
together with the symmetric entries; \(H_{zz}=0\). Since \(|z|\leq1\) and \(|w|\leq1\) on \(S^2\),
\[
\|D^2H(\omega)\|_F^2
=4\left(1406^2|z|^2|w|^{72}+38^2|w|^{74}\right)
\leq4(1406^2+38^2)
=76^2\cdot1370.
\]
The same bound holds for \(\overline H\). Thus the explicit safe constant
\[
\boxed{C_H=76\sqrt{1370}}
\]
satisfies
\[
|F_jG_i\,\partial_i\partial_j\overline H(\omega)|
\leq C_H|F(\omega)|\,|G(\omega)|
\]
for all complex vectors \(F,G\).

## 2. Angular spectral truncation

Let \(P_N\) be componentwise scalar spherical-harmonic projection of a Cartesian vector field onto degrees \(\ell\leq N\), and write \(F_{>N}=F-P_NF\). Use the standard componentwise Sobolev norm
\[
\|F\|_{H^\alpha(S^2)}^2
=\sum_{\ell,m}(1+\ell(\ell+1))^\alpha|\widehat F_{\ell m}|^2,
\qquad \alpha>0.
\]
Then
\[
\|F_{>N}\|_{L^2(S^2)}
\leq (N+1)^{-\alpha}\|F\|_{H^\alpha(S^2)}.
\]
For the ordered stress moment
\[
\mathcal M(F,G)=
\int_{S^2}F_jG_i\,\partial_i\partial_j\overline H\,d\omega,
\]
bilinearity, the Hessian bound and Cauchy--Schwarz give
\[
\boxed{
|\mathcal M(F,G)-\mathcal M(P_NF,P_NG)|
\leq C_H(N+1)^{-\alpha}
\left(
\|F\|_{H^\alpha}\|G\|_{L^2}
+\|F\|_{L^2}\|G\|_{H^\alpha}
\right).
}
\tag{1}
\]
For log-periodic coefficient fields, apply (1) at each logarithmic time and integrate over one period. The corresponding norms are \(L^2_sH^\alpha_\omega\) and \(L^2_sL^2_\omega\), with normalized period measure \(ds/S\).

## 3. Log-periodic Fourier truncation

In the co-rotating frame (equivalently, after resolving the screw-symmetry Floquet modes), let \(F(s,\omega)=\sum_nF_n(\omega)e^{i\xi_ns}\) and \(G(s,\omega)=\sum_nG_n(\omega)e^{i\xi_ns}\), with opposite-frequency pairing in the zero-frequency stress moment. Define
\[
\|F\|_{H^\alpha_sL^2_\omega}^2
=\sum_n(1+\xi_n^2)^\alpha\|F_n\|_{L^2_\omega}^2.
\]
For a cutoff \(M\), set \(\xi_{M+1}:=\min_{|n|>M}|\xi_n|\), the smallest omitted Fourier frequency. Weighted Cauchy--Schwarz gives
\[
\boxed{
\left|
\sum_{|n|>M}\int_{S^2}
F_{a,n,j}F_{b,-n,i}\,
\partial_i\partial_j\overline H\,d\omega
\right|
\leq
C_H(1+\xi_{M+1}^2)^{-\alpha/2}
\|F_a\|_{H^\alpha_sL^2_\omega}
\|F_b\|_{L^2_sL^2_\omega}.
}
\tag{2}
\]
The symmetric bound with the \(H^\alpha_s\) norm on \(F_b\) also holds; use the smaller of the two when both are certified.

## 4. Full D19 order-19 error budget

The full zero-frequency coefficient is an ordered sum over the 20 radial pairs \(a+b=19\), all opposite Fourier pairs \(n,-n\), and all D19-allowed angular modes. The fields \(F_a\) are the full vector coefficients, including poloidal and toroidal parts; the bound is vector-type agnostic and covers P-P, T-T, P-T and T-P contributions. For each radial pair, first apply the angular bound (1), then the Fourier bound (2). Summing the resulting finite collection of bounds gives a rigorous error \(E_{N,M}\) for the finite \((\ell\leq N,\ |\xi_n|\leq|\xi_M|)\) approximation \(\mathcal R_{N,M}\):
\[
|\mathcal R_{39,38}^{(0)}-\mathcal R_{N,M}|\leq E_{N,M}.
\]
One explicit combined bound is
\[
E_{\rm ang}(N)=C_H(N+1)^{-\alpha}
\sum_{a+b=19}\left(
\|F_a\|_{L^2_sH^\alpha_\omega}\|F_b\|_{L^2_sL^2_\omega}
+\|F_a\|_{L^2_sL^2_\omega}\|F_b\|_{L^2_sH^\alpha_\omega}
\right),
\]
\[
E_{\rm time}(M)=C_H(1+\xi_{M+1}^2)^{-\alpha/2}
\sum_{a+b=19}
\|F_a\|_{H^\alpha_sL^2_\omega}\|F_b\|_{L^2_sL^2_\omega}.
\]
Since angular projection is contractive in the time Sobolev norms, applying (1) and then (2) gives
\[
\boxed{E_{N,M}=E_{\rm ang}(N)+E_{\rm time}(M),\qquad
|\mathcal R_{39,38}^{(0)}-\mathcal R_{N,M}|\leq E_{N,M}.}
\]
Here \(F_a(s,\omega)\) is the full vector coefficient at radial order \(a\), the sum is over the 20 ordered radial pairs \(a+b=19\), and \(\mathcal R_{N,M}\) is the ordered stress sum truncated to componentwise angular degrees \(\ell\leq N\) and Fourier modes \(|n|\leq M\). All norms are of the exact coefficient fields and must themselves be certified.

This yields a direct nonvanishing test:
\[
\boxed{|\mathcal R_{N,M}|>E_{N,M}\quad\Longrightarrow\quad
\mathcal R_{39,38}^{(0)}\neq0.}
\]
For a real-valued pressure, the \(m=-38\) coefficient is the complex conjugate of the \(m=38\) coefficient.

## 5. What this does and does not establish

The bound is rigorous and converts infinite angular/Fourier sums into a finite calculation plus a quantified tail. It does not supply the missing Sobolev norms, the exact profile coefficients, or the finite truncated coefficient. Therefore it does not yet determine whether the actual order-19 resonance is nonzero.

The next certificate-facing task is to extract or certify the coefficient-field Sobolev norms and then evaluate \(\mathcal R_{N,M}\) with outward-rounded interval arithmetic. The sign/nonvanishing conclusion is valid only if the certified finite part exceeds the complete tail bound.
