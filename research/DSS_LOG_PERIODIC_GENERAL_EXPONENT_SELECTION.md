# General exponent selection for log-periodic DSS profile tails

**Date:** 2026-12-05

**Status:** conditional asymptotic theorem for exact unforced 3D similarity profiles.
**Scope:** classifies a periodic-in-log-radius leading tail; it is not a profile construction or a blow-up theorem.

## 1. Setup and tail hypothesis

Let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) be a smooth, globally divergence-free solution of
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nu>0.
\]
Assume discrete similarity closure with period \(S>0\) and fixed \(Q\in O(3)\):
\[
W(s+S,y)=QW(s,Q^{-1}y).
\]

For some \(\alpha>0\), suppose
\[
W(s,r\theta)=r^{-\alpha}A(s,\log r,\theta)+o(r^{-\alpha})
\tag{1}
\]
uniformly in \(s\in[0,S]\) and \(\theta\in S^2\). Assume
\(A\in C^1_s C^1_\rho C^2_\theta\) is periodic in
\(\rho=\log r\) with period \(\lambda>0\), and is not identically zero.
The little-\(o\) in (1) is uniform in \(s,\theta\).

This hypothesis includes genuinely log-periodic tails. It is stronger than
\(W=O(r^{-\alpha})\), but it does not assume that the leading coefficient is
independent of log radius or similarity time.
## 2. Annular limit and pressure-free profile equation

Set \(R_n=e^{n\lambda}\) and
\[
W_{R_n}(s,z)=R_n^\alpha W(s,R_nz).
\]
Periodicity of \(A\) and (1) give uniform convergence on every compact annulus:
\[
W_{R_n}(s,z)\longrightarrow
V(s,z)=|z|^{-\alpha}A(s,\log|z|,z/|z|).
\tag{2}
\]
The limit is \(C^1\), divergence-free, inherits the \(S,Q\) closure, and obeys
the discrete radial homogeneity
\[
V(s,e^\lambda z)=e^{-\alpha\lambda}V(s,z).
\tag{3}
\]

For a general scale \(R\), define \(W_R=R^\alpha W(s,Rz)\) and
\(q_R=R^{\alpha-1}q(s,Rz)\). The exact rescaled equation is
\[
\partial_sW_R-\nu R^{-2}\Delta_zW_R
+R^{-1-\alpha}\operatorname{div}_z(W_R\otimes W_R)
+\frac12(z\cdot\nabla_zW_R+W_R)+\nabla_zq_R=0.
\tag{4}
\]
Test (4) against \(\eta(s)\Phi(z)\), where
\(\Phi=\nabla_z\times\Psi\), \(\eta\) is compactly supported in time, and
\(\Psi\) is compactly supported away from the origin. The pressure vanishes
exactly because \(\operatorname{div}\Phi=0\). The diffusion and convection
terms vanish as \(R\to\infty\), with coefficients \(R^{-2}\) and
\(R^{-1-\alpha}\). Uniform convergence on annuli therefore yields
\[
\nabla_z\times\left[
\partial_sV+\frac12(z\cdot\nabla_zV+V)
\right]=0.
\tag{5}
\]
No pressure-decay estimate or derivative-tail estimate is used in this
weak-limit step.
## 3. Vorticity transport and Floquet exponent selection

Write \(\omega=\nabla_z\times V\). The identity
\[
\nabla_z\times((z\cdot\nabla_z)V)
=z\cdot\nabla_z\omega+\omega
\]
turns (5) into
\[
\partial_s\omega+\frac12z\cdot\nabla_z\omega+\omega=0.
\tag{6}
\]
In logarithmic radius \(\rho=\log r\), define
\[
F(s,\rho,\theta)=r^{\alpha+1}\omega(s,r\theta).
\]
Equation (3) makes \(F\) periodic in \(\rho\) with period \(\lambda\).
Equation (6) becomes
\[
\partial_sF+\frac12\partial_\rho F
+\frac{1-\alpha}{2}F=0.
\tag{7}
\]
The orthogonal DSS closure gives
\[
F(s+S,\rho,\theta)
=\det(Q)\,QF(s,\rho,Q^{-1}\theta).
\tag{8}
\]
Solving (7) over one period and comparing with (8),
\[
\det(Q)\,QF(s,\rho,Q^{-1}\theta)
=e^{-(1-\alpha)S/2}F(s,\rho-S/2,\theta).
\]
The angular \(L^2(S^2)\) norm is invariant under the orthogonal action. Thus,
with \(g(\rho)=\|F(s,\rho,\cdot)\|_{L^2(S^2)}\),
\[
g(\rho-S/2)=e^{(1-\alpha)S/2}g(\rho).
\tag{9}
\]
But \(g\) is bounded and periodic in \(\rho\). If \(\alpha\ne1\), iterating
(9) in one of the two radial directions makes a nonzero value unbounded.
Consequently
\[
\boxed{\alpha\ne1\quad\Longrightarrow\quad\nabla\times V=0.}
\tag{10}
\]
This is the Floquet selection step: a nonzero periodic log-radius vorticity
tail can occur only at the critical exponent \(\alpha=1\).
## 4. Harmonic-gradient exceptions

For \(\alpha\ne1\), (10) and \(\operatorname{div}V=0\) imply
\(V=\nabla h\), where \(h\) is harmonic on punctured \(\mathbb R^3\).
From (3), after adding an irrelevant constant to \(h\), it can be chosen
discretely homogeneous of degree \(1-\alpha\):
\[
h(s,e^\lambda z)=e^{(1-\alpha)\lambda}h(s,z).
\]
Write \(h=r^{1-\alpha}H(s,\rho,\theta)\), with \(H\) periodic in \(\rho\).
The scalar Laplacian is
\[
\Delta h=r^{-2}(\partial_\rho^2+\partial_\rho+\Delta_{S^2})h.
\]
For a Fourier mode \(e^{i\xi_n\rho}Y_{\ell m}(\theta)\), where
\(\xi_n=2\pi n/\lambda\), harmonicity requires
\[
-\xi_n^2+i(3-2\alpha)\xi_n
+(1-\alpha)(2-\alpha)-\ell(\ell+1)=0.
\tag{11}
\]
For \(n\ne0\), if \(\alpha\ne3/2\) the imaginary part is nonzero. If
\(\alpha=3/2\), the real part is
\(-\xi_n^2-\tfrac14-\ell(\ell+1)<0\). Hence every nonzero Fourier mode
vanishes. The zero mode gives
\[
(1-\alpha)(2-\alpha)=\ell(\ell+1),
\qquad
\alpha=1-\ell\ \text{or}\ \alpha=\ell+2.
\tag{12}
\]
For \(\alpha>0\), the first branch is only \(\alpha=1,\ell=0\), whose
potential is constant and whose velocity is zero. The nonzero
curl-free possibilities are therefore \(\alpha=\ell+2\).

At \(\alpha=2\), only the radial monopole \(h=c/r\) remains. Global
smoothness and incompressibility of \(W\) give zero flux through every
sphere, and the annular limit preserves that flux:
\[
\int_{S^2}V(s,\theta)\cdot\theta\,dS
=\lim_{n\to\infty}R_n^{\alpha-2}
\int_{|y|=R_n}W(s,y)\cdot n\,dS=0.
\]
The monopole has flux \(-4\pi c\), so \(c=0\). The first surviving
harmonic-gradient tail is the \(\ell=1\) dipole at \(\alpha=3\).
## 5. The critical \(\alpha=1\) branch

At \(\alpha=1\), (7) reduces to
\[
\partial_sF+\frac12\partial_\rho F=0,
\qquad
F(s,\rho,\theta)=G(\rho-s/2,\theta).
\tag{13}
\]
If \(V\) were curl-free, write \(V=\nabla h\). Discrete degree \(-1\)
gives \(h(s,e^\lambda z)-h(s,z)=C(s)\), so
\(h=c(s)\rho+H(s,\rho,\theta)\) with \(H\) \(\lambda\)-periodic.
Harmonicity gives
\(H_{\rho\rho}+H_\rho+\Delta_{S^2}H+c=0\). Every nonzero radial
Fourier frequency is excluded by its nonzero imaginary coefficient;
at zero frequency, all nonconstant spherical modes vanish and the
constant mode forces \(c=0\). Thus \(h\) is constant and \(V=0\).
Every nonzero critical leading tail is therefore vortical.

There is also a vector-level conclusion. Let
\[
B=\partial_sV+\frac12(z\cdot\nabla_zV+V).
\]
By (5), \(B\) is curl-free; because \(V\) is divergence-free, \(B\) is
also divergence-free. It inherits discrete degree \(-1\). The same
harmonic-gradient argument forces \(B=0\). Therefore the full leading
velocity, not just its vorticity, obeys the transport equation:
\[
V(s,r\theta)=r^{-1}P(\rho-s/2,\theta),
\qquad P(\cdot,\theta)\ \text{is }\lambda\text{-periodic}.
\tag{14}
\]
The DSS closure is the twisted shift
\[
P(\xi-S/2,\theta)=Q\,P(\xi,Q^{-1}\theta).
\tag{15}
\]

Define the unitary action
\((\mathcal U_QP)(\theta)=QP(Q^{-1}\theta)\). If
\(P(\xi,\theta)=\sum_{n\in\mathbb Z}e^{2\pi in\xi/\lambda}P_n(\theta)\),
(15) gives the exact mode-selection rule
\[
\boxed{\mathcal U_QP_n
=e^{-2\pi i n(S/2)/\lambda}P_n.}
\tag{16}
\]
For \(Q=I\), only radial Fourier modes with \(nS/(2\lambda)\in\mathbb Z\)
can occur. For a rotation by angle \(\varphi\), a vector-spherical-harmonic
mode of azimuthal weight \(m\) can occur only when its rotation eigenvalue
\(e^{-im\varphi}\) equals the radial phase in (16). This makes the
candidate's exact DSS rotation a testable constraint on its leading tail.
## 6. Approximate-profile residual condition

Suppose the left side of the profile equation equals a residual
\(\mathcal R\). Along the same sequence \(R_n\), define
\[
\mathcal R_{R_n}(s,z)=R_n^\alpha\mathcal R(s,R_nz).
\]
The proof above extends if
\(\mathcal R_{R_n}\to0\) in distributions on every compact annular
space-time region (or if its curl tends to zero there). A sufficient
condition for \(1\le p\le\infty\) is
\[
R^{\alpha-3/p}
\|\mathcal R\|_{L^p((0,S)\times RK)}\longrightarrow0
\]
for every compact annulus \(K\). In particular, a uniform residual
\(\mathcal R=O(r^{-\beta})\) with \(\beta>\alpha\) is sufficient. A
finite-radius residual bound alone is not sufficient; the decay must be
controlled as \(R\to\infty\).

## 7. Research implications and limitations

The result gives the following necessary tail alternatives for a nonzero
uniform log-periodic leading profile:
- \(\alpha=1\): a vortical traveling wave in \(\log r-s/2\), subject to
  the exact orthogonal twist (15) and Fourier compatibility (16);
- \(\alpha=3,4,5,\ldots\): a curl-free harmonic-gradient multipole;
- no other positive exponent is possible under the stated hypotheses.

For a proposed \(O(r^{-1})\) Alpöge–Buckmaster-type profile, this does not
create a contradiction. It says that if a uniform log-periodic leading
coefficient exists, it must collapse as a function of \(\log r-s/2\) and
obey the rotation twist. Once the actual profile/certificate data are
available, (14)–(16) give concrete diagnostics for checking that structure.

The theorem does **not** construct a profile, verify a numerical
certificate, establish smooth-data blow-up, or solve the Clay problem.
It does not cover tails with no uniform log-periodic leading profile,
intermittent tails, or approximate profiles whose annular residual does
not vanish. The Fourier/harmonic classification is conditional on the
stated smooth periodic leading coefficient.
## 8. Relation to neighboring audits

DSS_LOG_PERIODIC_LEADING_TAIL_AUDIT.md derives the \(\alpha=1\)
log-cylinder transport system and gives a toroidal leading-order example.
The present result adds the general-\(\alpha\) vorticity Floquet selection,
the harmonic-gradient exceptions, the global-flux removal of the
\(\alpha=2\) monopole, and the exact Fourier compatibility rule for
arbitrary \(Q\). LOG_RADIUS_DSS_FAR_FIELD_CYLINDER.md develops the
full log-cylinder pressure and subleading-correction operators; the
present weak-annular argument removes pressure from the leading
exponent-selection step.

## 9. Reproduction

Run:
~~~sh
python3 -B research/check_dss_log_periodic_general_exponent.py
~~~
The exact-rational checker verifies the rescaling powers, vorticity drift
coefficient, harmonic-mode exponents, the \(\alpha=3/2\) obstruction,
and the zero-flux monopole case. It checks algebraic bookkeeping only;
the distributional PDE argument and spherical-harmonic classification
are the mathematical proof.
