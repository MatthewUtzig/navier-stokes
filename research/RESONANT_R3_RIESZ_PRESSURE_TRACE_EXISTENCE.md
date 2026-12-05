# Riesz-pressure trace existence for a log-periodic DSS stress tail

**Date:** 2026-12-05
**Status:** conditional analytic lemma closing the pressure-trace existence gap, assuming the characteristic far-field velocity trace and its stated uniform bounds.
**Primary target:** the finite-order rotational DSS profile used in the unforced blowup construction.

## 1. Hypotheses

Fix a similarity time (s). Let (W(y)) be a smooth divergence-free profile with
[
W(r\theta)=r^{-1}\Phi(\log r-s/2,\theta)+O(r^{-3}),
\qquad
|W(r\theta)|\lesssim r^{-1},
\qquad
|\nabla W(r\theta)|\lesssim r^{-2}.
\tag{1.1}
]
Assume the characteristic trace (Phi(\zeta,\theta)) is bounded and smooth enough for the angular and phase derivatives below, and is relative-periodic:
[
\Phi(\zeta+P/2,\theta)=R^{-1}\Phi(\zeta,R\theta),
\tag{1.2}
]
where (R\in O(3)) has finite order (m). Then the stress
[
T(\zeta,\theta)=\Phi(\zeta,\theta)\otimes\Phi(\zeta,\theta)
]
is exactly periodic in (zeta) with period
[
L=mP/2.
	ag{1.3}
]
The characteristic-tail theorem supplies the (O(r^{-3})) velocity remainder in (1.1); the profile derivative bounds supply the first-derivative bounds used below.

## 2. Split the stress into a periodic tail and an integrable remainder

Choose a smooth radial cutoff (eta) with (eta(r)=0) for (r\le1) and (eta(r)=1) for (r\ge2). Define
[
S_0(y)=\eta(r)r^{-2}T(\log r-s/2,\theta),
\qquad
E(y)=W(y)\otimes W(y)-S_0(y).
\tag{2.1}
]
For (r\ge2), (1.1) gives
[
|E(y)|\lesssim r^{-4}.
\tag{2.2}
]
Also
[
|\nabla E(y)|\lesssim r^{-3},
\tag{2.3}
]
because (
abla(W\otimes W)=O(r^{-3})) and (
abla S_0=O(r^{-3})). Near the origin, (E) is smooth. Hence
[
E\in L^1(\mathbb R^3).
\tag{2.4}
]

Let (\mathcal R_{ij}=R_iR_j) denote the double Riesz transform and define the canonical pressure
[
q=\mathcal R_{ij}(W_iW_j).
]
By linearity,
[
q=Q_0+Q_E,
\qquad
Q_0=\mathcal R_{ij}(S_{0,ij}),
\qquad
Q_E=\mathcal R_{ij}(E_{ij}).
\tag{2.5}
]

## 3. The integrable stress remainder contributes only (O(r^{-3}))

The double-Riesz kernel consists of a local multiple of the identity plus a Calderón–Zygmund kernel (K(z)) satisfying
[
|K(z)|\lesssim |z|^{-3},
qquad
\int_{|z|=\rho}K(z)\,dS(z)=0.
]
For (|x|=r\) large, split the principal-value integral into (|z|\ge r/2) and (|z|<r/2).

**Far region.** Since (E\in L^1),
[
\left|\int_{|z|\ge r/2}K(z)E(x-z)\,dz\right|
\lesssim r^{-3}\|E\|_{L^1}.
\tag{3.1}
]

**Near region.** Spherical cancellation permits subtraction of (E(x)):
[
\int_{|z|<r/2}K(z)\big(E(x-z)-E(x)\big)\,dz.
]
For (|z|\le r^{-1}), (2.3) gives
[
|E(x-z)-E(x)|\lesssim r^{-3}|z|,
]
so this part is (O(r^{-4})). For (r^{-1}\le|z|\le r/2), (2.2) gives
[
|E(x-z)-E(x)|\lesssim r^{-4},
]
and the kernel integral is logarithmic, giving (O(r^{-4}\log r)). The local delta term is (O(r^{-4})). Consequently,
[
\boxed{Q_E(x)=O(r^{-3}).}
\tag{3.2}
]

This estimate does not require a differentiated (O(r^{-3})) expansion of the velocity remainder.

## 4. Discrete dilation produces a periodic pressure trace

Set
[
\lambda=e^L>1.
]
Since (T) has period (L) in (log r), the cutoff tail satisfies
[
S_0(\lambda y)=\lambda^{-2}S_0(y)
\qquad (|y|\ge2).
]
Therefore
[
g_\lambda(y)=\lambda^2S_0(\lambda y)-S_0(y)
\tag{4.1}
]
is smooth and compactly supported.

The double Riesz transform is homogeneous of degree zero and commutes with rotations and dilations. Thus
[
\lambda^2Q_0(\lambda x)-Q_0(x)
=\mathcal R_{ij}g_{\lambda,ij}(x).
\tag{4.2}
]
The Riesz transform of a smooth compactly supported tensor has a (|x|^{-3}) far field. Hence
[
|\lambda^2Q_0(\lambda r\theta)-Q_0(r\theta)|
\lesssim r^{-3}.
\tag{4.3}
]

Define
[
F(r,\theta)=r^2Q_0(r\theta).
]
Equation (4.3) gives the discrete increment estimate
[
|F(\lambda r,\theta)-F(r,\theta)|
\lesssim r^{-1}.
\tag{4.4}
]
Fix (\rho) in a fundamental annulus and define the expanding radii (r_n=\lambda^n\rho), so (r_n\to\infty). Applying (4.4) at (r_n) gives
[
|F(r_{n-1},\theta)-F(r_n,\theta)|
\lesssim r_n^{-1}=\rho^{-1}\lambda^n.
]
The increments are summable:
[
\sum_{n=1}^{\infty}(\lambda^{-n}\rho)^{-1}
=\frac{1}{\rho}\sum_{n=1}^{\infty}\lambda^n
=\frac{\lambda}{\rho(1-\lambda)}.
]
Thus (F(\lambda^{-n}\rho,\theta)) is uniformly Cauchy in (\theta). Define its far-field limit by
[
\Pi(\log\rho-s/2,\theta)
=\lim_{n\to\infty}F(\lambda^{-n}\rho,\theta).
\tag{4.5}
]
Shifting (\rho\) by (\lambda) only shifts the sequence index, so (Pi) is (L)-periodic in its logarithmic phase. Summing (4.4) from (r) to infinity yields
[
|F(r,\theta)-\Pi(\log r-s/2,\theta)|
\lesssim r^{-1}.
]
Therefore
[
\boxed{
Q_0(r\theta)=r^{-2}\Pi(\log r-s/2,\theta)+O(r^{-3}).
}
\tag{4.6}
]

Combining (2.5), (3.2), and (4.6) proves the pressure-trace expansion
[
\boxed{
q(s,r\theta)-c(s)
=r^{-2}\Pi(\log r-s/2,\theta)+O(r^{-3}),
}
\tag{4.7}
]
where the additive spatial constant (c(s)) is the usual pressure gauge.

The full-period construction uses (L=mP/2). Rotation covariance of the Riesz transform recovers the shorter twisted relation
[
\Pi(\zeta+P/2,\theta)=\Pi(\zeta,R\theta).
\tag{4.8}
]

## 5. Global dipole and cutoff independence

Changing the cutoff (eta) changes (S_0) by a smooth compactly supported tensor. Its double-Riesz transform is (O(r^{-3})), so the (r^{-2}) trace (Pi), including its zero-frequency (l=1) dipole, is independent of the cutoff.

Thus the constant (l=1) mode is not a freely adjustable local pressure gauge: it is selected by the canonical whole-space Riesz transform of the full stress. The moment formula in `RESONANT_R3_PRESSURE_DIPOLE_MOMENT.md` gives an explicit representation of this global selection.

The local cylinder equation then determines all nonresonant pressure modes; its constant (l=1) mode is fixed by the global Riesz-pressure matching. Passing the scaled Poisson equation \(-\Delta q=\partial_i\partial_j(W_iW_j)\) to the trace gives the cylinder equation \(\mathscr P\Pi=-\mathcal D_3\mathcal N_\Phi\), with \(\mathscr P=(\partial_\zeta-1)(\partial_\zeta-2)+\Delta_{\mathbb S^2}\), as in `RESONANT_R3_PRESSURE_PERIODIC_SOLVABILITY.md`.

## 6. Consequence and limitations

Under the characteristic velocity-tail theorem, finite-order rotational DSS symmetry, and the stated derivative bounds, the canonical pressure automatically has a log-periodic (r^{-2}) trace with an (O(r^{-3})) remainder. This removes the separate assumption that a pressure trace exists before applying the periodic (l=1) solver.

This result does **not** construct the velocity profile, validate the numerical certificate, or prove the profile-to-blowup theorem. It closes one analytical dependency in that chain.

## 7. Exact-rational scaling regression

Run:
```sh
python3 research/check_resonant_r3_riesz_pressure_trace.py
```

The checker verifies the exact power counting, (L^1) tail threshold, near/middle/far Riesz-kernel exponents, and geometric-series error factor. It is a regression aid; the kernel estimates and discrete-dilation argument above are the analytic proof.


## Erratum (2026-12-05): outward dilation direction

The sequence \(r_n=\lambda^{-n}\rho\) written in the preceding trace-limit argument is incorrect for the convention \(\lambda=e^L>1\): it tends to zero, not infinity. Its reciprocal increments therefore do not give the claimed summable far-field tail. The corrected outward sequence is \(r_n=\lambda^n\rho\). The uniform Cauchy argument, periodicity, and \(O(r^{-1})\) trace error are given in **RESONANT_R3_RIESZ_PRESSURE_TRACE_OUTWARD_LIMIT_CORRECTION.md**. Equations in the earlier inward iteration are superseded by that correction.
