# NS-10-S7: Lorentz-critical time source classes for pointwise Q4 heat response

Date: 2026-12-06 UTC
Parent: NS-10-S4/S5/S6
Scope: linear five-dimensional heat response to the lifted swirl source
Status: conditional endpoint estimate; full drift-coupled Q4 remains open

## 1. Heat response

Let
[
q_S(t)=int_0^t e^{
u(t-s)Delta_5}partial_z f(s),ds,
qquad f=F^2,
]
and target (q_Sin L^infty_tL^{5/3}_x(mathbb R^5)).

For (5/4<rle5/3), the heat-kernel estimate is
[
|partial_z e^{
u	auDelta_5}g|_{5/3}
le C(
u	au)^{-alpha(r)}|g|_r,
quad
alpha(r)=rac12+rac52left(rac1r-rac35ight)
=rac5{2r}-1.
]

## 2. Critical scaling line

Under the energy-preserving parabolic concentration
[
F_lambda(t,y)=lambda^{5/2}F(lambda^2t,lambda y),
qquad f_lambda=F_lambda^2,
]
the target scales as
[
|q_{S,lambda}|_{L^infty L^{5/3}}
=lambda|q_S|_{L^infty L^{5/3}}.
]
The mixed source norm (L^p_tL^r_x) scales as
[
|f_lambda|_{L^pL^r}
=lambda^{5-5/r-2/p}|f|_{L^pL^r}.
]
The scale-critical relation for the target is therefore
[
oxed{rac5r+rac2p=4.}
]
On this line,
[
alpha(r)=rac5{2r}-1=1-rac1p=rac1{p'}.
]
Thus the time kernel is exactly at the weak-Lorentz endpoint
(	au^{-1/p'}in L^{p',infty}(0,T)), not strong (L^{p'}).

## 3. Lorentz endpoint estimate

O'Neil's Lorentz Hölder inequality gives
[
int_0^t(t-s)^{-1/p'}g(s),ds
le C|g|_{L^{p,1}(0,t)}.
]
Consequently, for every finite critical pair
(5/4<rle5/3), (2le p<infty) satisfying
(5/r+2/p=4),
[
oxed{
|q_S|_{L^infty(0,T;L^{5/3})}
le C
u^{-1/p'}
|f|_{L^{p,1}(0,T;L^r)}.
}
]
In particular, the endpoint pair ((p,r)=(2,5/3)) yields
[
|q_S|_{L^infty L^{5/3}}
le C
u^{-1/2}|F^2|_{L^{2,1}_tL^{5/3}_x}.
]

This is a sufficient linear-source estimate. It does not assert that the Lorentz norm follows from Navier–Stokes energy.

## 4. Why ordinary time-Lp is not enough for this proof

At the critical line the kernel exponent equals (1/p'). The absolute-value
Hölder argument would require (	au^{-1/p'}in L^{p'}), which fails
logarithmically. For example, near (	au=0),
[
g(	au)=	au^{-1/p}(log(1/	au))^{-1}
]
belongs to (L^p(0,e^{-2})) for (p>1), while
[
int_0^{e^{-2}}	au^{-1/p'}g(	au),d	au
=int_0^{e^{-2}}rac{d	au}{	aulog(1/	au)}
=infty.
]
The Lorentz refinement (L^{p,1}) is therefore a natural endpoint target
for this heat-kernel route.

This does not prove that every possible PDE estimate fails on ordinary
(L^p_tL^r_x); it identifies the precise endpoint obstruction in the
standard kernel/Hölder argument.

## 5. Relation to NS-10-S6

The two Besov conditions from S6,
[
F^2in L^infty_tdot B^0_{5/4,1}
quad	ext{or}quad
F^2in L^2_tdot B^1_{5/4,1},
]
are alternative critical refinements that exploit spatial frequency
summability. S7 supplies a complementary time-Lorentz route along the
critical Lebesgue scaling line.

The standard energy estimate
(F^2in L^2_tL^{5/4}_x) is not one of these critical source conditions:
its parabolic scaling exponent is zero, while the pointwise quotient
target scales with exponent one. It does not close the endpoint.

## 6. Remaining Q4 obligations

- Prove one of the stated critical source bounds on the same Navier–Stokes
  trajectory, or find a different source estimate.
- Control the full drift (Ucdot
abla q), including its divergence and
  moving-core flux.
- Verify the canonical stream-function normalization and all boundary
  terms.
- Obtain same-trajectory bounds; do not substitute independent-time
  envelopes or model pulses for a solution.

No blow-up theorem or global-regularity theorem is claimed.
