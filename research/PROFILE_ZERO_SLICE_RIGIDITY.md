# Zero-slice rigidity for recurrent self-similar Navier–Stokes profiles

**Date:** 2026-12-05  
**Status:** conditional energy-uniqueness lemma under explicit decay and smoothness assumptions. It closes the periodic nonvanishing gap for the stated profile class; it is not a profile construction or a blow-up theorem.

## 1. Profile equation and hypotheses

For the backward similarity variables
\[
\tau=T-t,\qquad s=-\log(\tau/T),\qquad y=x/\sqrt\tau,
\qquad u(t,x)=\tau^{-1/2}W(s,y),
\]
the unforced incompressible Navier–Stokes equation becomes
\[
\partial_sW+\tfrac12 y\cdot\nabla W+\tfrac12W
 +(W\cdot\nabla)W
 =-\nabla P+\nu\Delta W,
\qquad \nabla\cdot W=0.
\tag{1}
\]

Assume on every compact similarity-time interval:
- \(W\) is smooth enough to justify the \(L^2\) energy identity;
- \(W(s)\in L^2(\mathbb R^3)\cap H^1(\mathbb R^3)\);
- the pressure pairing vanishes, \(\int W\cdot\nabla P=0\);
- the drift integration by parts is justified, \(\int y\cdot\nabla(|W|^2)=-3\int|W|^2\), for example by a cutoff limit with vanishing boundary term.

These are explicit hypotheses, not automatic consequences of mere pointwise decay.

## 2. Energy inequality and zero-slice rigidity

Pair (1) with \(W\) and integrate over \(\mathbb R^3\). The nonlinear term vanishes by incompressibility. The pressure term vanishes by the stated hypothesis. Diffusion gives \(-\nu\|\nabla W\|_2^2\). For the similarity drift,
\[
\frac12\int (y\cdot\nabla W)\cdot W
=\frac14\int y\cdot\nabla|W|^2
=-\frac34\|W\|_2^2.
\]
Combining this with \(\tfrac12\|W\|_2^2\) yields
\[
\frac12\frac{d}{ds}\|W\|_2^2
-\frac14\|W\|_2^2
=-\nu\|\nabla W\|_2^2.
\]
Equivalently,
\[
\frac{d}{ds}\|W\|_2^2
\le\frac12\|W\|_2^2.
\tag{2}
\]
By Grönwall, if \(W(s_0)=0\) in \(L^2\), then
\[
W(s)=0\quad\text{for all }s\ge s_0.
\tag{3}
\]

This is a direct forward uniqueness-from-zero statement in the stated energy class; it does not require an unproved backward uniqueness theorem.

## 3. Extend zero forward in time to all phases by recurrence

Suppose the profile is discretely self-similar in similarity time, possibly up to an orthogonal isometry:
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in O(3),\quad S>0.
\tag{4}
\]
If \(W(s_0)=0\), (3) gives \(W(s)=0\) for every \(s\ge s_0\). For any earlier phase \(s\), choose an integer \(n\ge0\) with \(s+nS\ge s_0\). Iterating (4),
\[
W(s+nS,\cdot)=0
\quad\Longrightarrow\quad
W(s,\cdot)=0,
\]
because orthogonal transformations are invertible. Hence
\[
\boxed{W(s_0)=0\text{ at one phase and recurrence imply }W\equiv0.}
\tag{5}
\]

## 4. Consequence: positive minimum of the profile gradient

On \(\mathbb R^3\), if \(\nabla W(s_0)=0\) in \(L^2\) and \(W(s_0)\) decays at spatial infinity, then \(W(s_0)\) is a spatial constant and therefore zero. By (5), a recurrent profile with nonzero field cannot have \(\|\nabla W(s)\|_2=0\) at any phase.

If additionally \(s\mapsto\nabla W(s)\) is continuous in \(L^2\), then \(s\mapsto\|\nabla W(s)\|_2\) is continuous. Periodicity (orthogonal recurrence preserves the norm) and compactness of one period now imply
\[
\boxed{\inf_{s\in\mathbb R}\|\nabla W(s)\|_2>0}
\]
for every nonzero profile in this class.

This supplies the missing PDE-specific step needed to upgrade periodicity plus nontriviality to a strictly positive minimum. The earlier logical correction remains important: the positive minimum follows from the **profile equation, energy uniqueness, decay and recurrence together**, not from periodicity and nontriviality as abstract function properties.

## 5. Scope and remaining obligations

- The result applies to the unforced profile equation (1). A forced profile equation has an additional work term and needs a separate estimate.
- A periodic solution with a nonzero spatial constant mode on a torus needs a normalization or a separate mean-mode argument; the decay-to-zero implication above is for \(\mathbb R^3\).
- Verify the precise decay, pressure pairing and drift boundary hypotheses in the candidate construction before invoking this lemma.
- If the candidate's solution concept is weaker than the stated energy class, prove the energy inequality and recurrence at that level rather than assuming smooth uniqueness.
- This lemma proves profile nonvanishing conditional on the profile existing. It neither constructs the profile nor validates any external numerical certificate.
