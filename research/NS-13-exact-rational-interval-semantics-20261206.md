# NS-13 — Exact-rational interval semantics reference

- Date: 2026-12-06
- Priority: P0 — certificate-verifier audit infrastructure
- Branch: research/NS-13-exact-rational-interval-semantics-20261206-gpt62
- Base commit: 2512cc9f8db9ec080b3bec930049e924e42942fa
- Evidence level: R1 — exact rational reference operations with deterministic regression tests
- Status: reference model implemented; certificate data not yet available for replay

## 1. Purpose

The Alpöge–Buckmaster unforced blow-up claim relies on a finite numerical certificate whose public description refers to 128-bit interval arithmetic using Arb through FLINT. The certificate itself and the external interval-verification run were not present in the public Lean package reviewed for the 2026-12-05 research snapshot.

This task adds an independent exact-rational reference model for the enclosure semantics needed by a certificate audit. Its purpose is to answer a basic question without trusting floating-point hardware or an interval library: does each claimed output interval rigorously contain the exact range of the corresponding rational operation?

The implementation is deliberately explicit about its scope. It is a sound endpoint-interval model with p-significant-bit outward dyadic rounding. It is **not** a bit-for-bit reproduction of Arb's internal midpoint-radius rounding algorithm, and it does not verify the missing certificate.

## 2. Mathematical representation

An interval is a closed pair of exact rational numbers
\[
I=[\ell,u],\qquad \ell,u\in\mathbb Q,\quad \ell\le u.
\]
All internal arithmetic uses Python integers and fractions, so no binary floating-point operation is involved in the reference calculation.

A precision context with p significant bits defines, for nonzero x,
\[
e=\lfloor\log_2|x|\rfloor,\qquad \Delta_p(x)=2^{e-p+1}.
\]
The outward rounded endpoints are
\[
\operatorname{rd}_p(x)=
\left\lfloor\frac{x}{\Delta_p(x)}\right\rfloor\Delta_p(x),
\qquad
\operatorname{ru}_p(x)=
\left\lceil\frac{x}{\Delta_p(x)}\right\rceil\Delta_p(x).
\]
The nearest rounding operation uses ties-to-even. Zero is represented exactly.

The exponent is unbounded; this is a dyadic significant-bit model rather than a fixed-point grid. Every rounded endpoint is an exact dyadic rational.

## 3. Operation semantics and enclosure arguments

For input intervals A and B, each operation first computes the exact rational range and only then rounds the lower endpoint downward and the upper endpoint upward.

### Addition and subtraction

\[
A+B=[a_\ell+b_\ell,a_u+b_u],
\qquad
A-B=[a_\ell-b_u,a_u-b_\ell].
\]
These are the exact endpoint ranges. Outward rounding can only enlarge the resulting interval.

### Multiplication and division

\[
AB=\left[
\min_{i,j\in\{\ell,u\}}a_i b_j,\,
\max_{i,j\in\{\ell,u\}}a_i b_j
\right].
\]
If \(0\notin B\), division is
\[
A/B=\left[
\min_{i,j\in\{\ell,u\}}a_i/b_j,\,
\max_{i,j\in\{\ell,u\}}a_i/b_j
\right].
\]
Division is rejected if the denominator interval contains zero. This avoids silently treating a pole as a finite enclosure.

### Square and absolute value

If \(0\in A\), the lower endpoint of \(A^2\) and \(|A|\) is zero. Otherwise the minimum is the smaller endpoint magnitude squared or absolute value. The upper endpoint is always determined by the larger endpoint magnitude.

### Square root

For a nonnegative rational x, the reference computes a dyadic lower and upper bound using integer square roots. With \(\Delta\) chosen at the p-bit scale of \(\sqrt{x}\), it computes
\[
n=\left\lfloor\sqrt{x/\Delta^2}\right\rfloor
\]
as an integer using \(\operatorname{isqrt}(\lfloor x/\Delta^2\rfloor)\). The lower endpoint is \(n\Delta\); the upper endpoint is the same if exact, otherwise \((n+1)\Delta\). Thus the square of the lower endpoint is at most x and the square of the upper endpoint is at least x.

### Midpoint-radius ball encoding

A rational interval [l,u] can be encoded as a midpoint-radius ball. Choose
\[
m=\operatorname{nearest}_p((\ell+u)/2),
\qquad
r=\operatorname{ru}_p(\max(m-\ell,u-m)).
\]
Then \(r\ge0\) and
\[
[m-r,m+r]\supseteq[\ell,u].
\]
The module provides this enclosure conversion as a simple reference ball format. Arb also uses midpoint-radius balls, but its exact internal rounding path and error propagation must be checked against the FLINT/Arb source before claiming bit-for-bit compatibility.

## 4. Matrix support

The module includes interval matrix multiplication, with outward rounding after each product and sum. Its Gershgorin lower-bound helper accepts a `SymmetricIntervalMatrix`, which stores only the upper triangle and uses each off-diagonal interval as one shared variable in both mirrored positions:
\[
\lambda_{\min}(A)\ge
\min_i\left(
\ell(A_{ii})-\sum_{j\ne i}\max(|\ell(A_{ij})|,|u(A_{ij})|)
\right).
\]
A positive lower bound certifies positive definiteness for every symmetric matrix in this constrained interval family. Indeed, for each member, the real-symmetric Gershgorin bound gives
\[
\lambda_{\min}(A)\ge \min_i\left(a_{ii}-\sum_{j\ne i}|a_{ij}|\right),
\]
and the stored endpoint bounds give the displayed uniform lower bound. A generic full matrix of intervals with identical mirrored bounds is not sufficient: its entries can vary independently and therefore include nonsymmetric realizations. For example, equal off-diagonal intervals \([-9/10,9/10]\) admit the nonsymmetric selection \(\begin{pmatrix}1&9/10\\-9/10&1\end{pmatrix}\). `SymmetricIntervalMatrix.from_full_matrix` explicitly interprets identical mirrored bounds as shared variables; it does not claim that the original Cartesian interval box was symmetric. This is a basic reference certificate, not a replacement for sharper spectral or coercivity estimates in the paper.

## 5. Files and reproducibility

- Module: research/rational_interval_reference.py
- Tests: research/test_rational_interval_reference.py
- Task ledger: NS-13 is claimed as in_progress on the branch above.

The implementation uses only the Python standard library: fractions, dataclasses, math.isqrt, random, and unittest. The deterministic property test uses a fixed seed. Tests should be run in normal, optimized, and docstring-stripped modes:
- python3 -B research/test_rational_interval_reference.py
- python3 -O -B research/test_rational_interval_reference.py
- python3 -OO -B research/test_rational_interval_reference.py

## 6. Scope limitations

The current reference supports exact rational endpoints, outward significant-bit dyadic rounding, addition, subtraction, multiplication, division, square, absolute value, square root, midpoint-radius enclosure conversion, interval matrix multiplication, and a Gershgorin positive-definiteness check.

It does not currently implement exp, log, trigonometric functions, complex balls, interval quadrature, eigenvalue isolation, or the complete Arb API. It does not ingest or replay the unpublished Alpöge–Buckmaster certificate. It does not claim that the paper's 128-bit Arb computation has been reproduced.

A wider reference interval is still a valid enclosure; it may simply be too conservative to prove a particular certificate inequality. A mismatch with an Arb result is a trigger for semantic investigation, not automatic evidence that either implementation is wrong.

## 7. Next obligations

1. Pin the exact FLINT/Arb version used by the certificate computation.
2. Inspect the relevant Arb/Arf source routines and document midpoint/radius rounding, precision propagation, and special cases.
3. When certificate data are released, parse the exact dyadic inputs and replay each arithmetic node with this rational reference.
4. Differential-test every supported operation against Arb on deterministic rational and dyadic inputs, checking enclosure rather than requiring identical midpoint/radius choices.
5. Extend the reference only when a concrete certificate operation requires it; add a soundness argument and regression tests for each extension.

## 8. Primary references

- Arb documentation: https://flintlib.org/doc/arb.html
- Arf documentation: https://flintlib.org/doc/arf.html
- Johansson, “Arb: efficient arbitrary-precision midpoint-radius interval arithmetic,” ACM Transactions on Mathematical Software (2017): https://doi.org/10.1145/3110260.3110270
- Alpöge–Buckmaster Navier–Stokes repository: https://github.com/tristanbuckmaster/navier-stokes

**Audit rule:** no result is labeled “certificate verified” until the certificate bytes, exact verifier version, complete arithmetic path, and independent replay are all available and checked.
