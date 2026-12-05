# Physical derivative closure from normalized chart coefficients

**Dependencies:** PR #484, PR #488, PR #499 and the definitions ChartScalar.eval,
chartT, heightRatio in Lean CellLayerChallenge.lean
(upstream ad53419de079eb8f95f60313473374624a348546).
**Classification:** conditional analytic lemma and exact reference verifier.

Let r=|y|, L=L0>0, t=r/(r+L), eta=y_3/r (r>0). Combine the two
joined rational splines in the signed chart P(t,eta), reflecting the lower
half. The physical multiplier is W(y)=(1-t)^d P(t,eta).
Write M_0, M_t, M_eta, M_tt, M_teta, M_etaeta for uniform absolute
bounds of the indicated polynomial derivatives on both half meshes.
All bounds exist by finiteness; the checker computes exact rational
enclosures using absolute monomial sums on each closed cell, tightened
by tensor Bernstein coefficients where the degree budget permits.
Reflection changes signs, not absolute bounds.

## 1. Chart geometry

Put e=y/r, a=e_3-eta e. Then grad t=(1-t)^2 e/L,
grad eta=a/r, with e.a=0 and |a|<=1. Thus

    ||grad t|| = (1-t)^2/L,
    ||grad eta|| <= (1-t)/(L t).

The Hessian of t has radial eigenvalue -2(1-t)^3/L^2 and two
tangential eigenvalues (1-t)^3/(L^2 t). Consequently

    ||Hess t||_op <= (1-t)^3/L^2 max(2,1/t).

Also r^2 Hess eta = -(a e^T + e a^T + eta(I-ee^T)).
On span(e,a) its two eigenvalues (up to simultaneous sign) are
(-eta +/- sqrt(4-3 eta^2))/2; the orthogonal eigenvalue has modulus
|eta|. This extends by continuity to |eta|=1. For s=|eta| in [0,1],
Cauchy-Schwarz gives s+sqrt(4-3s^2)<=4/sqrt(3). Hence

    ||Hess eta||_op <= 2/(sqrt(3) r^2) <= (7/6)/r^2.

Because grad t and grad eta are orthogonal, the operator norm of their
symmetric tensor product is the product of their lengths, not twice it.

## 2. Flat-origin auxiliary weights: global Lipschitz and decay

Suppose d=1 or 2, P is C0 across all chart interfaces, and P(0,eta)=v
is a common constant. In the interior of each angular interval,
P_eta(0,eta)=0. Across each internal t break P_eta is continuous
because tangential differentiation preserves the polynomial trace
identity, even when the t normal derivative jumps. Integrating the
piecewise derivative P_teta along t gives |P_eta(t,eta)|<=t M_teta.

The physical gradient splits into orthogonal radial and angular terms.
By the chain/product rule, for almost every y with r>0,

    |grad W|^2 <= (1-t)^(2d+2)/L^2 *
        ((d M_0 + (1-t) M_t)^2 + M_teta^2).

In particular K^2=((d M_0+M_t)^2+M_teta^2)/L^2 is a rational
upper bound for the squared global Lipschitz constant, with pointwise
decay |grad W| <= K (1-t)^(d+1).

Justification at interfaces: the finite polynomial partition gives a
continuous piecewise Lipschitz chart function. Away from the origin the
physical map is locally Lipschitz and the chain estimates apply in the
open cells. Generic line segments meet finitely many sphere/cone
interfaces; integrate the bound piecewise, then approximate exceptional
segments by generic ones and use continuity. At the origin the uniform
bound |P(t,eta)-v|<=t M_t proves continuity of W with W(0)=v.
The same segment argument across the origin then gives global Lipschitz.
The formula does not assert C1 for these order-zero joins.

## 3. Constant-core weights: global C2 and weighted Hessian bound

Suppose d=0, all chart joins hold through order two, and the common
constant core occupies t<=tau, 0<tau<=1. If tau=1 then W is constant.
Otherwise W is constant on the physical ball of radius L tau/(1-tau).
Polynomial normal-trace equalities imply equality of every mixed
partial trace of total order <=2, by tangential differentiation; hence
P is C2 across interfaces and corners. The signed height coordinate
is smooth off the origin, including the polar axes: a boundary
polynomial gives a local smooth extension at eta=+/-1. Composition and
the constant core yield global C2, including the origin.

Set A=1-tau. For t>=tau, orthogonality and the bounds in section 1 give

    |grad W|^2 <= (1-t)^2 C1sq,
    C1sq = (A^2 M_t^2 + M_eta^2/tau^2)/L^2.

On the same region, the Hessian chain rule gives

    ||Hess W||_op <= (1-t)^2 C2,
    C2 = (A^2 M_tt + A M_teta/tau
          + (M_etaeta+(7/6)M_eta)/tau^2
          + A M_t max(2,1/tau))/L^2.

Indeed the terms before factoring (1-t)^2/L^2 are bounded by
(1-t)^2 M_tt, (1-t)M_teta/t, M_etaeta/t^2,
(1-t)M_t max(2,1/t), and (7/6)M_eta/t^2.
Inside the core the physical gradient and Hessian vanish. Global
bounds are therefore Lip(W)^2 <= A^2 C1sq and ||Hess W||_op <= A^2 C2.
The bilinear Hessian operator norm is the scalar second Frechet
derivative norm. These estimates supply explicit normalized bounds,
not numerical verification of the full coercivity inequality.

## 4. Exact reference checks

    python3 -B research/chart_physical_regularity_audit.py weight.json
    python3 -B -m unittest discover -s research -p test_chart_physical_regularity_audit.py -v

Input keys: schema=navier_stokes.chart_physical_regularity.v1,
L0=positive canonical rational string, weight=PR #488 normalized weight
or PR #499 normalized SOS weight with complete cellwise positivity witnesses.
The latter uses the peer verifier's checked square identities, not an
untrusted positivity callback or an input Boolean.
Outputs use squared gradient/Lipschitz coefficients to avoid irrational
rounding, and rational Hessian coefficients. The verifier first requires
the exact scalar predicates from #488; it does not claim the existence
of any upstream certificate with those data. Derivative enclosures use
the previous finite degree/input budgets. Physical C2 follows only for
the normalized core fields. No bound on the full nonlinear operator,
certificate completeness, profile existence or blow-up is inferred.
