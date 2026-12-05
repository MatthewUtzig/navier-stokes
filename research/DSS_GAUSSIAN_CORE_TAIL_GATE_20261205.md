# DSS Gaussian moving-core absorption and exterior-tail gate

Status: conditional necessary-condition verifier. No actual DSS profile,
blow-up proof, source bounds verification or live Moana deployment.

This continues #557, #569, #594, #608, #626, #638 and #648. It recomputes
the periodic center-jet, ODE, Gramian and covariance bounds, then uses
a local Hessian bound and explicit Gaussian exterior integrals to bound
the nonlinear drift remainder without postulating its favorable sign.

## Derivation

Use the moving-center variables, periodic A_* and arbitrary periodic C1
center from #594. Choose B=I/2+grad U(c,s), N=U(c+r,s)-U(c,s)-grad U(c,s)r
and h=c/2+U(c,s)-c'. For a fixed 0<theta<1, rho=exp(-theta r^T A_* r).
The transport contribution in the weighted vorticity identity is

    delta=theta r^T A_* N
         +2 nu theta(1-theta)|A_* r|^2 +theta r^T A_* h.

On each phase cell use independently verified spatial hypotheses:
J bounds the Euclidean bilinear operator norm of the velocity Hessian
on the moving ball |r|<=R; M bounds the global velocity magnitude;
V bounds the exterior vorticity magnitude; optional V2 bounds
|r|^2 |vorticity| on |r|>R. E_min>0 bounds the weighted vorticity
energy below at every phase; sigma bounds the maximal strain eigenvalue
globally; residual_ratio bounds the weighted vorticity residual L2 norm
divided by sqrt(E). All refer to the same profile, center, cell and
theta. They are inputs, not verified by this arithmetic.

If a_min I<=A_*<=a_max I, Taylor's integral remainder gives

    |N|<= J |r|^2/2   on |r|<=R,
    |N|<= 2 M+G |r|  everywhere,

where G bounds the center gradient operator norm. The core contribution
therefore satisfies r^T A_* N >= -eta |A_*r|^2 for
eta=J R/(2 a_min). Write epsilon=2 nu(1-theta)-eta.
For epsilon>0, retain this margin everywhere, and pay separately for
the exterior:

    delta >= theta epsilon |A_*r|^2+theta r^T A_* h
             -theta 1_{|r|>R}|r^T A_* N|
          >= -theta |h|^2/(4 epsilon)
             -theta 1_{|r|>R}|r^T A_* N|.

The second inequality is exact square completion. No nonlinear
remainder sign is assumed. The core Hessian and radius are tradeoffs:
larger R improves the exterior tail but consumes more absorption margin.

## Exterior integral

Set gamma=theta a_min and I_n=int_R^infty r^n exp(-gamma r^2) dr.
With e=exp(-gamma R^2),

    I_0 <= e/(2 gamma R), I_1=e/(2 gamma),
    I_n = e R^(n-1)/(2 gamma)+(n-1) I_(n-2)/(2 gamma).

All coefficients are positive, so upper bounds propagate. A rational
upper bound e<=1/sum_(k=0)^16 (gamma R^2)^k/k! is valid for every
nonnegative argument. Use pi<22/7. The weighted exterior debt is bounded by

    T <= 4 pi theta a_max V^2 (G I_4+2 M I_3).

With the optional inverse-square vorticity decay hypothesis, it is also
bounded by

    T <= 4 pi theta a_max V2^2 (G+2 M/R) I_0.

This uses r^-1<=R^-1 outside the ball. Take the minimum when both
hypotheses hold. Each phase bound is divided by E_min.

## Necessary inequality

The exact Gaussian identity of #557/#594, after dropping nonnegative
viscous dissipation and taking the period mean of E'/E, implies

    mean(sigma + residual_ratio + T/E + theta |h|^2/(4 epsilon))
        >= 1/4 + theta nu mean(tr A_*).

For an incompressible center jet tr B=3/2, and the periodic covariance
log-determinant identity gives nu mean(tr A_*)=3/4. Hence the right side
equals 1/4+3 theta/4. The directional Gaussian Poincare improvement is
not used. The center debt is bounded both using cell defect boxes and
using the #638 exact mean-square upper bound H times theta/(4 min epsilon).
Use the minimum of the two upper bounds.

The exact verifier checks metric eigenvalue bounds, runs the full
conditional jet-to-phase pipeline, and uses rational arithmetic with
outward dyadic rounding of upper debts. Positive contradiction_gap_lower
means these supplied hypotheses cannot simultaneously hold for the
stated nontrivial periodic vorticity equation. A nonpositive gap is
not acceptance, existence or stability. A nonpositive core margin is
INCONCLUSIVE, not exclusion of the candidate.

## Validation and limitations

Eight offline exact-rational tests passed. They exercise a synthetic
conditional contradiction, absence of contradiction, center defect
penalty, failed core margin, tail decay improvement, tail recurrence,
matrix norm and invalid or failed witnesses. The synthetic data are
not asserted to be a physically realizable profile. Run:

    python3 -B research/test_dss_gaussian_core_tail_gate.py

All flags for actual source jet, spatial bounds, full PDE certificate
and dispatch remain false. The unresolved bottleneck is independent
verification of the actual nontrivial periodic profile, spatial
hypotheses and PDE residual, then stability and finite-energy
reconstruction. No worker role, scheduler, or live policy is changed.
