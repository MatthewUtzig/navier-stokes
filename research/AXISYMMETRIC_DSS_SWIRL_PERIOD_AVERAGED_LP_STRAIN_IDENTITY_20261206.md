# Period-averaged Lp strain identity for backward-DSS axisymmetric swirl

Date: 2026-12-06 UTC

Status: conditional integral identity for smooth periodic profiles with
sufficient decay and integrability. It is a necessary condition, not an
existence or blow-up theorem.

## 1. Rescaled swirl equation

Use backward similarity variables
`tau=T-t`, `s=-log(tau)`, `y=(X',z)/sqrt(tau)`, with
`u=tau^(-1/2)U` and `xi=tau^(-1)Xi`. Let
`A=U^r/rho`, `V=(A y',U^z)`. The swirl equation is
```
partial_s Xi + (V+y/2).grad_5 Xi + (1+2A)Xi = nu Delta_5 Xi,
div_5(V+y/2) = 2A + 5/2.
```

## 2. Conditional period-averaged identity

Assume `Xi` is smooth and `P`-periodic in `s`. For some `p>=2`,
assume `|Xi|^p`, `A|Xi|^p`, and
`|Xi|^(p-2)|grad_5 Xi|^2` are integrable over
`[0,P] x R^5`, with cut-off boundary terms vanishing.

Multiply the equation by `|Xi|^(p-2)Xi` and integrate. Periodicity removes
the time derivative. Integration by parts in the transport term gives
```
integral (V+y/2).grad_5 Xi * |Xi|^(p-2)Xi
    = -(1/p) integral (2A+5/2)|Xi|^p.
```
The diffusion term is
`-nu(p-1) integral |Xi|^(p-2)|grad_5 Xi|^2`. Therefore
```
nu(p-1) D_p
 + (1 - 5/(2p)) Y_p
 + (2(p-1)/p) A_p = 0,
```
where
```
Y_p = integral_0^P integral_R5 |Xi|^p,
D_p = integral_0^P integral_R5 |Xi|^(p-2)|grad_5 Xi|^2,
A_p = integral_0^P integral_R5 A |Xi|^p.
```
Equivalently,
```
A_p = -(2p-5)/(4(p-1)) * Y_p - (p nu)/2 * D_p.
```

For a nonzero decaying profile, `D_p>0`. Hence for every `p>=5/2`,
```
integral_0^P integral_R5 A |Xi|^p < 0.
```
In words: the radial strain must have a strictly negative average when
weighted by any sufficiently high integrable power of the rescaled swirl.

At `p=2`, the identity specializes to
```
A_2 = (1/4) Y_2 - nu D_2.
```
At `p=5/2`, the zeroth-order term vanishes and the weighted strain integral
is exactly `-(5 nu/4)D_(5/2)`.

## 3. Relation to the maximum-point threshold

The previous note
`AXISYMMETRIC_DSS_SWIRL_COMPRESSION_THRESHOLD_20261206.md`
shows that the maximum of a nonzero decaying periodic `|Xi|` requires
`A<=-1/2` at that point. The present identity is complementary: it requires
negative `|Xi|^p`-weighted mean strain for `p>=5/2`. The profile therefore
cannot sustain swirl using net radial expansion alone; a compressive
meridional component is necessary.

## 4. Research use

For a numerical or computer-assisted axisymmetric DSS candidate, this gives
two independent rejection tests:
1. At the peak of `|Xi|`, check `A<=-1/2`.
2. For every verified `p>=5/2` in the integrability range, check the
   period-averaged identity and the strict negativity of `A_p`.

A candidate failing either condition cannot solve the rescaled swirl
equation under the stated assumptions. Passing them does not establish the
meridional equation, pressure compatibility, profile existence, or a
finite-energy physical solution.

## 5. Limitations

The argument requires global integrability and vanishing boundary fluxes.
If the DSS profile has a non-integrable far-field tail, the identity must be
rederived with cutoffs and the tail flux retained. No conclusion about
non-axisymmetric profiles follows. The identity does not construct a profile
or prove blow-up.
