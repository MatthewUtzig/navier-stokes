# No-go theorem: globally positive compact radial swirl weights

Date: 2026-12-06 UTC
Status: unconditional one-dimensional cutoff obstruction; exact consequence for the localized swirl-flux identity. This is not a Navier–Stokes blow-up theorem.

## Statement

Let \(\phi\in C_c^1((0,\infty))\) be nonnegative. If
\[
\phi(r)+r\phi'(r)\geq 0\qquad\text{for every }r>0,
\]
then \(\phi\equiv0\).

Equivalently, no nonzero nonnegative compactly supported radial cutoff away from the axis can make the coefficient in the localized swirl-flux identity nonnegative at every radius.

## Proof

Set \(g(r)=r\phi(r)\). Then
\[
g'(r)=\phi(r)+r\phi'(r)\geq0.
\]
Thus \(g\) is nondecreasing on \((0,\infty)\). Since \(\phi\) is compactly supported in \((0,\infty)\), there is \(R>0\) such that \(g(r)=0\) for all \(r\geq R\). For any \(0<r<R\), monotonicity gives
\[
g(r)\leq g(R)=0.
\]
But \(g(r)=r\phi(r)\geq0\). Hence \(g(r)=0\) for every \(r>0\), and therefore \(\phi\equiv0\). \(\square\)

## Consequence for the swirl-flux localization

For \(\xi=u^\theta/r\), the exact radial identity is
\[
I_\phi=\int_0^\infty (\phi+r\phi')r\xi^2\,dr.
\]
The preceding theorem shows that the sufficient pointwise sign condition \(\phi+r\phi'\geq0\) cannot hold globally for any nontrivial nonnegative compactly supported radial cutoff.

This is stronger than exhibiting one cutoff for which the integral is negative: every nonzero nonnegative compact cutoff has a region where the commutator coefficient is negative. A test function supported in that region makes \(I_\phi<0\).

More explicitly, because \(g=r\phi\) is a nonzero nonnegative compactly supported \(C^1\) function, it cannot have \(g'\geq0\) everywhere. There is a point where \(g'<0\), and by continuity an open interval on which \(g'<0\). A nonzero smooth \(\xi\) supported in that interval gives
\[
I_\phi=\int g'(r)\xi(r)^2\,dr<0.
\]

## Research implication

Any nontrivial compact radial localization of this swirl-flux term must pay a negative commutator somewhere. A proof strategy cannot remove this cost merely by choosing a clever nonnegative compact cutoff. It must instead:

1. retain and quantitatively dominate the negative region using another term in the full PDE;
2. use a noncompact weight with a justified tail and boundary analysis; or
3. exploit a coupled structural constraint on \(\xi\) that prevents concentration in the negative-coefficient region.

The theorem rules out a particular pointwise-positive localization strategy. It does not rule out all weighted estimates, all axisymmetric regularity arguments, or blow-up constructions.
