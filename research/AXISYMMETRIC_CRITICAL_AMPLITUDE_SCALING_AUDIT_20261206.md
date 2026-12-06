# Axisymmetric concentration: subcritical versus Navier–Stokes-critical amplitude

Date: 2026-12-06 UTC

Status: exact scaling classification. It does not construct a time-dependent
solution or prove blow-up.

## 1. General amplitude family

Let a smooth compactly supported axisymmetric profile be concentrated at
spatial scale `epsilon`, with velocity amplitude
`u_epsilon = epsilon^(-alpha) u_0(x/epsilon)`. The parabolic time scale is
`t=epsilon^2 tau`. For the lifted variables
`xi=u^theta/r` and `eta=omega^theta/r`, this gives
```
u_epsilon amplitude:       epsilon^(-alpha)
xi_epsilon amplitude:      epsilon^(-alpha-1)
eta_epsilon amplitude:     epsilon^(-alpha-2).
```

The exact scaling exponents are:
```
kinetic energy ||u||_2^2:             epsilon^(3-2 alpha)
enstrophy ||omega||_2^2:              epsilon^(1-2 alpha)
velocity ||u||_3:                     epsilon^(1-alpha)
lifted ||xi||_2^2:                    epsilon^(3-2 alpha)
lifted ||grad_5 xi||_2^2:             epsilon^(1-2 alpha)
lifted ||eta||_2^2:                   epsilon^(1-2 alpha)
lifted ||eta||_(L^(5,1)):              epsilon^(-alpha-1).
```

The meridional advection and swirl source `partial_z(xi^2)` in the eta
equation both scale as `epsilon^(-2 alpha-3)`. The eta time derivative and
viscous diffusion scale as `epsilon^(-alpha-4)`. Their ratio is therefore
`epsilon^(1-alpha)/nu`.

## 2. The previous compact concentration is subcritical

The nonzero-swirl compact-data family in
`AXISYMMETRIC_NONZERO_SWIRL_COMPACT_DATA_CONCENTRATION_20261206.md`
uses `alpha=1/2`. It has:
- kinetic energy `~ epsilon^2`;
- bounded enstrophy;
- velocity `L^3` norm `~ epsilon^(1/2)`, tending to zero;
- eta `L^(5,1)` norm `~ epsilon^(-3/2)`;
- nonlinear advection and swirl-source terms smaller than viscosity by
  `epsilon^(1/2)/nu` on the parabolic scale.

For fixed positive viscosity, sufficiently small members fall into the
standard small-`L^3` global mild-solution regime (Kato, *Strong L^p
solutions of the Navier–Stokes equation in R^m*, Math. Z. 187 (1984),
471–480). Thus this static family is a useful obstruction to endpoint
interpolation, but it is not a plausible blow-up sequence: its large initial
eta Lorentz norm is accompanied by small critical velocity norm and rapid
diffusive dominance.

## 3. The critical amplitude

At `alpha=1`:
- velocity `L^3` is scale invariant;
- kinetic energy scales as `epsilon`;
- enstrophy scales as `epsilon^(-1)`;
- eta `L^(5,1)` scales as `epsilon^(-2)`;
- nonlinear advection, the swirl source, and viscosity balance on the
  parabolic time scale.

This is the correct amplitude for a candidate nonlinear concentration
mechanism. But taking `alpha=1` for a fixed profile is only the ordinary
Navier–Stokes scaling symmetry; it does not create blow-up from a global
solution. A genuine construction needs a time-dependent profile/scale
dynamics (for example, a backward discretely self-similar orbit) whose
rescaled shape persists and satisfies the full equations.

## 4. Research consequence

Do not optimize the previous `alpha=1/2` family as a blow-up candidate.
The next mathematical target is a critical `alpha=1` evolution with:
1. nontrivial swirl source `partial_z(xi^2)`;
2. a controlled meridional strain field;
3. a closed pressure and divergence constraint;
4. an error estimate that survives infinitely many rescalings;
5. finite-energy smooth initial data after the backward orbit is localized
   or matched to the far field.

## 5. Exact checker

Run:
```bash
python3 -B research/check_axisymmetric_critical_amplitude_scaling.py
```
The checker uses `fractions.Fraction` to verify the exponents and term
balances exactly. It is a scaling audit, not a numerical simulation or proof.
