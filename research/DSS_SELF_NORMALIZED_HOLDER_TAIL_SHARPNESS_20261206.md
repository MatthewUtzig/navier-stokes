# Self-normalized Hölder tail lemma: remove the global amplitude loss

**Date:** 2026-12-06
**Status:** proved abstract Hilbert-space estimate; sharp scaling example; conditional DSS application only.

## Main improvement

A previous quantitative phase-tail estimate used the global bound
\(\sup_s\|G(s)\|_H\le M\) to control the modulus of
\(F_R(s)=\|Q_RG(s)\|_H^2\). This loses information: the relevant projected
field is itself bounded by \(\sqrt{A_R}\), where
\(A_R=\sup_s F_R(s)\). Reusing that local amplitude gives a stronger
self-normalized estimate and removes \(M\) entirely.

## Theorem

Let \(H\) be a Hilbert space, \(Q_R:H\to H\) contractions, and
\(G:[0,P]\to H\) satisfy the common Hölder bound
\[
\|G(s)-G(t)\|_H\le L|s-t|^\alpha,\qquad 0<\alpha\le1.
\]
Set
\[
F_R(s)=\|Q_RG(s)\|_H^2,\quad
E_R=\int_0^P F_R(s)\,ds,\quad
A_R=\max_{s\in[0,P]}F_R(s).
\]
Then
\[
\boxed{
E_R\ge {A_R\over2}
\min\left\{{P\over2},
\left({\sqrt{A_R}\over4L}\right)^{1/\alpha}
\right\}.}
\tag{1}
\]
In particular, if
\[
A_R\le \left(4L(P/2)^\alpha\right)^2,
\]
then
\[
\boxed{
A_R\le
\left[2E_R(4L)^{1/\alpha}\right]^{\frac{2\alpha}{2\alpha+1}}.}
\tag{2}
\]
In the complementary regime, \(A_R\ge (4L(P/2)^\alpha)^2\), (1) gives
\(A_R\le4E_R/P\). Thus \(E_R\to0\) implies \(A_R\to0\), uniformly in phase.

## Proof

Write \(A=A_R\). Compactness and continuity give \(s_0\in[0,P]\)
with \(F_R(s_0)=A\). Since \(Q_R\) is a contraction,
\[
\begin{aligned}
|F_R(s)-F_R(s_0)|
&\le \big(\|Q_RG(s)\|+\|Q_RG(s_0)\|\big)
       \|Q_R(G(s)-G(s_0))\|\\
&\le 2\sqrt A\,L|s-s_0|^\alpha.
\end{aligned}
\]
The key point is \(\|Q_RG(s)\|\le\sqrt A\) for every \(s\), not merely
\(\|Q_RG(s)\|\le M\). Choose
\[
\delta=\min\{P/2,(\sqrt A/(4L))^{1/\alpha}\}.
\]
On \([s_0-\delta,s_0+\delta]\cap[0,P]\), whose length is at least
\(\delta\), we have \(F_R(s)\ge A/2\). Integration yields (1).
When the second term is the minimum,
\[
E_R\ge {1\over2}(4L)^{-1/\alpha}
A_R^{1+1/(2\alpha)},
\]
which rearranges to (2). When \(P/2\) is the minimum,
\(E_R\ge A_RP/4\). The convergence statement follows immediately.

## Sharpness of the exponent

The power \(2\alpha/(2\alpha+1)\) in (2) cannot be improved under only
these hypotheses. On the real line, take \(Q=I\), \(P\) large enough to
contain the support, and
\[
G_a(s)=\big(a-L|s-s_0|^\alpha\big)_+.
\]
For \(0<\alpha\le1\), this is \(\alpha\)-Hölder with constant at most
\(L\), has \(A=a^2\), and direct integration gives
\[
E={4\alpha^2\over(\alpha+1)(2\alpha+1)}
L^{-1/\alpha}a^{2+1/\alpha}
={4\alpha^2\over(\alpha+1)(2\alpha+1)}
L^{-1/\alpha}A^{1+1/(2\alpha)}.
\]
Consequently \(A\) is proportional to
\(E^{2\alpha/(2\alpha+1)}\) at fixed \(L,\alpha\). No larger exponent
of \(E\) can hold uniformly over this class.

## Consequence for the DSS programme

This strengthens the abstract compactness bridge from integrated
spatial-tail decay to uniform-in-phase tail decay. It does **not** supply
the PDE input. A DSS application still needs a single, uniform Hölder
modulus in similarity time for the exact field being projected (velocity,
vorticity, or strain), with constants independent of the similarity
period and radius. Velocity regularity does not automatically provide
the corresponding vorticity/strain modulus. The pressure and profile
equation must be used to prove the required modulus.

## Verification classification

- **PROVED:** (1), (2), the large-amplitude alternative, and the
  uniform-tail consequence under the stated Hilbert-space hypotheses.
- **SHARP:** the scalar Hölder pulse saturates the scaling exponent.
- **CONDITIONAL:** application to a DSS profile after proving the
  matching uniform Hölder estimate and integrated tail decay.
- **NOT ESTABLISHED:** the needed uniform vorticity/strain modulus for
  a Navier–Stokes candidate.
- **NOT A BLOW-UP RESULT:** no singular Navier–Stokes solution is
  constructed.
