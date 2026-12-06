# General parabolic Lorentz threshold for derivative Duhamel maps

**Date:** 2026-12-06 UTC  
**Status:** exact heat-kernel scaling and time-convolution criterion; no Navier–Stokes blow-up or regularity conclusion.

## 1. Setting

Let d >= 1, 1 < p <= q < infinity, integer m >= 1, and nu > 0. Consider a spatial derivative of order m applied to the heat semigroup:
[
mathcal T_m F(t)=int_0^t D^m e^{
u(t-s)Delta_d}F(s),ds.
]
For a fixed derivative component, heat-kernel scaling and Lorentz Young inequalities give
[
|D^m e^{
u	auDelta_d}g|_{L^{q,1}}
le C_{d,p,q,m}(
u	au)^{-gamma}
|g|_{L^{p,1}},
quad
gamma=rac m2+rac d2left(rac1p-rac1qight).
]

## 2. Exact time-convolution criterion

If F belongs to L^1((0,T);L^{p,1}), Tonelli and the time Young inequality yield
[
|mathcal T_mF|_{L^1_tL^{q,1}_x}
le rac{C_{d,p,q,m}}{1-gamma}

u^{-gamma}T^{1-gamma}
|F|_{L^1_tL^{p,1}_x}
]
whenever gamma < 1. Thus the elementary L1-in-time argument is available precisely in the range
[
oxed{rac1p-rac1q<rac{2-m}{d}.}
]
At gamma = 1, the scalar time kernel is tau^-1 and is not locally integrable; for gamma > 1 it has a power singularity. This is a criterion for this semigroup estimate, not a statement that the full PDE lacks compensating structure.

## 3. Parabolic concentration scaling

Let f be a smooth rapidly decaying function for which the selected differentiated heat response is nonzero on a fixed rescaled time interval. Define
[
F_epsilon(s,x)=epsilon^{-2-d/p}
mathbf 1_{(0,epsilon^2)}(s) f(x/epsilon).
]
Then
[
|F_epsilon|_{L^1_sL^{p,1}_x}
=|f|_{L^{p,1}},
]
while at t=epsilon^2 tau the Duhamel output has amplitude epsilon^{-d/p-m}. Consequently its L1_t Lq,1_x norm on a fixed rescaled interval has the scaling factor
[
epsilon^{2-m-d(1/p-1/q)}=epsilon^{2(1-gamma)}.
]
For gamma > 1 this diverges as epsilon tends to zero, proving that no scale-uniform estimate of the displayed type can hold in that range. At gamma = 1 the scaling is neutral; the failure of the elementary Young proof is logarithmic, and a separate endpoint argument is needed to prove unboundedness for a particular operator.

## 4. Navier–Stokes specialization

For the five-dimensional lifted eta equation, d=5, m=1, p=5/3 and q=5:
[
gamma=rac12+rac52left(rac35-rac15ight)=rac32.
]
The concentration factor is epsilon^-1. This recovers the concrete obstruction recorded in `NAVIER_STOKES_ETA_DUHAMEL_ENDPOINT_SCALING_NO_GO_20261206_GPT62.md`: bare L1_t L^(5/3,1)_x control of the source cannot yield the target L1_t L^(5,1)_x estimate through the zero-drift heat Duhamel map.

For q=12/5, gamma=23/24 and the estimate is valid, with time factor 24 nu^-23/24 T^1/24. This illustrates the subcritical range immediately below the endpoint q=5/2.

## 5. Verification boundary

- Heat-kernel exponent: follows from the Gaussian derivative scaling and Lorentz convolution.
- Time integrability condition: exact scalar integration of tau^-gamma.
- Concentration scaling: exact parabolic rescaling.
- Endpoint gamma=1 operator unboundedness: not asserted by the scaling calculation alone.
- Coupled drift/source cancellation in Navier–Stokes: remains open.
- Finite-time singularity: not claimed.

## 6. Next research question

Can the axisymmetric coupled system produce a compensated source norm, frequency-localized cancellation, or drift-dependent estimate that beats the zero-drift concentration obstruction without assuming the target critical norm? Any proposed estimate should be tested against the gamma>1 concentration family and should identify precisely which coupled-equation structure defeats that test.
