# Q5 Riccati debt placement: exact two-impulse counterexample

Date: 2026-12-05
Status: exact rational ODE counterexample; negative result / proof-obligation correction.
Scope: scalar comparison model only. This is not a Navier–Stokes blow-up result.

## Setup

Consider
```
m' = m^2,   m(0)=1/10,
```
on the interval [0,8], with nonnegative debt impulses of total mass d=1/2.
Across an impulse of size d_j, the state jumps by m(t_j^+)=m(t_j^-)-d_j.
Between impulses the exact flow is
```
Phi_t(m) = m/(1-t*m).
```
All trajectories below remain finite between impulses.

## Every single impulse

Place the entire debt d=1/2 at time tau in [0,8]. The pre-impulse state is
```
x(tau) = (1/10)/(1-tau/10) = 1/(10-tau).
```
For tau<8, the post-impulse state is x-1/2 and the terminal state is
```
F(tau) = Phi_(8-tau)(x-1/2) = (x-1/2)/(1-(8-tau)(x-1/2)).
```
The derivative of F has the sign of x(tau)-d/2. Since x increases from 1/10 to 1/2, the unique minimizer is where x=1/4, namely tau=6. At tau=6, x=1/4, the post-impulse state is zero, and the terminal state is exactly -1/6. Endpoint limits do not produce a smaller value.

## A split schedule is strictly worse

Instead place d_1=1/4 at t=0 and d_2=1/4 at t=8.

After the first impulse:
```
m(0+) = 1/10 - 1/4 = -3/20.
```
Evolving for eight time units:
```
m(8-) = (-3/20)/(1-8*(-3/20)) = -3/44.
```
After the second impulse:
```
m(8+) = -3/44 - 1/4 = -7/22.
```
Since -7/22 < -1/6, the split schedule is strictly more adverse than every single-impulse schedule with the same total debt.

## Consequence

An optimizer over arbitrary nonnegative debt measures cannot be reduced to a single impulse without an additional structural theorem. In particular, the sign-aware first-variation calculation for one impulse does not establish a global impulse-concentration principle. A valid Q5 cell update must either:

1. prove a restriction on the admissible Fisher-density time profile that excludes split schedules;
2. solve or rigorously bound the distributed-measure control problem; or
3. use a certified subcell adjoint-weight envelope that retains the shared-stock constraint.

The linear shared-stock fractional-knapsack dual remains a valid bound for a linearized integrated objective; it does not by itself optimize the nonlinear terminal Riccati state.

## Verification

Run:
```sh
python3 research/check_q5_two_impulse_counterexample.py
```
The checker uses only Python's `fractions.Fraction` and asserts the exact rational identities, the single-impulse threshold time, and the strict comparison.

## Limitations

This is a counterexample to a scalar debt-placement reduction, not a counterexample to a Navier–Stokes theorem. It does not derive the Fisher source from the PDE, establish a Riccati inequality for a Navier–Stokes solution, certify a pole, or prove blow-up.
