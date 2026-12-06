# Positive DSS trace forces logarithmic critical-\(L^3\) divergence

**Date:** 2026-12-06  
**Status:** conditional consequence of the positive spherical trace law; not a profile construction or a blow-up theorem.

## 1. Hypotheses

Let \(W(s,y)\) be a measurable backward DSS velocity profile with period \(P>0\) (allowing a fixed orthogonal spatial return). Define
\[
Z_r(s,\theta)=rW(s,r\theta),\qquad
S(r)=\int_0^P\int_{\mathbb S^2}|Z_r(s,\theta)|^2\,d\theta\,ds.
\]
Assume the already-derived positive-trace conclusion
\[
S(r)=L+o(1),\qquad L>0.
\]
No pointwise Type-I envelope is needed for the inequality below. The conclusion is conditional on the trace law and its positivity.

## 2. A finite-measure \(L^2\)-to-\(L^3\) inequality

The phase-sphere cylinder has measure
\[
M=|[0,P]\times\mathbb S^2|=4\pi P.
\]
Hölder gives
\[
\int |Z_r|^2
\le \left(\int |Z_r|^3\right)^{2/3}M^{1/3}.
\]
Rearranging,
\[
\boxed{\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^3\,d\theta\,ds
\ge \frac{S(r)^{3/2}}{\sqrt{4\pi P}}.}
\tag{1}
\]
Since \(S(r)\to L>0\), there is \(R_0\) such that \(S(r)\ge L/2\) for \(r\ge R_0\). Therefore
\[
\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^3\,d\theta\,ds
\ge \frac{L^{3/2}}{4\sqrt{2\pi P}}
=:c_{L,P}>0.
\tag{2}
\]

## 3. Logarithmic divergence of the phase-averaged critical norm

Using polar coordinates and \(W=r^{-1}Z_r\),
\[
\begin{aligned}
\int_0^P\int_{R_0<|y|<R}|W(s,y)|^3\,dy\,ds
&=\int_{R_0}^{R}\frac{1}{r}
\left(\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^3\,d\theta\,ds\right)dr\\
&\ge c_{L,P}\int_{R_0}^{R}\frac{dr}{r}\\
&=c_{L,P}\log(R/R_0).
\end{aligned}
\]
Hence
\[
\boxed{\int_0^P\|W(s)\|_{L^3(\mathbb R^3)}^3\,ds=\infty,}
\]
where the integral is understood as the monotone limit of truncated spatial integrals. More quantitatively,
\[
\sup_{s\in[0,P]}\|W(s)\|_{L^3(B_R\setminus B_{R_0})}^3
\ge \frac{c_{L,P}}{P}\log(R/R_0).
\tag{3}
\]
Thus a positive averaged spherical \(L^2\) trace rules out a uniform-in-phase \(L^3_x\) bound. The fixed orthogonal DSS return preserves spatial \(L^3\) norms, so the same obstruction repeats over every similarity period.

## 4. Consequence for finite-energy gluing

A spatial cutoff of the \(r^{-1}\)-scale DSS profile can have finite kinetic energy at each finite cutoff radius. But (2)–(3) show that its critical \(L^3\) norm cannot remain uniformly bounded as the cutoff radius tends to infinity. In particular, naive cutoff data do not converge to the full profile in \(L^3\), and a Kato/ESS continuation or stability argument requiring a uniform critical \(L^3\) bound cannot be invoked for this positive-trace branch.

This does **not** rule out finite-energy gluing in a different topology, a localized stability theorem with quantitative exterior control, or a construction whose core is not an exact global DSS profile. Those are separate tasks. It also does not show that a particular phase has infinite \(L^3_x\) norm; the unconditional conclusion here is divergence of the phase-integrated truncated norm and failure of a uniform phase bound.

## 5. Relation to the current blow-up program

The zero-trace branch is already conditionally excluded by the critical-\(L^3\) obstruction notes. This calculation clarifies the complementary positive-trace branch: it necessarily sits outside the uniformly bounded critical-\(L^3\) class. The positive trace is therefore not a route to an ESS contradiction; it is a quantitative obstruction to using critical-\(L^3\) continuation to dismiss the candidate.

The remaining decisive gap is still the same: verify the external Appendix B certificate and its interval computation, establish the weak-to-smooth profile upgrade with all hypotheses, and construct or justify finite-energy initial-data gluing/stability. No P=NP implication is used or claimed.

## 6. Evidence boundary

The proof uses only Hölder on the finite-measure phase-sphere cylinder, the positive trace limit, and polar coordinates. It is an analytic implication conditional on \(S(r)\to L>0\), not evidence that such a profile exists. It does not verify the unavailable numerical certificate or establish finite-time blow-up for finite-energy initial data.
