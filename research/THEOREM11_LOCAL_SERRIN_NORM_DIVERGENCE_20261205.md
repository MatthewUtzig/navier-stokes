# Theorem 1.1 forces divergence of the velocity Serrin-critical norm

**Date:** 2026-12-05
**Status:** rigorous corollary of the paper's Theorem 1.1 and the nontrivial DSS profile hypothesis; not an independent verification of the numerical certificate.

## 1. Key observation: local L4 convergence follows from global dot-H1 convergence

The whole-space theorem gives the similarity representation

[
u(t,x)=(1-t)^{-1/2}U(s,y),\qquad
s=-\log(1-t),\qquad y=x/\sqrt{1-t},
]

and the global estimate

[
\|\nabla(U(s)-W(s))\|_{L^2(\mathbb R^3)}
\leq A e^{-\kappa s},
\qquad 0<\kappa<1/4.
]

By the three-dimensional homogeneous Sobolev inequality,

[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
\leq C_S A e^{-\kappa s}.
]

For any fixed ball (B_\rho\subset\mathbb R^3), finite-volume Hölder gives

[
\begin{aligned}
\|U(s)-W(s)\|_{L^4(B_\rho)}
&\leq |B_\rho|^{1/12}
\|U(s)-W(s)\|_{L^6(B_\rho)}\\
&\leq D_\rho e^{-\kappa s},
\end{aligned}
]

where

[
D_\rho=|B_\rho|^{1/12}C_S A.
]

Thus global \(\dot H^1\) convergence gives exponentially fast local (L^4) convergence. No global (L^4) convergence of (U-W) is assumed.

## 2. A fixed ball has positive periodic profile mass

The profile (W) is smooth, nonzero, and relative-periodic with period (S>0) under a linear spatial isometry (Q).

Choose a point ((s_*,y_*)) with (W(s_*,y_*)\ne0), and fix any radius (\rho>\|y_*\|). Define

[
b_\rho(s)=\|W(s)\|_{L^4(B_\rho)},
\qquad
g_\rho(s)=b_\rho(s)^8.
]

Because (Q) preserves the centered ball (B_\rho), its volume measure, and the vector norm, (g_\rho) is (S)-periodic. Smoothness on the compact spatial ball implies (b_\rho) is bounded and continuous in (s).

The nonzero point lies inside (B_\rho). Continuity in space and time makes (b_\rho(s)>0) on a nonempty time interval. Periodicity therefore gives

[
M_\rho:=\int_0^S g_\rho(s)\,ds
\quad\text{with}\quad
0<M_\rho<\infty.
]

This positive local period mass does not require a global lower bound on the velocity profile.

## 3. Exponentially bounded accumulation error

Set

[
a_\rho(s)=\|U(s)\|_{L^4(B_\rho)},
\qquad
K_\rho=\sup_s b_\rho(s)<\infty.
]

The reverse triangle inequality and Section 1 give

[
|a_\rho(s)-b_\rho(s)|
\leq D_\rho e^{-\kappa s}.
]

The eighth-power mean-value inequality yields

[
|a_\rho(s)^8-b_\rho(s)^8|
\leq
8(K_\rho+D_\rho e^{-\kappa s})^7
D_\rho e^{-\kappa s}.
]

Integrating the right-hand side gives the explicit finite tail bound

[
\int_{s_0}^{\infty}|a_\rho(s)^8-g_\rho(s)|\,ds
\leq
\frac{(K_\rho+D_\rho e^{-\kappa s_0})^8-K_\rho^8}{\kappa}
=:R_\rho(s_0).
]

Consequently, for every integer (N\geq1),

[
\boxed{
\left|
\int_{s_0}^{s_0+NS}
\|U(s)\|_{L^4(B_\rho)}^8\,ds
-NM_\rho
\right|
\leq R_\rho(s_0).
}
]

Since the global spatial norm dominates its restriction to (B_\rho),

[
\int_{s_0}^{s_0+NS}
\|U(s)\|_{L^4(\mathbb R^3)}^8\,ds
\geq NM_\rho-R_\rho(s_0).
]

The global similarity-time Serrin integral therefore diverges at least linearly in the number of DSS periods.

## 4. Return to the physical Serrin norm

The velocity scaling gives

[
\|u(t)\|_{L^4_x}
=(1-t)^{-1/8}\|U(s)\|_{L^4_y}.
]

Since (dt=(1-t)\,ds),

[
\boxed{
\|u(t)\|_{L^4_x}^8\,dt
=\|U(s)\|_{L^4_y}^8\,ds.
}
]

The pair (p=8,q=4) satisfies the three-dimensional Serrin critical relation

[
\frac{2}{8}+\frac{3}{4}=1.
]

It follows that

[
\int_0^1\|u(t)\|_{L^4(\mathbb R^3)}^8\,dt
=
\int_0^\infty\|U(s)\|_{L^4(\mathbb R^3)}^8\,ds
=\infty.
]

More quantitatively, as (t\uparrow1), the truncated physical integral has a lower bound of the form

[
\int_0^t\|u(r)\|_4^8\,dr
\geq
\frac{M_\rho}{S}|\log(1-t)|-O(1).
]

This is a direct failure of the velocity Serrin integrability condition for the constructed solution. It is consistent with finite-time breakdown and gives a standard critical-norm witness, not a new independent construction of blow-up.

## 5. Why the local argument matters

The result avoids a tempting but unjustified step: global \(\dot H^1\) convergence does not by itself imply global (L^4) convergence on (mathbb R^3). Instead:

1. Use Sobolev to obtain global (L^6) convergence.
2. Restrict to a fixed finite ball and use (L^6\to L^4(B_\rho)).
3. Use the nonzero periodic profile to obtain positive local period mass.
4. Compare local norms, then bound the global norm below by the local norm.

No far-field estimate for (U-W) is needed.

## 6. Scope and caveats

- The argument uses the whole-space version of Theorem 1.1 and its global \(\dot H^1\) convergence estimate.
- The ball is centered at the origin so it is preserved by the linear isometry in the DSS relation.
- The profile must be nonzero and smooth; the positive mass is local.
- The global (L^4) norm of the error is never asserted to converge.
- The result is conditional on the paper's profile and solution construction. It does not verify the missing numerical certificate or the formal proof-to-certificate bridge.

**Classification:** rigorous local-to-global Serrin obstruction derived from Theorem 1.1; the solution's velocity (L^8_tL^4_x) norm diverges with an explicit positive per-period lower bound.
