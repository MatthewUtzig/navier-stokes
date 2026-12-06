# Parabolic time modulus yields uniform phase-tail tightness

Date: 2026-12-06  
Branch: `research/ns-phase-tail-parabolic-modulus-20261206`  
Status: rigorous conditional functional-analytic lemma; PDE application remains conditional. This is not a Navier–Stokes blow-up or regularity theorem.

## Theorem

Let (H=L^2(\mathbb R^3;\mathbb R^m)), with the Hilbert triple
(H^1\subset H\subset H^{-1}). Let (G:[0,P]\to H^1) be strongly measurable and suppose

1. (\sup_{s\in[0,P]}\|G(s)\|_{H^1}\le M_1);
2. (G\in W^{1,\infty}((0,P);H^{-1})), with
   (\|\partial_sG\|_{L^\infty_sH^{-1}}\le M_{-1});
3. for (Q_R f=\mathbf 1_{|x|>R}f), the integrated tails satisfy
   (E_R=\int_0^P\|Q_RG(s)\|_2^2\,ds\to0).

Then
[
\sup_{s\in[0,P]}\|Q_RG(s)\|_2^2\longrightarrow0.
]
More quantitatively, write (M_0=\sup_s\|G(s)\|_2\le M_1) (for the standard inhomogeneous Sobolev norm). For every (\varepsilon>0), if (M_0M_1M_{-1}>0), then
[
\sup_s\|Q_RG(s)\|_2^2\ge\varepsilon
\quad\Longrightarrow\quad
E_R\ge {\varepsilon\over2}
\min\!\left\{{P\over2},
{\varepsilon^2\over32M_0^2M_1M_{-1}}\right\}.
]
If any modulus constant is zero, the conclusion follows by the constant/zero limiting case.

## Proof

For (h=|s-t|), the (H^{-1}) fundamental theorem of calculus gives
[
\|G(s)-G(t)\|_{H^{-1}}\le M_{-1}h.
]
The (H^1) bound gives (\|G(s)-G(t)\|_{H^1}\le2M_1). Hilbert-scale interpolation yields
[
\|G(s)-G(t)\|_2^2
\le\|G(s)-G(t)\|_{H^{-1}}\,
   \|G(s)-G(t)\|_{H^1}
\le2M_1M_{-1}h.
]
Thus (G) has the uniform (L^2) modulus
[
\omega_2(h)=\sqrt{2M_1M_{-1}h}.
]
Set (f_R(s)=\|Q_RG(s)\|_2^2). Since (Q_R) is an (L^2)-contraction,
[
|f_R(s)-f_R(t)|
\le(\|Q_RG(s)\|_2+\|Q_RG(t)\|_2)
      \|Q_R(G(s)-G(t))\|_2
\le2M_0\sqrt{2M_1M_{-1}h}.
]
Choose
[
\delta=\min\left\{{P\over2},
{\varepsilon^2\over32M_0^2M_1M_{-1}}\right\}.
]
Then the last modulus is at most (\varepsilon/2) whenever (h\le\delta). If (f_R(s_0)\ge\varepsilon) at any phase, (f_R(s)\ge\varepsilon/2) on the intersection of ([0,P]) with the radius-(\delta) interval about (s_0), whose measure is at least (\delta). Therefore (E_R\ge\varepsilon\delta/2). Since (E_R\to0), no fixed positive (\varepsilon) can occur along radii tending to infinity, proving uniform phase-tail tightness.

## Why this is a useful bridge, and its exact boundary

A prior kinematic counterexample shows that bounded (L^\infty_sL^2_y), finite (L^2_sH^1_y), divergence-free smooth slices and finite spacetime (L^p) norms do not alone imply uniform-in-phase tail tightness. The missing ingredient can be a time modulus for the *same field* whose tails are being localized.

This theorem supplies one sufficient route: uniform (H^1) control plus a uniform (H^{-1}) time derivative bound imply a square-root (L^2) time modulus. Combined with integrated tail decay, this forces uniform phase tails.

For a Navier–Stokes similarity profile, the key unproved task is to establish these two uniform bounds for the exact velocity/vorticity/strain field used in the proposed profile argument. Do not infer them from Leray–Hopf energy bounds: those do not give uniform (H^1) or (L^\infty H^{-1}) time derivative control for arbitrary weak solutions. The profile PDE, pressure and forcing terms must be estimated in the correct spaces, with constants uniform across late similarity periods.

## Verification classification

- **PROVED:** the Hilbert-triple interpolation and uniform-tail implication under the three stated hypotheses.
- **CONDITIONAL:** a DSS application if the same profile field has the stated uniform bounds and integrated tails.
- **OPEN:** derive those bounds from the candidate Navier–Stokes profile construction.
- **NOT A BLOW-UP RESULT:** this closes a compactness/tightness implication only; it neither constructs a profile nor proves a singularity.
