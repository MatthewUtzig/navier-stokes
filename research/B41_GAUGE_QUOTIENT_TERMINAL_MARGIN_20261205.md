# B.41 quantitative terminal bridge with an independence set

2026-12-05. Conditional finite-dimensional supplement to
[B41_QUANTITATIVE_STATE_TERMINAL_MARGIN_20261205.md](B41_QUANTITATIVE_STATE_TERMINAL_MARGIN_20261205.md).
This treats the nonempty E in the actual StateTerminalTest interface.

## Theorem and proof

Use the state notation of the preceding note: x=(z0(v)+Lu,u) and
q_H(x)<=Q(v) for every free u, with z0(v0)=0 and Q(v0)<=0.
Let E be a subset of the a slaved coordinates such that the form q_H
is independent of those coordinates in the exact sense of
IsIndependentOf in CertificateStatements.lean. Let e=|E|, a'=a-e.
Let R discard precisely these E coordinates and retain all free coordinates,
and let z0', L' be the corresponding retained slaved rows.

The quadratic form factors through R: q_H(x)=q_H'(R x).
For a symmetric H the independence condition is equivalent to
the E rows and columns being identically zero; midpoint zeros alone
do not prove this property for interval data.

Suppose N^T H N >= M > 0 with N having k>=a' columns.
The reduced matrix N'=RN satisfies N'^T H' N' >= M.
In particular N' is injective. The reduced state has the same Q
and the free graph W'={(L'u,u)}. The previous terminal theorem
therefore implies k=a' and K'=[I,-L']N' is invertible if a'>0.

For every v we obtain the uniform quantitative bound

    Q(v) >= z0'(v)^T (K')^{-T} M (K')^{-1} z0'(v).

If a'=0 then k=0: the entire reduced form is nonpositive on the free
graph at v0, so no nonzero positive subspace can coexist with the
base condition. Choosing u=0 in the state inequality and using
independence of every slaved coordinate gives Q(v)>=0 for all v.

This is the quantitative counterpart of the quotient step in
lean/Breakdown/CertCell/CertTerminalTest.lean. It accounts for precisely
the dimension budget |A| <= dim P + |E|, rather than requiring the
stronger E-empty dimension budget. It does not prove the gauge
independence assumption or the state bound for an actual certificate.

## Exact example

a=2, b=1, E={second slaved coordinate}, L=(1/2,9)^T,
N=(2,100,1)^T, M=3/4. Then K'=3/2 and the resulting slaved margin
is 1/3 on the first coordinate, irrespective of the discarded
coordinate or its entry in L. Requiring two positive directions
would incorrectly reject the applicable dimension budget.

Run:

    python3 -B research/check_b41_gauge_terminal_margin.py

The checker delegates the reduced congruence to the earlier exact
terminal routine and separately provides an exact zero-row/column
test for an explicitly supplied symmetric H. Tests include E empty,
E full, dependent/singular reduced bases, nonzero gauge coupling
rejection, invalid gauges and the example above.
No Lean rebuild or upstream certificate verification is claimed.
