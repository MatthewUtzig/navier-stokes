# Pressure-free moving-frame witness persistence from local fluctuation energy

Date: 2026-12-05. Conditional dynamical lemma following PR #483
(DSS_SPARSE_SPACETIME_WITNESS_TO_BKM.md). No exact profile or blow-up
trajectory is constructed.

## 1. Similarity equation and moving test

For a classical unforced incompressible NS solution on R^3 with viscosity
nu>0, write tau=T-t=e^{-s}, y=x/sqrt(tau), U=sqrt(tau)u,
Pi=tau p. The exact equation is

    U_s + U/2 + (y/2+U) dot grad U + grad Pi = nu Delta U.

Take a nonzero smooth compact vector test psi supported in B_R with
phi=curl psi nonzero. Then div phi=0 and integral phi=0. On a similarity
interval [b,b+d], take any absolutely continuous center z(s).
Define c(s)=z'(s)-z(s)/2 a.e. and

    v(s,xi)=U(s,z(s)+xi)-c(s),
    m(s)=integral U(s,z(s)+xi) dot phi(xi) dxi
        =integral v(s,xi) dot phi(xi) dxi,
    F(s)=integral_{B_R}|v(s,xi)|^2 dxi.

Assume F is integrable on the interval. Set
K=||psi||_1>0, A=||nu Delta phi + phi + (xi dot grad phi)/2||_2,
B=max(0,sup_xi lambda_max(-S_phi(xi))),
where S_phi=(grad phi + grad phi^T)/2.

The exact scalar projected equation is

    m'(s)= integral v dot [nu Delta phi + phi + (xi dot grad phi)/2]
           + integral (v tensor v):S_phi.                     (1)

Proof: Differentiate the translated U pairing along z, justified
a.e. by absolute continuity and smoothness of U on compact slabs.
The drift y/2+U-z' becomes xi/2+v. Constant c drops from the
zeroth-order pairing because integral phi=0; spatial derivatives
annihilate c. Integrate by parts. The pressure pairs to zero because
div phi=0. The linear drift integration gives +3phi/2, and the
zeroth order gives -phi/2, leaving +phi. Since div v=0, the
transport pairs as +(v tensor v):grad phi, whose antisymmetric part
vanishes. No derivative of c is used, and no pressure norm is needed.

Thus m' >= -A sqrt(F)-B F a.e. The center may be chosen by the ODE
z'=z/2+c, with c the local mean U on B_R(z); then F is exactly the
local fluctuation energy about that mean (local existence follows
from smoothness; the lemma only requires the center on the chosen
finite window). Other moving frames are allowed. No global bound on
the mean velocity is assumed.

## 2. Exact BKM window lower bound

Assume m(b)>=a>0. Let E(h)=integral_b^{b+h} F(s) ds for 0<=h<=d.
Since m(s)=<curl U(s,z+.),psi>, |m(s)| <= K ||curl U(s)||_infty.
Integrate the lower bound for m' twice, using Tonelli:

    K integral_b^{b+d} ||curl U(s)||_infty ds
       >= [a d - A integral_0^d (d-r) sqrt(F(b+r)) dr
               - B integral_0^d (d-r) F(b+r) dr]_+.          (2)

The notation [x]_+ means max(x,0). The physical BKM integral on the
corresponding time interval is exactly the integral on the left divided
by K, since omega=tau^{-1} curl U and dt=tau ds.

By Cauchy--Schwarz and (d-r)<=d, (2) implies the single-budget bound

    integral_window ||omega||_infty dt
       >= (d/K) [a - A sqrt(d E(d)/3) - B E(d)]_+.             (3)

A sharper bound follows if E(h)<=M h^alpha for all 0<=h<=d with
M>=0 and 0<alpha<=1. Indeed,

    integral_0^d (d-r)F(b+r) dr = integral_0^d E(h) dh
        <= M d^(1+alpha)/(1+alpha),

and integrating integral_0^h sqrt(F(b+r)) dr <= sqrt(h E(h)) gives

    integral_0^d (d-r)sqrt(F(b+r)) dr
        <= 2 sqrt(M) d^((alpha+3)/2)/(alpha+3).

Therefore

    BKM_window >= (d/K) [a
        - 2 A sqrt(M) d^((alpha+1)/2)/(alpha+3)
        - B M d^alpha/(alpha+1)]_+.                         (4)

For alpha=1, put C=A sqrt(M)+B M. Then the right side is
(d/K)[a-C d/2]_+. On an available horizon H>0, d=min(H,a/C)
maximizes this lower quadratic when C>0; for C=0 take d=H.
The resulting floor is at least a d/(2K).

## 3. Sparse snapshots, adaptive durations, and concentration obstruction

Suppose there are disjoint available similarity-time windows
[b_n,b_n+H_n] with m_n(b_n)>=a>0 for the same translated test.
Independent centers may be chosen for each window. For any durations
0<d_n<=H_n satisfying

    A sqrt(d_n E_n(d_n)/3)+B E_n(d_n)<=a/2,

(3) yields BKM >= (a/(2K)) sum_n d_n. Thus divergence of the
duration sum suffices. The envelope (4) supplies an alternative,
often sharper, duration certificate. In particular if H_n>=H>0
and the E_n(h) are uniformly absolutely continuous at h=0
(sup_n E_n(h)->0), a fixed small d works for every n. There is no
pointwise L^2 tracking requirement and no pressure budget.

Conversely assume finite physical BKM mass and H_n>=H>0.
For any fixed 0<d<=H, the disjoint windows have BKM masses tending
to zero. Inequality (3) requires

    liminf_n [A sqrt(d E_n(d)/3)+B E_n(d)] >= a.

For B>0, the function B x + k sqrt(x) is strictly increasing
on x>=0, k=A sqrt(d/3), hence

    liminf_n E_n(d)
        >= [2a/(sqrt(k^2+4Ba)+k)]^2.

Letting d decrease to zero gives

    lim_{d downarrow 0} liminf_n E_n(d) >= a/B.

For B=0 and A>0 the lower bound is 3a^2/(A^2 d); if A=B=0,
finite BKM is already impossible. Thus finite BKM combined with
a persistent nonzero slice moment forces nonvanishing concentration
of local moving-frame fluctuation energy in arbitrarily short
similarity windows. Ordinary global physical energy bounds alone
do not exclude this similarity-coordinate concentration.

## 4. Evidence and next obligation

Equations (1)--(4) are exact conditional estimates for actual
classical unforced solutions, using a pressure-free solenoidal
projection and a translating frame. They upgrade a slice correlation
to positive integrated vorticity mass provided the explicitly stated
local fluctuation-energy receipt holds. They do not prove that any
smooth finite-energy admissible initial datum produces the required
slice correlations, nor that the local fluctuation energy is uniformly
integrable. They do not verify the profile certificate or establish
unconditional blow-up. A finite rational budget check cannot establish
an infinite sequence of such receipts.

Run: python3 -B research/check_dss_moving_witness_persistence.py
