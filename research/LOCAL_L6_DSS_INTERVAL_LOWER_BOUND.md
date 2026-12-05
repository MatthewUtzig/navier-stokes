# Interval-wise DSS concentration and critical Serrin divergence

**Status:** conditional corollary requiring strong continuity of the DSS orbit in the profile space. The discrete-time lower bound does not require this additional continuity. This note is not a certificate replay or a new Lean theorem.

## Additional hypothesis

In addition to the setup in `LOCAL_L6_DSS_ORBIT_LOWER_BOUND.md`, assume \(s\mapsto w(s)\) is continuous in \(X\). Since the field-reading map \(V:X\to L^6\) is bounded, the function

\[
F(s)=\|V(w(s))\|_{L^6(B_R)}
\]

is continuous. Choose \(s_0\) and \(R>0\) with \(F(s_0)=N>0\). Shrink \(\delta>0\), if necessary, so that \(\delta<P/2\) and

\[
F(s_0+\tau)\ge 3N/4
\quad\text{for every }|\tau|\le\delta.
\]

The DSS relation with an orthogonal rotation preserves the centered ball, hence

\[
F(s_0+nP+\tau)=F(s_0+\tau)
\]

for every integer \(n\) and \(|\tau|\le\delta\).

## Uniform lower bound on logarithmic time bands

Let \(s_n=s_0+nP\), \(\mu=e^{-s}\), and \(t=1-e^{-s}\). On the band

\[
s\in[s_n-\delta,s_n+\delta],
\]

the transfer error is bounded by \(\|V\|C e^{-\kappa(s_n-\delta)}\), which tends to zero uniformly in the band. For all sufficiently large \(n\), it is at most \(N/4\). Thus

\[
\|V(D_\mu u(t))\|_{L^6(B_R)}\ge N/2.
\]

Using the exact dilation identity gives, throughout each sufficiently late band,

\[
\|u(t)\|_{L^6(B_{R\sqrt{1-t}})}
\ge (N/2)(1-t)^{-1/4}.
\]

The finite-volume inequality then gives

\[
\|u(t)\|_{L^\infty(B_{R\sqrt{1-t}})}
\ge \frac{N}{2|B_R|^{1/6}}(1-t)^{-1/2}.
\]

For \(u(t)\in\dot H^1(\mathbb R^3)\), the Sobolev inequality \(\|u(t)\|_{L^6(\mathbb R^3)}\le C_S\|\nabla u(t)\|_{L^2}\), together with global \(L^6\) domination of the local norm, also gives

\[
\|\nabla u(t)\|_{L^2}
\ge \frac{N}{2C_S}(1-t)^{-1/4},
\qquad
\|\nabla u(t)\|_{L^2}^2
\ge \left(\frac{N}{2C_S}\right)^2(1-t)^{-1/2}.
\]

This is a one-sided \(\dot H^1\) blow-up lower bound on the same bands, obtained without assuming a smooth DSS profile. It is compatible with finite total energy dissipation: the integral of \((1-t)^{-1/2}\) over the \(n\)-th band is proportional to \(e^{-s_n/2}\), which is summable in \(n\).

These are interval-wise bounds, not merely bounds at one selected time per period.

## Critical time-integral consequences

The corresponding physical-time bands are

\[
J_n=\left[
1-e^{-(s_n-\delta)},1-e^{-(s_n+\delta)}
\right].
\]

They are disjoint because \(2\delta<P\), and they accumulate at \(t=1\). Since \(dt=e^{-s}ds=(1-t)ds\),

\[
\int_{J_n}(1-t)^{-1}\,dt=2\delta.
\]

Consequently, for all sufficiently large \(n\),

\[
\int_{J_n}
\|u(t)\|_{L^6(B_{R\sqrt{1-t}})}^4\,dt
\ge 2\delta(N/2)^4,
\]

and

\[
\int_{J_n}\|u(t)\|_{L^\infty}^2\,dt
\ge
2\delta\left(\frac{N}{2|B_R|^{1/6}}\right)^2.
\]

Summing over disjoint bands yields

\[
\int^{1}\|u(t)\|_{L^6(\mathbb R^3)}^4\,dt=\infty,
\qquad
\int^{1}\|u(t)\|_{L^\infty}^2\,dt=\infty,
\]

whenever the global norms are defined; if a global norm is already infinite, the corresponding conclusion is immediate. Both \((p,q)=(6,4)\) and \((\infty,2)\) are scaling-critical because \(2/q+3/p=1\). The finite-exponent pair \((6,4)\) is a classical Serrin pair. Record \((\infty,2)\) only as a scaling-critical endpoint quantity here; no endpoint regularity criterion is asserted.

## Relationship to existing research

The repository already records periodic critical-norm divergence by integrating over similarity time. This result adds an interval-wise physical-space lower bound on a shrinking ball and an explicit Type-I-scaled local \(L^\infty\) lower bound. It makes the recurring concentration phases visible in physical time.

## Formalization gate

1. Confirm that the existing `IsOrbit` structure supplies strong continuity of \(w\) in \(X\). If it supplies only weak continuity, prove strong continuity from the profile equation or keep this result explicitly conditional.
2. Formalize continuity of \(F(s)\) from boundedness of \(V\) and continuity of restriction to \(B_R\).
3. Formalize the uniform transfer-error estimate on each compact phase window.
4. Prove the disjoint-band integral lower bounds by the change of variables \(t=1-e^{-s}\).
5. Compare the resulting critical Serrin divergence with the existing periodic mixed-norm argument to avoid duplicate claims.

**Conclusion:** strong orbit continuity upgrades the discrete geometric-time concentration bound to a lower bound on recurring logarithmic-time intervals. This still depends on the profile and transfer hypotheses and does not independently validate the numerical certificate.
