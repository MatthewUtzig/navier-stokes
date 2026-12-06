# H^-2 time control does not imply uniform spatial-tail tightness

**Date:** 2026-12-06
**Status:** kinematic counterexample in a Hilbert/Sobolev scale; not a Navier–Stokes trajectory or blow-up result.

## Question

Can the H^-1 estimate for the vorticity time derivative be weakened to a more negative norm, such as H^-2, while retaining the uniform-in-phase spatial-tail conclusion from integrated tail decay?

The answer is no under the natural accompanying bounds
\[
\sup_t\|\omega(t)\|_2<\infty,\qquad
\sup_t\|\partial_t\omega(t)\|_{H^{-2}}<\infty,\qquad
\int_0^P\|\omega(t)\|_2^2\,dt<\infty.
\]
These conditions do not force
\[
\sup_t\|1_{|x|>R}\omega(t)\|_2\longrightarrow0.
\]

## Construction

Choose a nonzero \(\phi\in C_c^\infty(B(0,1))\), fixed vectors \(k,b\)
with \(k\cdot b=0\) and \(|k|=|b|=1\), and centers \(x_n\) with
\(|x_n|\to\infty\) and pairwise disjoint unit balls. Let \(N_n=2^n\) and
define
\[
A_n(x)=N_n^{-1}\phi(x-x_n)b
\sin(N_n k\cdot(x-x_n)),\qquad
\omega_n=c_n\nabla\times A_n,
\]
where \(c_n\) normalizes \(\|\omega_n\|_2=1\). For all sufficiently large
\(n\), the normalization constants remain bounded above and below: the
leading term is
\[
c_n\phi(x-x_n)(k\times b)\cos(N_n k\cdot(x-x_n))
\]
and its squared integral converges to a positive multiple of
\(\int\phi^2\). Each \(\omega_n\) is smooth, compactly supported, and
divergence-free. Since it is a curl of a compactly supported vector
potential, its mean is zero.

Oscillatory integration by parts twice in the \(k\)-direction gives
\[
\|\omega_n\|_{H^{-2}(\mathbb R^3)}\le C N_n^{-2}.
\tag{1}
\]
The lower-order cutoff term in the curl is \(O(N_n^{-1})\) before
integration by parts and is therefore smaller in H^-2. The constant C
depends on the fixed envelope and vectors, not on n.

Take pairwise disjoint time intervals \(I_n\subset(0,P)\) of lengths
\(\delta_n=2^{-n-2}\), and smooth bumps \(a_n\) supported in \(I_n\),
with \(0\le a_n\le1\), \(\max a_n=1\), and
\(\|a_n'\|_\infty\le C\delta_n^{-1}\). Define
\[
\omega(t,x)=\sum_n a_n(t)\omega_n(x).
\]
At each time at most one summand is nonzero. Equations (1) and
\(N_n=2^n\) imply
\[
\sup_t\|\omega(t)\|_2=1,\qquad
\sup_t\|\partial_t\omega(t)\|_{H^{-2}}
\le C\sup_n{\delta_n^{-1}\over N_n^2}<\infty.
\]
Also
\[
\int_0^P\|\omega(t)\|_2^2\,dt
\le \sum_n\delta_n<\infty.
\]
For the exterior tail \(Q_R=1_{|x|>R}\), choose n so large that the
support of \(\omega_n\) lies outside \(B_R\). At the peak time of \(a_n\),
\[
\|Q_R\omega(t_n)\|_2=1.
\]
Therefore
\[
\sup_t\|Q_R\omega(t)\|_2=1
\quad\text{for every finite }R,
\]
although the integrated tail tends to zero by dominated convergence.

## Why the construction is relevant

The PDE-derived vorticity estimate in the research programme uses an
H^-1 time derivative, obtained only after assuming a uniform H^1
vorticity bound. This construction shows that replacing that assumption
with a substantially weaker H^-2 time derivative plus energy-level
bounds cannot, by itself, recover uniform spatial-tail tightness.

The example can be realized as the vorticity of a finite-energy
divergence-free velocity at each time by the Biot–Savart inversion,
since the packets are smooth, compactly supported, divergence-free, and
have zero mean. The time-dependent field is nevertheless **not asserted
to solve Navier–Stokes**. It is a kinematic obstruction to a proposed
functional-analytic shortcut, not a counterexample to regularity.

## Exact scale audit

With \(\delta_n=2^{-n-2}\) and \(N_n=2^n\):
\[
N_n^{-2}\delta_n^{-1}=2^{-n+2}\le 2
\quad(n\ge1),\qquad
\sum_{n\ge1}\delta_n=1/4.
\]
Thus the negative-Sobolev time derivative is uniformly bounded while
the pulse durations are summable and the spatial supports escape.

## What remains possible

1. Retain the H^-1 derivative estimate together with a genuine H^1
   vorticity bound, while proving that bound non-circularly from the
   profile equation.
2. Find a PDE-specific cancellation or spatial propagation estimate
   that rules out these escaping high-frequency packets.
3. Derive a stronger time modulus in L2 for the exact vorticity field.
4. Keep integrated-tail conclusions separate from uniform-in-phase
   conclusions until one of these mechanisms is established.

## Classification

- **PROVED KINEMATIC OBSTRUCTION:** the listed L∞L², L∞H^-2 time
  derivative, and spacetime L² bounds do not imply uniform spatial tails.
- **NOT A PDE COUNTEREXAMPLE:** the constructed field is not claimed to
  satisfy the Navier–Stokes evolution equation.
- **NOT A BLOW-UP RESULT:** no singularity is constructed.
