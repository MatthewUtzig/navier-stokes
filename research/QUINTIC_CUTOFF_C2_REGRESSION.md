# Exact C2 audit of the quintic radial cutoff

**Date:** 2026-12-05  
**Status:** exact polynomial identity and regression test; not a PDE estimate or profile existence result.

## Definition

On the transition coordinate `t = r/R - 1` in `[0,1]`, use

`p(t) = 1 - 10 t^3 + 15 t^4 - 6 t^5`.

Extend by `p=1` on the inner region and `p=0` outside the outer radius.

## Endpoint matching

Direct differentiation gives

`p'(t) = -30 t^2 (1-t)^2`,

`p''(t) = -60 t + 180 t^2 - 120 t^3`.

At the inner endpoint, `(p,p',p'')=(1,0,0)`. At the outer endpoint, `(p,p',p'')=(0,0,0)`. Thus the piecewise extension is C2 across both radial interfaces. The derivative factorization also proves monotonicity on the transition interval.

The exact transition integral is

`integral_0^1 p(t) dt = 1/2`.

## Verification

`test_quintic_cutoff_c2.py` checks both endpoint jets, the derivative factorization, monotonicity at rational sample points, and the exact integral using `fractions.Fraction` only. Four tests pass under Python's unittest runner.

## Scope and limitation

These checks establish the algebraic regularity of this chosen cutoff polynomial only. They do not establish estimates for an unknown profile, justify any infinite-radius limit, or imply Navier–Stokes blow-up. Any PDE use must separately track the rescaling, radial measure, cutoff powers (for example `chi^2`), and boundary terms.
