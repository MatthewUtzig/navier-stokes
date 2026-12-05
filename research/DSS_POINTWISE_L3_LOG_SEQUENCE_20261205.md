# Pointwise sequence extraction from the DSS physical L3 phase-set bound

**Date:** 2026-12-05  
**Status:** conditional corollary of the explicit L3 onset-index result. It gives a pointwise sequence of physical times approaching T, rather than only positive-measure time sets.

## 1. Phase-set information

For every integer n≥n0, the explicit onset theorem gives a nonempty phase set
\[
F_n:=E_n+nP\subset[nP,(n+1)P]
\]
such that for every s∈F_n,
\[
\|U(s)\|_{L^3(A_n)}^3\ge\frac{K\alpha n}{32}.
\]
The phase set has measure at least δ_lo=21K/(352 C_W³)>0.

Choose any s_n∈F_n and set
\[
t_n=T-e^{-s_n}.
\]
Then \(s_n\ge nP\to\infty\), so \(t_n\uparrow T\). Critical L3 invariance under Navier–Stokes scaling gives
\[
\|u(t_n)\|_3^3\ge\frac{K\alpha n}{32}.
\]

## 2. Convert the integer index to logarithmic time

Since \(s_n\le(n+1)P\) and n≥1,
\[
s_n\le2nP,\qquad n\ge\frac{s_n}{2P}.
\]
Therefore
\[
\boxed{
\|u(t_n)\|_3^3
\ge\frac{K\alpha}{64P}s_n
=\frac{K\alpha}{64P}
\log\frac1{T-t_n}.
}
\]
Equivalently,
\[
\boxed{
\|u(t_n)\|_3
\ge
\left(\frac{K\alpha}{64P}
\log\frac1{T-t_n}\right)^{1/3}
\longrightarrow\infty.
}
\]
This gives a pointwise sequence along which the critical L3 norm diverges at least logarithmically in the cube of the norm.

## 3. Positive-measure refinement

The stronger phase-set statement is retained: in each geometric similarity interval [nP,(n+1)P], the set F_n has similarity-time measure at least δ_lo. Under t=T-e^{-s}, its physical-time measure is at least
\[
e^{-(n+1)P}\delta_{\rm lo}.
\]
Thus the sequence result is not obtained from isolated exceptional times only; each scale interval contains a positive-measure set of times with the same L3 lower bound.

## 4. Interpretation and limitations

If the exact unforced solution remains smooth up to T, this proves its critical L3 norm cannot remain bounded near T. It is consistent with the Escauriaza–Seregin–Šverák continuation criterion, but does not by itself prove finite-time singularity: the existence of the profile, the period-averaged tail lower bound, the numerical certificate, and the exponential stability estimate remain separate obligations.

**Classification:** conditional pointwise sequence corollary; no independent blow-up theorem claimed.
