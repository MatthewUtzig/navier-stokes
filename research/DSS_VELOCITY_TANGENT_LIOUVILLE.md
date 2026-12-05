# Velocity tangent transport and a harmonic Liouville lemma

**Status:** conditional corollary to the weak DSS vorticity blow-down theorem
**Purpose:** upgrade the vorticity tangent transport law to a velocity tangent transport law, without estimating the pressure pointwise.

## 1. Setup

Use the hypotheses and notation of
\`DSS_VORTICITY_WEAK_BLOWDOWN_LIMIT.md\`. In particular,
\[
A_n(s,\sigma,\theta)=e^{\tau_n+\sigma}
W(s,e^{\tau_n+\sigma}\theta)
\]
is uniformly bounded with uniformly bounded spatial derivatives in
\((\sigma,\theta)\), and a subsequence converges weak-* locally to
\(A_\infty\). The corresponding vorticity tangent is
\[
B_\infty=\mathfrak C_1 A_\infty,
\qquad
\mathfrak C_1 A:=r^2\nabla_y\times(r^{-1}A).
\tag{1}
\]
Incompressibility passes to the limit:
\[
\mathfrak D_1 A_\infty=0,
\qquad
\mathfrak D_1 A:=r^2\nabla_y\cdot(r^{-1}A).
\tag{2}
\]
The weak vorticity theorem gives
\[
\mathcal T B_\infty=0,\qquad
\mathcal T:=\partial_s+\frac12\partial_\sigma.
\tag{3}
\]

The operators \(\mathfrak C_1\) and \(\mathfrak D_1\) have coefficients
depending only on \(\theta\), so they commute with \(\mathcal T\).

## 2. The harmonic Liouville lemma

**Lemma.** Suppose
\[
z(y)=r^{-1}Z(\log r,\theta)
\]
is a distributional vector field on \(\mathbb R^3\setminus\{0\}\), with
\(Z\in L^\infty(\mathbb R\times S^2)\), and
\[
\nabla_y\times z=0,\qquad \nabla_y\cdot z=0.
\tag{4}
\]
Then \(z=0\).

**Proof.** Since \(\mathbb R^3\setminus\{0\}\) is simply connected,
the curl-free field has a scalar potential \(z=\nabla\phi\). The
divergence-free condition gives \(\Delta\phi=0\). Elliptic regularity
makes \(\phi\) smooth.

Set \(\Phi(\sigma,\theta)=\phi(e^\sigma\theta)\). The cylindrical
Laplacian identity is
\[
\partial_{\sigma\sigma}\Phi+\partial_\sigma\Phi
+\Delta_{S^2}\Phi=0.
\tag{5}
\]
Moreover,
\[
\partial_\sigma\Phi= r z_r=Z_r,\qquad
\nabla_{S^2}\Phi=r z_{\rm tan}=Z_{\rm tan},
\]
so both derivatives are bounded on the entire cylinder
\(\mathbb R\times S^2\).

Let \(U=\partial_\sigma\Phi\). Differentiating (5) shows that
\[
U_{\sigma\sigma}+U_\sigma+\Delta_{S^2}U=0.
\tag{6}
\]
Expand \(U\) in spherical harmonics. Each degree-\(\ell\) coefficient
satisfies
\[
u_{\ell m}''+u_{\ell m}'-\ell(\ell+1)u_{\ell m}=0,
\]
whose characteristic roots are \(\ell\) and \(-\ell-1\). Boundedness
for all \(\sigma\in\mathbb R\) eliminates both modes for every
\(\ell\ge1\); for \(\ell=0\), it eliminates the \(e^{-\sigma}\) mode.
Thus \(U=c\) is constant.

Equation (5) now gives
\[
c+\Delta_{S^2}\Phi_0=0,\qquad
\Phi(\sigma,\theta)=c\sigma+\Phi_0(\theta).
\]
Integrating over \(S^2\) forces \(c=0\), and then
\(\Delta_{S^2}\Phi_0=0\), so \(\Phi_0\) is constant. Therefore
\(z=\nabla\phi=0\). \(\square\)

The requirement that \(Z\) be bounded for every
\(\sigma\in\mathbb R\) is essential: it excludes both the radial
harmonic field \(r^{-2}\theta\) and constant vector fields.

## 3. Velocity tangent transport

From (1) and (3),
\[
\mathfrak C_1(\mathcal T A_\infty)
=\mathcal T(\mathfrak C_1 A_\infty)
=\mathcal T B_\infty=0.
\tag{7}
\]
Similarly, (2) gives
\[
\mathfrak D_1(\mathcal T A_\infty)=0.
\tag{8}
\]
Thus \(\mathcal T A_\infty\) is curl-free and divergence-free in the
spatial variables. It is initially only a distribution in \(s\), so
we test in \(s\).

For arbitrary \(\eta\in C_c^\infty(\mathbb R_s)\), define
\[
Z_\eta(\sigma,\theta)
=\langle\eta,\mathcal T A_\infty\rangle_s
=-\int\eta'(s)A_\infty(s,\sigma,\theta)\,ds
+\frac12\partial_\sigma\int\eta(s)A_\infty(s,\sigma,\theta)\,ds.
\tag{9}
\]
The global \(L^\infty\) bounds on \(A_\infty\) and
\(\partial_\sigma A_\infty\) imply \(Z_\eta\in L^\infty\) on the
entire \((\sigma,\theta)\) cylinder.

Consequently
\[
z_\eta(y)=r^{-1}Z_\eta(\log r,\theta)
\]
satisfies the hypotheses of the harmonic Liouville lemma. Hence
\(Z_\eta=0\) for every \(\eta\), which proves
\[
\boxed{
\left(\partial_s+\frac12\partial_\sigma\right)A_\infty=0
}
\quad\text{in distributions.}
\tag{10}
\]

This argument removes the pressure without estimating it: curl and
divergence, followed by the harmonic Liouville lemma, eliminate the
possible gradient component.

## 4. Log-periodic velocity tangent and averaged drift

The general solution of (10) is
\[
A_\infty(s,\sigma,\theta)=G(\sigma-s/2,\theta).
\tag{11}
\]
The DSS rotation passes to the limit:
\[
A_\infty(s+S,\sigma,\theta)
=QA_\infty(s,\sigma,Q^{-1}\theta).
\]
Therefore
\[
\boxed{
G(\xi+S/2,\theta)=Q^{-1}G(\xi,Q\theta).
}
\tag{12}
\]
Thus every velocity tangent is also log-periodic, modulo the DSS
rotation, not merely its vorticity.

Let
\[
H(\xi)=\int_{S^2}|G(\xi,\theta)|^2\,d\theta.
\]
Rotation invariance of surface measure and norm gives
\(H(\xi+S/2)=H(\xi)\). Since \(G\) is spatially Lipschitz,
\[
\int_{S^2}G\cdot\partial_\xi G\,d\theta
=\frac12H'(\xi)
\]
in distributions. Consequently the leading similarity-drift term of
the tangent profile has zero average over one logarithmic period:
\[
\boxed{
\int_{\xi_0}^{\xi_0+S/2}\int_{S^2}
G\cdot\partial_\xi G\,d\theta\,d\xi=0.
}
\tag{13}
\]

For a velocity tail \(W=r^{-1}A\), the combined drift density is
\[
|W|^2+W\cdot(y\cdot\nabla W)
=r^{-2}A\cdot\partial_\tau A.
\]
Equation (13) therefore extends the homogeneous-tail cancellation
to every velocity tangent allowed by the DSS blow-down theorem.

## 5. Limitations and remaining gap

This is a statement about subsequential tangent profiles. Weak-* convergence
alone does not pass quadratic quantities such as
\(A_n\cdot\partial_\sigma A_n\). The conditional Aubin–Lions argument in
[DSS_AUBIN_LIONS_NONZERO_VELOCITY_TANGENT_20261205.md](DSS_AUBIN_LIONS_NONZERO_VELOCITY_TANGENT_20261205.md)
now supplies strong local \(L^2\) and \(L^3\) convergence under additional
hypotheses: canonical Riesz pressure, uniform first-order profile tails,
the log-annular \(H^{-1}\) time-derivative bound, and the positive
every-sphere trace \(L>0\). It therefore passes
\(A_n\cdot\partial_\sigma A_n\) and proves that its period- and
sphere-averaged tangent defect vanishes. It also proves that the tangent
is nonzero.

This closes the specific averaged quadratic-drift gap under those
additional hypotheses. It does **not** prove convergence of every
cutoff-flux term or the full global energy identity, and it does not
remove the need to validate the profile certificate.

Subject to those caveats, the result upgrades the far-field structure
from a vorticity-only transport law to a velocity-level DSS transport
law without a pointwise pressure estimate or higher-derivative decay
assumptions.
