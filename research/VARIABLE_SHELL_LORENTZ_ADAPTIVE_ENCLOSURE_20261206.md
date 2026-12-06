# Adaptive exact-rational enclosure for variable-shell Lorentz bounds

**Status:** proved arithmetic refinement with regression tests. This is not a Navier–Stokes profile construction or a blow-up theorem.

## Defect addressed

A fixed denominator in an upward rational cube-root enclosure can round
\(\sqrt[3]{x}\) to exactly one even when \(0<x<1\). For example,
\(x=1-10^{-30}\) with denominator \(10^6\) produces the uninformative
upper bound one. In the variable-shell Lorentz estimate this destroys the
strictly positive lower shell gap.

## Adaptive denominator

For rational \(x\in[0,1)\), use
\[
1-\sqrt[3]{x}
=\frac{1-x}{1+x^{1/3}+x^{2/3}}
\ge \frac{1-x}{3}.
\]
Choose an integer
\[
D>\frac{3}{1-x}.
\]
The upward rational rounding error in the construction
\[
r=\frac{\lceil D\sqrt[3]{x}\rceil}{D}
\]
is at most \(1/D\), so \(r<1\), while integer cube-root arithmetic
ensures \(r^3\ge x\). The implementation chooses
\[
D=\max\left(D_0,\left\lfloor\frac{3}{1-x}\right\rfloor+1\right),
\]
using exact integer arithmetic.

For \(x=\rho^q\), \(q=1,2\), this guarantees
\(1-r>0\) for every rational \(0<\rho<1\). For \(q\ge3\),
\(\rho^{q/3}\le\rho\) already gives the exact lower bound \(1-\rho\).

## Verification

The companion test module checks outward enclosure, strict positivity for
\(\rho=1-10^{-7},1-10^{-30},1-10^{-100},1-10^{-250}\),
the exact \(q\ge3\) branch, linear shell accumulation, and invalid inputs.

The improvement repairs the finite-rational checker for arbitrarily
near-one rational shell ratios. It does not verify the PDE shell hypotheses,
a candidate profile, or transfer to a physical Navier–Stokes solution.
