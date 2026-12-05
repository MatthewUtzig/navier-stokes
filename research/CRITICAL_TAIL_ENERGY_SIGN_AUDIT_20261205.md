# Critical-tail energy identity: sign audit and correction

**Date:** 2026-12-05  
**Status:** exact algebraic correction under the smooth periodic-profile hypotheses; not a profile-existence or blow-up theorem.

## Summary

The previously recorded finite-radius identity
\[
E(R)+4\nu G(R)=R E'(R)+\mathcal R(R)
\]
has the wrong sign on the viscous term. Pairing the stated backward profile equation with \(W\), integrating over one similarity period and a ball, and using the outward-normal convention gives
\[
\boxed{E(R)-4\nu G(R)=R E'(R)+\mathcal R(R).}
\]

The remainder is unchanged:
\[
\begin{aligned}
\mathcal R(R)={}&
2\int_0^P\int_{\partial B_R}|W|^2W\cdot n\,dS\,ds\\
&+4\int_0^P\int_{\partial B_R}(q-c(s))W\cdot n\,dS\,ds\\
&-4\nu\int_0^P\int_{\partial B_R}W\cdot\partial_nW\,dS\,ds.
\end{aligned}
\]

The correction reverses the sign of the finite part:
\[
\boxed{E(R)=LR+4\nu G_\infty+o(1),}
\]
not \(LR-4\nu G_\infty+o(1)\).

## 1. Direct derivation

Use
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0.
\]

At a fixed time \(s\), define
\[
\begin{aligned}
M_s(R)&=\int_{B_R}|W|^2\,dy,\\
G_s(R)&=\int_{B_R}|\nabla W|^2\,dy,\\
S_s(R)&=\int_{\partial B_R}|W|^2\,dS,\\
C_s(R)&=\int_{\partial B_R}|W|^2W\cdot n\,dS,\\
P_s(R)&=\int_{\partial B_R}(q-c(s))W\cdot n\,dS,\\
D_s(R)&=\int_{\partial B_R}W\cdot\partial_nW\,dS.
\end{aligned}
\]

Pairing the equation with \(W\) gives
\[
\frac12\partial_s M_s(R)
+\frac14\big(RS_s(R)-M_s(R)\big)
+\frac12 C_s(R)+P_s(R)
=-\nu G_s(R)+\nu D_s(R).
\]

The sign on the right is fixed by
\[
\int_{B_R}\Delta W\cdot W\,dy
=-G_s(R)+D_s(R).
\]

Integrate over \(s\in[0,P]\). The time-endpoint term vanishes because
\(W(P,y)=U W(0,U^{-1}y)\), with \(U\) orthogonal and \(B_R\) rotation invariant. Multiplication by four and rearrangement yield
\[
E(R)-4\nu G(R)
=R S(R)+2C(R)+4P(R)-4\nu D(R),
\]
which is the corrected identity with \(E'(R)=S(R)\).

## 2. Independent cutoff cross-check

The localized profile energy identity has the drift contribution
\[
-\frac14E_R-\frac14D_R,
\qquad
D_R=\int |W|^2\,y\cdot\nabla(\chi_R^2)\,dy,
\]
and the viscous contribution \(+\nu G_R\), up to the explicitly tracked flux terms.

For a sharp-ball limit, \(D_R\) corresponds to \(-R S(R)\). The leading balance is therefore
\[
E(R)-R S(R)=4\nu G(R)+\text{boundary remainder},
\]
equivalent to the corrected spherical identity. This agrees with CUTOFF_PROFILE_ENERGY_IDENTITY.md and the \(E_R+D_R\) cutoff calculation.

## 3. Correct finite-part consequences

Set \(F(R)=E(R)/R\). The corrected identity implies
\[
F'(R)
=-\frac{4\nu G(R)+\mathcal R(R)}{R^2}.
\]

If \(|\mathcal R(R)|\le C_{\mathcal R}/R\) and
\(G(R)\uparrow G_\infty<\infty\), then \(F(R)\to L\ge0\) and
\[
E(R)=LR+4\nu G_\infty+o(1).
\]

With the quantitative exterior-gradient bound
\(G_\infty-G(R)\le C_G/R\), the finite-part estimate remains
\[
\left|E(R)-LR-4\nu G_\infty\right|
\le\frac{2\nu C_G+C_{\mathcal R}/2}{R}.
\]

The every-sphere trace formula becomes
\[
S(R)-L
=\frac{E(R)-LR-4\nu G_\infty
+4\nu(G_\infty-G(R))-\mathcal R(R)}{R}.
\]
Consequently the previous absolute estimate is unchanged:
\[
|S(R)-L|
\le\frac{6\nu C_G+\tfrac32 C_{\mathcal R}}{R^2}.
\]

The shell-average conclusion
\[
\frac1R\int_R^{2R}S(\rho)\,d\rho\longrightarrow L
\]
also remains valid.

## 4. Important change: the \(L=0\) case

The former argument that \(L=0\) forces \(G_\infty=0\) used the incorrect negative finite part and must be withdrawn.

With the corrected sign,
\[
L=0\quad\Longrightarrow\quad
E(R)\longrightarrow4\nu G_\infty.
\]
By monotone convergence, this says
\[
W\in L^2([0,P]\times\mathbb R^3),\qquad
\int_0^P\int_{\mathbb R^3}|W|^2=4\nu G_\infty.
\]

If \(G_\infty=0\), spatial decay gives \(W\equiv0\). The corrected identity alone does not exclude \(G_\infty>0\). The separate strong-profile argument in **DSS_L2_TAIL_EXCLUSION_VIA_ESS_20261205.md** supplies the needed exclusion: it upgrades the \(L=0\) branch to \(L^\infty_sL^2_y\), then \(L^\infty_sL^3_y\), and invokes the Escauriaza--Seregin--Šverák endpoint criterion and DSS recurrence. Thus \(L>0\) for a nonzero profile satisfying those full strong hypotheses, not from the scalar identity alone.

The positive every-sphere lower bound \(S(R)\ge L/2\) remains valid **conditionally on \(L>0\)**. If \(L=0\), the trace estimate instead gives \(S(R)=O(R^{-2})\).

## 5. Regression and scope

The exact-rational regression was corrected to use
\[
E=LR+4\nu G_\infty+\eta/R,\qquad
G=G_\infty-\gamma/R,\qquad
S=(E-4\nu G-\mathcal R)/R.
\]
It checks the finite-part error, the every-sphere trace error, and the radius threshold when \(L>0\). An additional scalar consistency case verifies that the corrected identity algebraically permits \(L=0\) with \(G_\infty>0\); this is not asserted to be a Navier–Stokes profile.

The regression passed in exact rational arithmetic. It verifies algebra only, not the PDE, the profile hypotheses, or the existence of an \(L^2\) DSS profile.

No blow-up theorem follows from this correction. Its value is to remove a false positivity inference and make the certificate diagnostics mathematically consistent before they are used in the unforced blow-up audit.
