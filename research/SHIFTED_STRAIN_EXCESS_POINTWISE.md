# Shifted strain-excess pointwise bound

**Date:** 2026-12-05  
**Status:** exact algebraic maximization; conditional pointwise estimate, not a profile construction or blow-up theorem.

## 1. Setup

Let (W) be smooth and divergence-free in three dimensions, and write
[

abla W=S+K,quad S=S^{mathsf T},quad K=-K^{mathsf T},quad
operatorname{tr}S=0,quad Omega=
abla	imes W.
]
Set
[
s=|S|_F^2,quad k=|K|_F^2=rac12|Omega|^2,quad
Q=|
abla W|_F^2=s+k,quad lambda=lambda_{max}(S).
]
The trace-free eigenvalue estimate gives
[
lambda_+^2le rac23s.
]
For any threshold (c>0),
[
(lambda-c)_+^2|Omega|^2
le 2kleft(sqrt{rac{2s}{3}}-cight)_+^2.
]

## 2. Exact optimization at fixed full gradient size

Fix (Q). Since (sin[0,Q]), put (z=sqrt{2s/3}), so
(s=3z^2/2), (k=Q-3z^2/2), and
(0le zlesqrt{2Q/3}). We must maximize
[
H_{Q,c}(z)=2left(Q-rac32z^2ight)(z-c)_+^2.
]
If (Qle 3c^2/2), the interval has (zle c), so the maximum is zero.
If (Q>3c^2/2), the positive interior critical point solves
[
2Q-6z^2+3cz=0.
]
The unique positive root above (c) is
[
z_*(Q,c)=rac{3c+sqrt{9c^2+48Q}}{12}.
]
It lies strictly between (c) and (sqrt{2Q/3}). The derivative has positive
sign on ((c,z_*)) and negative sign on ((z_*,sqrt{2Q/3})), hence it is
the global maximizer.

Define
[
Phi_c(Q)=
egin{cases}
0,&0le Qle 3c^2/2,\[2mm]
2left(Q-rac32z_*^2ight)(z_*-c)^2,&Q>3c^2/2.
end{cases}
]
Then the exact pointwise estimate is
[
oxed{(lambda-c)_+^2|Omega|^2le Phi_c(|
abla W|_F^2).}
]

For (c=0), the optimizer is (z_*=sqrt{Q/3}) and
(Phi_0(Q)=Q^2/3), recovering the unshifted estimate. For every (c>0)
and (Q>3c^2/2), the shifted bound is strictly smaller than (Q^2/3);
below the threshold it vanishes. Thus this refines the uniform estimate
((lambda-c)_+^2|Omega|^2le Q^2/3) by retaining the positive threshold.

## 3. Consequence for a profile certificate

Under the same smoothness, decay, and period-averaging assumptions used in
the strain-excess second-moment argument,
[
overline{int(lambda-c)_+^2|Omega|^2}
le overline{intPhi_c(|
abla W|_F^2)}.
]
The right side can be evaluated or rigorously upper-bounded from a validated
distribution/range enclosure for (Q=|
abla W|_F^2), rather than replacing
the threshold by the coarser (Q^2/3) everywhere. A certificate must control
the spatial integral and time average; point samples alone do not suffice.

Combining this with the lower bound
[
overline{int(lambda-c)_+^2|Omega|^2}
ge 2
u Adelta-Bdelta^2,qquad delta=c-rac14
]
is only legitimate when the corresponding hypotheses and threshold ranges
match. In particular, the lower bound above was derived for (cge1/4)
from the averaged enstrophy identity. The new pointwise upper bound is
valid for any (c>0).

## 4. Reproducibility

Run:
`python3 research/check_shifted_strain_excess_pointwise.py`

The script checks the optimizer against a dense one-dimensional grid, the
zero-threshold limiting identity, the threshold cutoff, and strict improvement
over (Q^2/3) at positive thresholds. These are regression checks of the
algebraic maximization, not validation of a Navier–Stokes profile.
