# Quantitative outer-transition debt for compact radial swirl cutoffs

Date: 2026-12-06 UTC

Status: rigorous one-dimensional variation lemma for the weighted flux coefficient; not a Navier–Stokes blow-up or regularity result.

## 1. Setup

For the axisymmetric swirl quotient \(\xi=u^\theta/r\), the radial-flux identity is
\[
\int_R^{R_*}\varphi(r)r[-\partial_r(r\xi^2)]\,dr
=-[\varphi r^2\xi^2]_{R}^{R_*}
+\int_R^{R_*}(r^2\varphi)' \xi^2\,dr.
\]
Write \(q(r)=r^2\varphi(r)\). The bulk coefficient is \(q'\), and the boundary flux must be retained.

Consider any nonnegative \(C^1\) cutoff satisfying
\[
\varphi(r)=1\quad(0\le r\le R),\qquad
\varphi(r)=0\quad(r\ge R_*),\qquad R_*<\infty.
\]
Then \(q(R)=R^2\), \(q(R_*)=0\), and \(q\ge0\).

## 2. Quantitative negative-variation lemma

For \(g\in\mathbb R\), write \(g_+=\max(g,0)\). The fundamental theorem of calculus gives
\[
\int_R^{R_*}(q')_+\,dr-\int_R^{R_*}(-q')_+\,dr
=\int_R^{R_*}q'(r)\,dr=-R^2.
\]
Consequently
\[
\boxed{\displaystyle
\int_R^{R_*}(-q')_+\,dr
=R^2+\int_R^{R_*}(q')_+\,dr
\ge R^2.}
\tag{2.1}
\]
This is stronger than merely saying that \(q'\) is negative somewhere: every compact cutoff equal to one on the core incurs at least \(R^2\) total negative variation in its outer transition. Any non-monotonicity of \(q\) in that transition increases the debt.

Equality in (2.1) holds exactly when \(q'\le0\) almost everywhere on \([R,R_*]\). For a \(C^1\) cutoff joined to the constant core, \(q'(R)=2R>0\); hence equality cannot hold for such a cutoff, and the negative variation is strictly larger than \(R^2\).

The statement is scale-sharp: under \(r=R s\), the lower bound is \(R^2\) times a dimensionless variation bound.

## 3. What this does and does not imply

The lemma quantifies the unavoidable sign-changing coefficient in a compact localization. It does **not** imply a lower bound for
\[
\int_R^{R_*}(-q')_+\xi^2\,dr\,dz,
\]
because an actual swirl field might be small on the transition annulus. Nor does it upper-bound that weighted term. A PDE argument must control the placement and transport of \(\xi^2\), retain the boundary flux, or derive a compensating term from the coupled meridional/pressure equations.

Thus a proposed localized positivity argument cannot make the transition debt disappear by choosing a more gradual compact cutoff: its unweighted coefficient variation is bounded below at the core scale.

## 4. Exact-rational regression

The companion checker \`check_axisymmetric_cutoff_transition_variation_20261206.py\` checks the signed-variation identity on rational piecewise-linear profiles, verifies the \(R^2\) scaling for several rational radii, and checks that any positive variation in the transition adds one-for-one to the required negative variation. This is an algebraic regression for the one-dimensional lemma, not a PDE simulation.

## 5. Classification

- **PROVED:** total negative variation of the localized bulk coefficient is at least \(R^2\).
- **PROVED:** any positive variation in the transition increases the negative-variation requirement by the same amount.
- **OPEN:** PDE control of the transition-weighted swirl and its coupling to pressure/meridional transport.
- **NOT CLAIMED:** a singular solution, a counterexample, or a blow-up theorem.
