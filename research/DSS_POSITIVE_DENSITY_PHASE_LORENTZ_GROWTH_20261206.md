# Positive-density phase strengthening for the DSS finite-Lorentz obstruction

**Date:** 2026-12-06  
**Classification:** conditional quantitative refinement of the velocity-tangent theorem. It is not a DSS profile construction or a Navier–Stokes blow-up theorem.

## 1. Existing phase-shell input

Retain the hypotheses and notation of **DSS finite-Lorentz obstruction from a nonzero velocity tangent**. In particular, there are a finite-measure phase interval (I), measurable sets (A_k\subset I), and constants (a_*>0), (L_*>0), (c>1), and disjoint logarithmic level intervals
\[
L_k=[\lambda_k/c,\lambda_k)
\]
such that
\[
|A_k|\ge a_*,
\qquad
\lambda d_s(\lambda)^{1/3}\ge L_*
\quad(s\in A_k,\ \lambda\in L_k).
\tag{1}
\]
The constants and sets (A_k) are independent of the Lorentz exponent (q). Necessarily (0<a_*\le |I|).

For (N\ge1), define the empirical good-shell density
\[
f_N(s)=\frac1N\sum_{k=1}^N\mathbf1_{A_k}(s),\qquad 0\le f_N\le1.
\]

## 2. Positive-density theorem

There exists a measurable set (E\subset I), independent of (q), with
\[
|E|\ge\frac{a_*}{2},
\qquad
\limsup_{N\to\infty} f_N(s)\ge\frac{a_*}{2|I|}
\quad(s\in E).
\tag{2}
\]
For every finite (q>0), define the truncated Lorentz distribution integral over the first (N) disjoint level intervals by
\[
\mathcal L_{q,N}(s)
=\sum_{k=1}^N\int_{L_k}
[\lambda d_s(\lambda)^{1/3}]^q\,\frac{d\lambda}{\lambda}.
\]
Then every (s\in E) satisfies
\[
\boxed{
\limsup_{N\to\infty}\frac{\mathcal L_{q,N}(s)}{N}
\ge \frac{a_*}{2|I|}L_*^q\log c>0.
}
\tag{3}
\]
The same set (E) works simultaneously for all finite (q>0). Thus the Lorentz distribution integral grows at least linearly along a subsequence of shell prefixes, not merely by infinitely many isolated contributions.

## 3. Proof

Since (|A_k|\ge a_*),
\[
\int_I f_N(s)\,ds
=\frac1N\sum_{k=1}^N|A_k|
\ge a_*.
\]
Set (f(s)=\limsup_{N\to\infty}f_N(s)). Reverse Fatou's lemma applies because (0\le f_N\le1) on the finite-measure interval (I), and gives
\[
\int_I f(s)\,ds
\ge\limsup_{N\to\infty}\int_I f_N(s)\,ds
\ge a_*.
\]
Let (E=\{s\in I:f(s)\ge a_*/(2|I|)\}). On (I\setminus E), (f<a_*/(2|I|)), and everywhere (f\le1). Hence
\[
a_*\le\int_I f
\le \frac{a_*}{2}+|E|,
\]
so (|E|\ge a_*/2). This proves (2).

For (s\in A_k), (1) gives
\[
\int_{L_k}[\lambda d_s(\lambda)^{1/3}]^q\frac{d\lambda}{\lambda}
\ge L_*^q\int_{\lambda_k/c}^{\lambda_k}\frac{d\lambda}{\lambda}
=L_*^q\log c.
\]
Summing over (k\le N),
\[
\mathcal L_{q,N}(s)
\ge L_*^q\log c\sum_{k=1}^N\mathbf1_{A_k}(s)
=N L_*^q\log c\,f_N(s).
\]
Taking limsup and using (2) proves (3). The construction of (E) is independent of (q), so the statement holds simultaneously for all finite (q>0). (square)

## 4. Exact interpretation and limitations

- This strengthens the positive-measure limsup-phase conclusion to a positive-measure set with positive upper density of good shells.
- The set of phases is common to all finite Lorentz exponents because it is constructed only from the (A_k), not from (q).
- The conclusion is a limsup-in-prefix statement; it does not assert a full limit or a lower density.
- The proof uses bounded reverse Fatou, counting, and the already established shellwise Lorentz lower bound.
- No PDE estimate is added. Nonvanishing of the velocity tangent, uniform (1/r) control, and all profile hypotheses remain conditional.
- This does not establish the existence of the Alpöge–Buckmaster profile, verify its certificate, or prove blow-up from smooth finite-energy data.

## 5. Verification boundary

The companion exact-rational checker tests the finite counting inequality and lower-bound accumulation on synthetic phase-incidence matrices. Measure-theoretic reverse Fatou and the PDE hypotheses are proved analytically, not by finite computation.
