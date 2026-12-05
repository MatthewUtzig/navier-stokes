# DSS forward ODE box enclosure

Status: conditional analytic/numerical infrastructure; not a verified PDE profile,
existence theorem, blow-up certificate, or worker admission.

Extends PR #608 by constructing interval monodromy and forward Gramian boxes
from whole-time-cell rational interval hypotheses for a measurable bounded 3x3
drift B(t). No commutativity, time differentiability, or constant-cell drift
assumption is needed.

## Augmented forward equation

Let X' = B X, X(0)=I, and Y'= B Y + Y B^T + 4 nu I, Y(0)=0.
The block transition for

    H = [[ B, 4 nu I ],
         [ 0, -B^T   ]]

has the form Z = [[X,R],[0,W]], with W=X^{-T}.
Then R'= B R + 4 nu W and (R X^T)' = B (R X^T)
+ (R X^T) B^T + 4 nu I, proving Y=R X^T. Thus M=X(T), Q=Y(T)
can be bounded using forward products, with no interval matrix inversion.

## Time-cell error bound

On a cell of length h, the degree-k Peano--Baker ordered product integral
lies in the interval matrix product H_box^k multiplied by h^k/k!.
For L the maximum absolute row-sum bound of H_box and z=hL,
the omitted tail beyond degree p is bounded entrywise by

    z^(p+1) / ((p+1)! (1-z/(p+2)))

when z/(p+2)<1. Otherwise the bounded implementation returns INCONCLUSIVE.
An identically zero interval power gives an exactly zero subsequent tail.
The positive-length support graph also identifies entries where no nonzero
product can occur: the corresponding transition entry is exactly the identity
entry. Products and accumulated sums are rounded outward to a dyadic grid,
including for negative endpoints. Later cell transitions multiply earlier
ones on the left. Exact symmetry of Q permits intersection of the two
independently valid transpose-entry boxes.

The routine bounds input dimensions, number of cells (64), order (2--12),
rounding bits (16--96), and endpoint sizes. The output rational strings are
compatible with dss_forward_monodromy_gramian.py. Callers must independently
prove that the input cells enclose the entire actual drift, including any
time dependence and nonlinear remainder; point samples are insufficient.

## Verification

Eight local exact-rational unittest methods passed. They include nilpotent
zero drift, scalar analytic expanding and contracting drift, uncertain
diagonal rates, exact noncommuting shears, negative outward rounding, tail
failure, malformed input, and successful downstream PR #608 certificate
composition on a synthetic expanding drift. Neither the example nor the
tests establish provenance of any Navier--Stokes profile.

Run: python3 -B research/test_dss_forward_ode_box.py

All results keep source_drift_verified, full_pde_certificate_verified and
dispatch_authorized false. No live Moana scheduler configuration or worker
roles are modified.
