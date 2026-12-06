# Axial zero-frequency obstruction to the global weighted strain moment

Date: 2026-12-06 UTC
Status: kinematic finite-energy counterexample to absolute integrability; not a Navier–Stokes solution or blow-up example.

## 1. The missing quantity

For the monotone saturating weight \(\phi(r)=r^2/(1+r^2)\), the global strain moment is
\[
A_\phi=\int_{\mathbb R}\int_0^\infty \phi(r)a(r,z)\,r\,dr\,dz
=\int_{\mathbb R}\int_0^\infty \phi(r)u^r(r,z)\,dr\,dz.
\]
The kinetic energy controls \(\int |u^r|^2r\,dr\,dz\), but the test function \(\phi(r)\), constant in \(z\), is not in the corresponding dual \(L^2(r\,dr\,dz)\) space. The issue is the axial zero-frequency component.

## 2. Explicit divergence-free finite-energy field

Choose a nonzero smooth compactly supported radial profile \(k(r)\), regular at the axis, satisfying
\[
\int_0^\infty r k(r)\,dr=0.
\]
Define
\[
F(r)=-\frac1r\int_0^r s k(s)\,ds.
\]
Then \(F\) is compactly supported, \(F(r)=O(r)\) at the axis, and
\[
\frac1r\partial_r(rF)=-k.
\]

Let
\[
H(z)=\frac{\sin(z^2)}{(1+z^2)^{7/8}}.
\]
Then \(H\in H^1(\mathbb R)\), but \(H'\notin L^1(\mathbb R)\). The latter follows from the leading large-\(|z|\) term \(2|z|^{-3/4}\cos(z^2)\), whose absolute integral diverges.

Set
\[
u^r(r,z)=F(r)H'(z),\qquad
u^z(r,z)=k(r)H(z),\qquad
u^\theta=0.
\]
A direct calculation gives
\[
\frac1r\partial_r(ru^r)+\partial_z u^z
=\left(\frac1r\partial_r(rF)+k\right)H'=0.
\]
Thus the field is divergence-free and axis-regular. Its kinetic energy is finite:
\[
\int_{\mathbb R}\int_0^\infty
\big(|u^r|^2+|u^z|^2\big)r\,dr\,dz
=
\left(\int F^2r\,dr\right)\|H'\|_2^2
+\left(\int k^2r\,dr\right)\|H\|_2^2<\infty.
\]

However, since \(F\not\equiv0\) and \(\phi>0\) for \(r>0\),
\[
\int_{\mathbb R}\int_0^\infty
|\phi(r)u^r(r,z)|\,dr\,dz
=
\left(\int_0^\infty\phi(r)|F(r)|\,dr\right)
\left(\int_{\mathbb R}|H'(z)|\,dz\right)
=\infty.
\]
So the global weighted strain moment is not guaranteed to be an absolutely convergent Lebesgue integral by finite kinetic energy and incompressibility alone.

## 3. Interpretation

This is a kinematic example, not a solution of Navier–Stokes. It does not show that the moment diverges along an actual Navier–Stokes trajectory. It proves that the proposed global test cannot be justified from the energy bound and divergence constraint alone.

A valid PDE argument needs an additional ingredient, such as:
- axial decay or an axial integrability condition propagated by the equations;
- a mean-zero/low-frequency cancellation;
- a localized-in-\(z\) identity with explicitly controlled cutoff errors;
- a distributional formulation in which the constant axial test is justified by a separate limiting argument.

The pressure and mixed-gradient terms remain independent proof obligations even if this axial integrability gate is resolved.

**Conclusion:** the monotone saturating radial weight has favorable radial signs, but its global strain pairing contains an axial zero-frequency obstruction invisible to the kinetic-energy norm.
