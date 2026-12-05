# Moving-lattice derivative identity for a physical periodic box

**Date:** 2026-12-05
**Status:** exact coordinate identity; not a blow-up or regularity theorem.
**Parent:** `FIXED_TORUS_SELF_SIMILAR_DOMAIN_AUDIT.md`.

## 1. Setup

Let the physical solution be periodic on `T_L^3 = R^3/(L Z)^3`. Set
[
\tau=T-t,\qquad s=-\log(\tau/T),\qquad y=x/\sqrt{\tau},
\qquad u(t,x)=\tau^{-1/2}W(s,y),\quad p(t,x)=\tau^{-1}P(s,y).
]
The rescaled period is
[
\ell(s)=L/\sqrt{\tau}=(L/\sqrt T)e^{s/2},\qquad \ell'(s)=\ell(s)/2.
]
Thus the exact periodicity constraint is
[
W(s,y+\ell(s)e_j)=W(s,y).
]

## 2. Derivative of a moving-periodic field

Differentiate the periodicity identity in (s), remembering that the period itself moves:
[
W_s(s,y+\ell e_j)+\ell'\partial_jW(s,y+\ell e_j)=W_s(s,y).
]
Using periodicity of the spatial derivative and (ell'=\ell/2),
[
W_s(s,y+\ell e_j)-W_s(s,y)=-\frac{\ell}{2}\partial_jW(s,y).
]
So (W_s) at fixed (y) is generally **not** periodic on the moving cell.

For the similarity drift,
[
(y+\ell e_j)\cdot\nabla W(s,y+\ell e_j)
-y\cdot\nabla W(s,y)=\ell\partial_jW(s,y).
]
Consequently the combination
[
\boxed{\;W_s+\frac12 y\cdot\nabla W\;}
]
is periodic on the moving lattice: the two non-periodic increments cancel exactly. This is a useful consistency check for any moving-torus similarity formulation.

## 3. Transformed equation

Direct differentiation at fixed physical (x) gives
[
\partial_tu=\tau^{-3/2}
\left(W_s+\frac12W+\frac12y\cdot\nabla W\right).
]
Also
[
(u\cdot\nabla_x)u=\tau^{-3/2}(W\cdot\nabla_y)W,
\quad \nabla_xp=\tau^{-3/2}\nabla_yP,
\quad \Delta_xu=\tau^{-3/2}\Delta_yW.
]
Therefore the unforced equation becomes
[
W_s+\frac12W+\frac12y\cdot\nabla W
+(W\cdot\nabla)W=-\nabla P+\nu\Delta W,
\qquad \nabla\cdot W=0.
]
The transport-plus-time-derivative combination has exactly the moving-periodicity cancellation established above. It is incorrect to require each term separately to be periodic.

## 4. Fourier interpretation

At each fixed (s), the reciprocal lattice is
[
k_n(s)=\frac{2\pi n}{\ell(s)}
=\frac{2\pi n\sqrt{\tau}}{L},\qquad k_n'(s)=-\frac12k_n(s).
]
A moving-cell Fourier expansion has phases
[
e^{i k_n(s)\cdot y}=e^{2\pi i n\cdot x/L}.
]
The physical Fourier phase is fixed, even though the similarity-coordinate wave number decays. This provides a direct way to check the cancellation and avoid incorrectly treating the rescaled torus as a fixed torus.

## 5. Scope and next obligation

This identity does not prove or disprove periodic blow-up. It supplies a necessary bookkeeping rule for any moving-lattice profile equation. A complete analysis must still specify the function spaces on the moving cells, pressure normalization, energy transformation, and uniform estimates as (\ell(s)\to\infty). In particular, it must not infer a Euclidean profile theorem from fixed-cell Fourier inequalities without controlling the moving-cell geometry.

## 6. Exact verification

The algebra above follows by the chain rule and differentiation of the moving periodicity relation. No numerical approximation is involved. A separate test should verify the scalar identities (\ell'/\ell=1/2), (k_n'/k_n=-1/2), and the cancellation of the two boundary increments for symbolic (\ell>0).
