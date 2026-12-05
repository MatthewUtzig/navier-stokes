# Weak-DSS enstrophy identity from the weak profile predicate

**Date:** 2026-12-05
**Status:** Analytic derivation for independent review; not yet Lean-formalized.
**Target:** The predicate \`WeakPeriodicSimilarityProfileExists\` in \`lean/Challenge.lean\`.

## Main statement

Let \((W,G,H,P,R,C)\) witness the weak periodic similarity-profile predicate. Set
\[
\Omega=\nabla\times W,\qquad S=\tfrac12(G+G^{T}),
\]
and define
\[
A=P^{-1}\int_0^P\|\nabla\Omega(s)\|_2^2\,ds,\qquad
B=P^{-1}\int_0^P\|\Omega(s)\|_2^2\,ds.
\]
Then the weak profile equation and its stated regularity imply
\[
\boxed{\frac1P\int_0^P\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy\,ds
=A+\frac14 B.}
\]
In particular, the enstrophy identity used in the weak-DSS strain-excess estimate is not an independent profile hypothesis: it follows from the displayed weak predicate, provided the local energy testing and cutoff passage below are accepted.

The claim is conditional on existence of a witness to the weak predicate. It does not assert that such a witness exists.

## 1. Regularity and integrability ledger

The predicate gives \(G\in L^\infty_sL^2_y\) and \(H=\nabla G\in L^2_sL^2_y\) on one period. Hence \(G\in L^2_sH^1_y\), and Sobolev gives \(G\in L^2_sL^6_y\). Since \(\Omega\) is a linear combination of entries of \(G\), and \(\nabla\Omega\) is controlled by \(H\), the same bounds hold for \(\Omega\):
\[
G,\Omega\in L^\infty_sL^2_y\cap L^2_sH^1_y.
\]
Interpolation yields
\[
\|G\|_{L^4_sL^3_y}^4
\leq \|G\|_{L^\infty_sL^2_y}^2
       \|G\|_{L^2_sL^6_y}^2,
\]
and the same estimate for \(\Omega\). Thus \(G,\Omega\in L^4_sL^3_y\).

A second interpolation, with spatial exponent \(12/5\), gives
\[
\|\Omega\|_{L^8_sL^{12/5}_y}^8
\leq \|\Omega\|_{L^\infty_sL^2_y}^6
       \|\Omega\|_{L^2_sL^6_y}^2.
\]
Consequently, on the finite period interval,
\[
\int_0^P\int |G|\,|\Omega|^2<\infty,\qquad
\int_0^P\int |W|\,|\Omega|^2<\infty.
\]
For the first integral use \(G,\Omega\in L^4_sL^3_y\); for the second use \(W\in L^\infty_sL^6_y\) and \(\Omega\in L^8_sL^{12/5}_y\). Also \(\Omega,\nabla\Omega\in L^2((0,P)\times\mathbb R^3)\). The nonlinear transport pairing is also integrable:
\[
\int_0^P\int |W|\,|\nabla\Omega|\,|\Omega|
\leq P^{1/4}\|W\|_{L^\infty_sL^6_y}
\|\nabla\Omega\|_{L^2_{s,y}}\|\Omega\|_{L^4_sL^3_y}<\infty.
\]

These are the integrability facts needed for the stretching term and all cutoff errors.

## 2. Distributional vorticity equation

The weak similarity identity is tested against smooth compactly supported divergence-free vector fields. Integrating its spatial terms by parts shows that the distribution
\[
F=\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W
 +(W\cdot\nabla)W-\Delta W
\]
annihilates every such test field. Taking a test field of the form \(\operatorname{curl}\Psi\), with \(\Psi\) smooth and compactly supported in space-time, gives \(\operatorname{curl}F=0\) distributionally.

The coefficient \(\tfrac12W\) in \(F\) is important: the weak-form term
\(-W\cdot\phi-\tfrac12W\cdot(D\phi\,y)\), after integration by parts and using \(\operatorname{div}W=0\), becomes
\(\tfrac12W\cdot\phi+\tfrac12(y\cdot\nabla W)\cdot\phi\).

Using
\[
\operatorname{curl}(y\cdot\nabla W)=\Omega+y\cdot\nabla\Omega,
\qquad
\operatorname{curl}((W\cdot\nabla)W)
 =W\cdot\nabla\Omega-\Omega\cdot\nabla W,
\]
the vorticity equation is
\[
\partial_s\Omega+\Omega+\tfrac12 y\cdot\nabla\Omega
 +W\cdot\nabla\Omega-(\Omega\cdot\nabla)W
 =\Delta\Omega. \tag{1}
\]
The weak spatial regularity \(W\in L^2_sH^2_{\rm loc}\) (from \(G\in L^\infty_sL^2_y\) and \(H\in L^2_sL^2_y\)) is sufficient for these product identities by local approximation.

## 3. Justification of the localized enstrophy test

Fix a bounded ball \(K\). Equation (1) gives
\(\partial_s\Omega\in L^2(0,P;H^{-1}(K))\). Indeed:
- \(\Delta\Omega\in L^2H^{-1}(K)\);
- \(y\cdot\nabla\Omega=\operatorname{div}(y\otimes\Omega)-3\Omega\) is locally in \(L^2H^{-1}\);
- \(W\cdot\nabla\Omega=\operatorname{div}(W\otimes\Omega)\), with \(W\Omega\in L^4_sL^2_y\subset L^2_sL^2_y\);
- \((\Omega\cdot\nabla)W\) is a contraction of \(G\) and \(\Omega\), in \(L^2_sL^{3/2}_y\), which embeds into \(L^2_sH^{-1}(K)\).

Also \(\Omega\in L^2_sH^1(K)\cap L^\infty_sL^2(K)\). For each cutoff, \(v_R=\chi_R\Omega\) lies in \(L^2_sH^1_0(K)\) and \(\partial_s v_R=\chi_R\partial_s\Omega\in L^2_sH^{-1}(K)\). The local Hilbert-triple chain rule gives \(v_R\in C([0,P];L^2(K))\) and justifies the time derivative of \(\frac12\int\chi_R^2|\Omega|^2\), hence testing (1) with \(\eta_R\Omega\).

## 4. Cutoff identity and removal of the cutoff

Choose a radial cutoff \(\chi_R\), equal to one on \(B_R\), zero outside \(B_{2R}\), with \(|\nabla\chi_R|\leq C/R\), and put \(\eta_R=\chi_R^2\). Pair (1) with \(\eta_R\Omega\), integrate by parts in space, and use \(\operatorname{div}W=0\). This gives, for almost every \(s\),
\[
\begin{aligned}
\frac12\frac{d}{ds}\int\eta_R|\Omega|^2
+\frac14\int\eta_R|\Omega|^2
+\int\eta_R|\nabla\Omega|^2
={}&\int\eta_R\,\Omega\cdot S\Omega\\
&+\frac14\int(y\cdot\nabla\eta_R)|\Omega|^2\\
&+\frac12\int(W\cdot\nabla\eta_R)|\Omega|^2\\
&-\int\Omega\cdot((\nabla\Omega)\nabla\eta_R).
\end{aligned} \tag{2}
\]
The coefficient \(1/4\) is the similarity-dilation contribution: curling the velocity dilation gives \(\Omega+\tfrac12y\cdot\nabla\Omega\); integrating the latter against \(\Omega\) contributes \(-3B/4\), leaving \(B/4\).

Integrate (2) over one period. Taking weak curls in the DSS relation gives
\[
\Omega(s+P,\cdot)=\det(R)\,R\Omega(s,R^{-1}\cdot)
\]
as an \(L^2\)-valued identity for almost every \(s\). For each radial cutoff, the local Hilbert-triple chain rule gives continuity of \(\chi_R\Omega\) in \(L^2\) on a ball containing its support. The orthogonal action preserves that ball and its \(L^2\) norm, so the almost-everywhere covariance extends by continuity to the representatives at \(s=0\) and \(s=P\). Thus the endpoint enstrophy terms in (2) cancel.

All three cutoff errors vanish as \(R\to\infty\):
\[
\left|\int_0^P\int(y\cdot\nabla\eta_R)|\Omega|^2\right|
\leq C\int_0^P\int_{R\leq|y|\leq2R}|\Omega|^2\longrightarrow0,
\]
\[
\left|\int_0^P\int(W\cdot\nabla\eta_R)|\Omega|^2\right|
\leq \frac CR\int_0^P\int|W|\,|\Omega|^2\longrightarrow0,
\]
and
\[
\left|\int_0^P\int\Omega\cdot((\nabla\Omega)\nabla\eta_R)\right|
\leq\frac CR\|\Omega\|_{L^2_{s,y}}\|\nabla\Omega\|_{L^2_{s,y}}
\longrightarrow0.
\]
The integrability ledger in Section 1 justifies these limits and dominated convergence for the principal terms. Letting \(R\to\infty\) in (2) proves the stated identity.

## 5. Consequence for the weak-DSS strain-excess bound

The identity now follows from the weak profile predicate rather than being an extra assumption. Therefore, for any such nonzero weak profile, the already merged weighted Cauchy--Schwarz argument yields
\[
\frac1P\int_0^P\int
(\lambda_{\max}(S)-\tfrac14)_+^2|\Omega|^2
\geq \frac{A^2}{B},
\]
where \(A,B>0\). Positivity follows because a divergence-free, curl-free \(L^6(\mathbb R^3)\) vector field is harmonic and hence zero; if \(A=0\), then \(\Omega\) is spatially constant and \(L^2\), so it is zero as well.

This strengthens the interpretation of PR #631: its enstrophy identity hypothesis is discharged by the weak predicate, subject to the analytic justification above. The scaling obstruction from PR #621 still applies to finite upper bounds on higher strain moments; no finite \(M_2\) upper bound follows from the listed norms alone.

## 6. Proof boundary and formalization tasks

This is an analytic proof note, not a Lean theorem or a verified blow-up certificate. The formalization still needs:
1. the Sobolev/interpolation ledger for \(G\) and \(\Omega\);
2. distributional passage from the divergence-free weak velocity equation to (1);
3. the local \(L^2H^1\)--\(L^2H^{-1}\) chain rule;
4. the three cutoff limits and DSS endpoint covariance.

No nonzero weak profile is constructed, no weak-to-smooth upgrade is supplied, and no finite-time blow-up theorem is proved.

## 7. Explicit finite-period Hölder correction

For \(g(s)=\|G(s)\|_3\) and \(h(s)=\|\Omega(s)\|_3\), the mixed-norm ledger gives \(g,h\in L^4(0,P)\). Therefore
\[
\int_0^P g(s)h(s)^2\,ds
\leq P^{1/4}\|g\|_{L^4(0,P)}\|h\|_{L^4(0,P)}^2<\infty.
\]
Equivalently, the product is first in \(L^{4/3}(0,P)\), and the finite-period embedding \(L^{4/3}(0,P)\subset L^1(0,P)\) supplies the last step. Thus the objection that three \(L^4_s\) factors give only \(L^{4/3}_s\) does not prevent spacetime \(L^1\) integrability when \(P<\infty\). This corrects the time-integrability assertion in the open audit PR #654; it does not remove the separate need to justify the weak vorticity equation, local chain rule, and cutoff limit.

For the transport cutoff term, the stronger interpolation in Section 1 gives
\[
\int_0^P\int |W|\,|\Omega|^2
\leq P^{3/4}\|W\|_{L^\infty_sL^6_y}
          \|\Omega\|_{L^8_sL^{12/5}_y}^2<\infty.
\]
