# Half-period rotation doubles the DSS critical-L3 shell density

**Date:** 2026-12-05
**Parent:** DSS_LOG_PERIODIC_FAR_FIELD_PROFILE_20261205.md (PR #515)
**Status:** Conditional quantitative corollary of the profile and stability theorems; not a certificate verification.

## 1. Main result

The Alpöge–Buckmaster candidate has an identity period \(S\) and an additional half-period rotational symmetry. The paper states that advancing self-similar time by \(S/2\) rotates the profile by \(\pi/19\) about the \(y_3\)-axis, and that the exact profile inherits this symmetry (paper, §1.1 and Remark 7.3).

Write \(Q=R_{\pi/19}\). The exact profile therefore satisfies
\[
W(s+S,y)=W(s,y),\qquad
W(s+S/2,y)=QW(s,Q^{-1}y).
\]

The identity-period far-field theorem in the parent note gives a nonzero Lipschitz field \(F\), with
\[
W(s,r\theta)
=r^{-1}F(\log r-s/2,\theta)+O(r^{-7/5})
\]
uniformly for \(s\in[0,S]\) and \(\theta\in\mathbb S^2\), under its stated smooth-tail and canonical-pressure hypotheses.

The extra half-period symmetry implies that \(F\) is not generally \(S/4\)-periodic as a vector field, but is twisted-periodic:
\[
\boxed{F(\eta+S/4,\theta)=Q^{-1}F(\eta,Q\theta).}
\]
Consequently its angular \(L^2\) mass
\[
f(\eta)=\int_{\mathbb S^2}|F(\eta,\theta)|^2\,d\theta
\]
is \(S/4\)-periodic. The radial patch sequence can therefore be spaced by \(S/4\), rather than the \(S/2\) spacing obtained from the identity period alone. This doubles the certified logarithmic shell density.

## 2. Twisted far-field relation

Set \(\eta=\log r-s/2\). Apply the half-period symmetry to the expansion:
\[
\begin{aligned}
rW(s+S/2,r\theta)
&=F(\eta-S/4,\theta)+O(r^{-2/5}),\\
rQW(s,rQ^{-1}\theta)
&=QF(\eta,Q^{-1}\theta)+O(r^{-2/5}).
\end{aligned}
\]
The remainders are uniform, and \(Q\) is orthogonal. Passing to \(r\to\infty\) gives
\[
F(\eta-S/4,\theta)=QF(\eta,Q^{-1}\theta).
\]
Equivalently,
\[
F(\eta+S/4,\theta)=Q^{-1}F(\eta,Q\theta).
\]
Taking squared magnitudes and integrating over the sphere, with the change of variables \(\vartheta=Q\theta\), proves
\[
f(\eta+S/4)=f(\eta).
\]

The parent note identifies the positive radial trace as
\[
L=\frac{2}{S}\int_0^{S/2}f(\eta)\,d\eta>0.
\]
Here \(L=L_{\rm av}\) is period-averaged; the period-integrated trace is \(L_{\rm int}=S L_{\rm av}\). Strict positivity is conditional on the zero-trace/ESS exclusion hypotheses in `DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md`.
Since \(f\) has period \(S/4\), this improves to
\[
\boxed{L=\frac{4}{S}\int_0^{S/4}f(\eta)\,d\eta.}
\]
In particular,
\[
\int_0^{S/4}\int_{\mathbb S^2}|F|^2\,d\theta\,d\eta=\frac{LS}{4}.
\]
## 3. A quantitative nonzero patch

The measure of \([0,S/4]\times\mathbb S^2\) is \(\pi S\). Therefore
\[
\|F\|_{L^\infty([0,S/4]\times\mathbb S^2)}^2
\geq \frac{L}{4\pi}.
\]
If an independently certified lower endpoint \(L_0>0\) is available, then \(\pi\leq22/7\) gives the rational witness bound
\[
\|F\|_\infty^2\geq \frac{7L_0}{88}.
\]
Choose a rational \(a_0>0\) strictly below the resulting lower bound and a point \((\eta_0,\theta_0)\) with \(|F(\eta_0,\theta_0)|\geq a_0\).

Let \(M\) be a Lipschitz constant for \(F\) in the product metric on log phase and \(\mathbb S^2\). For \(M>0\), choose rational \(\delta,\sigma\) such that
\[
0<\delta<S/8,\quad 0<\sigma\leq1,\quad
\delta^2+\sigma^2\leq\frac{a_0^2}{4M^2}.
\]
Then \(|F|\geq a_0/2\) on the product patch of log-radius half-width \(\delta\) and spherical-cap radius \(\sigma\) around \((\eta_0,\theta_0)\).

The twisted relation propagates this patch to
\[
\eta_j=\eta_0+jS/4,\qquad
\theta_j=Q^{-j}\theta_0,\qquad j\in\mathbb Z,
\]
with the same lower bound \(|F|\geq a_0/2\). Thus the angular cap rotates from shell to shell; it need not be fixed in physical angle.

The far-field remainder obeys
\[
r\,|W-r^{-1}F|\leq C_F r^{-2/5}.
\]
Choose \(R_0\geq1\) with
\[
R_0^2\geq (4C_F/a_0)^5.
\]
Then every patch shell with \(r\geq R_0\) satisfies \(|W(s,r\theta)|\geq a_0/(4r)\).

## 4. Shell mass and the factor-of-two improvement

For each \(j\), define the shell patch at phase \(s\) by
\[
\left|\log r-\frac{s}{2}-\eta_j\right|\leq\delta,
\qquad d_{\mathbb S^2}(\theta,\theta_j)\leq\sigma.
\]
The radial shells are disjoint because their log-centres are spaced by \(S/4\) and \(2\delta<S/4\).

Each complete shell contributes at least
\[
\begin{aligned}
m_0
&=\left(\frac{a_0}{4}\right)^3
\int_{e^{-\delta}}^{e^\delta}\frac{dr}{r}
\;2\pi(1-\cos\sigma)\\
&=\frac{\pi a_0^3}{16}\,\delta(1-\cos\sigma).
\end{aligned}
\]
The number of complete shells between \(R_0\) and \(R\) is
\[
N_s(R)=\frac{4}{S}\log(R/R_0)+O(1),
\]
uniformly in \(s\). Hence
\[
\boxed{
\int_{R_0<|y|<R}|W(s,y)|^3\,dy
\geq \frac{4m_0}{S}\log(R/R_0)-C_0
}
\]
for every similarity phase \(s\).

Using \(1-\cos\sigma\geq\sigma^2/3\) for \(0<\sigma\leq1\) and \(\pi\geq3\),
\[
m_0\geq\frac{a_0^3\delta\sigma^2}{16}.
\]
Thus a fully rational lower coefficient is
\[
\frac{4m_0}{S}\geq\frac{a_0^3\delta\sigma^2}{4S}.
\]

For comparison, using only the identity period \(S\) repeats the patches every \(S/2\) and gives coefficient \(2m_0/S\). The exact half-period rotation doubles the lower coefficient to \(4m_0/S\).
## 5. Transfer to the smooth finite-energy solution

Theorem 1.1 of Alpöge–Buckmaster gives a smooth finite-energy unforced solution and one exponent \(\kappa\in(0,1/4)\) such that, in self-similar variables,
\[
\|\nabla(U(s)-W(s))\|_{L^2(\mathbb R^3)}
\leq C_\kappa e^{-\kappa s}.
\]
The three-dimensional Sobolev inequality gives
\[
\|U(s)-W(s)\|_{L^6}\leq C_\kappa e^{-\kappa s}.
\]
For \(A_n=\{R_0<|y|<R_0e^n\}\), Hölder therefore yields
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\leq |A_n|^{1/6}\|U-W\|_6
\leq C_\kappa e^{n/2-\kappa s}.
\]

Fix any \(\gamma>0\) and choose
\[
n(s)=\left\lfloor2\kappa s-\gamma\log(2+s)\right\rfloor.
\]
Then \(n(s)/s\to2\kappa\) and
\[
\|U-W\|_{L^3(A_{n(s)})}
\leq C_\kappa(2+s)^{-\gamma/2}\to0.
\]
Combining the profile shell bound with the reverse triangle inequality and cubing gives
\[
\boxed{
\liminf_{s\to\infty}
\frac{\|U(s)\|_{L^3(\mathbb R^3)}^3}{s}
\geq \frac{8\kappa m_0}{S}>0.
}
\]
The physical \(L^3\) norm is scale invariant:
\[
\|u(t)\|_3^3=\|U(s)\|_3^3,\qquad
s=\log\frac{T}{T-t}.
\]
Consequently,
\[
\boxed{
\liminf_{t\uparrow T}
\frac{\|u(t)\|_3^3}{\log(T/(T-t))}
\geq \frac{8\kappa m_0}{S}>0.
}
\]
More precisely, set \(s=\log(T/(T-t))\), \(n(s)=\lfloor2\kappa s-\gamma\log(2+s)\rfloor\), and
\[
\rho(t)=\sqrt{T-t}\,R_0e^{n(s)}.
\]
Because the physical ball \(|x|<\rho(t)\) contains the rescaled annulus \(A_{n(s)}\),
\[
\boxed{
\liminf_{t\uparrow T}
\frac{1}{\log(T/(T-t))}
\int_{|x|<\rho(t)}|u(t,x)|^3\,dx
\geq \frac{8\kappa m_0}{S}>0.
}
\]
This is an all-time lower bound, not merely a subsequence or positive-measure-in-time statement. It shows that the constructed smooth solution's critical \(L^3\) norm diverges at least logarithmically in its cube. The outer physical radius of the selected annulus is
\[
\sqrt{T-t}\,R_0e^{n(s)}
=O\!\left(e^{-(1/2-2\kappa)s}(2+s)^{-\gamma}\right)\to0,
\]
so the lower bound is generated in a shrinking neighborhood of the blow-up point.

**Quantifier caution.** Theorem 1.1 supplies one \(\kappa\in(0,1/4)\) for the constructed solution. The bound above uses that \(\kappa\). One must not send \(\kappa\uparrow1/4\) unless a common initial datum is separately proved to satisfy the tracking estimate for every such \(\kappa\).

## 6. Scope and outstanding gates

This is a conditional quantitative corollary, not an independent proof of the Alpöge–Buckmaster claim. It depends on:

1. The exact profile and its identity period \(S\).
2. The inherited half-period rotation by \(\pi/19\).
3. The far-field limit and \(O(r^{-7/5})\) remainder from the parent note.
4. The positive trace \(L_{\rm av}>0\), including the hypotheses of DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md.
5. The finite-codimension \(\dot H^1\) tracking estimate in Theorem 1.1.

The numerical certificate and 128-bit interval computation remain separate verification gates. The result does not claim that the certificate has been released or independently checked.

**Mathematical improvement:** use the profile's exact half-period screw symmetry, rather than only its full identity period, to halve the log-radius shell spacing and double the explicit critical-\(L^3\) lower-bound coefficient.
