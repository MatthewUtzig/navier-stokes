# Direct Cauchy proof of the fixed-threshold strain-excess lower bound

**Date:** 2026-12-05  
**Status:** exact analytic lemma; simplifies the earlier layer-cake derivation.

Let the similarity-time average over one period be denoted by an overbar,
and suppose the averaged enstrophy identity holds:
\[
\overline{\int \lambda|\Omega|^2}
=\nu\,\overline{\|\nabla\Omega\|_2^2}
+\frac14\,\overline{\|\Omega\|_2^2}.
\]
Set
\[
A=\overline{\|\nabla\Omega\|_2^2},\qquad
B=\overline{\|\Omega\|_2^2},\qquad
g=(\lambda-\tfrac14)_+.
\]
Since \(g\ge\lambda-\tfrac14\) pointwise,
\[
\overline{\int g|\Omega|^2}
\ge
\overline{\int(\lambda-\tfrac14)|\Omega|^2}
=\nu A.
\]
Apply Cauchy–Schwarz on the space-time measure
\(d\mu=|\Omega(s,x)|^2\,dx\,ds/T\), whose total mass is \(B\):
\[
\left(\overline{\int g|\Omega|^2}\right)^2
\le
\left(\overline{\int g^2|\Omega|^2}\right)
\left(\overline{\int|\Omega|^2}\right).
\]
Therefore, for \(B>0\),
\[
\boxed{\displaystyle
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\ge\frac{\nu^2A^2}{B}.}
\]

This is the complete lower-bound argument. The auxiliary layer-cake endpoint
\(M\) used in an earlier derivation is unnecessary: optimizing
\(2\nu A\delta-B\delta^2\) over \(\delta\ge0\) reproduces the same
Cauchy–Schwarz bound. In either formulation, the second-moment threshold
is fixed at \(1/4\). The parameter \(M\) is not a different moment
threshold.

**Scope:** this lemma depends on the stated averaged enstrophy identity and
finite \(A,B\). It does not establish a lower bound at any other threshold
\(c\ne1/4\), and it does not construct a profile or prove blow-up.
