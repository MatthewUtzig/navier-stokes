# Twisted-periodic Hölder tail tightness with the sharp circle factor

**Date:** 2026-12-06

**Classification:** rigorous abstract Hilbert-space lemma; conditional DSS application. Not a Navier–Stokes profile construction or blow-up theorem.

## Theorem

Let \(H\) be a Hilbert space, \(P>0\), and \(U:H\to H\) be unitary. Let \(Q_R:H\to H\) be contractions satisfying \(Q_RU=UQ_R\). Suppose \(G:\mathbb R\to H\) obeys the relative-periodicity and uniform Hölder bounds
\[
G(s+P)=UG(s),\qquad
\sup_{s\in\mathbb R}\|G(s)\|_H\le M,
\]
\[
\|G(s)-G(t)\|_H\le L|s-t|^\alpha
\quad(s,t\in\mathbb R),
\]
where \(M,L>0\) and \(0<\alpha\le1\).

Define
\[
F_R(s)=\|Q_RG(s)\|_H^2,\quad
A_R=\max_{s\in[0,P]}F_R(s),\quad
E_R=\int_0^P F_R(s)\,ds.
\]
Then \(F_R\) is \(P\)-periodic and
\[
\boxed{
E_R\ge A_R\min\left\{\frac P2,
\left(\frac{A_R}{4ML}\right)^{1/\alpha}\right\}.
}
\tag{1}
\]

Set \(h_*=4ML(P/2)^\alpha\). Consequently:
- If \(A_R\le h_*\), then
\[
\boxed{
A_R\le
\left[E_R(4ML)^{1/\alpha}\right]^{\alpha/(\alpha+1)}.
}
\tag{2}
\]
- If \(A_R\ge h_*\), then
\[
\boxed{A_R\le \frac{2E_R}{P}.}
\tag{3}
\]

In particular, if \(M,L,P,\alpha\) are uniform in \(R\) and \(E_R\to0\), then \(A_R\to0\). The estimate is twice as strong as the corresponding one-period interval estimate: periodicity lets the neighborhood of a maximum wrap across the endpoints instead of losing half its measure.

## Proof

Commutation and unitarity give
\[
F_R(s+P)=\|Q_RUG(s)\|_H^2
=\|UQ_RG(s)\|_H^2=F_R(s).
\]
Also, since \(Q_R\) is a contraction,
\[
\begin{aligned}
|F_R(s)-F_R(t)|
&\le \big(\|Q_RG(s)\|_H+\|Q_RG(t)\|_H\big)
       \|Q_R(G(s)-G(t))\|_H\\
&\le 2ML|s-t|^\alpha.
\end{aligned}
\tag{4}
\]

Continuity and periodicity give a maximizing phase \(s_R\) on the circle \(\mathbb R/P\mathbb Z\), with \(F_R(s_R)=A_R\). Put
\[
\delta_R=\min\left\{\frac P2,
\left(\frac{A_R}{4ML}\right)^{1/\alpha}\right\}.
\]
For every phase whose circle distance from \(s_R\) is at most \(\delta_R\), choose a representative \(t\in\mathbb R\) with \(|t-s_R|\le\delta_R\). Periodicity and (4) imply
\[
F_R(t)\ge A_R-2ML\delta_R^\alpha\ge A_R/2.
\]
The closed circle arc of radius \(\delta_R\) has measure \(2\delta_R\) (equal to \(P\) when \(\delta_R=P/2\)). Therefore
\[
E_R\ge (A_R/2)(2\delta_R)=A_R\delta_R,
\]
which is (1).

If \(A_R\le h_*\), then \(\delta_R=(A_R/(4ML))^{1/\alpha}\), so
\[
E_R\ge \frac{A_R^{1+1/\alpha}}{(4ML)^{1/\alpha}}.
\]
Rearranging gives (2). If \(A_R\ge h_*\), then \(\delta_R=P/2\), and (1) gives (3). The convergence assertion follows directly from (1): if \(A_R\ge\varepsilon>0\) along a sequence, its right-hand side is bounded below by
\[
\varepsilon\min\left\{P/2,(\varepsilon/(4ML))^{1/\alpha}\right\}>0,
\]
contradicting \(E_R\to0\).

## DSS interpretation and hypotheses that must not be skipped

For a discretely self-similar profile, \(s\) can be similarity time and \(U\) the unitary action induced by the profile's orthogonal rotation over one similarity period. A radial exterior projection or radial cutoff commutes with that action. The lemma can therefore upgrade period-integrated tail decay to uniform-in-phase tail decay for a field that genuinely belongs to the chosen Hilbert space.

Examples of possible \(H\)-valued fields include \(\nabla W(s)\) or \(\omega(s)=\nabla\times W(s)\), provided the required square-integrability and uniform bounds are established. Do not apply the \(L^2\) statement to a velocity profile with an \(r^{-1}\) tail unless that velocity is actually in \(L^2\); such a tail is not square-integrable at spatial infinity.

A valid PDE application still has to prove all of the following for the *same* field:
1. Exact relative periodicity \(G(s+P)=UG(s)\), with the correct vector/tensor transformation.
2. A uniform-in-\(R\), all-similarity-time bound \(M\).
3. A uniform Hölder modulus \(L|s-t|^\alpha\) in the selected Hilbert norm, including across period boundaries.
4. Commutation of the spatial tail operator with the orthogonal action.
5. Vanishing of the period-integrated tail \(E_R\).

A velocity Hölder estimate does not automatically give a vorticity or strain Hölder estimate. Weak continuity alone is insufficient. In particular, this note does **not** establish the uniform similarity-time modulus for the Alpöge–Buckmaster candidate profile.

## Research value and status

**PROVED:** the periodic/twisted-periodic Hilbert-space estimate (1), the explicit branches (2)–(3), and the uniform-tail consequence under the stated hypotheses.

**CONDITIONAL:** use as a profile-tail compactness bridge after the five PDE hypotheses above are independently proved.

**NOT ESTABLISHED:** the required uniform Hölder modulus, the profile itself, its certificate, or transfer to a physical Navier–Stokes solution.

**NOT A BLOW-UP RESULT:** this is a factor-two sharpening of a functional-analytic tail lemma, not a singularity construction.
