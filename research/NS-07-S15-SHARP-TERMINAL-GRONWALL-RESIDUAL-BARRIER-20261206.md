# NS-07-S15: sharp terminal-time Gronwall barrier for residual tracking

**Date:** 2026-12-06  
**Status:** exact conditional perturbation lemma and sharp scalar model; not a Navier–Stokes counterexample or blow-up result.  
**Parent:** `NS-07-S14-terminal-stability-amplification-audit-20261206.md`.

## 1. Setup

Let (U) be a smooth divergence-free approximate field on ([0,T)), and let (u) be a sufficiently regular exact solution of the same-viscosity unforced Navier–Stokes equation, with (w=u-U). Define the Leray-projected residual
[
R=partial_t U+mathbb Poperatorname{div}(Uotimes U)-\nu\Delta U.
]
Under the smoothness needed for the (L^2) pairing, the difference equation gives
[
\frac12\frac{d}{dt}\|w\|_2^2+\frac{\nu}{2}\|\nabla w\|_2^2
\leq a(t)\|w\|_2^2+\frac{1}{2\nu}\|R(t)\|_{\dot H^{-1}}^2,
\qquad a(t)=\|\nabla U(t)\|_\infty.
]
Dropping the nonnegative dissipation and multiplying by two yields
[
E'(t)\leq 2a(t)E(t)+\nu^{-1}r(t)^2,
\quad E=\|w\|_2^2,\quad r=\|R\|_{\dot H^{-1}}.
]

## 2. Exact integrating-factor estimate

Set (A(t)=\int_0^t a(s)\,ds). Gronwall gives
[
E(t)\leq e^{2A(t)}
\left(E(0)+\nu^{-1}\int_0^t e^{-2A(s)}r(s)^2\,ds\right).
\tag{1}
]
If (a(t)\leq K/(T-t)) for (0\leq t<T), then
[
A(t)\leq K\log\frac{T}{T-t},
]
and therefore
[
E(t)\leq \left(\frac{T}{T-t}\right)^{2K}
\left[
E(0)+\nu^{-1}\int_0^t
\left(\frac{T-s}{T}\right)^{2K}r(s)^2\,ds
\right].
\tag{2}
]
This is the explicit terminal-time weighted estimate. No asymptotic equivalence is used.

## 3. Sharp obstruction within this estimate

Define the nondecreasing accumulated defect
[
B(t)=E(0)+\nu^{-1}\int_0^t
\left(\frac{T-s}{T}\right)^{2K}r(s)^2\,ds.
]
If (E(0)>0), then (B(t)\geq E(0)>0). If (E(0)=0) but (r\not\equiv0) on a set of positive measure in ([0,T)), then there is (t_0<T) with (B(t_0)>0), and monotonicity gives (B(t)\geq B(t_0)) for every (t\geq t_0). In either case the right-hand side of (2) diverges at least like a positive constant times ((T-t)^{-2K}) as (t\uparrow T), for (K>0).

Consequently, **this global forward Gronwall estimate cannot yield a uniform terminal (L^2) tracking bound from any fixed nonzero initial mismatch or any nonzero accumulated residual**. In particular, making the residual arbitrarily small but fixed does not solve the terminal amplification problem.

This is a limitation of estimate (2), not a theorem that the true Navier–Stokes difference diverges. The inequality is one-sided; a diverging upper bound is inconclusive about the actual error.

## 4. Sharpness: scalar equality model

For (K>0), (\epsilon>0), consider the scalar equality model with the same coefficient as the energy inequality:
[
y'(t)=\frac{2K}{T-t}y(t)+\epsilon,\qquad y(0)=0.
]
Direct integration gives
[
y(t)=\frac{\epsilon}{(T-t)^{2K}}
\frac{T^{2K+1}-(T-t)^{2K+1}}{2K+1}.
]
Thus (y(t)\sim \epsilon T^{2K+1}[(2K+1)(T-t)^{2K}]^{-1}), which diverges at the same terminal power as the Gronwall multiplier in (2). The forcing has arbitrarily small (L^2(0,T)) norm (\epsilon\sqrt T). The scalar model realizes the same Gronwall amplification and shows why an unweighted smallness claim cannot be substituted for terminal stability.

## 5. What can close the gap

A successful NS-07 shadowing argument must improve at least one structural feature of (2), for example:

1. **A genuinely scale-critical perturbation theory** whose nonlinear coefficient is integrable or controlled in a critical norm, rather than bounded only by (\|\nabla U\|_\infty\).
2. **A terminal-window formulation** with a separately chosen exact initial datum at the window's left endpoint and a compatibility argument linking windows; this cannot silently reset the initial error.
3. **A stable/unstable mode decomposition** with a proved spectral estimate and a modulation condition that cancels the growing component.
4. **A stronger residual topology** plus a theorem that converts it into (H^1) tracking; (L^2) tracking alone cannot transfer divergence of (\|\nabla U\|_2\).
5. **A valid solution-class bridge** ensuring the perturbation estimate remains justified up to the maximal classical time, without assuming the continuation property being proved.

These are alternative proof strategies, not interchangeable assumptions. Each needs its own theorem and verification.

## 6. Consequences for the research programme

- Do not describe the NS-07 cutoff residual tending to zero as a shadowing theorem.
- Record the terminal Gronwall multiplier and weighted accumulated defect for every proposed residual estimate.
- A finite numerical window is evidence about that window only; it does not control the (t\uparrow T) limit.
- Keep the Alpöge–Buckmaster DSS certificate audit separate: this lemma neither verifies nor refutes their construction.
- Keep all claims conditional until the exact unforced solution, its data class, and the terminal norm transfer are established.

**Conclusion.** The S14 audit's concern is now an explicit sharp barrier: the naive global (L^2) energy/Gronwall route is structurally incapable of proving terminal tracking for a Type-I coefficient with fixed nonzero accumulated defect. Research effort should move to a critical-space or spectral-stability argument, not merely reduce the unweighted residual constant.
