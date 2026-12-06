# Positive DSS trace forces a phasewise \(L^p\) tail obstruction for \(1\le p\le3\)

**Date:** 2026-12-06  
**Status:** conditional theorem under a positive spherical trace and uniform Type-I profile envelope. It generalizes the positive-measure infinite-\(L^3\) phase result. It is not a profile construction or a finite-energy blow-up theorem.

## 1. Hypotheses

Let \(W(s,y)\) be a measurable backward DSS profile with period \(P>0\), allowing a fixed orthogonal spatial return. Put
\[
Z_r(s,\theta)=rW(s,r\theta),\qquad
S(r)=\int_0^P\int_{\mathbb S^2}|Z_r(s,\theta)|^2\,d\theta\,ds.
\]
Assume
\[
S(r)\longrightarrow L>0
\]
and a uniform Type-I profile envelope
\[
|Z_r(s,\theta)|\le K<\infty
\quad (r\ge R_0,\ s\in[0,P],\ \theta\in\mathbb S^2).
\tag{1}
\]
Increase \(R_0\) so that \(S(r)\ge L/2\) for all \(r\ge R_0\). The phase-sphere cylinder has measure \(M=4\pi P\).

For a fixed exponent \(p\in[1,3]\), define
\[
g_{p,s}(r)=\int_{\mathbb S^2}|Z_r(s,\theta)|^p\,d\theta,
\qquad G_p=4\pi K^p.
\]
Then \(0\le g_{p,s}(r)\le G_p\).

## 2. Positive phase-average of the \(p\)-trace

There are two elementary regimes.

### 2.1. \(1\le p\le2\)

Since \(|Z|\le K\) and \(p-2\le0\),
\[
|Z|^p\ge K^{p-2}|Z|^2.
\]
Thus
\[
\int_0^P g_{p,s}(r)\,ds
\ge K^{p-2}S(r)
\ge \frac{L}{2}K^{p-2}
=:c_p>0.
\tag{2a}
\]

### 2.2. \(2\le p\le3\)

Hölder on the phase-sphere cylinder gives
\[
S(r)\le
\left(\int_0^P g_{p,s}(r)\,ds\right)^{2/p}
(4\pi P)^{1-2/p}.
\]
Therefore
\[
\int_0^P g_{p,s}(r)\,ds
\ge \frac{S(r)^{p/2}}{(4\pi P)^{p/2-1}}
\ge \frac{(L/2)^{p/2}}{(4\pi P)^{p/2-1}}
=:c_p>0.
\tag{2b}
\]
At \(p=2\), either formula gives \(c_2=L/2\).

## 3. Radial divergence and positive-measure phase set

For \(R>R_0\), set
\[
J_p(R)=\int_{R_0}^{R}r^{2-p}\,dr.
\]
For every \(1\le p\le3\), \(J_p(R)\to\infty\): it grows like \(R^{3-p}/(3-p)\) for \(p<3\), and like \(\log R\) for \(p=3\).

Choose any sequence \(R_n\to\infty\) and define
\[
A_n(s)=\frac{1}{J_p(R_n)}
\int_{R_0}^{R_n}g_{p,s}(r)r^{2-p}\,dr.
\]
The envelope gives \(0\le A_n(s)\le G_p\). By Tonelli and (2a) or (2b),
\[
\int_0^P A_n(s)\,ds
=\frac{1}{J_p(R_n)}
\int_{R_0}^{R_n}
\left(\int_0^P g_{p,s}(r)\,ds\right)r^{2-p}\,dr
\ge c_p.
\tag{3}
\]
Let \(A_\infty(s)=\limsup_n A_n(s)\). Reverse Fatou, obtained by applying Fatou to \(G_p-A_n\), gives
\[
\int_0^P A_\infty(s)\,ds\ge
\limsup_n\int_0^P A_n(s)\,ds\ge c_pP.
\]
For \(E_p=\{s:A_\infty(s)\ge c_p/2\}\), the bound \(A_\infty\le G_p\) implies
\[
\boxed{|E_p|\ge\frac{c_pP}{2G_p}>0.}
\tag{4}
\]
For every \(s\in E_p\), infinitely many \(n\) have \(A_n(s)\ge c_p/4\). Hence
\[
\int_{R_0}^{R_n}g_{p,s}(r)r^{2-p}\,dr
\ge \frac{c_p}{4}J_p(R_n)\longrightarrow\infty
\]
along a subsequence. Polar coordinates identify the left side with the truncated spatial \(L^p\) integral:
\[
\int_{R_0<|y|<R_n}|W(s,y)|^p\,dy
=\int_{R_0}^{R_n}g_{p,s}(r)r^{2-p}\,dr.
\]
Therefore, for every fixed \(p\in[1,3]\),
\[
\boxed{\|W(s)\|_{L^p(\mathbb R^3)}=\infty
\quad\text{on a set }E_p\subset[0,P]\text{ with }|E_p|>0.}
\tag{5}
\]
The set \(E_p\) may depend on \(p\); no common positive-measure set for all exponents is asserted. Orthogonal DSS returns preserve every spatial \(L^p\) norm, so the phase obstruction repeats over similarity periods.

## 4. Interpretation and blow-up relevance

This yields a whole tail-integrability spectrum:

- \(p=2\): positive-measure infinite-kinetic-energy phases.
- \(2<p<3\): positive-measure infinite-\(L^p\) phases with polynomial radial divergence.
- \(p=3\): positive-measure infinite-critical-\(L^3\) phases with logarithmic radial divergence.
- \(p>3\): this argument gives no divergence because \(J_p(\infty)<\infty\).

The result explains why a positive-trace global DSS profile cannot be treated as a uniformly finite-energy or uniformly critical-\(L^3\) family. It does not prevent a localized core from being glued to finite-energy data in another topology, and it does not establish that any candidate profile exists.

## 5. Evidence boundary

The proof uses only the stated trace/envelope hypotheses, the pointwise comparison for \(p\le2\), Hölder for \(p\ge2\), Tonelli, reverse Fatou for uniformly bounded functions, and polar coordinates. It does not verify the external Appendix B certificate, prove the hypotheses from Navier–Stokes, establish finite-energy gluing, or prove finite-time blow-up. No P=NP implication is used.
