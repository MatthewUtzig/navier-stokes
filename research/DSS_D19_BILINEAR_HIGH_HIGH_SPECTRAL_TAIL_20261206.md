# D19 stress multipole: bilinear high-high spectral tails

**Date:** 2026-12-06

**Status:** exact conditional refinement of the D19 stress-multipole truncation theorem. It improves the angular and opposite-frequency tail rates when both coefficient factors have the stated Sobolev regularity. It does not recover the missing profile coefficients or establish nonvanishing.

## 1. Fixed-degree structure of the stress kernel

Let
\[
H(x,y,z)=z(x+iy)^{38}.
\]
This is a homogeneous harmonic polynomial of degree 39. Each Cartesian component
\[
K_{ij}(\omega)=\partial_i\partial_j\overline H(\omega),
\qquad \omega\in S^2,
\]
is therefore either zero or the restriction of a homogeneous harmonic polynomial of degree 37. In particular, \(K_{ij}\) belongs to the scalar spherical-harmonic space \(\mathcal H_{37}\).

For scalar spherical harmonics, the Gaunt selection rule implies
\[
\int_{S^2}Y_{\ell m}Y_{\ell' m'}K_{ij}\,d\omega=0
\quad\text{whenever}\quad |\ell-\ell'|>37.
\tag{1}
\]
The additional azimuthal and parity selection rules can only remove more interactions. We use only the triangle-inequality part of the rule.

For Cartesian vector fields define
\[
\mathcal M(F,G)=
\int_{S^2}F_jG_iK_{ij}\,d\omega,
\]
and let \(P_N\) be componentwise scalar spherical-harmonic projection onto degrees \(\ell\leq N\). All vector components are projected separately; no vector-spherical-harmonic convention is needed.

## 2. Bilinear high-high angular tail

Write \(F_{>N}=(I-P_N)F\) and similarly for \(G\). Bilinearity gives
\[
\mathcal M(F,G)-\mathcal M(P_NF,P_NG)
=\mathcal M(F_{>N},G)+\mathcal M(P_NF,G_{>N}).
\tag{2}
\]

In the first term, every degree of \(F_{>N}\) is at least \(N+1\). By (1), a nonzero interaction therefore requires the degree of the \(G\) factor to be at least
\[
(N+1)-37=N-36.
\]
Thus \(G\) can be replaced by \(G_{>N-37}\).

In the second term, every degree of \(G_{>N}\) is at least \(N+1\). The same selection rule forces the \(P_NF\) factor to have degree at least \(N-36\), so it can be replaced by \(F_{>N-37}\).

Using the sharp Frobenius bound \(C_H^\sharp=76\sqrt{37}(37/38)^{18}<287\) from the existing D19 Hessian audit and Cauchy--Schwarz,
\[
\begin{aligned}
|\mathcal M(F,G)-\mathcal M(P_NF,P_NG)|
\leq C_H^\sharp\big(&
\|F_{>N}\|_2\|G_{>N-37}\|_2\\
&+\|F_{>N-37}\|_2\|G_{>N}\|_2\big).
\end{aligned}
\tag{3}
\]

For the componentwise Sobolev norm
\[
\|F\|_{H^\alpha(S^2)}^2
=\sum_{\ell,m}(1+\ell(\ell+1))^\alpha
|\widehat F_{\ell m}|^2,
\]
the elementary tail estimates, valid for \(N\geq37\), are
\[
\|F_{>N}\|_2\leq(N+1)^{-\alpha}\|F\|_{H^\alpha},
\qquad
\|F_{>N-37}\|_2\leq(N-36)^{-\alpha}\|F\|_{H^\alpha}.
\]
Consequently, for any \(\alpha,\beta\geq0\),
\[
\boxed{
\begin{aligned}
|\mathcal M(F,G)-\mathcal M(P_NF,P_NG)|
\leq C_H^\sharp\big[&
(N+1)^{-\alpha}(N-36)^{-\beta}\\
&+(N-36)^{-\alpha}(N+1)^{-\beta}\big]
\|F\|_{H^\alpha}\|G\|_{H^\beta}.
\end{aligned}}
\tag{4}
\]
For equal regularity \(\alpha=\beta>0\), this is
\[
2C_H^\sharp(N+1)^{-\alpha}(N-36)^{-\alpha}
\|F\|_{H^\alpha}\|G\|_{H^\alpha}
=O(N^{-2\alpha}).
\tag{5}
\]
The previous one-sided tail estimate is \(O(N^{-\alpha})\). The new rate uses the same angular regularity on both factors already present in the previous symmetric estimate.

The shift \(N-37\) is the smallest cutoff justified uniformly by the degree-37 triangle rule. In fact, the boundary coupling can be nonzero for this kernel in the unrestricted scalar-component bilinear form. Since
\[
K_{xz}=38(x-iy)^{37}\big|_{S^2},
\]
take scalar factors \(Y_{74,0}\) and \(Y_{37,37}\), corresponding to \(N=73\), \(\ell_F=N+1=74\), and \(\ell_G=N-36=37\). Their azimuthal factors cancel against \(K_{xz}\), and their polar integral is a nonzero multiple of
\[
I=\int_{-1}^{1}P_{74}(x)(1-x^2)^{37}\,dx
=-\frac{2^{75}(74!)^2}{149!}<0.
\]
The identity follows from Rodrigues' formula for \(P_{74}\), 74 integrations by parts (all boundary terms vanish), and
\(\int_{-1}^{1}(1-x^2)^{74}dx=2^{149}(74!)^2/149!\).
Thus the degree-37 band cannot be narrowed using the scalar kernel selection alone. This scalar example is not asserted to satisfy the full vector divergence-free constraints; those constraints may provide additional structure beyond the uniform estimate (4).

For log-periodic fields, apply (4) at each similarity time and integrate over one period. Cauchy--Schwarz in time replaces the two angular Sobolev norms by \(L^2_sH^\alpha_\omega\) and \(L^2_sH^\beta_\omega\).

## 3. Bilinear high-high tail for the zero-frequency Fourier sum

In the co-rotating/Floquet representation used by the D19 stress moment, the zero-frequency coefficient pairs opposite frequencies. The index \(-n\) denotes the paired coefficient in the opposite-frequency sector, so its frequency is exactly \(-\xi_n\) even if the Floquet implementation stores that sector separately:
\[
\mathcal T(F,G)=\sum_n\mathcal M(F_n,G_{-n}).
\]
If \(|\xi_n|>\xi_{M+1}\), then \(|\xi_{-n}|=|\xi_n|\): both factors are in the omitted high-frequency tail. Let
\[
\|F\|_{H^\alpha_sL^2_\omega}^2
=\sum_n(1+\xi_n^2)^\alpha\|F_n\|_{L^2_\omega}^2.
\]
For any \(\alpha,\beta\geq0\), weighted Cauchy--Schwarz gives
\[
\boxed{
\left|\sum_{|n|>M}\mathcal M(F_n,G_{-n})\right|
\leq C_H^\sharp(1+\xi_{M+1}^2)^{-(\alpha+\beta)/2}
\|F\|_{H^\alpha_sL^2_\omega}
\|G\|_{H^\beta_sL^2_\omega}.
}
\tag{6}
\]
Indeed, each summand is multiplied by
\((1+\xi_n^2)^{-\alpha/2}(1+\xi_n^2)^{-\beta/2}\), and the remaining two sequences are controlled by their respective Sobolev norms.

For equal time regularity \(\alpha=\beta>0\), the factor is
\[
(1+\xi_{M+1}^2)^{-\alpha}=O(M^{-2\alpha})
\]
on a linearly spaced Fourier lattice. The previous one-sided estimate is \(O(M^{-\alpha})\). This improvement requires both paired coefficient fields to have certified \(H^\alpha_sL^2_\omega\) norms; if only one such norm is available, retain the previous one-sided estimate.

## 4. Consequence for the complete D19 order-19 coefficient

The full stress coefficient is an ordered sum over all 20 radial pairs \(a+b=19\), all opposite-frequency pairs, and all D19-allowed angular modes. The coefficient fields \(F_a\) include their complete poloidal and toroidal parts.

For equal angular regularity \(\alpha_\omega\), define
\[
\begin{aligned}
E_{\rm ang}^{\rm hh}(N)
=2C_H^\sharp&(N+1)^{-\alpha_\omega}(N-36)^{-\alpha_\omega}\\
&\times\sum_{a+b=19}
\|F_a\|_{L^2_sH^{\alpha_\omega}_\omega}
\|F_b\|_{L^2_sH^{\alpha_\omega}_\omega}.
\end{aligned}
\tag{7}
\]
When both factors have equal time regularity \(\alpha_s\), define
\[
E_{\rm time}^{\rm hh}(M)
=C_H^\sharp(1+\xi_{M+1}^2)^{-\alpha_s}
\sum_{a+b=19}
\|F_a\|_{H^{\alpha_s}_sL^2_\omega}
\|F_b\|_{H^{\alpha_s}_sL^2_\omega}.
\tag{8}
\]
The asymmetric versions follow by using (4) and (6) with distinct exponents for the two factors.

Applying angular truncation first and Fourier truncation second, with the projections contractive in the other variable, yields
\[
\boxed{
|\mathcal R_{39,38}^{(0)}-\mathcal R_{N,M}|
\leq E_{\rm ang}^{\rm hh}(N)+E_{\rm time}^{\rm hh}(M).
}
\tag{9}
\]
Thus the finite-part nonvanishing test remains
\[
|\mathcal R_{N,M}|>
E_{\rm ang}^{\rm hh}(N)+E_{\rm time}^{\rm hh}(M)
\quad\Longrightarrow\quad
\mathcal R_{39,38}^{(0)}\neq0.
\]

The old one-sided bounds remain valid and should be used whenever the two-sided time Sobolev data are unavailable. If both old and new bounds are certified, use their minimum.

## 5. What this improves and what remains open

This is a bilinear support improvement, not a new profile construction. It exploits two independent high-high facts:

1. The angular kernel has exactly degree 37, so a high angular mode cannot couple to a sufficiently low mode.
2. The stationary Fourier coefficient pairs \(\xi\) with \(-\xi\), so an omitted frequency forces both coefficient factors into the high-frequency tail.

The angular error improves from \(O(N^{-\alpha})\) to \(O(N^{-2\alpha})\) with the same symmetric angular Sobolev regularity. The Fourier error improves from \(O(M^{-\alpha})\) to \(O(M^{-2\alpha})\) when both factors have the time Sobolev regularity.

The exact profile coefficient norms, the finite outward-rounded stress sum, and the complete cancellation/noncancellation decision remain unavailable. The P-P, T-T, P-T and T-P sectors must all remain in the ordered sum. No actual-profile pressure logarithm or blow-up conclusion follows until the certificate-facing inputs are supplied and checked.

## 6. Reproducibility

Run from the repository root:

\`\`\`sh
python3 -B -W error research/check_dss_d19_bilinear_high_high_tail.py
PYTHONPATH=research python3 -B -W error -m unittest -v research.test_dss_d19_bilinear_high_high_tail
\`\`\`

The standard-library checker uses exact integer and rational arithmetic for the degree-37 cutoff shift, the sharp boundary index, Sobolev tail weights, opposite-frequency pairing, weighted Cauchy factors, and the old/new decay ratios. The Gaunt selection rule and the analytic inequalities are proved above; the checker is a regression check, not a substitute for those proofs.


## 2026-12-06 correction: full divergence-free sharpness witness

The degree-37 shift cannot be uniformly narrowed to 36 even after imposing the full divergence-free poloidal structure. The exact D19/Floquet-compatible pair at radial orders 9 and 10 has component degrees (40,38) and (3,1). The degree-40-by-degree-1 contraction is zero, while the degree-40-by-degree-3 contraction is exactly
\[
-\frac{27276388805055070754308096}{564596096773992203997019125}\ne0.
\]
The complete four-term vector contraction is also nonzero:
\[
-\frac{27276388805055070754308096}{13272602636639961395951625}.
\]
More importantly, the entire high-degree tail of the first field paired with the full second field equals the nonzero degree-40-by-degree-3 term. Thus the partner degree 3 is genuinely required at \(N=39\). See DSS_D19_DIVERGENCE_FREE_ANGULAR_BAND_SHARPNESS_20261206.md and its checker. This remains a model angular witness, not an actual-profile coefficient evaluation.
