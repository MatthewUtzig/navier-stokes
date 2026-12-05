# Moving-torus Fourier mode system for backward similarity variables

**Date:** 2026-12-05

**Status:** exact Fourier-coordinate identities for smooth periodic solutions; not a blow-up or regularity theorem.

**Parent:** \`FIXED_TORUS_SELF_SIMILAR_DOMAIN_AUDIT.md\` and the fixed-torus pullback equation merged in PR #137.

## 1. Physical Fourier basis and the moving similarity lattice

Let \(u,p\) be a smooth unforced incompressible solution on
\[
\mathbb T_L^3=\mathbb R^3/(L\mathbb Z)^3,
\qquad
\partial_tu+(u\cdot\nabla)u=-\nabla p+\nu\Delta u,
\qquad \nabla\cdot u=0.
\]
Write \(\kappa=2\pi/L\), \(\tau=T-t\), \(s=-\log(\tau/T)\), and
\[
r(s)=\sqrt{\tau}=\sqrt T\,e^{-s/2},\qquad
y=x/r(s),\qquad
W(s,y)=r(s)u(t,r(s)y),\qquad P(s,y)=\tau p(t,r(s)y).
\]
The similarity torus has side length
\[
\ell(s)=L/r(s),\qquad \ell'(s)=\ell(s)/2.
\]
Expand the physical fields in the fixed physical Fourier basis:
\[
u(t,x)=\sum_{n\in\mathbb Z^3}\widehat u_n(t)e^{i\kappa n\cdot x},
\qquad
p(t,x)=\sum_{n\in\mathbb Z^3}\widehat p_n(t)e^{i\kappa n\cdot x}.
\]
Then
\[
W(s,y)=\sum_n V_n(s)e^{ik_n(s)\cdot y},
\qquad
V_n(s)=r(s)\widehat u_n(t),
\qquad
k_n(s)=r(s)\kappa n.
\]
The pressure coefficients are \(P_n(s)=r(s)^2\widehat p_n(t)\). The phase is unchanged:
\[
e^{ik_n(s)\cdot y}=e^{i\kappa n\cdot x}.
\]
Thus the moving similarity lattice is exactly the fixed physical Fourier basis expressed in \(y\)-coordinates.

## 2. Exact cancellation in the moving Fourier basis

Since \(r'/r=-1/2\),
\[
k_n'(s)=-\tfrac12 k_n(s).
\]
For each Fourier mode,
\[
\partial_s\!\left(V_n(s)e^{ik_n(s)\cdot y}\right)
=
\left(V_n'+i(k_n'\cdot y)V_n\right)e^{ik_n\cdot y},
\]
whereas
\[
\tfrac12 y\cdot\nabla_y\!\left(V_ne^{ik_n\cdot y}\right)
=
\tfrac i2(y\cdot k_n)V_ne^{ik_n\cdot y}.
\]
The \(y\)-dependent terms cancel exactly. Therefore
\[
\boxed{
W_s+\tfrac12y\cdot\nabla_yW
=\sum_n V_n'(s)e^{ik_n(s)\cdot y}.
}
\]
This is the Fourier-space form of the moving-periodicity identity: \(W_s\) and \(y\cdot\nabla W\) need not separately be periodic on the moving cell, but their indicated combination is periodic.

The linear similarity term contributes
\[
W_s+\tfrac12W+\tfrac12y\cdot\nabla W
=
\sum_n\left(V_n'+\tfrac12V_n\right)e^{ik_n\cdot y}.
\]
The chain rule gives the independent physical-coordinate check:
\[
V_n'+\tfrac12V_n
=r^3\partial_t\widehat u_n(t),
\]
because \(r'=-r/2\) and \(dt/ds=\tau=r^2\).

## 3. Exact Fourier-mode Navier–Stokes system

For smooth fields, the physical Fourier equation is
\[
\partial_t\widehat u_n
+i\sum_{m+\ell=n}
(\widehat u_m\cdot\kappa\ell)\widehat u_\ell
=
-i\kappa n\,\widehat p_n
-\nu\kappa^2|n|^2\widehat u_n.
\]
Multiplication by \(r^3\), together with the coefficient identities above, yields
\[
V_n'+\tfrac12V_n
+i\sum_{m+\ell=n}(V_m\cdot k_\ell)V_\ell
=
-ik_nP_n-\nu|k_n|^2V_n.
\]
For \(n\ne0\), define the Leray matrix
\[
\Pi_n=I-\frac{n\otimes n}{|n|^2}.
\]
Since \(k_n(s)=r(s)\kappa n\) is a positive scalar multiple of \(n\),
\[
I-\frac{k_n(s)\otimes k_n(s)}{|k_n(s)|^2}=\Pi_n
\]
is independent of similarity time. Eliminating pressure gives
\[
\boxed{
V_n'+\tfrac12V_n
+i\Pi_n\sum_{m+\ell=n}(V_m\cdot k_\ell)V_\ell
=-\nu|k_n|^2V_n,\qquad n\ne0.
}
\]
The divergence constraint is \(n\cdot V_n=0\). The zero mode is treated separately: the physical mean velocity is conserved, so \(V_0'+\tfrac12V_0=0\); the zero-mode convective sum vanishes by incompressibility.

These identities are exact for smooth periodic solutions (and for consistently formed finite Galerkin truncations). For infinite Fourier series, smoothness supplies the convergence needed to justify the convolutions.

## 4. Spectral energy identity

With Fourier coefficients normalized so that Parseval reads
\(\|u\|_{L^2(\mathbb T_L^3)}^2=L^3\sum_n|\widehat u_n|^2\), the mode equation and the skew-symmetry of the divergence-free convective term give
\[
\frac{d}{ds}\frac12\sum_n|V_n|^2
+\frac12\sum_n|V_n|^2
+\nu\sum_n|k_n(s)|^2|V_n|^2=0.
\]
Multiplying by \(e^s\) and using \(e^sr(s)^2=T\),
\[
\boxed{
\frac{d}{ds}\left(\frac12e^s\sum_n|V_n|^2\right)
+\nu T\kappa^2\sum_n|n|^2|V_n|^2=0.
}
\]
The physical kinetic energy is
\[
E(t)=\frac{L^3}{2\tau}\sum_n|V_n|^2
=\frac{L^3}{2T}e^s\sum_n|V_n|^2.
\]
Multiplying the boxed identity by \(L^3/T\) gives
\[
\frac{dE}{ds}+\nu L^3\kappa^2\sum_n|n|^2|V_n|^2=0.
\]
The second term here is the physical viscous dissipation multiplied by \(dt/ds=\tau\). Thus the moving-basis Fourier calculation recovers the physical energy equality without treating the similarity lattice as fixed.

## 5. Spectral-resolution and viscous-window consequences

The similarity-coordinate wave number is
\[
|k_n(s)|=\frac{2\pi\sqrt T}{L}e^{-s/2}|n|.
\]
A fixed physical Fourier cutoff \(|n|\le N\) therefore has maximum similarity wave number tending to zero. To retain a fixed similarity wave number \(K>0\), the physical cutoff must satisfy
\[
N(s)\ \ge\ \frac{KL}{2\pi\sqrt T}e^{s/2}.
\]
Likewise, to keep the similarity-time viscous damping rate
\(\nu|k_n(s)|^2\) at least \(\lambda>0\), one needs
\[
|n|\ \ge\
\frac{L\sqrt{\lambda}}{2\pi\sqrt{\nu T}}e^{s/2}.
\]
Thus physical Fourier indices representing a fixed similarity-scale feature, or a fixed similarity-scale viscous window, must grow like \(e^{s/2}\) as \(t\uparrow T\).

This is a necessary resolution law for numerical studies of periodic self-similar concentration. A fixed-resolution physical Fourier truncation becomes progressively under-resolved in similarity coordinates; an apparent absence of high-frequency growth at fixed \(N\) cannot rule out a shrinking-scale mechanism. For every fixed mode \(n\), \(|k_n(s)|\to0\) and its similarity-time viscous damping rate tends to zero; the relevant high-frequency window moves to increasing physical indices.

## 6. Scope and research use

No discrete-self-similar profile-existence hypothesis is used: these are coordinate and Fourier identities for any smooth periodic solution on the fixed physical torus. The result complements [PR #137](https://github.com/MatthewUtzig/navier-stokes/pull/137), which derives the fixed-torus pullback equation, and is distinct from [PR #60](https://github.com/MatthewUtzig/navier-stokes/pull/60), which studies a conditional log-periodic far-field trace and period-averaged energy balance.

The result supplies a direct bridge between:
- the physical periodic Fourier basis;
- the expanding similarity-coordinate torus;
- the periodic combination \(W_s+\tfrac12y\cdot\nabla W\);
- the time-dependent Fourier-mode equations and their fixed Leray projectors;
- the physical energy budget and the moving high-frequency window.

It does **not** construct a singular solution, prove a cascade, or exclude blow-up. In particular, the fact that \(|k_n(s)|\) decays for each fixed \(n\) does not control modes with \(n=n(s)\) growing like \(e^{s/2}\). The unresolved research problem is to control or construct transfer into that moving high-frequency window while satisfying the exact energy and pressure constraints.
