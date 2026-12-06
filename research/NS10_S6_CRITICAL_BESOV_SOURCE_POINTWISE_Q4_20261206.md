# NS-10-S6: critical Besov source conditions for pointwise Q4 heat response

Date: 2026-12-06 UTC
Parent: NS-10-S4 high-frequency heat decay and NS-10-S5 energy-class swirl-source audit
Evidence: R1 — exact Littlewood–Paley heat estimate and scaling obstruction
Scope: linear heat response to the full-swirl source in the five-dimensional lift
Status: conditional sufficient criterion; not a full drift-coupled Navier–Stokes estimate

## 1. Question

For the lifted swirl quotient equation,
[
\partial_t q+U\cdot\nabla_5q=\nu\Delta_5q+\partial_z(F^2),
\qquad F=u^\theta/r,
]
NS-10-S5 showed that the standard energy class yields
(F^2\in L^2_tL^{5/4}_x), but the associated linear heat response need not
be bounded in (L^\infty_tL^{5/3}_x). The parabolic pulse scaling in S5
makes the pointwise critical quotient grow while all energy-class norms stay
bounded.

This note identifies a natural critical source regularity that *is*
sufficient for pointwise control of the linear source response.

## 2. Littlewood–Paley estimate

Let (f=F^2), and let
[
q_S(t)=\int_0^t e^{\nu(t-s)\Delta_5}\partial_z f(s)\,ds,
\qquad q_S(0)=0.
]
Choose a homogeneous five-dimensional Littlewood–Paley decomposition
((\Delta_j)_{j\in\mathbb Z}), with each multiplier supported where
(|\xi|\simeq2^j). For (1<p<q<\infty), Bernstein gives
[
\|\Delta_j g\|_{L^q}
\le C2^{5j(1/p-1/q)}\|\Delta_j g\|_{L^p}.
]
Here (p=5/4), (q=5/3), so (5(1/p-1/q)=1). On the j-th annulus,
[
\|\partial_z e^{\nu\tau\Delta_5}\Delta_j f\|_{5/3}
\le C2^{2j}e^{-c\nu2^{2j}\tau}\|\Delta_j f\|_{5/4}.
\tag{1}
]
The two powers of (2^j) are one derivative and one Bernstein gain.

Integrating (1) in (	au=t-s) yields
[
\|\Delta_j q_S(t)\|_{5/3}
\le C2^{2j}\int_0^t e^{-c\nu2^{2j}(t-s)}
\|\Delta_j f(s)\|_{5/4}\,ds
\le C\nu^{-1}\|\Delta_j f\|_{L^\infty_tL^{5/4}_x}.
]
Summing over j and using (L^{5/3}\hookleftarrow\dot B^0_{5/3,1}),
[
\boxed{
\|q_S\|_{L^\infty(0,T;L^{5/3})}
\le C\nu^{-1}
\|F^2\|_{L^\infty(0,T;\dot B^0_{5/4,1})}.
}
\tag{2}
]
The homogeneous-space statement is understood modulo polynomials, with
the usual reconstruction/finite-norm hypotheses. The estimate is for the
linear heat response only.

## 3. An alternative time-integrated sufficient condition

Cauchy–Schwarz in time applied to (1) gives
[
\begin{aligned}
\|\Delta_jq_S(t)\|_{5/3}
&\le C2^{2j}
\left(\int_0^t e^{-2c\nu2^{2j}(t-s)}ds\right)^{1/2}
\|\Delta_jf\|_{L^2_tL^{5/4}}\\
&\le C\nu^{-1/2}2^j
\|\Delta_jf\|_{L^2_tL^{5/4}}.
\end{aligned}
]
Therefore
[
\boxed{
\|q_S\|_{L^\infty_tL^{5/3}_x}
\le C\nu^{-1/2}
\|F^2\|_{L^2_t\dot B^1_{5/4,1}}.
}
\tag{3}
]
Both (2) and (3) are critical under the five-dimensional parabolic
Navier–Stokes scaling.

## 4. Why standard energy does not supply these conditions

The energy class gives
[
F\in L^\infty_tL^2_x\cap L^2_t\dot H^1_x,
\qquad
F^2\in L^2_tL^{5/4}_x.
]
It does not give either
[
F^2\in L^\infty_t\dot B^0_{5/4,1}
\quad\text{or}\quad
F^2\in L^2_t\dot B^1_{5/4,1}.
]

Indeed, the parabolic pulse
[
F_\lambda(t,y)=\lambda^{5/2}F(\lambda^2t,\lambda y)
]
has invariant (L^\infty_tL^2_x) and (L^2_t\dot H^1_x) norms, while
[
\|F_\lambda^2\|_{L^\infty_t\dot B^0_{5/4,1}}
=\lambda\|F^2\|_{L^\infty_t\dot B^0_{5/4,1}},
\]
and
[
\|F_\lambda^2\|_{L^2_t\dot B^1_{5/4,1}}
=\lambda\|F^2\|_{L^2_t\dot B^1_{5/4,1}}.
]
The heat response scales as
[
\|q_{S,\lambda}(t)\|_{5/3}
=\lambda\|q_S(\lambda^2t)\|_{5/3}.
]
Thus the additional source regularity is genuinely stronger than the
energy-class bounds and is at the same critical scaling as the target
pointwise quotient.

## 5. What this does and does not close

The estimates provide two concrete targets for the Q4 trajectory analysis:
- an (L^\infty_t\dot B^0_{5/4,1}) bound on (F^2); or
- an (L^2_t\dot B^1_{5/4,1}) bound on (F^2).

Either would control the linear heat response in (L^\infty_tL^{5/3}_x).
Neither is currently derived from the standard Navier–Stokes energy class.

The full equation also contains (U\cdot\nabla q). No estimate here
controls the self-generated drift, its divergence, or the interaction
between drift and source. A full Q4 closure still requires same-trajectory
bounds for these terms and the moving-core flux.

The result is a conditional functional-analytic lemma and a precise
regularity target, not a blow-up construction or a global-regularity proof.

## 6. Validation

The accompanying exact-rational checker verifies:
- the 5D Bernstein exponent from L5/4 to L5/3;
- the two powers of frequency in (1);
- cancellation of the frequency powers after time integration in (2);
- the one-frequency power in (3);
- critical parabolic scaling of both source spaces and the target quotient.

Command:
`python3 -B research/check_ns10_s6_critical_besov_source.py`
