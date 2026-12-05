# Shifted all-q strain-excess closure with a pointwise gradient cap

**Status:** exact algebraic refinement and conditional profile obstruction  
**Parent results:** ALL_Q_STRAIN_EXCESS_MOMENT_CLOSURE, SHIFTED_STRAIN_EXCESS_POINTWISE, CLOSED_FORM_SHIFTED_STRAIN_ENVELOPE

## 1. Setting and the lower moment hierarchy

Let W(s,y) be a smooth, divergence-free backward-similarity profile, periodic in s (or periodic up to an orthogonal rotation), with enough decay and regularity for the following integrations by parts. Write
[
S=	frac12(
abla W+
abla W^T),quad
K=	frac12(
abla W-
abla W^T),quad
Omega=
abla	imes W.
]
Use period averages and define
[
A=overline{|
ablaOmega|_2^2},quad
B=overline{|Omega|_2^2},quad
X_*=sup_s|
abla W(s)|_2,quad
Y_*=sup_s|Delta W(s)|_2,
]
and the additional pointwise certificate field
[
G_*=operatorname*{ess,sup}_{s,y}|
abla W(s,y)|_F<infty.
]
Let (C_S=2^{2/3}/(sqrt3pi^{2/3})) be the sharp scalar Sobolev constant in three dimensions.

The profile enstrophy identity is
[
overline{int Omegacdot SOmega,dy}
=
u A+	frac14 B.
]
With (lambda_1=lambda_{max}(S)) and
[
Z=(lambda_1-	frac14)_+,
]
the pointwise inequality (Omegacdot SOmegaleqlambda_1|Omega|^2) gives
[
overline{int Z|Omega|^2,dy}geq
u A.
]
Jensen's inequality with measure (|Omega|^2,ds,dy) therefore yields, for every real (qgeq1),
[
overline{int Z^q|Omega|^2,dy}
geq rac{(
u A)^q}{B^{q-1}}.
	ag{1}
]

## 2. Exact shifted pointwise matrix envelope for every real q

Put (Q=|
abla W|_F^2=|S|_F^2+|K|_F^2) and (a=sqrt{2/3}). Since S is trace-free,
[
lambda_1leq a|S|_F,qquad |Omega|^2=2|K|_F^2.
]
For (Q>0), set (t=|S|_F/sqrt Qin[0,1]) and (	heta=(1/4)/sqrt Q). Then
[
Z^q|Omega|^2
leq 2Q^{(q+2)/2}(at-	heta)_+^q(1-t^2).
]
Define the normalized shifted coefficient
[
alpha_q(	heta)
=2max_{0leq tleq1}(at-	heta)_+^q(1-t^2).
	ag{2}
]
If (	hetageq a), then (alpha_q(	heta)=0). If (0leq	heta<a), the maximizer is unique and interior. Differentiating (2) gives
[
qa(1-t^2)=2t(at-	heta).
]
Writing (u=at-	heta), the positive solution is
[
u(q,	heta)
=rac{sqrt{	heta^2+q(q+2)a^2}-(q+1)	heta}{q+2},
qquad
t(q,	heta)=rac{u(q,	heta)+	heta}{a}.
	ag{3}
]
Consequently
[
alpha_q(	heta)
=2u(q,	heta)^q
left(1-rac{(u(q,	heta)+	heta)^2}{a^2}
ight).
	ag{4}
]
At (	heta=0), this reduces exactly to the unshifted matrix constant
[
C_{
m mat}(q)
=rac4{q+2}left(rac{2q}{3(q+2)}
ight)^{q/2}.
]
For every (	heta>0), (alpha_q(	heta)<C_{
m mat}(q)): the positive shift is retained instead of discarded.

The envelope theorem at the unique maximizer gives
[
partial_	hetalogalpha_q(	heta)=-rac q{u(q,	heta)}<0.
	ag{5}
]
Thus (alpha_q) decreases with (	heta), equivalently increases with Q. The q=2 specialization of (2)–(4) is exactly the closed-form shifted envelope in CLOSED_FORM_SHIFTED_STRAIN_ENVELOPE.

## 3. Use of the pointwise gradient cap

Since (Qleq G_*^2), one has (	hetageq1/(4G_*)). By (5),
[
Z^q|Omega|^2
leq
alpha_q!left(rac1{4G_*}
ight)|
abla W|_F^{q+2}.
	ag{6}
]
If (G_*leq (1/4)/a=sqrt{3/2}/4), then Z vanishes identically, contradicting (1) for (
u A>0). Hence a candidate profile must satisfy
[
G_*>rac{sqrt{3/2}}4.
	ag{7}
]

Integrating (6) and applying the Sobolev interpolation
[
overline{int|
abla W|^{q+2},dy}
leq C_S^{3q/2}X_*^{(4-q)/2}Y_*^{3q/2},
qquad 1leq qleq4,
]
gives the shifted all-q necessary profile constraint
[
oxed{
rac{(
u A)^q}{B^{q-1}}
leq
alpha_q!left(rac1{4G_*}
ight)
C_S^{3q/2}X_*^{(4-q)/2}Y_*^{3q/2},
qquad 1<qleq4.
}
	ag{8}
]
The q=1 endpoint is understood as the limit q down to 1. For finite G_* the coefficient in (8) is strictly smaller than C_mat(q). This is a strict refinement of the existing all-q closure, under the additional pointwise-gradient-cap hypothesis.

## 4. Closed-form optimizer over the continuous q-family

Set
[
	heta=rac1{4G_*},qquad
kappa=rac{
u Asqrt{X_*}}{B,C_S^{3/2}Y_*^{3/2}},
]
and define
[
L_	heta(q)=
log!left(
rac{(
u A)^q}
{B^{q-1}alpha_q(	heta)
 C_S^{3q/2}X_*^{(4-q)/2}Y_*^{3q/2}}

ight).
]
At the maximizing t in (2), differentiation with respect to q gives
[
partial_qlogalpha_q(	heta)=log u(q,	heta),
qquad
L_	heta'(q)=lograc{kappa}{u(q,	heta)}.
	ag{9}
]
Implicit differentiation of the stationarity equation gives
[
partial_q t
=rac{a(1-t^2)}{2(at(q+2)-	heta)}>0.
]
Thus u(q,theta) is strictly increasing and (L_	heta''(q)=-u_q/u<0): the continuous all-q family is strictly concave and has a unique maximizer, possibly at an endpoint.

Define the endpoint values
[
u_1(	heta)=rac{sqrt{	heta^2+3a^2}-2	heta}{3},
qquad
u_4(	heta)=rac{sqrt{	heta^2+24a^2}-5	heta}{6}.
]
The maximizing exponent on [1,4] is
[
q_*=
egin{cases}
1,&kappaleq u_1(	heta),\[2mm]
dfrac{2kappa(kappa+	heta)}
{a^2-(kappa+	heta)^2},
&u_1(	heta)<kappa<u_4(	heta),\[3mm]
4,&kappageq u_4(	heta).
end{cases}
	ag{10}
]
The interior formula follows by setting u(q,theta)=kappa in (9) and substituting (t=(kappa+	heta)/a) into the stationarity equation. Therefore the entire continuous family (8) is equivalent to checking (L_	heta(q_*)leq0); if (L_	heta(q_*)>0), the supplied profile bounds are incompatible with the profile equations.

When theta tends to zero, (u_1	osqrt2/3), (u_4	o2/3), and (10) reduces to the previously established unshifted optimizer (q_*=6kappa^2/(2-3kappa^2)), clamped to [1,4].

## 5. Certificate requirements and limitations

A usable certificate must provide a rigorous global upper bound (G_*) for (|
abla W|_F), not merely a sampled maximum. A uniform derivative-decay estimate plus a validated compact-region bound is sufficient. Smoothness alone, or the velocity tail (W=O(|y|^{-1})) alone, is not enough to assert a numerical value of (G_*).

The exact-rational companion checker validates the algebraic root, shifted coefficient improvement, q=2 crosswalk, endpoint thresholds, and closed-form q_* identity. It does not verify the PDE, Sobolev inequality, a profile, a numerical certificate, or blow-up.

This result is a stronger necessary condition for candidate backward-DSS profiles. It neither constructs a profile nor proves finite-time Navier–Stokes blow-up.
