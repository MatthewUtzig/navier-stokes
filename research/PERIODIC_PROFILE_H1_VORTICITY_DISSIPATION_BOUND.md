# Periodic-profile H1 vorticity estimate and dissipation supremum

**Date:** 2026-12-05  
**Status:** conditional a priori estimate for smooth whole-space backward self-similar profiles.  
**Objective:** convert a certified strain supremum and mean enstrophy dissipation into a bound on the temporal peak of the dissipation. This addresses the \(L_s^{3/2}\) gap in the enstrophy-weighted strain second-moment estimate.

## 1. Profile equation and notation

Assume \(W(s,y)\) solves the unforced backward self-similar profile equation
\[
\partial_sW+(W\cdot\nabla)W+\tfrac12y\cdot\nabla W
+\tfrac12W+\nabla P=\nu\Delta W,\qquad
\nabla\cdot W=0
\]
on \(\mathbb R^3\), with enough smoothness and spatial decay to justify
the integrations by parts below. Its vorticity satisfies
\[
\partial_s\Omega+(W\cdot\nabla)\Omega
-(\Omega\cdot\nabla)W+\tfrac12y\cdot\nabla\Omega+\Omega
=\nu\Delta\Omega.
\tag{1}
\]

Define
\[
B_s=\|\Omega(s)\|_2^2,\qquad
D_s=\|\nabla\Omega(s)\|_2^2,\qquad
E_s=\|\Delta\Omega(s)\|_2^2.
\]
Assume the scalar quantities \(B_s,D_s\) are \(T\)-periodic. This
also holds for a relative-periodic profile when the return map is an
orthogonal transformation, since the norms are rotation-invariant.

Let
\[
B_*=\sup_{s\in[0,T]}B_s,\qquad
M_S=\sup_{s,y}\|S(s,y)\|_{\rm op},\qquad
S=\tfrac12(\nabla W+\nabla W^T).
\tag{2}
\]
The single strain envelope \(M_S\) controls both nonlinear terms below.
It is an additional profile bound, not a consequence of the mean
enstrophy identity alone.

## 2. H1 vorticity energy identity

Pair (1) with \(-\Delta\Omega\) and integrate over \(\mathbb R^3\).
The transport term can be integrated by parts:
\[
\int (W\cdot\nabla)\Omega\cdot(-\Delta\Omega)\,dy
=\int \partial_jW_k\,\partial_k\Omega_i\,\partial_j\Omega_i\,dy
=:T_{\rm adv}(s),
\]
where the remaining transport contribution vanishes by
\(\nabla\cdot W=0\). Set
\(G_{jk}=\sum_i\partial_j\Omega_i\,\partial_k\Omega_i\).
The matrix \(G\) is symmetric positive semidefinite, so the
antisymmetric part of \(\nabla W\) makes no contribution to its
contraction with \(G\). Thus
\[
T_{\rm adv}(s)=\int S_{kj}G_{jk}\,dy,\qquad
|T_{\rm adv}(s)|\le M_SD_s.
\tag{3}
\]

The vortex-stretching identity is also strain-only. If
\(\nabla W=S+K\) with \(K\) skew-symmetric, then in three dimensions
\(K\Omega=0\), because the skew matrix \(K\) represents cross product
with a multiple of \(\Omega\). Hence
\[
(\Omega\cdot\nabla)W=(\nabla W)\Omega=S\Omega.
\]
The stretching contribution after pairing with \(-\Delta\Omega\) is
\[
T_{\rm str}(s)=\int S\Omega\cdot\Delta\Omega\,dy,
\]
and satisfies
\[
|T_{\rm str}(s)|
\le M_S\|\Omega\|_2\|\Delta\Omega\|_2
\le \tfrac{\nu}{2}E_s+\frac{M_S^2B_s}{2\nu}.
\tag{4}
\]

The similarity drift contributes
\[
\tfrac12\int (y\cdot\nabla\Omega)\cdot(-\Delta\Omega)\,dy
=-\tfrac14D_s
\]
in three dimensions: before multiplication by \(1/2\), the integral
is \(D_s-\frac32D_s=-\frac12D_s\). The additional \(+\Omega\) term
contributes \(+D_s\). Combining these terms gives
\[
\boxed{
\tfrac12D_s'+\nu E_s+\tfrac34D_s
+T_{\rm adv}(s)+T_{\rm str}(s)=0.
}
\tag{5}
\]
Using (3)–(4) and \(B_s\le B_*\),
\[
D_s'+\nu E_s+
\left(\tfrac32-2M_S\right)D_s
\le \frac{M_S^2B_*}{\nu}.
\tag{6}
\]
In particular,
\[
\boxed{D_s'\le\alpha D_s+\beta,\qquad
\alpha=\max\{2M_S-\tfrac32,0\},\quad
\beta=\frac{M_S^2B_*}{\nu}.}
\tag{7}
\]
The constants in (7) are conservative: the positive diffusion term
and any positive part of the \(D_s\) coefficient were discarded.

## 3. Periodic one-sided derivative lemma

Let \(D\ge0\) be \(C^1\), \(T\)-periodic, with mean
\[
\overline D=\frac1T\int_0^T D(s)\,ds,
\]
and suppose \(D'\le\alpha D+\beta\) for constants \(\alpha,\beta\ge0\).
Then its maximum \(D_*=\max_sD(s)\) satisfies
\[
\boxed{
D_*\le
\begin{cases}
\overline D+\tfrac12\beta T,&\alpha=0,\\[2mm]
\displaystyle
\frac{\alpha T\overline D+\beta T}{1-e^{-\alpha T}}
-\frac{\beta}{\alpha},&\alpha>0.
\end{cases}
}
\tag{8}
\]

**Proof.** Choose \(s_*\) with \(D(s_*)=D_*\). For \(\alpha>0\),
integrating the differential inequality backwards gives, for
\(0\le r\le T\),
\[
D(s_*-r)\ge
e^{-\alpha r}\left(D_*+\frac{\beta}{\alpha}\right)
-\frac{\beta}{\alpha}.
\]
Integrate this inequality over one period and use periodicity to obtain
(8). For \(\alpha=0\), use
\(D(s_*-r)\ge D_*-\beta r\) and integrate over \(0\le r\le T\).
\(\square\)

Applying (8) to (7), with
\[
\overline D=\frac1T\int_0^T D_s\,ds,
\]
produces an explicit certified upper bound \(D_*\) from
\(M_S,B_*,\nu,T,\overline D\).

## 4. Closing the temporal moment conditionally

Since \(0\le D_s\le D_*\),
\[
\boxed{
\int_0^T D_s^{3/2}\,ds
\le D_*^{1/2}\int_0^T D_s\,ds
=T\overline D\,D_*^{1/2}.
}
\tag{9}
\]
Thus the temporal \(L_s^{3/2}\) quantity required by the strain
second-moment estimate is bounded once the profile certificate supplies
the uniform quantities in (2).

For completeness, let \(B=\int_0^T B_s\,ds\) and
\(Q=B^{-1}\int_0^T I(s)\,ds\), where
\[
I(s)=\int_{\mathbb R^3}|\Omega|^2\lambda_{\max}(S)^2\,dy.
\]
Let \(C_S\) and \(C_\Omega\) be valid \(L^4\) Gagliardo–Nirenberg
constants for matrix-valued \(S\) and vector-valued \(\Omega\).
For decaying divergence-free fields,
\[
\|S\|_2^2=\tfrac12B_s,\qquad
\|\nabla S\|_2^2=\tfrac12D_s.
\]
The GN inequalities give
\[
\|\Omega\|_4^2\le C_\Omega^2B_s^{1/4}D_s^{3/4},\qquad
\|S\|_4^2\le\tfrac12C_S^2B_s^{1/4}D_s^{3/4}.
\]
The trace-free matrix inequality
\(\lambda_{\max}(S)^2\le\tfrac23|S|_F^2\) then yields
\[
I(s)\le\tfrac13C_S^2C_\Omega^2B_s^{1/2}D_s^{3/2}.
\]
Consequently,
\[
\boxed{
Q\le
\frac{C_S^2C_\Omega^2}{3B}
B_*^{1/2}T\overline D\,D_*^{1/2}.
}
\tag{10}
\]
A certified upper bound for \(Q\) can then be combined with the
first/second-moment superlevel estimates. If it falls below the square
of a certified lower bound for the mean strain, the proposed profile
is impossible; otherwise it gives a quantitative lower bound on its
high-strain enstrophy fraction.

## 5. Scope and limitations

- The estimate is for the whole-space backward self-similar profile
  equation (1); it is not automatically a periodic-domain estimate.
- It requires enough regularity to pair the vorticity equation with
  \(-\Delta\Omega\), including \(\Delta\Omega\in L^2\), and enough
  decay to remove boundary terms.
- It depends on a quantitative uniform strain bound
  \(M_S=\sup\|S\|_{\rm op}\) and an enstrophy envelope \(B_*\).
  Smoothness of an individual profile makes these finite under the
  stated decay assumptions, but does not supply useful numerical values.
- If only a Frobenius gradient envelope \(M_1=\sup|\nabla W|_F\) is
  available, \(M_S\le M_1\) can be used. If a positive strain cap
  \(\sup\lambda_{\max}(S)\le M\) is available, trace-freeness gives
  \(M_S\le2M\).
- A large \(M_S\) can make the exponential factor in (8) weak. The
  certificate must be tight enough for the resulting \(D_*\) and \(Q\)
  bounds to be useful.
- This is a conditional profile obstruction/validation estimate, not
  a construction of a singular profile or a proof of Navier–Stokes
  blowup.

## 6. Reproduction

Run python3 -B research/check_periodic_profile_h1_vorticity_dissipation_bound.py.
The checker validates the strain-only nonlinear bounds' algebraic
identities, the one-sided periodic lemma on test profiles, the drift
coefficient, Young inequality bookkeeping, and the consequence
\(D^{3/2}\le D_*^{1/2}D\). It does not prove the PDE
integration-by-parts identity or certify profile suprema.
