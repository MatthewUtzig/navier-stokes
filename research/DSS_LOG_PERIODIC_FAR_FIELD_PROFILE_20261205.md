# Log-periodic far-field profile of a smooth DSS solution

**Date:** 2026-12-05
**Scope:** Derive a nonzero log-periodic leading coefficient at spatial infinity from the profile equation, the canonical pressure bound, and the identity-isometry DSS period.
**Status:** Conditional asymptotic theorem for the smooth profile class under audit.

## 1. Statement

Let \((W,q)\) be a smooth profile satisfying
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,\qquad
\nabla\cdot W=0,
\]
with the uniform tails
\[
|W|\leq C(1+|y|)^{-1},\quad
|\nabla W|\leq C(1+|y|)^{-2},\quad
|\nabla^2W|\leq C(1+|y|)^{-3}.
\]
Assume identity-isometry periodicity \(W(s+P,y)=W(s,y)\). Use the canonical pressure gauge from
DSS_PRESSURE_GAUGE_ELIMINATION_FROM_PROFILE_DECAY_20261205.md, so
\[
|q(s,y)|\leq C(1+|y|)^{-2}.
\]

Set \(r=|y|\), \(\rho=\log r\), \(\theta=y/r\), and
\[
Z(s,\rho,\theta)=rW(s,r\theta),\qquad
Q(s,\rho,\theta)=r^2q(s,r\theta).
\]
Then there exists a nonzero Lipschitz vector field
\[
F:\big(\mathbb R/(P/2)\mathbb Z\big)\times\mathbb S^2\to\mathbb R^3
\]
such that
\[
\boxed{
W(s,r\theta)
=r^{-1}F\!\left(\log r-\frac{s}{2},\theta\right)
+O(r^{-7/5})
}
\]
uniformly for \(s\in[0,P]\) and \(\theta\in\mathbb S^2\). The exponent \(7/5\) is a robust consequence of the \(H^{-1}\)-to-\(L^\infty\) interpolation below; it is not claimed to be optimal.

The leading profile is log-periodic:
\[
F(\eta+P/2,\theta)=F(\eta,\theta).
\]
Writing \(F=F_r\theta+F_T\), it obeys the limiting divergence constraint
\[
\boxed{\partial_\eta F_r+F_r+\operatorname{div}_{\mathbb S^2}F_T=0}
\]
in distributions (and almost everywhere for its Lipschitz representative).

The averaged radial-trace limit is supplied by `WEAK_RADIAL_ENERGY_FLUX_CLOSURE.md`. Strict positivity for a profile that genuinely reconstructs a finite-time singularity is supplied conditionally by `DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md`; that theorem uses the manuscript's profile-to-physical solution and gradient blow-up statements and the corrected clock \(s=-\log(1-t)\). Here \(L=L_{\rm av}\) is the period-averaged trace coefficient; the period-integrated coefficient is \(L_{\rm int}=P L_{\rm av}\). It is exactly
\[
\boxed{
L=\frac{2}{P}\int_0^{P/2}\int_{\mathbb S^2}|F(\eta,\theta)|^2\,d\theta\,d\eta>0.
}
\]
Thus the DSS profile has a nontrivial log-periodic \(r^{-1}\) far-field coefficient.

## 2. Equation in logarithmic radius

The pressure bound gives \(\|Q\|_{L^\infty}\leq C\). The profile tails give uniform \(W^{1,\infty}\) bounds for \(Z\), since
\[
\partial_\rho Z=rW+r^2\partial_rW=O(1),\qquad
\nabla_{\mathbb S^2}Z=r\nabla_{\mathbb S^2}W=O(1).
\]
Thus these bounds hold on every unit \(\rho\)-slab at sufficiently large radius, uniformly in \(s\).

In these variables the profile equation is
\[
\partial_s Z+\frac12\partial_\rho Z
+e^{-2\rho}\left[
\mathcal N(Z)+\mathcal P(Q)-\nu\mathcal L Z
\right]=0,
\]
where
\[
\mathcal P(Q)
=(\partial_\rho Q-2Q)\theta+\nabla_{\mathbb S^2}Q,
\]
\[
\mathcal L Z
=\partial_\rho^2Z-\partial_\rho Z+\Delta_{\mathbb S^2}Z,
\]
and, with \(Z_r=Z\cdot\theta\) and \(Z_T=Z-Z_r\theta\),
\[
\mathcal N(Z)
=Z_r(\partial_\rho Z-Z)
 +(Z_T\cdot\nabla_{\mathbb S^2})Z.
\]
Angular derivatives of vector-valued functions are taken componentwise in fixed Cartesian coordinates.

The residual is uniformly bounded in \(H^{-1}\) on unit cylinders
\[
K_a=(a,a+1)\times\mathbb S^2,\qquad a\geq\rho_0:
\]
\[
\|\mathcal N(Z)+\mathcal P(Q)-\nu\mathcal LZ\|_{H^{-1}(K_a)}
\leq C.
\]
Indeed, the nonlinear term is bounded in \(L^2\); first derivatives of the bounded \(Q\) are bounded in \(H^{-1}\); and the second-order diffusion operator is bounded in \(H^{-1}\) by the \(H^1\) norm of \(Z\).

## 3. Characteristic compactness

Introduce the characteristic coordinate
\[
\eta=\rho-\frac{s}{2},\qquad
Y(s,\eta,\theta)=Z\!\left(s,\eta+\frac{s}{2},\theta\right).
\]
Then
\[
\partial_sY
=\left(\partial_sZ+\frac12\partial_\rho Z\right)
 \left(s,\eta+\frac{s}{2},\theta\right).
\]
On \(K_a\), the coefficient satisfies
\[
e^{-2\rho}=e^{-2\eta-s}\leq e^{-2a-s}.
\]
The residual estimate therefore gives
\[
\|\partial_sY(s)\|_{H^{-1}(K_a)}
\leq Ce^{-2a-s}.
\]
For \(s_2>s_1\),
\[
\|Y(s_2)-Y(s_1)\|_{H^{-1}(K_a)}
\leq Ce^{-2a-s_1}.
\]

The uniform \(W^{1,\infty}\) profile bound gives
\[
\|Y(s_2)-Y(s_1)\|_{H^1(K_a)}\leq C.
\]
Hilbert-scale interpolation in the three-dimensional cylinder yields
\[
\|Y(s_2)-Y(s_1)\|_{L^2(K_a)}
\leq C e^{-a-s_1/2}.
\]
A uniformly Lipschitz function on a three-dimensional unit cylinder satisfies
\[
\|g\|_{L^\infty(K_a')}
\leq C\|g\|_{L^2(K_a)}^{2/5}
\]
on a slightly smaller cylinder \(K_a'\). This follows by comparing the value at a maximum with the \(L^2\) mass on a ball whose radius is proportional to that value divided by the Lipschitz bound. Hence
\[
\|Y(s_2)-Y(s_1)\|_{L^\infty(K_a')}
\leq C e^{-2a/5-s_1/5}.
\]
The constants are uniform for \(a\geq\rho_0\). Thus \(Y(s)\) is Cauchy in \(L^\infty\) on each compact \(\eta\)-slab as \(s\to\infty\), with a uniform rate. Its limit is a Lipschitz field \(F(\eta,\theta)\).

## 4. Log-periodicity and the far-field expansion

The identity-isometry period gives
\[
Y(s+P,\eta,\theta)
=Y\!\left(s,\eta+\frac P2,\theta\right).
\]
Letting \(s\to\infty\) yields
\[
F(\eta,\theta)=F(\eta+P/2,\theta).
\]

Now fix \(s\in[0,P]\) and large \(\rho\). Write
\[
\eta=\rho-\frac s2=\eta_0+\frac{nP}{2},
\qquad 0\leq\eta_0<P/2.
\]
Repeated use of the period relation gives
\[
Y(s,\eta,\theta)=Y(s+nP,\eta_0,\theta).
\]
The characteristic convergence estimate on the fixed compact slab
\([0,P/2]\times\mathbb S^2\) gives
\[
Y(s+nP,\eta_0,\theta)
=F(\eta_0,\theta)+O(e^{-(s+nP)/5}).
\]
Since
\[
s+nP=2\rho-2\eta_0,
\]
and \(\eta_0\) remains bounded, the error is \(O(e^{-2\rho/5})\), uniformly in \(s,\theta\). By the \(P/2\)-periodicity of \(F\),
\[
Z(s,\rho,\theta)
=F(\rho-s/2,\theta)+O(e^{-2\rho/5}).
\]
Multiplying by \(r^{-1}=e^{-\rho}\) proves
\[
W(s,r\theta)
=r^{-1}F(\log r-s/2,\theta)+O(r^{-7/5}).
\]

## 5. Divergence constraint and identification of the trace

Write \(F=F_r\theta+F_T\), with \(F_T\cdot\theta=0\). For \(W=r^{-1}Z\), the divergence equation in spherical coordinates is
\[
\partial_\rho Z_r+Z_r+\operatorname{div}_{\mathbb S^2}Z_T=0.
\]
The uniform far-field convergence, together with the uniform \(W^{1,\infty}\) bounds (hence weak-* convergence of first derivatives), allows passage to the limit in distributions, giving
\[
\partial_\eta F_r+F_r+\operatorname{div}_{\mathbb S^2}F_T=0.
\]

The shell trace is
\[
\bar S(R)
=\frac1P\int_0^P\int_{\mathbb S^2}
|Z(s,\log R,\theta)|^2\,d\theta\,ds.
\]
The far-field expansion and boundedness of \(F,Z\) imply
\[
\bar S(R)
=\frac1P\int_0^P\int_{\mathbb S^2}
\left|F\!\left(\log R-\frac s2,\theta\right)\right|^2
\,d\theta\,ds+O(R^{-2/5}).
\]
Because \(F\) is \(P/2\)-periodic, the leading integral is independent of \(R\):
\[
\frac1P\int_0^P f(\log R-s/2)\,ds
=\frac2P\int_0^{P/2}f(\eta)\,d\eta,
\]
where \(f(\eta)=\int_{\mathbb S^2}|F(\eta,\theta)|^2d\theta\).

Therefore the limit of \(\bar S(R)\) is
\[
L_F=\frac2P\int_0^{P/2}\int_{\mathbb S^2}|F|^2\,d\theta\,d\eta.
\]
The every-sphere shell law gives the same limit \(L\), so \(L=L_F\). The zero-trace exclusion theorem proves \(L>0\), hence \(F\not\equiv0\).

## 6. Scope and limitations

- This derivation is for the identity-isometry DSS branch. The orthogonal relative-return case is treated separately in DSS_RELATIVE_ORTHOGONAL_HMINUS1_LOG_RADIUS_TAIL_20261205_GPT62.md, where the slab bounds are stated explicitly as hypotheses.
- The \(O(r^{-7/5})\) remainder is a robust interpolation rate, not an optimal asymptotic expansion.
- The result identifies the leading far-field structure and its positive trace; it does not construct the profile or verify the numerical blow-up certificate.
