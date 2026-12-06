# DSS profile vorticity-tail tightness from the projection-independent Hilbert bridge

**Date:** 2026-12-06
**Status:** Conditional analytic lemma. This is not a profile-existence theorem and not a Navier–Stokes blow-up proof.

## 1. Purpose

There are two routes to uniform-in-phase spatial tails for a DSS profile: a qualitative compact-image argument using the profile's continuity in \(\dot H^1\), and an optional quantitative Hilbert-scale bridge using \(H^1/H^{-1}\) derivative bounds. The compact-image route is the minimal one and is directly supported by the functional framework in Theorem 7.1 and Lemma 7.4 of Alpöge–Buckmaster. The quantitative route below is stronger but requires additional tail/derivative hypotheses; it is not inferred from Theorem 7.1 alone.

The dilation term must not be silently dropped. The physical-time vorticity estimate alone is not the profile estimate.

## 2. Profile equation and hypotheses

Let \(W=W(s,y)\), \(q=q(s,y)\) be a smooth divergence-free profile on \(s\in[0,P]\), \(y\in\mathbb R^3\), satisfying
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W+\mathcal L W+\nabla q=0,
\qquad \nabla\cdot W=0,
\qquad
\mathcal L=\tfrac12(y\cdot\nabla+1).
\]

Assume the hypotheses and conclusions of the preceding general solenoidal-tail cutoff lemma
\[
\texttt{DSS\_GENERAL\_SOLENOIDAL\_TAIL\_LAPLACIAN\_L2.md}.
\]
In particular, use its uniform-in-\(s\) bounds
\[
\nabla W,\ \Delta W,\ \mathcal L W\in L^2(\mathbb R^3),
\qquad
W,\ \nabla W\in L^\infty(\mathbb R^3).
\]
These bounds are not inferred from the leading \(r^{-1}\) asymptotic alone.

The relevant tail mechanism is \(W=W_0+V\), where \(W_0\) is a smooth divergence-free cutoff of the stationary homogeneous leading field \(a(y)=r^{-1}A(\theta)\), and
\[
|V|+r|\nabla V|\lesssim r^{-1-\delta},
\qquad \delta>\tfrac12.
\]
For a degree \(-1\) field, \(\mathcal L a=0\). Thus \(\mathcal L W_0\) is supported in the cutoff transition annulus. The remainder satisfies \(\mathcal L V=O(r^{-1-\delta})\), which is in \(L^2(\mathbb R^3)\) exactly when \(\delta>\tfrac12\). This is the reason the preceding cutoff lemma supplies \(\mathcal L W\in L^2\).

## 3. Vorticity equation, including dilation

Set \(\Omega=\nabla\times W\). Taking curl of the profile equation and using \(\nabla\cdot W=0\) gives
\[
\partial_s\Omega-\nu\Delta\Omega
 +(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W
 +\nabla\times(\mathcal L W)=0.
\]
The dilation term is
\[
\nabla\times(\mathcal L W)
=\tfrac12(y\cdot\nabla+2)\Omega.
\]
It is present. For this estimate, control it as the curl of the vector field \(\mathcal L W\), not by pretending the similarity equation is the physical-time vorticity equation:
\[
\|\nabla\times(\mathcal L W)\|_{H^{-1}}
\lesssim \|\mathcal L W\|_{L^2}.
\]
Indeed, for \(\varphi\in H^1\), duality gives
\[
|\langle\nabla\times F,\varphi\rangle|
=|\langle F,\nabla\times\varphi\rangle|
\lesssim \|F\|_2\|\varphi\|_{H^1}.
\]
The \(L^2\) control of \(\mathcal L W\) is precisely what the homogeneous-tail cutoff supplies.

## 4. Uniform Hilbert-triple bounds

Use the pivot Gelfand triple
\[
H^1(\mathbb R^3)\hookrightarrow L^2(\mathbb R^3)
\hookrightarrow H^{-1}(\mathbb R^3).
\]
The tail lemma gives \(\Omega\in L^\infty_s H^1_y\): first
\[
\|\Omega\|_2\lesssim\|\nabla W\|_2,
\]
and then the standard Riesz-transform/elliptic estimate for these smooth decaying fields gives
\[
\|\nabla\Omega\|_2\lesssim\|\Delta W\|_2.
\]
Consequently there is a finite \(K\) with
\[
\sup_{s\in[0,P]}\|\Omega(s)\|_{H^1}\le K.
\]

The four terms in the vorticity equation obey
\[
\begin{aligned}
\|\Delta\Omega\|_{H^{-1}}&\lesssim\|\nabla\Omega\|_2,\\
\|(W\cdot\nabla)\Omega\|_{H^{-1}}
&=\|\nabla\cdot(W\otimes\Omega)\|_{H^{-1}}
 \lesssim\|W\|_\infty\|\Omega\|_2,\\
\|(\Omega\cdot\nabla)W\|_{H^{-1}}
&\lesssim\|\Omega\|_2\|\nabla W\|_\infty,\\
\|\nabla\times(\mathcal L W)\|_{H^{-1}}
&\lesssim\|\mathcal L W\|_2.
\end{aligned}
\]
All right-hand sides are uniformly bounded on the period. Hence there is a finite \(M\) such that
\[
\|\partial_s\Omega\|_{L^\infty(0,P;H^{-1})}\le M.
\]

This estimate explicitly accounts for the similarity dilation. It does not require the generally stronger weighted moment \(y\Omega\in L^2\).

## 5. Integrated tails and the Hilbert bridge

For \(R>0\), let \(Q_R f=\mathbf 1_{\{|y|>R\}}f\), a linear contraction on \(H=L^2(\mathbb R^3;\mathbb R^3)\). Since \(\Omega\in L^\infty_sL^2_y\),
\[
E_R=\int_0^P\|Q_R\Omega(s)\|_2^2\,ds
=\int_0^P\int_{|y|>R}|\Omega(s,y)|^2\,dy\,ds
\longrightarrow0
\]
by dominated convergence.

Apply the projection-independent Hilbert-tail bridge in
\[
\texttt{DSS\_PROJECTION\_INDEPENDENT\_HILBERT\_TAIL\_BRIDGE\_20261206.md}
\]
with \(G=\Omega\), \(V=H^1\), \(H=L^2\), \(V'=H^{-1}\), and \(Q_R\) as above. Its hypotheses are now verified: the uniform \(H^1\) bound is \(K\), the time-derivative bound is \(M\), and \(E_R\to0\). Therefore
\[
\boxed{\quad
\sup_{s\in[0,P]}\int_{|y|>R}|\Omega(s,y)|^2\,dy
\longrightarrow0\quad(R\to\infty).
\quad}
\]

If the DSS recurrence is relative periodicity under an orthogonal map \(O\), then \(\Omega(s+P,y)=\det(O)\,O\Omega(s,O^{-1}y)\). Radial tail norms are invariant under this transformation, so the same bound extends from one period to all \(s\).

## 6. What this does and does not establish

**Established conditionally:** uniform-in-phase spatial \(L^2\)-tightness of profile vorticity, provided the preceding solenoidal-tail hypotheses hold. This can justify radial truncation limits in arguments that require no vorticity mass to escape to spatial infinity.

**Not established:** existence of a DSS profile; the Alpöge–Buckmaster certificate; a bound on the velocity's critical \(L^3\) tail; pressure-tail control; or finite-time blow-up. In particular, \(L^2\)-tightness of vorticity is not a substitute for a critical velocity estimate.

The key bookkeeping point is that the similarity dilation contributes \(\nabla\times(\mathcal L W)\). The estimate closes because \(\mathcal L W\in L^2\) follows from the degree-\(-1\) leading-tail cancellation and the \(\delta>\tfrac12\) remainder. Omitting this term would leave a gap.

## 7. Next verification obligation

Compare every tail and derivative hypothesis used here with the exact hypotheses and decay statements in the Alpöge–Buckmaster profile construction. Record any missing derivative, uniformity, or relative-periodicity assumption explicitly; do not promote this conditional corollary to an unconditional theorem until that comparison is complete.


## 8. Direct compact-image route for the Alpöge–Buckmaster profile

The qualitative tail conclusion does not require the stronger hypotheses in Sections 2–5.

### Compact-image lemma

Let \(H\) be a Hilbert space, \(K\subset H\) compact, and \(Q_R:H\to H\) linear contractions such that \(Q_R f\to0\) in \(H\) for every fixed \(f\in H\). Then
\[
\sup_{f\in K}\|Q_R f\|_H\longrightarrow0.
\]
Proof: given \(\varepsilon>0\), choose a finite \(\varepsilon/2\)-net \(f_1,\ldots,f_N\) for \(K\). Strong convergence gives an \(R_0\) such that \(\|Q_Rf_j\|_H<\varepsilon/2\) for every \(j\) and \(R\ge R_0\). For any \(f\in K\), choose \(j\) with \(\|f-f_j\|_H<\varepsilon/2\). Contractivity gives
\[
\|Q_Rf\|_H\le\|Q_R(f-f_j)\|_H+\|Q_Rf_j\|_H<\varepsilon.
\]
For \(H=L^2(\mathbb R^3)\) and \(Q_R=\mathbf1_{\{|y|>R\}}\), strong convergence follows from dominated convergence.

### Application to the certified profile

In the paper's notation, \(X=\dot H^1_{\mathrm{div}}(\mathbb R^3)\), with norm equivalent to \(\|\nabla v\|_2\). Lemma 7.4 states that every \(v\in\mathcal D_S\), with the prescribed representative, is continuous as a map \(\mathbb R\to X\). Theorem 7.1 constructs
\[
W(s)=\bar W_\alpha^2(s)+v(s),\qquad v\in\mathcal D_S.
\]
The explicit approximate profile \(\bar W_\alpha^2\) is smooth and periodic and has \(\nabla\bar W_\alpha^2\in L^2\) (its \(r^{-1}\) velocity tail has \(r^{-2}\) gradient). Thus \(W\in C([0,S];X)\). The bounded linear maps
\[
W\mapsto\nabla W:X\to L^2(\mathbb R^3;\mathbb R^{3\times3}),
\qquad
W\mapsto\Omega=\nabla\times W:X\to L^2(\mathbb R^3;\mathbb R^3)
\]
show that both \(s\mapsto\nabla W(s)\) and \(s\mapsto\Omega(s)\) have compact images in their respective \(L^2\) spaces.

Applying the compact-image lemma to the spatial tail projections gives
\[
\boxed{\quad
\sup_{s\in[0,S]}\int_{|y|>R}
\bigl(|\nabla W(s,y)|^2+|\Omega(s,y)|^2\bigr)\,dy
\longrightarrow0.
\quad}
\]
This is a direct consequence of the functional regularity of the profile in Theorem 7.1/Lemma 7.4; it does not require \(\Delta W=O(r^{-3})\), \(\mathcal L W\in L^2\), or a uniform \(H^{-1}\) bound on \(\partial_s\Omega\). Relative DSS recurrence under an orthogonal map extends the radial-tail statement from one period to all phases.

### Nonlinear tail consequences

The profile theorem also gives the uniform velocity decay \(|W(s,y)|\le C(1+|y|)^{-1}\). Hence
\[
\sup_s\|\mathbf1_{\{|y|>R\}}\,W\otimes\Omega\|_2
\le \frac{C}{1+R}\sup_s\|\Omega(s)\|_2
\longrightarrow0.
\]
Moreover, Cauchy–Schwarz and the two uniform \(L^2\)-tail bounds give
\[
\sup_s\int_{|y|>R}|\Omega(s,y)|\,|\nabla W(s,y)|\,dy
\longrightarrow0.
\]
Thus the vorticity transport flux is uniformly tight in \(L^2\), and the vorticity-stretching density is uniformly tight in \(L^1\). These statements can justify spatial truncation limits for these terms in profile identities.

### Scope and audit boundary

This compactness argument is qualitative: it supplies no explicit rate in \(R\), no pointwise derivative decay, no critical velocity \(L^3\) bound, and no new blow-up theorem. It relies on the precise \(\mathcal D_S\to C(\mathbb R;X)\) representative in Lemma 7.4 and on \(\bar W_\alpha^2\in C([0,S];X)\); those two facts must remain explicit in any formalized use.

The quantitative \(H^1/H^{-1}\) argument in Sections 2–5 is a separate stronger route. Its tail hypotheses must not be attributed to Theorem 7.1 unless each is independently derived from the certificate and regularity upgrade.
