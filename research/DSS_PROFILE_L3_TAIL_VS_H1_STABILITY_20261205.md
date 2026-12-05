# DSS profile critical-tail obstruction versus H1 stability

**Date:** 2026-12-05  
**Status:** Conditional functional-analytic audit  
**Parent:** Navier–Stokes master research programme

## 1. Question

A backward discretely self-similar profile can have a nonzero critical (1/r) tail, and the positive radial trace gives a uniform lower bound on its (L^3) mass over logarithmic annuli. The profile-to-blowup theorem, however, uses a homogeneous (\dot H^1) stability topology.

This note quantifies an important distinction:

> The profile's infinite (L^3)/finite-Lorentz tail is not stable under small (\dot H^1) perturbations. The same topology can truncate the far-field tail at arbitrarily small cost.

This does not contradict the profile-to-blowup theorem. Its claimed gradient blowup is driven by the nonzero (\dot H^1) profile norm and the physical similarity scaling, not by transferring the profile's global (L^3) divergence to the physical solution.

## 2. Positive (L^3) mass on logarithmic annuli

Assume the profile satisfies, uniformly over one logarithmic time period (P),
[
|W(s,y)|\le \frac{C_0}{1+|y|},\qquad
|\nabla W(s,y)|\le \frac{C_1}{(1+|y|)^2},
]
and the radial trace has positive asymptotic average
[
\frac1R\int_{B_R}\int_0^P |W(s,y)|^2\,ds\,dy
\longrightarrow L>0.
]

Writing
[
S(r)=\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\theta\,ds,
]
the coarea identity gives one radius in every sufficiently large dyadic shell with (S(r_k)\ge L/2). The first-order tail bounds make (S(e^\rho)) uniformly Lipschitz in logarithmic radius. Thus there is a fixed interval (J=(-\delta,\delta)), (\delta>0), such that
[
S(e^{\rho_k+\sigma})\ge L/4
\qquad (\sigma\in J).
]

Let (Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta)). Hölder on the fixed cylinder ((0,P)\times J\times\mathbb S^2) yields
[
\int_0^P\int_J\int_{\mathbb S^2}
|Z(s,\rho_k+\sigma,\theta)|^3
\,d\theta\,d\sigma\,ds
\ge c_3,
\qquad
c_3=\frac{L^{3/2}|J|}{16\sqrt{\pi P}}>0.
]
The logarithmic change of variables identifies this with the spacetime (L^3) mass of (W) on the corresponding physical annulus. Choosing every other dyadic shell makes these annuli disjoint (take (\delta\le1/8)). Consequently, for large (R),
[
\int_0^P\int_{|y|<R}|W(s,y)|^3\,dy\,ds
\ge c\log R-O(1)
]
for a positive constant (c) depending on the trace and period.

This is an integrated-in-(s) lower bound. It is not being used here as a per-time-slice estimate.

## 3. A divergence-free compact cutoff costs only (O(R^{-1/2})) in (\dot H^1)

Choose a smooth radial cutoff (\chi_R(y)=\chi(|y|/R)) with
[
\chi_R=1\text{ on }B_R,\qquad
\chi_R=0\text{ outside }B_{2R},\qquad
|\nabla\chi_R|\le C/R.
]

The naive cutoff (\chi_R W) is not divergence-free. Its divergence is
[
g_R=\nabla\chi_R\cdot W,
]
supported in the annulus (A_R=B_{2R}\setminus B_R).

The mean of (g_R) on (A_R) is zero: since (\nabla\cdot W=0),
[
\int_{A_R}g_R\,dy
=\int_{\partial A_R}\chi_R W\cdot n\,dS=0,
]
where the inner flux vanishes by incompressibility in (B_R), and (\chi_R=0) on the outer boundary.

The tail and cutoff-gradient estimates are
[
\int_{|y|>R}|\nabla W|^2\,dy
\le C\int_R^\infty r^{-2}\,dr
=\frac CR,
]
and
[
\int_{A_R}|\nabla\chi_R|^2|W|^2\,dy
\le \frac C{R^2}\int_R^{2R}dr
=\frac CR.
]
Hence
[
\|g_R\|_{L^2(A_R)}\le CR^{-1/2}.
]

Let \(\mathcal B_R\) be a Bogovskii right inverse of divergence on the smooth annulus, with the scale-invariant estimate
[
\nabla\cdot\mathcal B_Rg_R=g_R,
\qquad
\|\nabla\mathcal B_Rg_R\|_2
\le C\|g_R\|_2.
]
The constant is independent of (R), since the annuli are dilates of one fixed shape. Define
[
W_R=\chi_RW-\mathcal B_Rg_R.
]
Then (W_R) is divergence-free, supported in (B_{2R}), and belongs to (L^3) (indeed (H^1) with compact support). Moreover,
[
\|W-W_R\|_{\dot H^1}
\le CR^{-1/2}.
]

Thus compactly supported divergence-free finite-(L^3) fields approximate the profile arbitrarily closely in (\dot H^1), despite the profile's logarithmically divergent spacetime (L^3) mass.

The Bogovskii step is a standard functional-analytic construction; its domain regularity and uniform scaled estimate must be cited or verified in a formal proof. The estimate above is not a numerical computation.

## 4. What this means for the blowup argument

The result identifies a topology mismatch:

- The profile has a critical (1/r) tail and positive (L^3) mass on infinitely many logarithmic annuli.
- Truncating that tail can have arbitrarily small (\dot H^1) cost.
- Therefore global (\dot H^1) closeness alone does not transfer the profile's global (L^3) or finite-Lorentz obstruction to the physical solution.
- This is not a defect in a proof whose target is (\|\nabla u(t)\|_2\to\infty); it only limits what can be inferred about critical velocity norms from the profile tail.

For the physical similarity field (U), with (\tau=T-t) and
[
u(t,x)=\tau^{-1/2}U\left(s,\frac{x}{\sqrt\tau}\right),
]
the exact scaling is
[
\|\nabla_xu(t)\|_2
=\tau^{-1/4}\|\nabla_yU(s)\|_2.
]
Thus if the profile-to-solution theorem proves
[
\|U(s)-W(s)\|_{\dot H^1}\longrightarrow0
]
and verifies a uniform positive lower bound on (\|\nabla W(s)\|_2), then
[
\|\nabla_xu(t)\|_2\gtrsim (T-t)^{-1/4}.
]
That is the appropriate route to the claimed gradient blowup rate. The tail-cutoff observation does not undermine it.

## 5. Proof-audit checklist

1. Verify the profile's (r^{-1}) and (r^{-2}) tail bounds uniformly in similarity time.
2. Verify the positive radial trace and the annular (L^3) lower bound.
3. Verify the zero-mean condition and scaled Bogovskii estimate for the divergence correction.
4. Compare the exact norm used in the profile-to-solution stability theorem with the norm needed for each claimed conclusion.
5. Do not infer physical-solution (L^3) divergence solely from (\dot H^1) convergence to a profile with infinite (L^3) tail.
6. For gradient blowup, independently verify convergence in (\dot H^1), the nonzero profile gradient lower bound, and the similarity scaling.

## 6. Conclusion

The DSS profile can have a persistent critical (L^3) tail while remaining approximable in (\dot H^1) by compactly supported divergence-free fields. This explains why the profile's Lorentz obstruction and the physical solution's gradient blowup are logically distinct.

The result sharpens the proof audit: use (\dot H^1) convergence for the gradient blowup rate, and require additional critical or weighted estimates before making claims about the physical solution's (L^3) or Lorentz norms.
