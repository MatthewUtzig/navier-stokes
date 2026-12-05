# Physical finite-Lorentz growth from a nonzero DSS velocity tangent

**Date:** 2026-12-05  
**Status:** conditional quantitative corollary; not a profile construction and not an independent blow-up proof.

**Depends on:**
- `DSS_FINITE_LORENTZ_OBSTRUCTION_FROM_VELOCITY_TANGENT.md` (PR #240), which derives a positive-measure set of phases on which the DSS profile is in weak-L3 but in no finite L3,q.
- `DSS_PROFILE_TO_PHYSICAL_L3_GROWTH_RATE.md` (PR #228), which transfers profile critical-norm lower bounds to a localized physical solution using exponential similarity-time L6 stability.

## 1. Result

Let T=1 be a finite blow-up time and write the similarity variables
\[
s=-\log(1-t),\qquad
u(t,x)=(1-t)^{-1/2}
U\!\left(s,\frac{x-x_0}{\sqrt{1-t}}\right).
\]

Assume the hypotheses of the nonzero-DSS-velocity-tangent theorem:
- W is smooth and discretely self-similar with period S>0 up to a fixed orthogonal map Q;
- a nonzero weak-* velocity tangent exists along radial logarithmic scales;
- the tangent has the twisted log-periodicity with shift S/2;
- there is a uniform tail envelope |W(s,y)| <= C/|y| on a bounded phase interval I and all sufficiently large |y|.

Assume additionally the profile-to-solution stability estimate
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
\le C_e e^{-\kappa s},\qquad s\ge s_0,
\]
for constants C_e,kappa>0.

Then there exist:
- a measurable phase set I_* contained in I with |I_*|>0;
- an increasing sequence of integers m_k;
- radii R_k tending to infinity;
- a constant rho_0>0;

such that for every finite Lorentz exponent q>=1 there is a constant c_q>0 for which, for every s in I_* and infinitely many k,
\[
\boxed{
\|u(1-e^{-(s+m_kS)})\|_{L^{3,q}(\mathbb R^3)}
\ge c_q(k+1)^{1/q}.
}
\]
The same phase set I_* and the same sequence m_k work for every q>=1. In particular,
\[
\boxed{
\limsup_{t\uparrow1}\|u(t)\|_{L^{3,q}(\mathbb R^3)}=\infty
\quad\text{for every finite }q\ge1,
}
\]
on a common positive-measure set of similarity phases.

An explicit choice is
\[
c_q=\frac{L_0}{4}(\rho_0\log c)^{1/q},
\]
where
\[
L_0=\frac{\eta e^{-\ell}e_0^{1/3}}{c}>0.
\]
The definitions of eta and e0 are given below. The statement is conditional on the tangent, tail, and stability hypotheses; it does not establish any of them.

## 2. Tangent data and a diagonal family of shells

Let I be a bounded phase interval, J=(a,b) have length ell=b-a with
\[
0<\ell<S/2,
\]
and define the radial blow-down
\[
A_n(s,\sigma,\theta)
=e^{\tau_n+\sigma}W(s,e^{\tau_n+\sigma}\theta),
\qquad \theta\in S^2,
\]
where tau_n tends to infinity. Suppose
\[
A_n\rightharpoonup^* A_\infty,\qquad
A_\infty(s,\sigma,\theta)=G(\sigma-s/2,\theta),
\]
locally in L-infinity, with A-infinity nonzero, and
\[
G(\xi+S/2,\theta)=Q^{-1}G(\xi,Q\theta).
\]

Choose I and J so that
\[
m=\int_I\int_J\int_{S^2}|A_\infty|^3\,d\theta\,d\sigma\,ds>0.
\]
The twisted periodicity and rotational invariance imply that every shifted band J+jS/2 has the same limiting cubic mass m.

For each integer k>=0, local weak-* convergence on the finite union of bands j=0,...,k permits choosing one sufficiently large radial index n_k such that
\[
\int_{I\times(J+jS/2)\times S^2}|A_{n_k}|^3
\ge m/2,\qquad 0\le j\le k.
\]
Choose the indices increasing and large enough that all these bands lie beyond the radius where the uniform 1/r envelope holds. This simultaneous finite-band diagonalization is the key strengthening: each radial blow-down contains all of the first k+1 log shells, not just one shell.

Let C be the uniform bound |A_n|<=C on these far-field bands. Set
\[
V_0=4\pi |I|\ell,\qquad M_0=4\pi\ell,
\]
and define
\[
\eta=\left(\frac{m}{4V_0}\right)^{1/3},\qquad
\mu_0=\frac{m}{4C^3},\qquad
e_0=\frac{\mu_0}{2|I|},\qquad
a_0=\frac{\mu_0}{2M_0},\qquad
\rho_0=\frac{a_0}{2|I|}.
\]

For each k and j<=k, the high-value set
\[
E_{k,j}=
\{(s,\sigma,\theta)\in I\times J\times S^2:
|A_{n_k}(s,\sigma+jS/2,\theta)|\ge\eta\}
\]
has measure at least mu_0. Indeed, the part where |A|<eta contributes at most eta^3 V_0=m/4 to the integral, while the total integral is at least m/2 and |A|<=C.

By Fubini, the phase section
\[
P_{k,j}=\{s\in I:
|\{(\sigma,\theta)\in J\times S^2:(s,\sigma,\theta)\in E_{k,j}\}|
\ge e_0\}
\]
has measure at least a_0. The section measure is bounded above by M_0=4 pi ell, and its integral over I is at least mu_0.

Define
\[
N_k(s)=\sum_{j=0}^k {\bf1}_{P_{k,j}}(s),\qquad
H_k=\{s\in I:N_k(s)\ge\rho_0(k+1)\}.
\]
Since integral_I N_k >= (k+1)a_0 and 0<=N_k<=k+1, the elementary level-set estimate gives
\[
|H_k|\ge a_0/2>0.
\]
Reverse Fatou on the finite-measure interval I yields
\[
I_*=\limsup_{k\to\infty}H_k,\qquad
|I_*|\ge a_0/2.
\]
Thus every s in I_* belongs to H_k for infinitely many k.

## 3. Each good shell contributes to a truncated Lorentz norm

Write J=(a,b), ell=b-a, and define the radial shell endpoints
\[
r^-_{k,j}=e^{\tau_{n_k}+a+jS/2},\qquad
r^+_{k,j}=e^{\tau_{n_k}+b+jS/2}.
\]
The shells are disjoint because ell<S/2. Set
\[
R_k=r^+_{k,k},\qquad
\lambda_{k,j}=\eta/r^+_{k,j}.
\]

For s in P_{k,j}, the high-value section has (sigma,theta)-measure at least e_0. Since dy=r^3 d sigma d theta and |W|>=eta/r on that section, the spatial distribution function restricted to the ball B_{R_k} satisfies
\[
d_{s,k}(\lambda)
=|\{y\in B_{R_k}:|W(s,y)|>\lambda\}|
\ge e_0(r^-_{k,j})^3
\]
for every lambda<lambda_{k,j}.

Choose a rational c with
\[
1<c<e^{S/2}.
\]
Then the intervals
\[
L_{k,j}=[\lambda_{k,j}/c,\lambda_{k,j})
\]
are pairwise disjoint, since lambda_{k,j+1}/lambda_{k,j}=e^{-S/2}<1/c.

For lambda in L_{k,j},
\[
\lambda d_{s,k}(\lambda)^{1/3}
\ge \frac{\eta e^{-\ell}e_0^{1/3}}{c}
=:L_0>0.
\]
Using the distribution-function Lorentz quasi-norm
\[
\|f\|_{L^{3,q}(B)}^q
=\int_0^\infty
[\lambda |\{y\in B:|f(y)|>\lambda\}|^{1/3}]^q
\frac{d\lambda}{\lambda},
\]
each good shell contributes at least L_0^q log(c). Hence
\[
\|W(s)\|_{L^{3,q}(B_{R_k})}
\ge L_0[N_k(s)\log c]^{1/q}.
\]
In particular, for s in H_k,
\[
\|W(s)\|_{L^{3,q}(B_{R_k})}
\ge L_0[\rho_0(k+1)\log c]^{1/q}.
\tag{1}
\]

Because W(s+mS) is obtained from W(s) by an orthogonal transformation, the same lower bound holds for W(s+mS) on the centered ball B_{R_k}, for every integer m.

## 4. Transfer from the profile to the physical solution

For q>=1, the distribution-function Lorentz quasi-norm obeys
\[
\|f+g\|_{L^{3,q}(B)}
\le 2(\|f\|_{L^{3,q}(B)}+\|g\|_{L^{3,q}(B)}).
\tag{2}
\]
This follows from d_{f+g}(lambda)<=d_f(lambda/2)+d_g(lambda/2), subadditivity of the one-third power, and Minkowski in L^q(d lambda/lambda).

If B has finite volume V, Chebyshev's inequality and a split at lambda_0=||f||_6 V^{-1/6} give
\[
\|f\|_{L^{3,q}(B)}
\le (2/q)^{1/q}V^{1/6}\|f\|_6
\le 2V^{1/6}\|f\|_6,\qquad q\ge1.
\tag{3}
\]

Combining (3) with the assumed L6 stability estimate gives, for s in I,
\[
\begin{aligned}
&\|U(s+mS)-W(s+mS)\|_{L^{3,q}(B_{R_k})}\\
&\quad\le
2C_e(4\pi/3)^{1/6}R_k^{1/2}
e^{-\kappa(s_-+mS)},
\end{aligned}
\]
where s_-=inf I.

For each k choose an integer m_k, strictly increasing and sufficiently large, such that
\[
m_kS+s_-\ge s_0,\qquad
2C_e(4\pi/3)^{1/6}R_k^{1/2}
e^{-\kappa(s_-+m_kS)}
\le L_0/4.
\tag{4}
\]
This is possible because kappa>0. The choice is independent of s and q.

For all sufficiently large k, rho_0(k+1)log(c)>=1. Then (1), (2), and (4) imply, for every s in H_k and every q>=1,
\[
\|U(s+m_kS)\|_{L^{3,q}(B_{R_k})}
\ge \frac{L_0}{4}
[\rho_0(k+1)\log c]^{1/q}.
\tag{5}
\]

The L^{3,q} norm is invariant under the three-dimensional Navier-Stokes similarity scaling. Thus the same bound holds for the physical velocity on the ball
\[
B(x_0,\sqrt{1-t}\,R_k),\qquad
t=1-e^{-(s+m_kS)}.
\]
The global Lorentz norm is at least the norm on this ball.

For every s in I_*=limsup H_k, infinitely many k satisfy s in H_k. Since m_k tends to infinity, the corresponding physical times tend to T=1, and (5) diverges for every finite q>=1. The phase set I_* is independent of q, so the same set works simultaneously for all finite Lorentz exponents q>=1.

Moreover, for each sufficiently large k the phase-time set H_k+m_kS has similarity-time measure at least a_0/2. Its physical-time image has positive measure at least
\[
(a_0/2)e^{-(m_kS+s_+)},\qquad s_+=\sup I.
\]
This measure shrinks with k; no uniform positive physical-time measure is claimed.

## 5. Exact-rational verification boundary

The accompanying checker verifies:
- rational lower bounds for eta, e_0^(1/3), a_0, theta, and L_0;
- a rational exponential enclosure sufficient to certify disjoint log-level intervals;
- the positive phase-measure and shell-count thresholds;
- the finite-volume L6-to-Lorentz error bound for a supplied radius upper bound and integer period shift;
- representative q=1,2,4 lower bounds.

It does not prove weak-* compactness, nonvanishing of the velocity tangent, the PDE stability estimate, or the existence of the DSS profile. Its numerical fixture is synthetic and does not use the missing Alpöge–Buckmaster certificate.

## 6. Scope

This is a conditional bridge between the nonzero-tangent profile obstruction and the physical solution. It shows that if the proposed profile has a nonzero radial velocity tangent, a uniform 1/r tail, and the stated exponential L6 tracking, then the physical solution's critical Lorentz norms cannot remain uniformly bounded near the singular time.

It does not construct the profile, prove the tangent is nonzero, validate the numerical certificate, or prove a new unforced blow-up theorem. It is a stronger quantitative compatibility consequence of the existing blow-up construction hypotheses, not independent evidence that those hypotheses hold.
