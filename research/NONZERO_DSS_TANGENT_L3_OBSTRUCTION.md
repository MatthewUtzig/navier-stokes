# Nonzero DSS blow-down tangents force strong-\(L^3\) endpoint failure

**Date:** 2026-12-05
**Status:** rigorous conditional consequence of the weak blow-down compactness theorem; not a profile-existence or blow-up theorem.
**Depends on:** DSS_VORTICITY_WEAK_BLOWDOWN_LIMIT.md and the profile-to-solution transfer estimate used in LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md.

## 1. Question and result

The weak blow-down theorem gives subsequential limits of the rescaled velocity
\[
A_n(s,\sigma,\theta)
=e^{\tau_n+\sigma}W(s,e^{\tau_n+\sigma}\theta),
\qquad \tau_n\to\infty,
\]
but it does not show that a tangent is nonzero. The existing endpoint lemma assumes a fixed similarity phase whose profile is not in strong \(L^3\).

The result below closes the implication between these two statements:

> **A nonzero weak-* velocity blow-down tangent already forces**
> \[
> \operatorname*{ess\,sup}_{s\in I}
> \|W(s)\|_{L^3(\mathbb R^3)}=\infty
> \]
> on some finite similarity-time interval \(I\).

No pointwise lower bound \(c/r\) on a cone, uniform angular limit, or strong convergence of \(A_n\) is needed. The proof uses weak lower semicontinuity of the \(L^3\) norm and disjoint logarithmic annuli.

This is useful only after a nonzero tangent has been established from the actual profile or its certificate.

## 2. Hypotheses

Assume \(W(s,y)\) is smooth on \(\mathbb R_s\times\{|y|\ge R_0\}\) and
\[
|W(s,y)|\le C|y|^{-1}
\]
uniformly in \(s\) for \(|y|\ge R_0\).

Let \(\tau_n\to+\infty\) and define
\[
A_n(s,\sigma,\theta)
=e^{\tau_n+\sigma}
W(s,e^{\tau_n+\sigma}\theta).
\]
Assume, after passage to a subsequence,
\[
A_n\rightharpoonup^\ast A_\infty
\quad\text{locally in }L^\infty(
\mathbb R_s\times\mathbb R_\sigma\times\mathbb S^2).
\tag{1}
\]
The uniform velocity tail gives the local \(L^\infty\) bound needed for this compactness. The additional hypothesis for the theorem is
\[
A_\infty\not\equiv0
\quad\text{as an }L^\infty_{\rm loc}\text{ equivalence class}.
\tag{2}
\]

## 3. Nonzero tangent implies divergent profile \(L^3\) mass

**Theorem.** Under (1)–(2), there is a bounded interval \(I\subset\mathbb R_s\), a bounded interval \(J\subset\mathbb R_\sigma\), and a constant \(c>0\) such that
\[
\boxed{
\operatorname*{ess\,sup}_{s\in I}
\|W(s)\|_{L^3(\mathbb R^3)}=\infty.
}
\tag{3}
\]

**Proof.**

Since \(A_\infty\) is a nonzero locally bounded equivalence class, choose bounded intervals \(I,J\), with \(|I|,|J|>0\), such that
\[
m:=\int_I\int_J\int_{\mathbb S^2}
|A_\infty(s,\sigma,\theta)|^3
\,d\theta\,d\sigma\,ds>0.
\tag{4}
\]

On the finite-measure cylinder \(K=I\times J\times\mathbb S^2\), weak-* convergence in \(L^\infty(K)\) implies weak convergence in \(L^3(K)\): every \(L^{3/2}(K)\) test function belongs to \(L^1(K)\). Weak lower semicontinuity therefore gives
\[
\liminf_{n\to\infty}
\int_K|A_n|^3\ge m.
\]
After discarding finitely many indices,
\[
\int_K|A_n|^3\ge m/2.
\tag{5}
\]

For \(r=e^{\tau_n+\sigma}\), the polar-coordinate Jacobian is
\[
dy=r^2\,dr\,d\theta=r^3\,d\sigma\,d\theta.
\]
Since \(A_n=rW(s,r\theta)\), the scale factors cancel exactly:
\[
\begin{aligned}
&\int_I\int_{\{e^{\tau_n+\inf J}<|y|<
e^{\tau_n+\sup J}\}}|W(s,y)|^3\,dy\,ds\\
&\hspace{25mm}=
\int_I\int_J\int_{\mathbb S^2}|A_n(s,\sigma,\theta)|^3
\,d\theta\,d\sigma\,ds
\ge m/2.
\end{aligned}
\tag{6}
\]

Because \(\tau_n\to\infty\), extract a further subsequence \(\tau_{n_k}\) whose translated intervals \(\tau_{n_k}+J\) are pairwise disjoint. The corresponding physical annuli are disjoint. Summing (6) yields
\[
\int_I\int_{\mathbb R^3}|W(s,y)|^3\,dy\,ds
\ge\sum_{k=1}^\infty m/2=\infty.
\tag{7}
\]
Tonelli's theorem identifies the left side with
\(\int_I\|W(s)\|_3^3\,ds\). Since \(I\) has finite measure, this forces the essential supremum in (3) to be infinite. \(\square\)

### What is and is not proved

- A nonzero tangent yields unbounded strong-\(L^3\) profile norm in similarity time.
- The conclusion does **not** say that every phase has infinite \(L^3\) norm.
- It does not require a pointwise \(r^{-1}\) lower tail or strong convergence of the blow-down sequence.
- It does not show that a tangent is nonzero.
- It does not validate the numerical profile certificate.

## 4. DSS recurrence

If in addition
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in O(3),
\]
then rotation/reflection invariance of centered balls and Lebesgue measure gives
\[
\|W(s+S)\|_{L^3(B_R)}=\|W(s)\|_{L^3(B_R)}
\]
for every finite \(R\), and likewise for the global norm when defined. Thus the phase sets witnessing arbitrarily large profile \(L^3\) norm recur every period.

## 5. Consequence for the stable physical solution

This is a conditional transfer corollary. After the harmless normalization \(T=1\), suppose the profile-to-solution stability theorem supplies a rescaled physical field \(V(s,y)\) with
\[
u(t,x)=\tau^{-1/2}V(s,x/\sqrt{\tau}),
\qquad \tau=T-t=e^{-s},
\]
and
\[
\|V(s)-W(s)\|_{L^6(\mathbb R^3)}
\le C e^{-\kappa s}
\tag{8}
\]
for all sufficiently large \(s\), with \(\kappa>0\). Assume also the local \(L^3\) norms of \(W(s)\) are continuous in \(s\), as follows from smoothness on bounded spatial sets.

By (3), for every \(M>0\) the set of phases in \(I\) with
\(\|W(s)\|_3>4M\) has positive measure. Since
\[
\{s:\|W(s)\|_3>4M\}
=\bigcup_{R\in\mathbb N}
\{s:\|W(s)\|_{L^3(B_R)}>4M\},
\]
some finite \(R=R_M\) has a positive-measure set of phases with local norm \(>4M\). Continuity gives a phase interval on which the local norm remains \(>3M\).

DSS recurrence repeats this interval at arbitrarily large \(s+nS\). Choose \(n\) large enough that
\[
|B_{R_M}|^{1/6}C e^{-\kappa(s+nS)}
\le M
\]
throughout the repeated interval. Hölder and (8) then give
\[
\|V(s+nS)\|_{L^3(B_{R_M})}\ge2M.
\]
The \(L^3\) norm is invariant under the Navier–Stokes similarity scaling, so
\[
\|u(t)\|_{L^3(B_{R_M}\sqrt{T-t})}\ge2M
\]
on a physical-time interval of positive measure. Since \(M\) is arbitrary,
\[
\boxed{
\operatorname*{ess\,sup}_{t<T}
\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
}
\tag{9}
\]

This is consistent with the Escauriaza–Seregin–Šverák endpoint criterion: a genuine blow-up solution cannot remain bounded in \(L^\infty_tL^3_x\). The corollary is conditional on the transfer estimate (8); it is not an independent blow-up proof.

## 6. Relation to the fixed-phase endpoint lemma

The existing LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md starts from one fixed phase \(s_0\) with unbounded local \(L^3\) profile norms as \(R\to\infty\). The theorem here supplies a different sufficient input: a nonzero weak-* blow-down tangent. It yields essential unboundedness over a phase interval, and the transfer argument uses phase intervals that may depend on the requested lower bound \(M\).

This removes the need to assume a preselected phase with a pointwise cone lower tail, but it does not remove the need to certify a nonzero tangent.

## 7. Certificate-facing next obligation

The decisive missing premise is (2). To use this result for the Alpöge–Buckmaster candidate, obtain from the actual profile construction/certificate a quantitative lower bound on at least one rescaled annular \(L^3\) mass:
\[
\liminf_{n\to\infty}
\int_I\int_J\int_{\mathbb S^2}|A_n|^3
\,d\theta\,d\sigma\,ds>0.
\]
Such a bound directly implies a nonzero tangent along a subsequence (or can be used directly in the disjoint-annulus proof). An upper bound \(|W|\lesssim r^{-1}\) is insufficient.

The verifier should expose this lower-mass observable separately from upper-tail enclosures. It must be outward-rounded and tied to the exact certificate inputs; a numerical plot or floating-point fit is not a proof.

## 8. Reproduction

Run:

~~~sh
python3 research/check_nonzero_dss_tangent_l3_obstruction.py
~~~

The companion script checks the critical \(r^{-1}\) scaling, scale-invariant annular \(L^3\) mass, and growth under disjoint logarithmic annuli. It is a manufactured scaling regression; the weak lower-semicontinuity and Tonelli steps are analytic and are not proved by the script.
