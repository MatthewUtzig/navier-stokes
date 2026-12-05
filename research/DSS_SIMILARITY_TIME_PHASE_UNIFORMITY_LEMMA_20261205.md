# DSS similarity-time normalization and phase-uniformity lemma

**Status:** R1 exact change-of-variables and compact-phase lemma. This is a normalization/audit aid for the DSS zero-trace ESS route; it does not by itself prove the hypotheses needed in any particular PR or theorem.

## Similarity-time conventions

Set tau=T-t and use the type-I ansatz
[
u(x,t)=\tau^{-1/2}U(y,s),\qquad
y=x/\sqrt{\tau},\qquad
p(x,t)=\tau^{-1}P(y,s),
\qquad s=-\log\tau.
]
Then
[
\frac{ds}{dt}=\frac1\tau,\qquad
\frac{dy}{dt}=\frac{y}{2\tau}.
]
A direct differentiation gives
[
\partial_tu=\tau^{-3/2}
\left(U_s+\frac12y\cdot\nabla U+\frac12U\right).
]
Substituting into unforced incompressible Navier-Stokes yields
[
\boxed{
U_s+U\cdot\nabla U+\frac12y\cdot\nabla U
+\frac12U+\nabla P=\nu\Delta U,
\qquad \nabla\cdot U=0.
}
\tag{1}
]

An alternative logarithmic scale is
[
\eta=-\log\sqrt{\tau}=-\frac12\log\tau.
]
Thus
[
s=2\eta,\qquad
\frac{d\eta}{dt}=\frac1{2\tau},\qquad
ds=2d\eta.
]
If W(y,eta)=U(y,2eta), then (1) becomes
[
\frac12W_\eta+W\cdot\nabla W+\frac12y\cdot\nabla W
+\frac12W+\nabla P=\nu\Delta W.
\tag{2}
]
Equivalently, after multiplying the entire equation by two,
[
W_\eta+2W\cdot\nabla W+y\cdot\nabla W
+W+2\nabla P=2\nu\Delta W.
\tag{3}
]

Therefore a switch from s to eta changes:
- time derivatives by a factor of two;
- integration measures by ds=2 deta;
- a period P in s to period P/2 in eta for W(eta)=U(2eta).

Do not change the time variable in an energy ODE while retaining its old derivative coefficient, integration measure, or period. Equations (1)-(3) assume only a time-coordinate change; any additional amplitude or pressure renormalization must be derived separately.

## A.e.-to-every-phase upgrade

Let Theta be a compact circle with its usual distance. Let E_n:Theta->R be uniformly equicontinuous with a common modulus omega(r), where omega(r)->0 as r->0. If
[
\liminf_{n\to\infty}E_n(\theta)\ge c
\quad\text{for almost every }\theta,
\]
then the same lower bound holds for every theta:
[
\boxed{
\liminf_{n\to\infty}E_n(\theta_0)\ge c
\quad\text{for every }\theta_0\in\Theta.
}
\tag{4}
]

**Proof.** Fix theta_0 and r>0. The full-measure set on which the liminf bound holds intersects every open r-ball, so choose theta_r in that set with dist(theta_r,theta_0)<r. Uniform equicontinuity gives
[
E_n(\theta_0)\ge E_n(\theta_r)-\omega(r).
]
Taking liminf in n gives at least c-omega(r). Let r decrease to zero.

For E_n(theta)=||U_n(theta)||_2^2, a sufficient condition is a uniform bound
[
|E_n'(\theta)|\le
2\|U_n(\theta)\|_2\,\|\partial_\theta U_n(\theta)\|_2\le L.
]
Other dual-space estimates may be used, but the required common modulus must be proved for the actual energy functional.

## Why Fatou alone is insufficient

Fatou's lemma can give an integrated lower bound or an almost-every-phase statement. It does not upgrade an a.e. liminf bound to every phase.

For a concrete continuous counterexample on a circle, let
[
E_n(\theta)=\min\{1,n\,d(\theta,0)\}.
]
Then E_n(0)=0 for every n, while E_n(theta)->1 for every theta!=0. The sequence has no common modulus of continuity. Thus the uniform equicontinuity hypothesis in (4) is substantive, not cosmetic.

## Audit checklist for a DSS zero-trace argument

1. Write the exact tau, s, eta, y, velocity, and pressure definitions used by the energy ODE.
2. Derive ds/dt or deta/dt from tau=T-t; do not infer it from notation.
3. Convert every derivative, time integral, and periodic phase length consistently.
4. State whether the lower bound is integrated, almost everywhere in phase, or pointwise in every phase.
5. If an every-phase conclusion is needed, prove a uniform modulus for the exact energy functional and invoke (4).
6. Verify the modulus from the available PDE bounds; do not assume uniform H1 or time-derivative control without proof.

This note provides the exact conversion and the missing logical bridge, but the particular DSS argument must still establish its own uniform energy modulus and match its actual profile normalization.
