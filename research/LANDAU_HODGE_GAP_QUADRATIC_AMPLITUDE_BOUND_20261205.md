# Quadratic Landau Hodge-defect bound

**Date:** 2026-12-05  
**Status:** exact coefficientwise strengthening for the Landau family; DSS application remains conditional on differentiated far-field convergence and stationary classification.

## 1. Setup

Let \(a>1\), \(x=a^{-1}\in(0,1)\), and use the dimensionless angular masses from
\[
L_a=2\pi\nu^2 I_L(x),\qquad M_a=2\pi\nu^2 I_M(x).
\]
The exact Landau series are
\[
I_L(x)=\sum_{n\ge1}\ell_nx^{2n},\qquad
D(x):=I_M(x)-\frac43 I_L(x)=\sum_{n\ge2}d_nx^{2n},
\]
with
\[
\ell_n=\frac{16}{2n+1}+\frac{32}{3},\qquad
d_n=\frac{256}{45}\frac{(n-1)(9n+7)}{2n+1}.
\]

The previous amplitude estimate gives \(D\ge \frac{16}{9}x^2 I_L\). The result below is stronger for every \(x\in(0,1)\).

## 2. Exact convolution coefficient

Write
\[
I_L(x)^2=\sum_{n\ge2}s_nx^{2n},\qquad
s_n=\sum_{k=1}^{n-1}\ell_k\ell_{n-k}.
\]
Set
\[
H_n=\sum_{k=1}^{n-1}\frac{1}{2k+1}.
\]
Using \(\ell_k=32/3+16/(2k+1)\) and
\[
\frac{1}{(2k+1)(2n-2k+1)}
=\frac{1}{2n+2}
\left(\frac{1}{2k+1}+\frac{1}{2n-2k+1}\right),
\]
we obtain the exact identity
\[
s_n=\frac{1024}{9}(n-1)
+\left(\frac{1024}{3}+\frac{256}{n+1}\right)H_n.
\]
Consequently,
\[
9d_n-s_n
=256\left[
\frac{(n-1)(41n+43)}{45(2n+1)}
-\left(\frac43+\frac{1}{n+1}\right)H_n
\right].
\tag{1}
\]

## 3. Positivity for every coefficient

For \(n\ge4\), the harmonic estimate is strict:
\[
H_n<\frac{n-1}{3},
\]
because the sum contains the term \(1/5<1/3\) and every other summand is at most \(1/3\). The exact rational identity
\[
\frac{41n+43}{45(2n+1)}
-\frac{4n+7}{9(n+1)}
=\frac{(n-2)(n-4)}{45(2n+1)(n+1)}
\ge0
\]
show from (1) that \(9d_n-s_n\ge0\).

The two remaining cases are exact:
\[
9d_2-s_2=0,\qquad
9d_3-s_3=\frac{5632}{105}>0.
\]
Thus
\[
9d_n\ge s_n\quad(n\ge2),
\]
with strict inequality for every \(n\ge3\).

Since \(x\in(0,1)\), all series converge absolutely and coefficient comparison gives
\[
9D(x)-I_L(x)^2
=\sum_{n\ge2}(9d_n-s_n)x^{2n}>0.
\]
Therefore the exact quadratic strengthening is
\[
\boxed{\quad I_M-\frac43I_L>\frac19 I_L^2
\qquad (a>1).\quad}
\tag{2}
\]

## 4. Physical angular-mass form

Substituting \(L_a=2\pi\nu^2I_L\) and \(M_a=2\pi\nu^2I_M\) into (2) yields
\[
\boxed{\quad
M_a-\frac43L_a>
\frac{L_a^2}{18\pi\nu^2}
\qquad (a>1).\quad}
\tag{3}
\]
The constant is sharp in the small-amplitude limit \(a\to\infty\), because
\[
I_L(x)=16x^2+O(x^4),\qquad
D(x)=\frac{256}{9}x^4+O(x^6),
\]
and hence
\[
\lim_{a\to\infty}
\frac{M_a-\frac43L_a}{L_a^2}
=\frac{1}{18\pi\nu^2}.
\]

For a period-integrated stationary coefficient over a period \(P\), the corresponding form is
\[
M_P-\frac43L_P>\frac{L_P^2}{18\pi\nu^2P},
\]
where \(L_P=PL_a\) and \(M_P=PM_a\).

This improves the previous estimate
\[
D\ge\frac{16}{9}x^2I_L
\ge\frac{16}{9}\frac{I_L^2}{16+I_L}.
\]
Indeed \(I_L\ge16x^2\), and (2) gives the stronger quadratic dependence for all positive amplitudes.

## 5. Scope and next use

This is an exact inequality for the degree-minus-one Landau family. It is a quantitative refinement of the sharp spherical Hodge gap, not a new profile-existence theorem.

Its application to an unforced DSS blow-up profile still requires:
1. a differentiated far-field limit \(rW(s,r\theta)\to A(\theta)\);
2. stationarity of the leading coefficient from the profile equation;
3. smoothness and divergence-freeness of the homogeneous coefficient;
4. the classification theorem identifying a nonzero coefficient with a Landau solution.

If these hypotheses are certified, (3) supplies a quantitative lower bound on the vorticity-tail excess in terms of the kinetic-tail amplitude. It can be compared with the tail-renormalized enstrophy balance and candidate certificate data. It does not alone rule out the profile or prove blow-up.

