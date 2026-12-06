# PDE-derived logarithmic lower bound for the critical \(L^3\) norm

**Date:** 2026-12-06
**Status:** conditional theorem derived from the quantitative spherical-trace law; not a profile-existence or blow-up theorem.

**Depends on:** \`QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md\`.

## 1. Hypotheses inherited from the trace theorem

Let \(W(s,y)\) be a smooth similarity profile, periodic in \(s\) with period \(P>0\), satisfying the hypotheses of the quantitative spherical-trace tail law. In particular, assume its finite-radius identity and remainder estimates imply
\[
S(R):=\int_0^P\int_{\partial B_R}|W(s,y)|^2\,dS\,ds,
\qquad
|S(R)-L|\le \frac{K}{R^2},\quad R\ge1,
\]
where \(L>0\) for a nonzero profile in the stated class and
\[
K=6\nu C_G+\frac32 C_{\mathcal R}.
\]
Set
\[
R_*=\max\left(1,\sqrt{\frac{2K}{L}}\right).
\]
Then \(S(R)\ge L/2\) for every \(R\ge R_*\).

## 2. Spherewise Hölder estimate

The measure of \([0,P]\times\partial B_R\) is \(4\pi P R^2\). Hölder gives
\[
\int_0^P\int_{\partial B_R}|W|^2
\le
\left(\int_0^P\int_{\partial B_R}|W|^3\right)^{2/3}
(4\pi P R^2)^{1/3}.
\]
Rearranging and using \(S(R)\ge L/2\),
\[
\boxed{
\int_0^P\int_{\partial B_R}|W|^3
\ge
\frac{(L/2)^{3/2}}{2\sqrt{\pi P}\,R}
\quad (R\ge R_*).
}
\]

No pointwise upper bound, angular asymptotic, or leading-coefficient expansion is used in this step.

## 3. Logarithmic exterior divergence

Integrating the spherewise estimate in polar radius,
\[
\boxed{
\int_0^P\int_{R_*<|y|<R}|W(s,y)|^3\,dy\,ds
\ge
\frac{(L/2)^{3/2}}{2\sqrt{\pi P}}
\log\frac{R}{R_*}
\quad (R\ge R_*).
}
\]
Thus the space-time critical \(L^3\) mass of the profile diverges at least logarithmically. In particular, a nonzero profile satisfying the trace theorem cannot belong to \(L^3([0,P]\times\mathbb R^3)\).

This conclusion is stronger than a shellwise lower bound along a selected sequence: it holds for every sufficiently large outer radius and follows from the PDE-derived trace estimate alone.

## 4. Exact-rational conservative certificate

For \(Q=R/R_*>1\), use
\[
\log Q\ge \frac{2(Q-1)}{Q+1}.
\]
Since \(\pi<22/7\), the square of the logarithmic lower bound is strictly larger than the rational quantity
\[
\frac{7L^3}{704P}
\left(\frac{2(Q-1)}{Q+1}\right)^2.
\]
The companion checker evaluates this conservative squared bound using only exact rational arithmetic over a parameter grid.

The checker validates constants and the rational logarithm surrogate; it does not verify the PDE, trace theorem hypotheses, or any numerical profile certificate.

## 5. Blow-up relevance and limitations

This result identifies a necessary far-field critical-norm cost for every nonzero periodic profile in the trace-law class. It can be used to audit any claim that the same profile has finite global space-time \(L^3\) norm.

It does **not** automatically transfer this divergence to a localized physical solution on a fixed domain. Such a transfer requires a separate matching argument on the expanding similarity region, with quantitative control of the outer cutoff, pressure, and time-dependent errors. Nor does divergence of a profile norm by itself establish a finite-time singularity.

The next decisive task is to reconcile this trace-law consequence with the precise function spaces and physical-domain matching used by the Alpöge–Buckmaster construction.

## 6. Elementary proof of the logarithm surrogate

For `Q > 1`, define `h(Q) = log(Q) - 2(Q-1)/(Q+1)`. Then `h(1)=0` and

`h'(Q) = (Q-1)^2 / (Q (Q+1)^2) >= 0`.

Therefore `log(Q) >= 2(Q-1)/(Q+1)` for every `Q >= 1`, with strict inequality for `Q > 1`. This supplies the analytic justification for the rational lower bound used by the checker.
