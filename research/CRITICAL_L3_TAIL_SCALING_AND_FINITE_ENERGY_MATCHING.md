# Critical L3 escape and finite-energy matching for 1/r similarity tails

**Date:** 2026-12-05
**Status:** conditional scaling lemma and proof-audit obligation for backward self-similar blow-up constructions.

## 1. Similarity scaling

Let \(\tau=T-t\) and suppose that in a physical ball \(B_\rho\) the solution
has a backward self-similar core
\[
u(x,t)=\tau^{-1/2}W\left(s,\frac{x}{\sqrt{\tau}}\right),
\qquad s=-\log\tau,
\]
throughout the expanding similarity region
\(|y|<\rho/\sqrt{\tau}\). A change of variables gives, for \(p>0\),
\[
\|u(t)\|_{L^p(B_\rho)}^p
=\tau^{(3-p)/2}
\int_{|y|<\rho/\sqrt{\tau}}|W(s,y)|^p\,dy.
\]

## 2. A nonzero critical tail

Assume that \(W\) is smooth and periodic in \(s\), that
\[
|W(s,y)|\le \frac{C}{1+|y|},
\]
and that there are a measurable angular sector \(E\subset S^2\) of positive
surface measure, constants \(c_0>0\), \(R_0>0\), and a nonzero angular
profile \(V(s,\theta)\) such that
\[
rW(s,r\theta)\longrightarrow V(s,\theta)
\]
uniformly in \(s\) and \(\theta\in E\), with
\[
|V(s,\theta)|\ge c_0
\quad(s\text{ in one period},\ \theta\in E).
\]
After increasing \(R_0\), this implies
\[
\frac{c_0}{2r}\le |W(s,r\theta)|\le\frac{C}{r}
\quad(r\ge R_0,\ \theta\in E),
\]
uniformly in \(s\).

Consequently, for every fixed \(p>0\), the tail contribution obeys
\[
\int_{R_0<|y|<R}|W(s,y)|^p\,dy
\asymp \int_{R_0}^R r^{2-p}\,dr
\]
for \(p\le3\), with constants uniform in \(s\). In particular,
\[
\int_{R_0<|y|<R}|W|^2\,dy\asymp R,\qquad
\int_{R_0<|y|<R}|W|^3\,dy\asymp\log(R/R_0).
\]
For \(p>3\), the global upper tail bound and smoothness imply
\(W(s,\cdot)\in L^p(\mathbb R^3)\); if the profile is nonzero, its truncated
\(L^p\) integral tends to a finite positive limit.

## 3. Physical-space consequences

Substitute \(R=\rho/\sqrt{\tau}\) into the similarity scaling identity.
For fixed \(\rho>0\), as \(\tau\downarrow0\),
\[
\|u(t)\|_{L^p(B_\rho)}^p\asymp
\begin{cases}
\rho^{3-p},&0<p<3,\\[1mm]
\log\!\left(\dfrac{\rho}{R_0\sqrt{\tau}}\right),&p=3,\\[3mm]
\tau^{-(p-3)/2},&p>3.
\end{cases}
\]
The constants may depend on the profile, angular sector, and \(\rho\).
In particular:
- the local kinetic energy (\(p=2\)) remains bounded as \(t\uparrow T\);
- the critical \(L^3\) norm grows like \(|\log(T-t)|^{1/3}\);
- supercritical \(L^p\) norms for \(p>3\) grow by a power law.

Thus a nonzero \(1/r\) velocity tail is exactly critical for \(L^3\):
it can coexist with bounded local kinetic energy while making the
Escauriaza–Seregin–Šverák uniform \(L^\infty_tL^3_x\) continuation criterion
inapplicable.

## 4. Vorticity integrability and finite-energy matching

If, in addition,
\[
|\nabla W(s,y)|\le C_1(1+|y|)^{-2},\qquad
|\nabla^2W(s,y)|\le C_2(1+|y|)^{-3},
\]
then
\[
|\Omega|=|\nabla\times W|=O(|y|^{-2}),\qquad
|\nabla\Omega|=O(|y|^{-3}).
\]
Hence the profile vorticity norms
\(\|\Omega\|_2^2\) and \(\|\nabla\Omega\|_2^2\) have integrable spatial tails,
even though the global profile velocity with a nonzero \(1/r\) tail is not
in \(L^2\).

This distinction is important. A global exact DSS field with such a tail has
infinite kinetic energy. A finite-energy solution from compactly supported
data must instead match the self-similar core to an outer finite-energy
region. The profile-to-solution theorem must justify this matching on an
expanding similarity region; it cannot simply identify the global profile
with the full finite-energy solution.

## 5. Proof-audit checklist for an unforced blow-up claim

1. Establish a nonzero \(1/r\) tail (or another explicit mechanism for
   unbounded critical \(L^3\)); the upper estimate \(|W|\le C/(1+r)\) alone
   is insufficient.
2. Verify the tail lower bound uniformly over the DSS phase and on a
   positive-measure angular sector.
3. Verify the physical solution matches the profile on an expanding core
   large enough to produce the logarithmic \(L^3\) growth.
4. Verify the outer matching preserves finite energy and the claimed smooth
   initial datum.
5. Check the vorticity and dissipation tails independently; velocity
   \(L^2\) divergence does not imply vorticity \(L^2\) divergence.

This lemma does not prove blow-up. It identifies a necessary critical-space
escape mechanism and a concrete matching obligation for a proposed
finite-energy DSS construction.