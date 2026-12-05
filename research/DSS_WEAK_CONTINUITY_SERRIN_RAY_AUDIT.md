# Weakly continuous DSS orbits force divergence of the finite Serrin ray

**Date:** 2026-12-05
**Classification:** conditional norm-divergence lemma and exact scaling audit. This is not a profile construction, certificate replay, or unforced blow-up theorem.

## 1. Setup and hypotheses

Let \(X\) be a Banach space, \(w:\mathbb R\to X\) weakly continuous, \(P>0\), and let \(\rho:X\to X\) be a linear isometry such that
\[
w(s+P)=\rho w(s).
\]
Let
\[
V_6:X\longrightarrow L^6(\mathbb R^3;\mathbb R^3)
\]
be bounded and linear. Assume an orthogonal map \(Q\) intertwines the actions:
\[
V_6(\rho x)(y)=Q\,V_6(x)(Q^{-1}y).
\]
Thus centered balls and their \(L^p\) norms are invariant under the recurrence.

For a physical velocity \(u\) on \([0,T)\), put
\[
\tau=T-t=e^{-s},\qquad
U(s,y)=\tau^{1/2}u(T-\tau,\sqrt{\tau}\,y).
\]
Assume the physical-to-profile transfer estimate
\[
\|U(s)-V_6(w(s))\|_{L^6(B_R)}
\le C e^{-\kappa s}\qquad(s\ge s_*),
\tag{1}
\]
where \(C\ge0\), \(\kappa>0\), and \(R>0\).

Assume that for some phase \(s_0\),
\[
N_6:=\|V_6(w(s_0))\|_{L^6(B_R)}>0.
\tag{2}
\]
A sufficient condition is \(w(s_0)\ne0\) and injectivity of \(V_6\), followed by choosing a sufficiently large finite ball. In the Lean interface, the field-reading structure records this injectivity.

## 2. Weak continuity supplies recurring phase windows

For \(3\le p\le6\), restriction to \(B_R\) followed by the finite-volume embedding \(L^6(B_R)\hookrightarrow L^p(B_R)\) defines a bounded linear map
\[
V_p:X\longrightarrow L^p(B_R).
\]
Since \(w\) is weakly continuous, \(V_p w\) is weakly continuous. The norm is weakly lower semicontinuous, so
\[
s\longmapsto \|V_p(w(s))\|_{L^p(B_R)}
\]
is lower semicontinuous.

Set \(N_p=\|V_p(w(s_0))\|_{L^p(B_R)}>0\). There is a \(\delta_p>0\), chosen with \(2\delta_p<P\), such that
\[
\|V_p(w(s_0+\theta))\|_{L^p(B_R)}
\ge \frac{3N_p}{4}
\qquad (|\theta|\le\delta_p).
\tag{3}
\]
The rotation-periodic relation preserves the centered ball, hence (3) repeats on every band centered at \(s_n=s_0+nP).

For \(3\le p\le6\), Hölder on \(B_R\) gives
\[
\|U(s)-V_6(w(s))\|_{L^p(B_R)}
\le |B_R|^{1/p-1/6} C e^{-\kappa s}.
\]
For all sufficiently large \(n\), this error is at most \(N_p/4\) throughout the \(n\)-th phase window. Therefore
\[
\|U(s)\|_{L^p(B_R)}\ge N_p/2
\quad\text{when }|s-s_n|\le\delta_p.
\tag{4}
\]
Only weak continuity is used here; strong continuity is more than sufficient.

## 3. Physical scaling and the entire finite Serrin ray

The exact dilation identity is
\[
\|u(T-\tau)\|_{L^p(B_{R\sqrt{\tau}})}
=\tau^{-\alpha_p}\|U(s)\|_{L^p(B_R)},
\qquad
\alpha_p=\frac12-\frac{3}{2p}.
\tag{5}
\]
For every \(3<p\le6\), (4) yields
\[
\|u(t)\|_{L^p(B_{R\sqrt{T-t}})}
\ge c_p(T-t)^{-\alpha_p},
\qquad c_p=N_p/2>0.
\tag{6}
\]
For \(6<p<\infty\), use the \(p=6\) bound and
\[
\|f\|_{L^p(B_R)}
\ge |B_R|^{1/p-1/6}\|f\|_{L^6(B_R)}.
\]
If the local \(L^p\) norm is infinite the lower bound is immediate; otherwise this is the finite-volume Hölder inequality. Thus (6) holds for every finite \(p>3\), with a positive constant depending on \(p\).

For \(p>3\), define
\[
q_p=\frac1{\alpha_p}=\frac{2p}{p-3}.
\]
Then \(2/q_p+3/p=1\) and \(q_p\alpha_p=1\). The physical-time bands are
\[
J_n=\left[
T-e^{-(s_n-\delta_p)},\
T-e^{-(s_n+\delta_p)}
\right].
\]
They are disjoint and accumulate at \(T\). Since \(dt=(T-t)\,ds\),
\[
\int_{J_n}(T-t)^{-1}\,dt=2\delta_p.
\]
Combining this with (6) gives, for every sufficiently large \(n\),
\[
\int_{J_n}\|u(t)\|_{L^p(\mathbb R^3)}^{q_p}\,dt
\ge 2\delta_p c_p^{q_p}>0.
\]
Summing over disjoint bands proves the conditional conclusion
\[
\boxed{
u\notin L^{q_p}\big((t_0,T);L^p(\mathbb R^3)\big)
\quad\text{for every finite }p>3,\quad
q_p=\frac{2p}{p-3}.
}
\tag{7}
\]
This fills the \(3<p<6\) part not obtained by the \(L^6\)-to-\(L^p\) lower-bound argument alone.

## 4. Endpoints and dissipation compatibility

At \(p=3\), \(\alpha_3=0\). The same phase-window argument gives a positive local \(L^3\) lower bound on recurring bands, hence
\[
\limsup_{t\uparrow T}\|u(t)\|_{L^3(\mathbb R^3)}\ge c_3>0.
\]
It does not prove that the \(L^3\) norm is unbounded. The stronger endpoint conclusion requires a separate non-\(L^3\) profile-tail hypothesis.

At \(p=\infty\), the local \(L^6\) lower bound gives
\[
\|u(t)\|_{L^\infty(B_{R\sqrt{T-t}})}
\ge \frac{N_6}{2|B_R|^{1/6}}(T-t)^{-1/2}.
\]
This is a scaling statement only; no endpoint regularity criterion is asserted.

Let \(C_S\) be a Sobolev constant in \(\|u\|_6\le C_S\|\nabla u\|_2\). The \(p=6\) estimate implies
\[
\|\nabla u(t)\|_2^2
\ge \left(\frac{N_6}{2C_S}\right)^2(T-t)^{-1/2}.
\]
The exact band integral is
\[
\boxed{
\int_{J_n}(T-t)^{-1/2}\,dt
=4e^{-s_n/2}\sinh(\delta_6/2).
}
\tag{8}
\]
Indeed, with \(T-t=e^{-s}\) and \(dt=e^{-s}ds\), the integral is
\[
\int_{s_n-\delta_6}^{s_n+\delta_6}e^{-s/2}\,ds
=2e^{-s_n/2}\big(e^{\delta_6/2}-e^{-\delta_6/2}\big).
\]
The coefficient is therefore 4, not 2, when expressed using \(\sinh(\delta_6/2)\).

The sum over all bands \(n\ge n_0\) is
\[
\frac{4e^{-(s_0+n_0P)/2}\sinh(\delta_6/2)}
{1-e^{-P/2}}<\infty.
\]
Thus the one-sided \(\dot H^1\) lower bound is compatible with finite total energy dissipation; it does not contradict the energy inequality.

## 5. Formal interface cross-check

The inspected Lean interface has the following relevant fields:

- ScaledMildFramework.IsOrbit records cont : Continuous w, which is stronger than the weak continuity used in the lower-semicontinuity argument.
- FieldReading records injectivity of the velocity map and its rotation/dilation compatibility.
- TransferHolds is a separate proposition giving a quantitative estimate between the dilated physical mild solution and the orbit. It is not a consequence of IsOrbit alone.

Consequently, weak continuity is a valid weakening of the orbit-continuity input, but the physical transfer estimate must still be established by the transfer theorem or by an exact realization. The estimate must not be inferred merely from periodicity.

## 6. Proof obligations and limits

1. Verify a nonzero orbit phase and injectivity (or directly certify \(N_6>0\)).
2. Verify the field-reading map intertwines the orbit isometry with an orthogonal spatial action.
3. Establish the transfer estimate (1), including its rate and its validity on the selected ball.
4. Check that the physical solution has the required smooth initial data, equation, domain, and energy class.
5. Do not infer \(L^3\) unboundedness from a positive limsup lower bound.
6. Do not infer profile existence, numerical-certificate validity, or nonlinear stability from this norm argument.

**Classification:** conditional necessary norm divergence for a nonzero DSS orbit with a quantitative physical transfer estimate. The proof uses weak continuity, finite-volume embeddings, exact scaling, and disjoint logarithmic-time bands. It is not a construction of a profile or a solution, and it does not independently prove finite-time blow-up.

Related repository results: LOCAL_L6_DSS_INTERVAL_LOWER_BOUND.md, LOCAL_DSS_ALL_SERRIN_PAIRS.md, and LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md.
