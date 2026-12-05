# Solenoidal blend of Gaussian core absorption and dissipation

Status: conditional necessary-condition verifier, not a PDE existence or
blow-up certificate. Extends #658 without changing the prior gate.

For the actual incompressible center jet, N(r,s)=U(c+r,s)-U(c,s)-grad
U(c,s)r has div_r N=0. Let V denote vorticity, rho=exp(-theta r^T A_* r)
and D=int rho |grad V|^2, with the hypotheses of #658. Integration by parts
at each phase gives

    theta int rho (r^T A_* N) |V|^2
      = (1/2) int rho N dot grad |V|^2
      = int rho V dot (N dot grad)V.

For any 0<lambda<=1 and 0<=w<=1, complete the square:

    lambda nu D + w theta int rho (r^T A_* N) |V|^2
      = lambda nu sum_i int rho |partial_i V + w N_i V/(2 lambda nu)|^2
        - w^2/(4 lambda nu) int rho |N|^2 |V|^2.

This leaves (1-lambda)nu D and (1-w) times the original transport debt.
The remaining dissipation is nonnegative and discarded here; a separate
Poincare improvement is possible if its hypotheses are verified. The
blend weight can be chosen separately on each phase cell, since this is
a spatial identity and no time derivative of w occurs.

On |r|<=R, use g=J R/(2 a_min), so |N|<=g |A_*r|. The combined core cost
in the quadratic coefficient is

    K_cost(w)=(1-w) theta g + w^2 g^2/(4 lambda nu).

For g>0 the exact minimizer over [0,1] is

    w_star=min(1, 2 lambda nu theta/g).

If g=0, all w have zero core cost, and the implementation chooses w=0.
This minimizes only the core coefficient, not the full tail and center
debt; users may supply any rational w. The minimizing cost is no larger
than either endpoint. If g>=2 lambda nu theta it equals
theta g-lambda nu theta^2, otherwise g^2/(4 lambda nu).

Let epsilon=2 nu theta(1-theta)-K_cost. For epsilon>0 the core can be
absorbed, and square completion of theta r^T A_* h against the remaining
quadratic margin gives center penalty theta^2 |h|^2/(4 epsilon).
As before, the reduced margin is valid outside the core as well when
the two exterior costs are separately charged.

With I_n from #658 and G the center gradient bound, the exterior upper
bound for int rho |N|^2 |V|^2 is

    S <= 4 pi V0^2 (G^2 I_4 + 4 M G I_3 + 4 M^2 I_2).

For the optional exterior inverse-square vorticity bound, it is also
bounded by

    S <= 4 pi V2^2 (G + 2 M/R)^2 I_0.

Take the minimum of both valid upper bounds. The full exterior debt is
at most (1-w) T + w^2 S/(4 lambda nu), where T is the first-order
exterior debt of #658 including theta. After division by E_min and
period averaging, the same trace-based necessary threshold
1/4+3 theta/4 applies. The exact verifier recomputes the conditional
jet-to-period pipeline, propagates both tail contributions with rational
upper rounding, and keeps all actual-source and dispatch flags false.

Seven local exact-rational unit tests passed, including exact square
completion, analytic minimizer checks, equality with #658 at w=0, a
synthetic case recovering positive margin when #658 is inconclusive,
tail reduction, center defect, and malformed inputs. The synthetic case
is not claimed to be physically realizable. Run:

    python3 -B research/test_dss_gaussian_solenoidal_blend_gate.py

The source drift, spatial bounds, nonzero periodic profile, PDE
residual, stability and finite-energy reconstruction remain independent
proof obligations. No fleet compute or live configuration change.
