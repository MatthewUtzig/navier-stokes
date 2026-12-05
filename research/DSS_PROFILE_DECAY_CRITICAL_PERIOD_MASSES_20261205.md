# Critical period masses forced by the formal DSS profile decay

**Date:** 2026-12-05
**Status:** conditional consequence of the smooth periodic-profile hypotheses in the repository's formal challenge; not a profile construction or a blow-up proof.

## 1. Hypotheses inherited from the formal profile statement

The strong profile predicate `PeriodicSimilarityProfileExists` in `lean/Challenge.lean` assumes a smooth profile (W(s,y)), a period (P>0), a linear isometry (R), relative periodicity

[
W(s+P,y)=R\bigl(W(s,R^{-1}y)\bigr),
]

nontriviality, and a constant C>=0 giving the uniform spatial decay estimates

[
\|D_y^kW(s,y)\|
\leq \frac{C}{(1+\|y\|)^{k+1}},
\qquad k=0,1,2.
]

Here (D^0W=W), and derivative norms are the Euclidean tensor norms. The estimates are uniform in similarity time; nontriviality forces C>0.

The goal of this note is to extract finite, strictly positive period masses for concrete critical observables from those assumptions alone.

## 2. Radial integrability identity

For (p>3), polar coordinates and the beta integral give

[
\begin{aligned}
\int_{\mathbb R^3}(1+\|y\|)^{-p}\,dy
&=4\pi\int_0^\infty r^2(1+r)^{-p}\,dr\\
&=4\pi B(3,p-3)\\
&=\frac{8\pi}{(p-1)(p-2)(p-3)}.
\end{aligned}
]

Thus a pointwise bound (\|D^kW(s,y)\|\leq C(1+\|y\|)^{-(k+1)}) implies a uniform (L^m_y) bound whenever (m(k+1)>3):

[
\|D^kW(s)\|_{L^m_y}^{m}
\leq
C^m\frac{8\pi}
{(m(k+1)-1)(m(k+1)-2)(m(k+1)-3)}.
]

## 3. Three critical observable choices

The Navier–Stokes scaling-critical derivative relation in three dimensions is

[
\frac{2}{q}+\frac{3}{m}=k+1.
]

The following choices satisfy that relation and the spatial integrability condition:

| Derivative | (q) | (m) | (m(k+1)) | Radial coefficient |
|---|---:|---:|---:|---:|
| (W) | 8 | 4 | 4 | (4\pi/3) |
| (\nabla W) | 2 | 3 | 6 | (2\pi/15) |
| (D^2W) | 2 | (3/2) | (9/2) | (64\pi/105) |

Consequently, uniformly in (s),

[
\|W(s)\|_4^8
\leq \left(\frac{4\pi}{3}\right)^2 C^8,
]

[
\|\nabla W(s)\|_3^2
\leq \left(\frac{2\pi}{15}\right)^{2/3} C^2,
]

and

[
\|D^2W(s)\|_{3/2}^2
\leq \left(\frac{64\pi}{105}\right)^{4/3} C^2.
]

All three are therefore finite, uniformly bounded critical observables over each similarity period.

## 4. Periodicity and strict positivity

Relative periodicity by a linear isometry preserves the (L^m_y) norms of (D_y^kW): differentiating the relative-periodicity identity applies (R) to the output tensor and (R^{-1}) to each input slot, all of which preserve Euclidean tensor norms and Lebesgue measure. Hence

[
g_k(s):=\|D_y^kW(s)\|_{L^{m_k}_y}^{q_k}
]

is (P)-periodic for each of the three pairs above.

The uniform spatial decay and smoothness imply continuity of these norms in (s), by dominated convergence. Their period masses

[
M_k:=\int_0^P g_k(s)\,ds
]

are finite by the bounds in Section 3.

They are also strictly positive:

- (M_0>0) because the formal profile is nonzero.
- If (\nabla W\equiv0), then (W) is spatially constant; its decay forces (W\equiv0), a contradiction. Thus (M_1>0).
- If (D^2W\equiv0), then (W) is affine in space; its decay again forces (W\equiv0). Thus (M_2>0).

For each derivative order, smoothness turns a nonzero point into a positive norm on a time interval; periodicity moves that interval into any representative period. Therefore

[
0<M_k<\infty,\qquad k=0,1,2.
]

In particular, the formal profile hypotheses already imply three nonzero periodic critical-observable masses. No separate pointwise lower bound on the profile is needed.

## 5. Consequence when a physical solution converges to the profile

Let (U(s,y)) be the similarity profile of an actual Navier–Stokes solution. If, for one of the pairs ((q_k,m_k)), its derivative converges blockwise to (D^kW) in

[
L^{q_k}\bigl([s_0+nP,s_0+(n+1)P];L^{m_k}_y\bigr)
]

as (n\to\infty), the blockwise accumulation theorem in `DSS_VANISHING_PROFILE_DEFECT_SUBLINEAR_ACCUMULATION_20261205.md` applies. It gives

[
\int_{s_0}^{s_0+NP}
\|D_y^kU(s)\|_{m_k}^{q_k}\,ds
=NM_k+o(N).
]

The physical mixed norm is therefore infinite at the terminal time, with asymptotic linear accumulation in similarity time.

This conclusion is compatible with finite-time breakdown. It identifies the exact critical norms that a convergent-to-profile solution cannot keep finite.

## 6. The remaining proof obligation

The formal predicate `PeriodicSimilarityProfileExists` supplies the smooth profile, relative periodicity, nontriviality, and spatial decay. The current Lean statement does **not** encode convergence of the physical solution's similarity profile (U) to (W) in any of the blockwise spaces above.

Thus the missing bridge is not positivity or finiteness of the periodic profile masses. It is proving the actual solution-to-profile convergence in at least one of these critical norms, with the correct global spatial control. Local convergence alone is insufficient.

**Classification:** rigorous conditional consequence of the formal DSS profile assumptions; it supplies finite positive critical period masses and isolates the remaining solution-to-profile convergence requirement.
