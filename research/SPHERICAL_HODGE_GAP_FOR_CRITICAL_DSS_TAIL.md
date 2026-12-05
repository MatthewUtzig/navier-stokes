# Sharp spherical Hodge gap for critical DSS velocity tails

**Date:** 2026-12-05  
**Status:** conditional geometric theorem; not a profile-existence theorem and not a blow-up proof.

## Purpose

The critical far-field scale for a backward discretely self-similar (DSS) velocity profile is
\(W(s,r\theta)\sim r^{-1}A(s,\theta)\). The associated vorticity scale is
\(\omega(s,r\theta)\sim r^{-2}C(s,\theta)\). This note proves a sharp angular inequality
between these two coefficients and identifies the resulting nonzero defect in the
\(\alpha\uparrow1\) weighted-enstrophy limit.

The result is useful for auditing a proposed DSS profile: a nonzero kinetic-energy tail
cannot have arbitrarily small vorticity-tail mass. It does **not** establish that the
Alpöge–Buckmaster profile has a limiting angular coefficient.

## Asymptotic hypotheses and notation

Let \(P>0\) be a similarity-time period, with any DSS rotation acting orthogonally on
the angular variables. Write \(r=|y|\), \(\theta=y/r\), and
\(\omega=\nabla\times W\).

Assume, uniformly in \(s\in[0,P]\) and \(\theta\in S^2\), that
\[
rW(s,r\theta)\longrightarrow A(s,\theta),
\qquad
r^2\omega(s,r\theta)\longrightarrow C(s,\theta),
\]
with first-derivative asymptotics strong enough that
\[
C(s,\theta)=\mathcal C A(s,\theta),\qquad
\nabla\times\big(r^{-1}A(s,\theta)\big)=r^{-2}\mathcal C A(s,\theta).
\]
Assume \(W\) is divergence-free. The limiting homogeneous field
\(V_A(y)=r^{-1}A(\theta)\) is then divergence-free on
\(\mathbb R^3\setminus\{0\}\).

Define the finite-part kinetic tail and vorticity-tail mass by
\[
L=\lim_{R\to\infty}\frac1R
\int_0^P\int_{|y|\le R}|W(s,y)|^2\,dy\,ds,
\qquad
M=\int_0^P\int_{S^2}|C(s,\theta)|^2\,dS\,ds.
\]
Under the stated uniform asymptotic, the first limit exists and
\[
L=\int_0^P\int_{S^2}|A(s,\theta)|^2\,dS\,ds.
\]
This is the same finite-part coefficient studied in
CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md and
QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md.

## Theorem: sharp spherical Hodge gap

For every smooth divergence-free homogeneous degree-\(-1\) vector field
\(V_A(y)=r^{-1}A(\theta)\),
\[
\boxed{\quad
\int_{S^2}|\mathcal C A|^2\,dS
\ \ge\ \frac43\int_{S^2}|A|^2\,dS.
\quad}
\]
The constant \(4/3\) is sharp. Equality holds precisely for
\[
A(\theta)=2\psi_1(\theta)\theta+\nabla_{S^2}\psi_1(\theta),
\]
where \(\psi_1\) is a spherical harmonic of degree one (including the zero field).

### Proof

Decompose \(A=a\theta+B\), where \(B\) is tangent to \(S^2\). The divergence formula for a
degree-\(-1\) homogeneous field gives
\[
\nabla\cdot(r^{-1}A)=r^{-2}\big(a+\operatorname{div}_{S^2}B\big).
\]
Thus \(a=-\operatorname{div}_{S^2}B\).

The curl coefficient is
\[
\mathcal C A
=(\operatorname{rot}_{S^2}B)\theta-\theta\times\nabla_{S^2}a.
\]
Since \(S^2\) has no harmonic one-forms, the Hodge decomposition gives mean-zero scalar
potentials \(\psi,\chi\) such that
\[
B=\nabla_{S^2}\psi+\theta\times\nabla_{S^2}\chi.
\]
Consequently,
\[
a=-\Delta_{S^2}\psi,\qquad
\mathcal C A=(\Delta_{S^2}\chi)\theta+
\theta\times\nabla_{S^2}\Delta_{S^2}\psi.
\]
The gradient and co-gradient components are orthogonal in \(L^2(S^2)\), as are the radial
and tangential components. Therefore
\[
\|A\|_2^2
=\|\Delta_{S^2}\psi\|_2^2+\|\nabla_{S^2}\psi\|_2^2+
\|\nabla_{S^2}\chi\|_2^2,
\]
and
\[
\|\mathcal C A\|_2^2
=\|\nabla_{S^2}\Delta_{S^2}\psi\|_2^2+
\|\Delta_{S^2}\chi\|_2^2.
\]

Expand \(\psi,\chi\) in orthonormal spherical harmonics. For degree \(\ell\ge1\), put
\(\lambda_\ell=\ell(\ell+1)\ge2\). The poloidal contribution to
\(\|\mathcal C A\|_2^2-\frac43\|A\|_2^2\) has coefficient
\[
\lambda^3-\frac43(\lambda^2+\lambda)
=\frac{\lambda(3\lambda+2)(\lambda-2)}3\ge0,
\]
while the toroidal contribution has coefficient
\[
\lambda^2-\frac43\lambda
=\frac{\lambda(3\lambda-4)}3>0
\qquad(\lambda\ge2).
\]
This proves the inequality. Equality requires \(\chi=0\) and \(\psi\) supported only
on degree one, yielding the stated equality family.

Sharpness is explicit: take \(\psi_1(\theta)=\theta_3\). Then
\(A=\theta_3\theta+e_3\), and direct spherical integration gives
\(\|A\|_2^2=8\pi\) and \(\|\mathcal C A\|_2^2=32\pi/3\).

## Corollary: a nonzero kinetic tail forces a vorticity-tail defect

Apply the theorem at each similarity time and integrate over one period. Then
\[
\boxed{\quad M\ge\frac43L.\quad}
\]
In particular, whenever the finite-part kinetic tail is nonzero, the leading vorticity
tail is nonzero as well.

For \(0<\alpha<1\), let
\[
\phi_\alpha(y)=(1+|y|^2)^{\alpha/2},
\qquad
E_\alpha=\int_0^P\int_{\mathbb R^3}\phi_\alpha|\omega|^2\,dy\,ds.
\]
The uniform vorticity asymptotic implies
\[
\boxed{\quad
\lim_{\alpha\uparrow1}(1-\alpha)E_\alpha=M
\ \ge\ \frac43L.
\quad}
\]
Indeed, the radial leading term is
\[
\int_1^\infty r^{-2}(1+r^2)^{\alpha/2}\,dr
\sim \int_1^\infty r^{\alpha-2}\,dr
=\frac1{1-\alpha}.
\]
With \(x=\log r\), the normalized kernel becomes
\((1-\alpha)e^{-(1-\alpha)x}\,dx\), an approximate identity at \(x=\infty\).
The uniformly smaller \(o(r^{-2})\) vorticity remainder contributes zero after
multiplication by \(1-\alpha\).

## Tail-renormalized weighted-enstrophy balance

Let \(S=(\nabla W+\nabla W^\mathsf T)/2\). For a smooth periodic profile satisfying
sufficient decay, for example
\[
|W|\lesssim(1+r)^{-1},\quad
|\omega|\lesssim(1+r)^{-2},\quad
|\nabla\omega|\lesssim(1+r)^{-3},\quad
|S|\lesssim(1+r)^{-2},
\]
the period-integrated vorticity equation yields
\[
\int_0^P\int \phi_\alpha\,\omega\cdot S\omega
=\nu\int_0^P\int\phi_\alpha|\nabla\omega|^2
+\frac14\int_0^P\int
(\phi_\alpha-y\cdot\nabla\phi_\alpha)|\omega|^2
-\frac{\nu}{2}\int_0^P\int\Delta\phi_\alpha|\omega|^2
-\frac12\int_0^P\int(W\cdot\nabla\phi_\alpha)|\omega|^2.
\]
Here and below, spatial integrals are over \(\mathbb R^3\).

The exact decomposition
\[
\phi_\alpha-y\cdot\nabla\phi_\alpha
=(1-\alpha)\phi_\alpha+
\alpha\frac{\phi_\alpha}{1+r^2}
\]
shows why setting \(\alpha=1\) before taking the limit loses a boundary defect.
Writing \(\phi_1=\sqrt{1+r^2}\), dominated convergence in the other terms gives
\[
\begin{aligned}
\int_0^P\int\phi_1\,\omega\cdot S\omega
={}&\nu\int_0^P\int\phi_1|\nabla\omega|^2
+\frac14M
+\frac14\int_0^P\int\frac{|\omega|^2}{\phi_1}\\
&-\frac{\nu}{2}\int_0^P\int\Delta\phi_1|\omega|^2
-\frac12\int_0^P\int(W\cdot\nabla\phi_1)|\omega|^2.
\end{aligned}
\]
Since \(M/4\ge L/3\), the renormalized identity contains a compulsory positive tail
budget of at least \(L/3\). This is a necessary balance, not a contradiction.

## Relevance and limitations

1. The sharp constant is geometric and independent of viscosity and DSS period.
2. The lowest-cost tail is the degree-one poloidal mode. Higher poloidal modes and all
   toroidal modes increase the vorticity-tail mass relative to the kinetic-tail
   coefficient.
3. A numerical tail extraction can test the inequality \(M\ge4L/3\). Violation signals
   an inconsistent asymptotic fit, loss of incompressibility, or insufficient resolution.
4. The published pointwise bounds \(W=O(r^{-1})\) and \(\nabla W=O(r^{-2})\) alone do not
   imply convergence of \(rW\) or \(r^2\omega\). Establishing such an asymptotic expansion
   for the claimed DSS profile remains a separate open task.
5. This theorem neither constructs a DSS profile nor proves or disproves finite-time
   blow-up. It supplies a sharp necessary condition if the critical angular tail exists.

## Next research step

Derive the far-field angular equation for the leading coefficient \(A\), then combine it
with the degree-one equality characterization and the tail-renormalized enstrophy
identity. The key question is whether the profile equation permits a nonzero
degree-one-dominated tail while satisfying all decay, periodicity, and pressure
compatibility conditions.
