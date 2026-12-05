# Local relative-energy Caccioppoli budget for DSS-to-BKM transfer

**Date:** 2026-12-05

**Status:** conditional local-energy theorem and exact-rational sufficient-condition checker.

**Target:** unforced three-dimensional incompressible Navier–Stokes.

## 1. Purpose

A local BKM-transfer criterion can turn a sufficiently small periodwise
spacetime-gradient error into a positive BKM contribution on every late
similarity period. The missing analytical step is to obtain that gradient
error from quantities that can be controlled by a localized perturbation
argument.

This note supplies the exact localized relative-energy identity and an
explicit Caccioppoli budget. It does **not** prove that the required boundary
flux, pressure, residual, or initial-mismatch receipts are small for the
candidate profile. Those remain separate PDE obligations.

## 2. Similarity equation and perturbation

Use backward similarity variables
\[
s=\log\frac{T}{T-t},\qquad y=\frac{x}{\sqrt{T-t}},\qquad
u(t,x)=(T-t)^{-1/2}U(s,y).
\]
The rescaled unforced equation is
\[
\partial_s U-\Delta U+(U\cdot\nabla)U
+\frac12 U+\frac12(y\cdot\nabla)U+\nabla P=0,
\qquad \nabla\cdot U=0.
\]

Let \(W\) be a divergence-free comparison profile, with pressure \(Q\), and
define its residual by
\[
R_W=\partial_s W-\Delta W+(W\cdot\nabla)W
+\frac12 W+\frac12(y\cdot\nabla)W+\nabla Q.
\]
For \(E=U-W\) and \(\Pi=P-Q\), subtraction gives
\[
\begin{aligned}
\partial_s E-\Delta E
 +(W\cdot\nabla)E+(E\cdot\nabla)W+(E\cdot\nabla)E\\
 +\frac12 E+\frac12(y\cdot\nabla)E+\nabla\Pi=-R_W,
 \qquad \nabla\cdot E=0.
\end{aligned}
\]
The sign of \(R_W\) is fixed by this definition. If \(W\) is an exact
DSS profile, then \(R_W=0\).

## 3. Exact localized identity

Fix \(R>0\) and a cutoff
\[
0\leq\phi\leq1,\qquad
\phi\in C_c^\infty(B_{2R}),\qquad \phi\equiv1\text{ on }B_R.
\]
Write \(A_\phi=\operatorname{supp}\nabla\phi\), and define
\[
C_\phi=\|\nabla\phi\|_\infty,\qquad
D_\phi=\|y\cdot\nabla\phi\|_\infty.
\]
For smooth divergence-free \(E,W\), multiplication by \(\phi^2E\) and
integration over space gives
\[
\begin{aligned}
\frac12\frac{d}{ds}\int\phi^2|E|^2
+\int\phi^2|\nabla E|^2
={}&-2\int\phi\,E_j\,\partial_iE_j\,\partial_i\phi\\
&+\int\phi(W\cdot\nabla\phi)|E|^2
+\int\phi(E\cdot\nabla\phi)|E|^2\\
&-\int\phi^2(E\cdot\nabla W)\cdot E
+\frac14\int\phi^2|E|^2\\
&+\frac12\int\phi(y\cdot\nabla\phi)|E|^2
+2\int\phi\Pi E\cdot\nabla\phi\\
&-\int\phi^2R_W\cdot E.
\end{aligned}
\tag{3.1}
\]
All spatial integrals are over \(\mathbb R^3\); cutoff support makes them
local. In particular, the pressure term is retained rather than discarded.

The coefficient \(+1/4\) on the right is important. Indeed,
\[
\int\phi^2 E\cdot\left(\frac12E+\frac12y\cdot\nabla E\right)
=-\frac14\int\phi^2|E|^2
-\frac12\int\phi(y\cdot\nabla\phi)|E|^2.
\]
Thus the backward-similarity drift is not an \(L^2\) damping term in this
unweighted local energy identity.

For the diffusion cutoff term, Young's inequality gives
\[
2\left|\int\phi E_j\partial_iE_j\partial_i\phi\right|
\leq\frac12\int\phi^2|\nabla E|^2
+2\int|\nabla\phi|^2|E|^2.
\]
Let
\[
\Gamma_W=\sup_{s\in I}\|\nabla W(s)\|_{L^\infty(B_{2R})},
\qquad
M_W=\sup_{s\in I}\|W(s)\|_{L^\infty(A_\phi)}.
\]
Hölder's inequality on the pressure term yields
\[
\int_{A_\phi}|\Pi||E|
\leq\|\Pi\|_{L^{3/2}(A_\phi)}\|E\|_{L^3(A_\phi)}.
\]
Consequently,
\[
\begin{aligned}
\frac12\frac{d}{ds}\int\phi^2|E|^2
+\frac12\int\phi^2|\nabla E|^2
\leq{}&
\left(\frac14+\Gamma_W\right)\|E\|_{L^2(B_{2R})}^2\\
&+\left(2C_\phi^2+C_\phi M_W+\frac12D_\phi\right)
 \|E\|_{L^2(A_\phi)}^2\\
&+C_\phi\|E\|_{L^3(A_\phi)}^3\\
&+2C_\phi\|\Pi\|_{L^{3/2}(A_\phi)}
                 \|E\|_{L^3(A_\phi)}\\
&+\|R_W\|_{L^2(B_{2R})}\|E\|_{L^2(B_{2R})}.
\end{aligned}
\tag{3.2}
\]

## 4. Periodwise Caccioppoli estimate

Let \(I_n=[s_n,s_n+P]\) be a complete similarity period of length \(P>0\).
Define the time-integrated receipts
\[
\begin{aligned}
E_{2,B,n}&=\int_{I_n}\|E(s)\|_{L^2(B_{2R})}^2\,ds,\\
E_{2,A,n}&=\int_{I_n}\|E(s)\|_{L^2(A_\phi)}^2\,ds,\\
E_{3,A,n}&=\int_{I_n}\|E(s)\|_{L^3(A_\phi)}^3\,ds,\\
\mathcal P_n&=\int_{I_n}
 \|\Pi(s)\|_{L^{3/2}(A_\phi)}\|E(s)\|_{L^3(A_\phi)}\,ds,\\
\mathcal R_n&=\int_{I_n}
 \|R_W(s)\|_{L^2(B_{2R})}\|E(s)\|_{L^2(B_{2R})}\,ds.
\end{aligned}
\]
Set
\[
\begin{aligned}
\mathcal B_n={}&
\left(\frac14+\Gamma_W\right)E_{2,B,n}\\
&+\left(2C_\phi^2+C_\phi M_W+\frac12D_\phi\right)E_{2,A,n}\\
&+C_\phi E_{3,A,n}+2C_\phi\mathcal P_n+\mathcal R_n.
\end{aligned}
\tag{4.1}
\]
Integrating (3.2), dropping the nonnegative terminal cutoff energy, and
using \(\phi=1\) on \(B_R\) gives
\[
\boxed{
G_n^2:=
\int_{I_n}\int_{B_R}|\nabla E|^2\,dy\,ds
\leq
\|\phi E(s_n)\|_{L^2}^2+2\mathcal B_n.
}
\tag{4.2}
\]

This is the local \(L^2_sH^1_y(B_R)\) estimate needed by the local BKM
transfer. It is valid for smooth solutions on the period and finite receipts
in (4.1). It does not assume global \(\dot H^1\) convergence.

## 5. Explicit sufficient condition for BKM divergence

Let
\[
A_R\leq
\int_{I_n}\|\operatorname{curl}W(s)\|_{L^2(B_R)}^2\,ds
\]
be a positive, uniform profile enstrophy-mass lower receipt on every period,
and suppose the weak-profile global bound holds:
\[
\int_{\mathbb R^3}|\nabla W(s,y)|_{\mathrm{op}}^2\,dy\leq C_G
\quad\text{for a.e. }s.
\]
Because \(W(s)\in L^6(\mathbb R^3)\), its weak gradient is globally in \(L^2\), and \(\nabla\cdot W=0\), the homogeneous Hodge identity gives
\[
\int_{\mathbb R^3}|\operatorname{curl}W|^2\,dy
=\int_{\mathbb R^3}|\nabla W|_{\mathrm{HS}}^2\,dy
\leq3C_G.
\]
The last inequality uses \(|\nabla W|_{\mathrm{HS}}^2\leq3|\nabla W|_{\mathrm{op}}^2\) in dimension three. Restricting the vorticity integral to \(B_R\) therefore yields
\[
\|\operatorname{curl}W(s)\|_{L^2(B_R)}^2\leq3C_G,
\]
so
\[
\int_{I_n}\|\operatorname{curl}W(s)\|_{L^2(B_R)}\,ds
\geq\frac{A_R}{\sqrt{3C_G}}.
\]
The norm convention is important: factor 3 is justified here by the **global** Hodge identity plus the global operator-norm receipt. It is not a pointwise/local-ball inequality. A pure rigid-rotation gradient has \(|\operatorname{curl}W|^2=4|\nabla W|_{\mathrm{op}}^2\) pointwise, so a factor 3 cannot be used if only a local operator-norm integral is known. The exact matrix witness in the checker records this distinction. Combining (4.2) with
\[
\int_{I_n}\|\operatorname{curl}E(s)\|_{L^2(B_R)}\,ds
\leq\sqrt{2P}\,G_n
\]
shows that a sufficient condition is
\[
\boxed{
\limsup_{n\to\infty}
\left(\|\phi E(s_n)\|_2^2+2\mathcal B_n\right)^{1/2}
<
\frac{A_R}{\sqrt{6PC_G}}.
}
\tag{5.1}
\]
Under (5.1), there is a constant \(c_R>0\) such that every sufficiently
late period satisfies
\[
\int_{I_n}\|\operatorname{curl}U(s)\|_\infty\,ds\geq c_R.
\]
The similarity-time integral therefore diverges over infinitely many
periods. Since \(ds=dt/(T-t)\) and
\(\|\omega(t)\|_\infty=(T-t)^{-1}\|\operatorname{curl}U(s)\|_\infty\),
this is exactly divergence of the physical-time BKM integral.

The exact-rational checker in
check_dss_local_relative_energy_caccioppoli.py accepts upper receipts for
all terms in (4.1), computes the right side of (4.2), and certifies (5.1)
with outward rational square-root bounds. It uses
\[
|B_R|<\frac{88}{21}R^3
\]
from \(\pi<22/7\) to produce a conservative per-period BKM lower bound.

## 6. Why local \(L^2\) mismatch alone cannot close the estimate

The cubic annular flux in (3.2) is not controlled by local \(L^2\) size.
Choose a nonzero divergence-free \(v\in C_c^\infty(B_1)\), for example
\(v=\operatorname{curl}(0,0,\psi)\), and choose \(y_0\in A_\phi\).
For sufficiently large \(\lambda\), define
\[
E_\lambda(y)=\lambda^{1+\varepsilon}
v(\lambda(y-y_0)),\qquad 0<\varepsilon<\frac12.
\]
It remains divergence-free and is supported in the cutoff annulus. Direct
scaling gives
\[
\begin{aligned}
\|E_\lambda\|_2^2
 &=\lambda^{-1+2\varepsilon}\|v\|_2^2\longrightarrow0,\\
\|\nabla E_\lambda\|_2^2
 &=\lambda^{1+2\varepsilon}\|\nabla v\|_2^2\longrightarrow\infty,\\
\|E_\lambda\|_3^3
 &=\lambda^{3\varepsilon}\|v\|_3^3\longrightarrow\infty.
\end{aligned}
\]
The same exponents hold for period integrals if the field is held constant
in similarity time. This is a functional scaling obstruction, **not** a
Navier–Stokes solution or PDE counterexample. It proves that no estimate
controlling the local gradient receipt from local \(L^2\) size alone can hold
for arbitrary divergence-free perturbation fields.

## 7. Exact remaining proof obligations

The estimate isolates the quantities that must be controlled to turn a
profile into a local BKM blowup argument:

1. A uniform positive profile enstrophy-mass receipt \(A_R\).
2. A uniform phasewise gradient bound \(C_G\).
3. A small initial cutoff mismatch at the beginning of every sufficiently
   late similarity period.
4. The annular cubic flux \(E_{3,A,n}\).
5. The nonlocal pressure/error product \(\mathcal P_n\), including any
   harmonic or far-field pressure contribution.
6. The profile residual pairing \(\mathcal R_n\).
7. Uniform bounds on \(W\), \(\nabla W\), and the fixed cutoff constants.

A localized pressure decomposition or a PDE stability theorem may control
some of these receipts, but neither is supplied here. In particular, (5.1)
is a conditional sufficient criterion; it does not prove that the
Alpöge–Buckmaster profile exists, that its external certificate is correct,
or that an exact Navier–Stokes solution satisfies the required small-flux
budget.
