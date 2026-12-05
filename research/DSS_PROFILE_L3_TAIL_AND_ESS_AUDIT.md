# DSS tail integrability and endpoint-regularity audit

**Date:** 2026-12-05  
**Status:** necessary consistency check; no actual profile tail certificate evaluated.

## 1. Scaling makes the profile's L3 norm decisive

For the reconstructed unforced solution
\[
u(t,x)=(T-t)^{-1/2}
W\left(\log\frac{T}{T-t},\frac{x}{\sqrt{T-t}}\right),
\]
the three-dimensional critical norm is exactly scale invariant:
\[
\boxed{\|u(t)\|_{L^3_x}=\|W(s)\|_{L^3_y}.}
\]
Therefore, if
\[
\sup_{s\in[0,P]}\|W(s)\|_3<\infty,
\]
then the reconstructed solution is uniformly bounded in
\(L^\infty_tL^3_x\) as \(t\uparrow T\). For an unforced suitable
solution in the class covered by the Escauriaza–Seregin–Šverák endpoint
criterion, that bound precludes a singularity at \(T\).

Thus a claimed unforced DSS blow-up profile must not have a uniformly
bounded \(L^3\) norm over one similarity period. This is a consistency
test, not a proof that a weak-\(L^3\) profile blows up.

## 2. The 1/r tail is exactly borderline

The profile upper bound \(|W(s,y)|\leq C(1+|y|)^{-1}\) implies a
weak-\(L^3\)-type tail bound, but does not decide whether \(W(s)\)
belongs to strong \(L^3\). The radial comparison is
\[
\int_{|y|>R}|W|^3\,dy
\lesssim C^3\int_R^\infty\frac{dr}{r}.
\]
The right side diverges, so the upper bound alone gives no strong-\(L^3\)
conclusion.

For the model tail
\[
|W(s,r\theta)|\asymp r^{-1}(\log r)^{-\alpha},
\]
the cubic radial integral is
\[
\int_R^\infty\frac{dr}{r(\log r)^{3\alpha}}.
\]
It converges exactly when \(\alpha>1/3\), and diverges when
\(\alpha\leq1/3\).

More precisely:

- A uniform upper bound
  \(|W(s,r\theta)|\leq C r^{-1}(\log r)^{-\alpha}\) for all
  \(s\in[0,P]\), all directions, and all large \(r\), with
  \(\alpha>1/3\), implies a uniform strong-\(L^3\) tail bound.
  Combined with smooth local bounds, this triggers the endpoint
  regularity obstruction above.
- A uniform lower bound
  \(|W(s,r\theta)|\geq c r^{-1}(\log r)^{-\alpha}\) on a fixed
  angular set of positive surface measure, for all phases and all
  sufficiently large \(r\), with \(\alpha\leq1/3\), proves
  \(W(s)\notin L^3\) for every phase.

The lower-tail condition only shows how the profile avoids this
particular strong-\(L^3\) obstruction. It does not establish profile
existence or blow-up.

## 3. Lorentz-space questions

For the same model tail, the rearrangement behaves like
\[
W^*(t)\asymp t^{-1/3}(\log t)^{-\alpha}.
\]
The Lorentz \(L^{3,q}\) integral at large \(t\) therefore behaves like
\[
\int^\infty\frac{dt}{t(\log t)^{\alpha q}},
\]
which converges when \(\alpha q>1\). This model calculation identifies
which Lorentz refinements a candidate tail might satisfy. It must not be
confused with a regularity theorem: the precise endpoint criterion and
its hypotheses must be checked before using any Lorentz-space exclusion.

## 4. Required certificate audit

The existing upper bounds \(|W|\lesssim r^{-1}\) and
\(|\nabla W|\lesssim r^{-2}\) do not certify the required non-\(L^3\)
behavior. A future profile certificate should provide one of:

1. A uniform angular lower bound on the (r^{-1}) tail over a set of
   directions with certified positive surface measure; or
2. A direct proof that \(\sup_{s\in[0,P]}\|W(s)\|_3=\infty\), with
   the phase dependence specified; or
3. A sharper tail asymptotic with a nonzero leading coefficient and a
   rigorous remainder.

Conversely, if a certificate establishes a uniform strong-\(L^3\)
bound, the claimed unforced blow-up reconstruction conflicts with the
endpoint regularity criterion and the proof chain must be re-examined.

## 5. Scope and references

This audit uses the scale invariance of \(L^3(\mathbb R^3)\) and the
Escauriaza–Seregin–Šverák endpoint regularity criterion. It does not
assert that every weak-\(L^3\) profile is admissible, nor that the
DSS construction satisfies all hypotheses of any Lorentz-space
regularity theorem. Those hypotheses require separate verification.

Primary reference: L. Escauriaza, G. Seregin and V. Šverák,
*L^{3,\infty}-solutions of Navier–Stokes equations and backward
uniqueness*, Russian Mathematical Surveys 58 (2003), 211–250, together
with the endpoint regularity work of the same authors. Verify the exact
solution class and norm assumptions against the primary theorem before
using it to reject a candidate.
