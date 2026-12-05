# Symmetry criterion for cancellation of the first subleading angular cross moment

**Date:** 2026-12-05  
**Status:** exact conditional lemma; it does not assert that the candidate Navier–Stokes profile has the required character symmetry.

## 1. Why this matters

For a two-term far-field expansion
\[
W(s,r\theta)=r^{-1}A(s,\theta)+r^{-1-\alpha}B(s,\theta)+o(r^{-1-\alpha}),
\]
the cross term in the localized quadratic energy is controlled by
\[
a(s)=\int_{\mathbb S^2}A(s,\theta)\cdot B(s,\theta)\,d\theta.
\]
The previous cutoff analysis shows that this coefficient creates an \(R^{1-\alpha}\) contribution for \(0<\alpha<1\), and a logarithmic contribution at \(\alpha=1\). Thus an exact symmetry forcing \(a(s)=0\) would remove this particular obstruction. It would not imply that the next term is integrable.

## 2. Finite-group character lemma

Let a finite group \(G\) act on \(\mathbb S^2\) by orthogonal transformations, so surface measure is invariant. Let
\[
\rho:G\to O(3),\qquad \chi:G\to\{+1,-1\}
\]
be respectively an orthogonal representation and a one-dimensional character. Suppose, for a fixed profile time \(s\), that
\[
A(s,g\theta)=\rho(g)A(s,\theta),\qquad
B(s,g\theta)=\chi(g)\rho(g)B(s,\theta)
\]
for every \(g\in G\) and almost every \(\theta\in\mathbb S^2\), with \(A\cdot B\in L^1(\mathbb S^2)\).

Then
\[
a(s)=\chi(g)a(s)\qquad\text{for every }g\in G.
\]
In particular, if \(\chi\) is nontrivial, there exists \(g_0\) with \(\chi(g_0)=-1\), and therefore
\[
\boxed{a(s)=0.}
\]

### Proof

By measure invariance, change variables \(\varphi=g\theta\):
\[
\begin{aligned}
a(s)
&=\int_{\mathbb S^2}A(s,g\theta)\cdot B(s,g\theta)\,d\theta\\
&=\int_{\mathbb S^2}
  (\rho(g)A(s,\theta))\cdot
  (\chi(g)\rho(g)B(s,\theta))\,d\theta\\
&=\chi(g)\int_{\mathbb S^2}A(s,\theta)\cdot B(s,\theta)\,d\theta,
\end{aligned}
\]
because \(\rho(g)\) is orthogonal. Choosing \(g_0\) with \(\chi(g_0)=-1\) gives \(a(s)=-a(s)\), hence \(a(s)=0\). QED.

## 3. General invariant-projection formulation

For a finite orthogonal group \(G\), define the Reynolds projection on scalar angular functions by
\[
\Pi_G h(\theta)=\frac1{|G|}\sum_{g\in G}h(g\theta).
\]
Then
\[
a(s)=\int_{\mathbb S^2}\Pi_G(A(s,\cdot)\cdot B(s,\cdot))\,d\theta.
\]
Consequently, it is sufficient that the trivial-representation component of the scalar product vanish. The character lemma is a simple checkable sufficient condition: the scalar product transforms by a nontrivial character, so its Reynolds projection is zero.

## 4. What must be checked for the Navier–Stokes profile

The profile's stated discrete isometric equivariance may imply
\[
A(g\theta)=\rho(g)A(\theta),\qquad B(g\theta)=\rho(g)B(\theta),
\]
in which case the scalar product is invariant, not odd, and this lemma gives no cancellation. Cancellation requires an additional character mismatch (or a more general absence of the trivial representation).

A valid application therefore needs all of the following:
1. Derive the angular coefficients \(A,B\) from the actual profile equation and its far-field expansion, rather than assuming they exist.
2. Identify the exact finite symmetry group and its action on the coefficient fields.
3. Prove the transformation law for each coefficient, including any time shift in a spatiotemporal/discrete-self-similarity symmetry.
4. Check whether the scalar product has zero group average; do not infer this merely from equivariance of \(W\).
5. If cancellation holds only after a profile-period average, keep it separate from pointwise-in-time cancellation and control the oscillatory remainder.

## 5. Consequence and limitation

If \(a(s)=0\), the displayed cross term disappears from the subleading cutoff asymptotics. The \(|B|^2\) term, the next coefficient in the expansion, pressure flux, convection, diffusion, and the exact remainder still need independent estimates. This lemma is a conditional cancellation tool, not a profile existence theorem, a contradiction, or a blow-up proof.

## 6. Reproducibility

Run:
\
\`python3 -B research/check_angular_cross_moment_symmetry.py\`
\
The checker uses exact rational arithmetic for a half-turn orthogonal symmetry and verifies the sign reversal of the scalar product on rational sample vectors. It checks the algebraic mechanism only; it does not verify a Navier–Stokes profile's symmetry.
