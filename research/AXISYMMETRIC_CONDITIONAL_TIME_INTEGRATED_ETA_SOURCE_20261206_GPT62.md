# Axisymmetric 5D swirl: conditional time-integrated eta-source bound

Date: 2026-12-06 UTC

Status: combined conditional estimate for smooth decaying solutions; the required strain hypothesis is not established by the current research and this is not a blow-up or regularity theorem.

## 1. Definitions

Let `xi=u^theta/r`, `a=u^r/r`, and let `q>=2`. In the five-dimensional lift, define

`Y_q(t)=||xi(t)||_(L^q(R^5))^q`

`D_q(t)=nu(q-1)q int_R5 |xi|^(q-2)|grad xi|^2 dX`.

The exact finite-q identity is

`dY_q/dt + D_q = -2(q-1) int_R5 a |xi|^q dX`.

## 2. Critical strain absorption

Set `A(t)=||a_-(t)||_(L^(5/2)(R^5))` and `f=|xi|^(q/2)`. Five-dimensional Sobolev gives

`int a_- |xi|^q <= S_5^2 A(t) ||grad f||_2^2`.

Since

`D_q = [4 nu(q-1)/q] ||grad f||_2^2`,

the production is at most

`theta_q(t) D_q(t)`, where `theta_q(t)=q S_5^2 A(t)/(2 nu)`.

If `sup_(0<=t<=T) theta_q(t) <= theta_* < 1`, then

`dY_q/dt + (1-theta_*)D_q <= 0`.

Integration yields

`int_0^T D_q(t) dt <= Y_q(0)/(1-theta_*)`.

## 3. Feed the dissipation into the eta-source Hardy bound

The transverse R^4 Hardy estimate from the companion note gives

`F_q(t)=(1/(2 pi^2)) int_R5 |xi|^q/r^2 dX <= [q/(8 pi^2 nu(q-1))]D_q(t)`.

Combining the two inequalities,

`int_0^T F_q(t)dt <= q/[8 pi^2 nu(q-1)(1-theta_*)] ||xi(0)||_q^q`.

For the eta-energy source, take q=4. Then

`int_0^T int_R int_0^infty r |xi|^4 dr dz dt <= ||xi(0)||_4^4/[6 pi^2 nu(1-theta_*)]`,

provided

`S_5^2 sup_t ||(u^r/r)_-||_(5/2) <= theta_* nu/2`, with `theta_*<1`.

## 4. Exact scope and remaining obstruction

This closes the time integral of the eta source under a uniform critical negative-strain smallness hypothesis at the matching exponent q. It removes the need for a separate L-infinity bound on xi in this particular source estimate.

It does **not** derive the strain smallness from Navier–Stokes, nor control the eta equation's remaining transport, stretching, or pressure terms. The threshold becomes more restrictive with q; it is not a uniform-in-q estimate. The next step is to derive A(t) from the coupled meridional equations or to identify a rigorous obstruction to doing so.
