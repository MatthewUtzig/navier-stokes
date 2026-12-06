# Similarity-drift audit: the unweighted H1 vorticity envelope is insufficient

Date: 2026-12-06
Status: rigorous obstruction to a proposed estimate; identifies an additional weighted hypothesis needed for a DSS phase-time modulus. Not a blow-up result.

## Exact rescaled vorticity equation

For backward similarity variables
\[
u(x,t)=(T-t)^{-1/2}U(y,s),\quad
y=x/(T-t)^{1/2},\quad s=-\log(T-t),
\]
the velocity profile equation is
\[
\partial_s U+(U\cdot\nabla)U+\nabla P
=\Delta U-\tfrac12 y\cdot\nabla U-\tfrac12 U.
\]
Taking curl gives
\[
\partial_s\Omega+(U\cdot\nabla)\Omega
=(\Omega\cdot\nabla)U+\Delta\Omega
-\tfrac12 y\cdot\nabla\Omega-\Omega,
\quad \Omega=\nabla\times U.
\]
The similarity drift term is absent from the physical-coordinate vorticity estimate. Consequently, that estimate cannot simply be transferred to a DSS profile.

## What the unweighted norms do control

The transport, stretching, diffusion, and zeroth-order terms have the familiar estimates (under sufficient regularity)
\[
\|(U\cdot\nabla)\Omega\|_{H^{-1}}
+\|(\Omega\cdot\nabla)U\|_{H^{-1}}
\lesssim \|U\|_6\|\Omega\|_3
+\|\Omega\|_3\|\nabla U\|_2,
\]
\[
\|\Delta\Omega\|_{H^{-1}}\le\|\nabla\Omega\|_2,
\qquad \|\Omega\|_{H^{-1}}\le\|\Omega\|_2.
\]
These are bounded by the usual unweighted energy/H1 envelopes.

But multiplication by y is unbounded on unweighted Sobolev spaces. In particular, there is no estimate of the form
\[
\|y\cdot\nabla\Omega\|_{H^{-1}}
\le C\|\Omega\|_{H^1}
\]
with a universal C.

## Translation counterexample

Choose a nonzero smooth compactly supported divergence-free field
\(\phi\) with \(\partial_1\phi\not\equiv0\), and set
\[
\Omega_R(y)=\phi(y-Re_1).
\]
Translation invariance gives
\[
\|\Omega_R\|_{H^1}=\|\phi\|_{H^1}
\]
for every R. With z=y-Re1,
\[
y\cdot\nabla\Omega_R
=R(\partial_1\phi)(z)+z\cdot\nabla\phi(z),
\]
up to translation of the displayed functions. Therefore
\[
\|y\cdot\nabla\Omega_R\|_{H^{-1}}
\ge R\|\partial_1\phi\|_{H^{-1}}
-\|z\cdot\nabla\phi\|_{H^{-1}}
\longrightarrow\infty.
\]
The coefficient \(\|\partial_1\phi\|_{H^{-1}}\) is strictly positive. Thus uniform unweighted H1 control alone cannot bound the similarity-drift contribution.

## A sufficient weighted repair

Using
\[
y\cdot\nabla\Omega=\nabla\cdot(y\otimes\Omega)-3\Omega
\]
(componentwise divergence in the y-index), we obtain
\[
\|y\cdot\nabla\Omega\|_{H^{-1}}
\lesssim \||y|\Omega\|_2+\|\Omega\|_2.
\]
Hence a uniform weighted moment
\[
\sup_s\||y|\Omega(s)\|_2<\infty
\]
together with the unweighted envelopes supplies the missing drift bound. Other weighted distributional hypotheses may also suffice, but they must be stated and proved for the actual profile.

## Consequence for the tail-compactness chain

The periodic two-sided phase-tail lemma remains valid. Its application to a DSS vorticity profile, however, needs an actual uniform phase modulus for that same vorticity field. The physical-coordinate PDE estimate alone does not provide it for the similarity-profile equation unless the drift term is separately controlled.

The corrected dependency is:
- unweighted H1/L2 envelopes control transport, stretching, diffusion, and zeroth order;
- a weighted spatial moment (or an alternative drift estimate) controls similarity drift in H-1;
- the resulting H-1 time derivative plus H1 control yields an L2 1/2-Holder modulus;
- integrated spatial-tail decay then upgrades to uniform-in-phase tail decay.

This is a gap diagnosis and a conditional repair, not evidence that the required weighted moment holds for the candidate profile. It neither proves nor disproves existence of a DSS blow-up profile.

Classification: RIGOROUS_OBSTRUCTION; CONDITIONAL_REPAIR; NO_BLOWUP_CONCLUSION.
