# Annular Bogovskii Cutoff and Unstable-Mode Projection Stability

**Status:** conditional functional-analytic lemma; not a blow-up proof  
**Parent:** `research/finite-energy-divfree-cutoff-20261205` (PR #40)  
**Target:** improve the finite-energy approximation of a backward discretely self-similar profile without changing its core, and quantify preservation of finitely many localized adjoint-mode coordinates.

## 1. Setup and annular correction

Let (W:\mathbb R^3\to\mathbb R^3) be divergence-free and satisfy
[
 |W(y)|\le C_0(1+|y|)^{-1},\qquad
 |\nabla W(y)|\le C_1(1+|y|)^{-2}.
]
Choose a smooth radial cutoff (\chi_R(y)=\chi(|y|/R)), with (\chi=1) on ([0,1]), (\chi=0) on ([2,\infty)), and (|\nabla\chi_R|\le C/R). Write
[
 A_R=\{R<|y|<2R\},\qquad
 U_R=\chi_R W,\qquad
 g_R=\nabla\chi_R\cdot W.
]
Then (\operatorname{div}U_R=g_R), and (g_R) is supported in (A_R). Moreover,
[
 \int_{A_R}g_R\,dy
 =\int_{\mathbb R^3}\operatorname{div}(\chi_R W)\,dy=0,
]
because (\chi_R W) is compactly supported and (\operatorname{div}W=0).

The fixed annulus (A_1=\{1<|y|<2\}) is a connected bounded Lipschitz domain. The standard Bogovskii right-inverse theorem (obtained on a general such domain by a finite star-shaped cover and partition of unity) gives a bounded map
[
 \mathcal B_{A_R}:L^2_0(A_R)\longrightarrow H^1_0(A_R)^3,
 \qquad \operatorname{div}\mathcal B_{A_R}g=g.
]
By dilation from the fixed annulus (A_1), its gradient estimate has a constant independent of (R):
[
 \|\nabla\mathcal B_{A_R}g\|_{L^2(A_R)}
 \le C_A\|g\|_{L^2(A_R)}.
]
Set (V_R=\mathcal B_{A_R}g_R), extend it by zero, and define
[
 W_R=\chi_R W-V_R.
]
Then (W_R) is divergence-free, belongs to (H^1(\mathbb R^3)), and is compactly supported in \(\overline B_{2R}\). Crucially,
[
 W_R=W\quad\text{on }B_R,
]
because (\chi_R=1) there and the zero extension of (V_R\in H^1_0(A_R)^3) vanishes there. This is the improvement over a correction solved on a ball: the correction is confined to the cutoff annulus and does not modify the inner core.

## 2. Scale estimates

On (A_R), (|W|=O(R^{-1})) and (|\nabla\chi_R|=O(R^{-1})). Since (|A_R|=O(R^3)),
[
 \|g_R\|_2^2
 \le C R^{-4}|A_R|=O(R^{-1}),
 \qquad \|g_R\|_2=O(R^{-1/2}).
]
The annular Bogovskii estimate and the scaled Poincare inequality give
[
 \|\nabla V_R\|_2=O(R^{-1/2}),\qquad
 \|V_R\|_2\le C R\|\nabla V_R\|_2=O(R^{1/2}).
]
For the naive cutoff,
[
 \begin{aligned}
 \|\nabla(\chi_R W-W)\|_2^2
 &\le C\int_{|y|>R}|\nabla W|^2dy
   +C\int_{A_R}|W|^2|\nabla\chi_R|^2dy\\
 &=O(R^{-1})+O(R^{-1}).
 \end{aligned}
]
Consequently,
[
 \boxed{\|\nabla(W_R-W)\|_2=O(R^{-1/2}).}
]
Also (|\chi_R W\|_2^2=O(R)) and (|V_R|_2^2=O(R)), hence
[
 \boxed{\|W_R\|_2^2=O(R).}
]
Thus each (W_R) has finite energy, although the energy bound is not uniform in (R).

For fixed (R), convolution with a standard compactly supported mollifier produces smooth compactly supported divergence-free data (W_{R,\epsilon}). Since convolution commutes with divergence and (W_R\in H^1\cap L^2), the mollification error can be made arbitrarily small in (H^1) and (L^2). Before mollification the core is exact; after mollification it is arbitrarily close on every fixed compact subset of the core.

## 3. Preservation of localized adjoint-mode coordinates

Let (\phi\) be a vector-valued test or adjoint mode with
[
 |\phi(y)|\le C_\phi(1+|y|)^{-p},\qquad p>2.
]
The pairing (\langle W,\phi\rangle) is absolutely convergent even though (W\notin L^2). Since
[
 W_R-W=(\chi_R-1)W-V_R,
]
we have
[
 |\langle W_R-W,\phi\rangle|
 \le \int_{|y|>R}|W||\phi|dy
   +\|V_R\|_2\|\phi\|_{L^2(A_R)}.
]
The tail term satisfies
[
 \int_{|y|>R}|W||\phi|dy
 \le C\int_R^\infty r^{1-p}dr
 =O(R^{2-p}).
]
The annular mode norm obeys
[
 \|\phi\|_{L^2(A_R)}
 \le C\left(\int_R^{2R}r^{2-2p}dr\right)^{1/2}
 =O(R^{3/2-p}).
]
Using (\|V_R\|_2=O(R^{1/2})) gives the same rate for the correction term. Therefore
[
 \boxed{
 |\langle W_R-W,\phi\rangle|\le C R^{2-p}\longrightarrow0
 \quad(p>2).
 }
]
For a finite family of adjoint modes (\phi_1,\ldots,\phi_m) with decay exponents (p_j>2), all (m) projection coordinates converge simultaneously, at rate (O(R^{2-p_*})), where (p_* =\min_j p_j).

## 4. The critical logarithmic mode tail

The power threshold has a logarithmic endpoint. Suppose instead that, for large (r),
[
 |\phi(y)|\le C r^{-2}(\log r)^{-\gamma}.
]
Then
[
 \int_{|y|>R}|W||\phi|dy
 \le C\int_R^\infty\frac{dr}{r(\log r)^\gamma}.
]
This tail is finite exactly when (\gamma>1), in which case it is
[
 O((\log R)^{1-\gamma}).
]
At (\gamma=1) it diverges like (\log\log r); for (\gamma<1) it diverges faster. Meanwhile,
[
 R^{1/2}\|\phi\|_{L^2(A_R)}
 =O((\log R)^{-\gamma}).
]
Thus the projection error tends to zero for (\gamma>1), with the tail term controlling the rate:
[
 |\langle W_R-W,\phi\rangle|
 =O((\log R)^{1-\gamma}).
]
The same borderline integral (\int dr/(r\log r)) appears in the critical-tail renormalization audit. This is not a coincidence: both questions ask whether a nominally lower-order (r^{-2}) contribution is integrable after the three-dimensional radial measure and the (r^{-1}) leading profile are paired.

A convenient general sufficient condition, not requiring pointwise power decay, is
[
 \int_{|y|>R}|W(y)||\phi(y)|dy
 +R^{1/2}\|\phi\|_{L^2(A_R)}\longrightarrow0.
]
Angular cancellation may weaken the absolute-integrability condition, but it must be proved for the actual mode pairing; it cannot be inferred from a pointwise (o(r^{-2})) statement.

## 5. Consequence for the finite-codimensional matching step

Suppose the stability argument for a candidate DSS profile uses finitely many coordinates given by (L^2)-pairings against adjoint/Floquet modes. If those modes satisfy the decay condition above, the annular cutoff produces smooth finite-energy divergence-free data whose mode coordinates converge to those of the profile. The inner core is left unchanged before mollification, and the projection error is quantitatively controlled.

This isolates a concrete next proof obligation: determine the far-field decay of the actual adjoint unstable modes. If every mode has (p>2), or the critical logarithmic decay with (\gamma>1), the cutoff does not destroy its coordinate. If a mode has only (r^{-2}) decay with no integrable logarithmic gain, this lemma gives no convergence guarantee.

**This does not** prove that the unstable coordinates can be set to zero, that the nonlinear stability theorem applies, or that blow-up follows. A finite-dimensional correction/tuning argument is still required. Also, the (L^2) energy grows like (O(R)); if the stability theorem needs a uniform energy bound, that is a separate obstruction.

## 6. Verification checklist

1. Verify the annular Bogovskii right inverse and its scale-independent constant on (A_R).
2. Extract the actual adjoint/Floquet mode basis from the blow-up construction.
3. Prove (p_j>2), or a critical logarithmic gain (\gamma_j>1), for each mode.
4. Compute the projection map and determine whether its finite-dimensional error can be canceled by an admissible divergence-free perturbation.
5. Check whether the theorem's topology permits the (O(R)) energy growth.

## References and provenance

- Parent finite-energy cutoff construction: PR #40, `research/FINITE_ENERGY_DIVERGENCE_FREE_CUTOFF.md`.
- Bogovskii right inverse: M. E. Bogovskii, *Solution of some vector analysis problems connected with operators div and grad*; see also G. P. Galdi, *An Introduction to the Mathematical Theory of the Navier–Stokes Equations*, 2nd ed., Springer (2011), Ch. III, and M. E. Durán, *An elementary proof of the continuity from (L^2_0(\Omega)) to (H^1_0(\Omega)) of Bogovskii's right inverse of divergence*, Rev. Un. Mat. Argentina 53 (2012).

## 7. Periodic and relative-periodic DSS extension

If (W=W(s,y)) is periodic in (s) and the decay bounds on (W) and (
abla W) hold uniformly in (s), apply the same fixed annular Bogovskii operator to (g_R(s,y)=\nabla\chi_R\cdot W(s,y)) for each (s). Linearity and the uniform operator bound give the same estimates in (L^2_sH^1_y) and (L^2_sL^2_y). If a periodic adjoint mode (\phi(s,y)) has a uniform (r^{-p}) bound with (p>2), integrating the projection estimate over one period preserves the (O(R^{2-p})) rate.

For a relative-periodic profile whose period map is an orthogonal transformation (Q\in O(3)) fixing the origin, the radial annulus and cutoff are invariant. To preserve the relative-periodicity of the correction, choose a (Q)-equivariant Bogovskii right inverse: average any bounded right inverse over the compact closure of the cyclic group generated by (Q), using its normalized Haar measure. Orthogonal conjugation preserves the divergence equation and the operator bound, so the averaged operator remains a right inverse and commutes with (Q). A spatial translation does not preserve the centered annulus; that case requires a translated or moving cutoff and is not covered here.

## 8. Conditional finite-dimensional coordinate cancellation

The projection estimate gives a direct algebraic route to remove small errors in a finite set of unstable coordinates. Let (\phi_1,\ldots,\phi_m) be the relevant adjoint modes and suppose there are compactly supported smooth divergence-free fields (h_1,\ldots,h_m) for which the matrix
[
M_{jk}=\langle h_k,\phi_j\rangle
]
is invertible. This is a finite-dimensional nondegeneracy condition on the modes as functionals on the solenoidal test space.

Define the cutoff error vector
[
c_R=\big(\langle W_R-W,\phi_j\rangle\big)_{j=1}^m,
\qquad
a_R=-M^{-1}c_R,
]
and set
[
\widetilde W_R=W_R+\sum_{k=1}^m(a_R)_k h_k.
]
Then, exactly,
[
\langle\widetilde W_R-W,\phi_j\rangle=0
\quad\text{for every }j.
]
If all modes satisfy the (p_j>2) decay hypothesis, then
[
|a_R|\le C|c_R|=O(R^{2-p_*}),
\qquad
\|\widetilde W_R-W_R\|_{\dot H^1}
\le C\,R^{2-p_*}.
]
For critical logarithmic modes with (\gamma_j>1), the corresponding correction is (O((\log R)^{1-\gamma_*})). Since each (h_k) is smooth, compactly supported and divergence-free, the corrected data remain finite-energy and divergence-free.

For smooth data, mollify (W_R) first, recompute the finite-dimensional projection vector, and apply the same correction; the mollification changes the pairings by an arbitrarily small amount because each (phi_jin L^2). This only cancels the selected *linear* adjoint coordinates. It does not prove that the corrected data lie on the nonlinear stable manifold, that the mode family is complete, or that the blow-up stability theorem applies. Those are separate obligations. The useful conclusion is narrower: once the actual adjoint modes and a nondegenerate solenoidal test family are known, the annular cutoff error can be removed by a quantitatively small finite-dimensional correction.

## 9. Sharp kinetic-energy growth: an unavoidable limitation

Suppose the profile has a nontrivial leading tail
[
W(r,\theta)=r^{-1}A(\theta)+o(r^{-1})
quad\text{in }L^2(S^2),\qquad
\|A\|_{L^2(S^2)}>0.
]
Because the annular correction leaves the core unchanged, (W_R=W) on (B_R). Therefore
[
\begin{aligned}
\|W_R\|_2^2
&\ge \int_{|y|<R}|W(y)|^2dy\\
&=\int_{r_0}^R r^2
\left[\int_{S^2}|W(r,\theta)|^2d\theta\right]dr\\
&=\int_{r_0}^R\left(\|A\|_{L^2(S^2)}^2+o(1)\right)dr\\
&=R\|A\|_{L^2(S^2)}^2+o(R).
\end{aligned}
]
Thus the (O(R)) upper bound is sharp whenever the (r^{-1}) tail is nonzero. No core-preserving cutoff sequence can have uniformly bounded kinetic energy while converging to this profile on expanding balls.

This does **not** invalidate the finite-energy approximation: each fixed (W_R) has finite energy. It does mean that a stability theorem requiring a uniform (L^2) bound along the approximation sequence cannot be invoked without additional work. The relevant theorem must either:
- depend only on the small homogeneous-(H^1) distance and tolerate the finite (possibly large) (L^2) norm of each datum; or
- provide estimates whose constants remain controlled as the (L^2) norm grows; or
- use a different profile/tail with better (L^2) behavior.

This is now an explicit audit item for the finite-energy-to-blow-up stability step.
