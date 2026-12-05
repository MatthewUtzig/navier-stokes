# Positive spherical trace forces a nonzero velocity blow-down tangent

**Date:** 2026-12-05
**Status:** conditional analytic bridge; not a profile-existence, certificate-verification, or blow-up theorem.
**Purpose:** close the nonzero-tangent premise in NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md using pressure control and compactness derived from the profile equation.

## 1. Main result

Let W(s,y) be a smooth, nonzero, divergence-free backward profile solving
\[
\partial_s W+\tfrac12W+\tfrac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0,
\]
and recurrent with period P up to an orthogonal map U:
\[
W(s+P,y)=U W(s,U^{-1}y).
\]
Assume the global, phase-uniform bounds
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_\nabla(1+|y|)^{-2}.
\]
Assume q is the canonical whole-space Leray pressure modulo a spatially constant function of s. The pressure normalization is a genuine hypothesis; see Section 2.

Then:

1. The canonical pressure tail is q=O(r^{-2}), by PRESSURE_RIESZ_TAIL_BOUND.md; no pointwise \nabla q bound is needed.
2. The radial energy identity gives a positive finite-part trace constant L>0 and an every-sphere lower bound S(R)>=L/2 for all sufficiently large R.
3. The profile equation gives uniform time Hölder continuity of the log-radial velocity Z=rW in L-infinity on fixed log-radial slabs.
4. Every sequence of radii tending to infinity has a subsequence whose rescaled velocity fields converge locally uniformly to a nonzero blow-down tangent.

Combining item 4 with NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md gives essential unboundedness of the profile strong-L3 norm over a finite similarity-time interval. If the published profile-to-solution transfer estimate holds, the reconstructed physical solution has
\[
\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
\]

This closes the nonzero-tangent premise in the existing endpoint obstruction. It does not construct W or validate the numerical certificate.

## 2. Pressure input and normalization

The existing PRESSURE_RIESZ_TAIL_BOUND.md proves that if
\[
q_R=R_iR_j(W_iW_j)
\]
is the canonical L2 Leray pressure, then
\[
|q_R(s,y)|\le C_{q,*}|y|^{-2},\qquad |y|\ge4,
\]
under the global velocity and first-derivative bounds above. The proof uses the double-Riesz kernel, its spherical cancellation, and a near/far split. In particular, it does not require a pointwise \nabla q estimate.

The pressure reconstruction audit PRESSURE_RECONSTRUCTION_AND_HARMONIC_MODE_AUDIT.md records the remaining gauge issue: the Poisson equation alone does not exclude a nonconstant harmonic pressure addition. We therefore explicitly assume the profile pressure is the L2 Leray representative, or that its difference from q_R is bounded harmonic and hence spatially constant. The time-dependent constant has zero boundary flux because \nabla\cdot W=0.

Write C_{q,*} for the tail constant supplied by the Riesz estimate. This is the only pressure bound used below.

## 3. Positive every-sphere trace using q=O(r^-2)

Define
\[
E(R)=\int_0^P\int_{B_R}|W|^2,\quad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2,\quad
S(R)=\int_0^P\int_{\partial B_R}|W|^2.
\]
Periodicity up to an orthogonal map cancels the time-boundary term when the profile equation is paired with W. Integration by parts gives
\[
E(R)+4\nu G(R)=RS(R)+\mathcal R(R),
\]
where
\[
\begin{aligned}
\mathcal R(R)={}&
2\int_0^P\int_{\partial B_R}|W|^2W\cdot n\\
&+4\int_0^P\int_{\partial B_R}qW\cdot n
-4\nu\int_0^P\int_{\partial B_R}W\cdot\partial_nW.
\end{aligned}
\]
The global velocity bounds and the pressure tail imply
\[
|\mathcal R(R)|\le C_{\mathcal R}/R,\qquad R\ge4,
\]
with
\[
C_{\mathcal R}
=8\pi PC_W^3+16\pi PC_WC_{q,*}
 +16\pi\nu PC_WC_\nabla.
\]
Also
\[
0\le G_\infty-G(R)\le C_G/R,\qquad
C_G=4\pi PC_\nabla^2.
\]
Putting F(R)=E(R)/R, the identity yields
\[
F'(R)=\frac{4\nu G(R)-\mathcal R(R)}{R^2}.
\]
Hence F has a finite limit L>=0 and
\[
|E(R)-LR+4\nu G_\infty|
\le \frac{2\nu C_G+C_{\mathcal R}/2}{R}.
\]
If L=0, nonnegativity of E and G forces G_\infty=0; spatial decay then forces W=0. Thus every nonzero profile has L>0.

Rearranging the exact identity gives
\[
|S(R)-L|\le \frac{C_{\rm tr}}{R^2},\qquad
C_{\rm tr}=6\nu C_G+\tfrac32C_{\mathcal R}.
\]
Consequently
\[
S(R)\ge L/2\quad\text{for}\quad
R\ge R_*:=\max\left(4,\sqrt{2C_{\rm tr}/L}\right).
\]
This is a lower bound on every sufficiently large sphere, integrated over one similarity period. It uses q=O(r^-2), not a pointwise pressure-gradient estimate.

## 4. Log-radial equation and uniform time regularity

Write r=e^rho and
\[
W(s,r\theta)=r^{-1}Z(s,\rho,\theta),\qquad
q(s,r\theta)=r^{-2}Q(s,\rho,\theta).
\]
The first-derivative tails imply uniform bounds
\[
|Z|+|\partial_\rho Z|+|\nabla_{\mathbb S^2}Z|\le C
\]
on every exterior log-radial slab. The pressure estimate gives |Q|<=C_{q,*}.

For Cartesian components,
\[
\Delta W=r^{-3}
(\partial_\rho^2Z-\partial_\rho Z+\Delta_{\mathbb S^2}Z),
\quad
\tfrac12W+\tfrac12(y\cdot\nabla)W
=\tfrac1{2r}\partial_\rho Z.
\]
The profile equation therefore has the form
\[
\partial_sZ+\tfrac12\partial_\rho Z
=e^{-2\rho}\{\nu\mathcal L Z-\mathcal N(Z,\partial Z)-\mathcal P(Q)\},
\]
where \mathcal L is second order on the cylinder, \mathcal N is bounded in L2 by the first-derivative bounds, and
\[
\mathcal P(Q)=(\partial_\rho Q-2Q)\theta+\nabla_{\mathbb S^2}Q
\]
contains only first derivatives of Q.

Fix nested slabs D0=[rho0,rho0+1]xS2 and D1=[rho0-1,rho0+2]xS2. Choose a smooth cutoff chi supported in D1 and equal to one on D0. For each phi in H1_0(D0), test the equation against chi phi, moving the second derivatives of Z and first derivatives of Q onto the test function. The cutoff commutators involve only the bounded first derivatives of Z and the fixed cutoff. The uniform H1 bound on Z and L2 bound on Q imply
\[
\sup_{\rho_0\ge\log4}\sup_{s\in[0,P]}
\|\partial_sZ(s)\|_{H^{-1}(D_0)}\le C,
\]
with C independent of rho0. No boundary trace of a second derivative is used.

For s,s' in [0,P], interpolation between H^-1 and H1 gives
\[
\|Z(s)-Z(s')\|_{L^2(D_0)}
\le C|s-s'|^{1/2}.
\]
The difference Z(s)-Z(s') is uniformly Lipschitz in the three spatial slab variables (rho,theta). The Lipschitz-to-L2 interpolation inequality in dimension three gives
\[
\boxed{\|Z(s)-Z(s')\|_{L^\infty(D_0)}
\le C|s-s'|^{1/5}.}
\]
The exponent is (1/2)*(2/(3+2))=1/5. The constant is uniform in rho0.

## 5. Positive trace forces a nonzero blow-down tangent

Let rho_n tend to infinity and set
\[
A_n(s,\sigma,\theta)=Z(s,\rho_n+\sigma,\theta).
\]
The bounds on Z, its rho/angular derivatives, and the uniform time-Holder estimate make A_n uniformly bounded and equicontinuous on every compact subset of [0,P]xR xS2. By Arzela-Ascoli and a diagonal subsequence,
\[
A_n\longrightarrow A_\infty
\]
locally uniformly, hence also weak-* locally in L-infinity.

For every fixed compact sigma interval and all sufficiently large n, the every-sphere trace estimate gives
\[
\int_0^P\int_{\mathbb S^2}|A_n(s,\sigma,\theta)|^2
\,d\theta\,ds
=S(e^{\rho_n+\sigma})\ge L/2.
\]
Uniform convergence passes this lower bound to the limit:
\[
\boxed{
\int_0^P\int_{\mathbb S^2}|A_\infty(s,\sigma,\theta)|^2
\,d\theta\,ds\ge L/2.
}
\]
Thus A_infinity is nonzero. This is stronger than weak-* compactness alone: a bounded oscillatory sequence can have a nonzero L2 norm and converge weak-* to zero, but the PDE-derived equicontinuity rules out that loss here.

The limit is a nonzero velocity blow-down tangent in the sense of DSS_VELOCITY_TANGENT_LIOUVILLE.md. The vorticity transport and harmonic Liouville argument there identify its transport law; no pointwise second-derivative decay is needed for this compactness step.

## 6. Endpoint L3 consequence and transfer boundary

NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md proves that a nonzero weak-* velocity tangent forces
\[
\operatorname*{ess\,sup}_{s\in I}\|W(s)\|_{L^3(\mathbb R^3)}=\infty
\]
on some bounded similarity-time interval I. The locally uniform tangent obtained above satisfies that theorem's nonzero-tangent hypothesis.

If, in addition, the profile-to-solution stability estimate
\[
\|V(s)-W(s)\|_{L^6(\mathbb R^3)}\le Ce^{-\kappa s}
\]
holds, the existing endpoint transfer argument gives
\[
\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
\]
This is consistent with the Escauriaza-Seregin-Sverak endpoint criterion. It is a necessary singularity diagnostic, not a proof that the profile or transfer solution exists.

## 7. Exact remaining obligations

1. Verify that the paper's profile pressure is the canonical L2 Leray pressure modulo a spatial constant; the Poisson equation alone is insufficient.
2. Verify the global first-derivative velocity tails uniformly over the full DSS phase.
3. Check the nested-slab H^-1 estimate against the exact profile equation and its viscosity convention.
4. Verify that the profile-to-solution transfer estimate in L6 is available with the stated exponential rate.
5. Independently reproduce the numerical profile certificate. This note does not replace that certificate or its interval-arithmetic verification.

**Classification:** conditional theorem closing the nonzero blow-down tangent premise from the positive spherical trace, under the canonical pressure and profile regularity hypotheses. The resulting endpoint L3 obstruction remains conditional on the existing stability transfer.