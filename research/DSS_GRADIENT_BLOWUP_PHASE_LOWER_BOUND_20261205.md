# Phase-uniform versus subsequential gradient blow-up from a DSS profile

**Date:** 2026-12-05  
**Status:** exact conditional implication from similarity scaling and periodicity. This is a proof-audit lemma, not a profile-existence or blow-up theorem.

## 1. Physical gradient scaling

For \(\tau=T-t=e^{-s}\), \(y=x/\sqrt\tau\), and
\[
u(t,x)=\tau^{-1/2}W(s,y),
\]
we have in three dimensions
\[
\|\nabla_xu(t)\|_{L^2_x}
=\tau^{-1/4}G(s)
=e^{s/4}G(s),
\qquad G(s)=\|\nabla_yW(s)\|_{L^2_y}.
\]
If \(W\) is relative-periodic under a fixed orthogonal spatial map, then \(G(s+P)=G(s)\).

## 2. What periodicity and nonzero period mass actually imply

Assume \(G\) is continuous, nonnegative, and \(P\)-periodic, with
\[
\int_0^P G(s)^2\,ds>0.
\]
Then there is a phase \(s_*\in[0,P)\) with \(G(s_*)>0\). Periodicity gives
\[
\|\nabla u(t_n)\|_2
=e^{(s_*+nP)/4}G(s_*)
\longrightarrow\infty,
\qquad t_n=T-e^{-(s_*+nP)}\uparrow T.
\]
Thus the physical gradient is unbounded along a sequence approaching \(T\). Continuity also gives a phase interval around \(s_*\) on which \(G\ge c>0\), so the same lower bound holds on repeated logarithmic-time intervals.

However, positive period mass does **not** imply a positive lower bound at every phase. For example,
\[
G(s)=\left|\sin\frac{2\pi s}{P}\right|
\]
is continuous, periodic and has positive period mass, but vanishes at every integer multiple of \(P\). Along the corresponding physical sequence, the scaled gradient is zero.

## 3. Exact condition for a two-sided all-phase rate

If, in addition,
\[
0<g_*:=\min_{s\in[0,P]}G(s)
\le \max_{s\in[0,P]}G(s)=:g^*<\infty,
\]
then for all sufficiently late times (indeed all represented times),
\[
g_*(T-t)^{-1/4}
\le \|\nabla u(t)\|_2
\le g^*(T-t)^{-1/4}.
\]
Continuity and compact-period periodicity give the upper bound automatically if \(G\) is finite and continuous. They do not give the strict positive minimum; that must be separately proved.

If only \(G\not\equiv0\), the valid conclusion is subsequential unboundedness and a repeated phase-window lower bound, not a full-time asymptotic equivalence.

## 4. Stability perturbations

The same lower bounds survive a profile-to-solution approximation in the gradient norm. Let \(U(s)\) be the similarity field of the physical solution and suppose
\[
\|\nabla_y(U(s)-W(s))\|_2\longrightarrow0\qquad(s\to\infty).
\]
At a phase \(s_*\) with \(G(s_*)=g_*>0\), relative periodicity gives \(G(s_*+nP)=g_*\). The reverse triangle inequality yields, for all sufficiently large \(n\),
\[
\|\nabla_yU(s_*+nP)\|_2\ge g_*/2,
\]
and hence the physical gradient diverges along the same sequence at least as \((g_*/2)e^{(s_*+nP)/4}\). If \(\inf_sG(s)>0\), the same convergence assumption gives the all-time lower envelope after sufficiently large similarity time.

The convergence must be in the actual \(\dot H^1\) norm used by the theorem, and must hold as \(s\to\infty\), not merely on a subsequence. If the theorem supplies weaker convergence, this perturbation step cannot be silently inferred.

## 5. Proof boundary and relevance

A profile-to-solution theorem claiming a two-sided rate \(\|\nabla u(t)\|_2\asymp(T-t)^{-1/4}\) must establish a uniform positive lower bound for the profile gradient norm, not merely that the profile is nonzero or has positive period-averaged gradient energy.

If the theorem only needs to prove failure of smooth continuation, a sequence with \(\|\nabla u(t_n)\|_2\to\infty\) may suffice, provided the continuation criterion and solution class are stated correctly.

This distinction is independent of whether a critical \(L^3\) profile tail transfers through the stability topology. It audits the precise conclusion obtained from the \(\dot H^1\) similarity scaling.

**Classification:** exact conditional phase-logic lemma. It does not establish that any proposed DSS profile satisfies the hypotheses.
