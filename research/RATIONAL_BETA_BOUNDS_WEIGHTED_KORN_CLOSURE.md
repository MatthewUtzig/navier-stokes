# Rational tail remainders for the weighted Korn peak closure

**Date:** 2026-12-05  
**Status:** explicit rational upper bounds and a conservative exact-arithmetic exclusion evaluator.  
**Parent:** WEIGHTED_KORN_TAIL_REMAINDER_CLOSURE.md.

## 1. Remove beta-function evaluation from the tail constants

For \(b>0\),
\[
B\!\left(\frac32,b\right)
=\int_0^1 t^{1/2}(1-t)^{b-1}\,dt.
\]
The arithmetic-geometric mean inequality gives
\[
\sqrt t\le\frac{1+t}{2}
=1-\frac12(1-t),\qquad 0\le t\le1.
\]
Therefore
\[
\boxed{
B\!\left(\frac32,b\right)
\le \frac1b-\frac1{2(b+1)}.
}\tag{1}
\]
For the two beta factors in the weighted Korn closure this yields
\[
B\!\left(\frac32,\frac{1-\alpha}{2}\right)
\le \frac{2}{1-\alpha}-\frac{1}{3-\alpha},
\]
\[
B\!\left(\frac32,\frac{3-\alpha}{2}\right)
\le \frac{2}{3-\alpha}-\frac{1}{5-\alpha}.
\]

Use the classical rational bounds \(3<\pi<22/7\). The upper bound follows, for example, from
\[
0<\int_0^1\frac{x^4(1-x)^4}{1+x^2}\,dx
=\frac{22}{7}-\pi.
\]
Consequently, the beta-function remainders from the weighted Korn lemma have the following purely rational upper bounds:
\[
\boxed{
\widehat\kappa_{0,\alpha}
=\frac{44}{7}\alpha C_W^2
\left(\frac{2}{1-\alpha}-\frac{1}{3-\alpha}\right)
\ge\kappa_{0,\alpha},
}\tag{2}
\]
\[
\boxed{
\widehat\kappa_{1,\alpha}
=\frac{44}{7}\alpha C_1^2
\left(\frac{2}{3-\alpha}-\frac{1}{5-\alpha}\right)
\ge\kappa_{1,\alpha}.
}\tag{3}
\]
No special-function library is required.

## 2. A rational upper bound for the Talenti coefficient

The coefficient in the closed peak inequality is
\[
C_*=\frac{\sqrt2}{3^{5/4}\pi},\qquad
C_*^4=\frac{4}{243\pi^4}.
\]
Since \(\pi>3\),
\[
C_*^4<\frac{4}{243\cdot81}
=\frac{4}{19683}
<\frac1{4096}=\left(\frac18\right)^4.
\]
Thus
\[
\boxed{C_*<\widehat C_*:=\frac18.}\tag{4}
\]

## 3. Conservative scalar exclusion test

Suppose rational enclosures are available for
\[
\alpha,\nu,C_W,C_1,\quad E_\alpha\in[E_-,E_+],
\quad 0\le\rho_\alpha\le\rho_+.
\]
Compute \(\widehat\kappa_0,\widehat\kappa_1\) from (2)–(3), then set
\[
\widehat A=\frac12E_++\widehat\kappa_0,
\qquad
\widehat B=2\widehat\kappa_1
+\frac{\alpha^2}{16}E_+
+\frac{\alpha^2}{8}\widehat\kappa_0.
\]
Let
\[
\gamma_\alpha=\frac{1-\alpha}{4}
-\frac{3\nu\alpha}{2}-\frac{C_W\alpha}{2},
\]
\[
c_E=\frac32\alpha C_W-\frac34(\gamma_\alpha-\rho_+),
\qquad
\widehat K=\frac32\alpha C_W\widehat\kappa_0
+\begin{cases}
c_E E_+,&c_E\ge0,\\
c_E E_-,&c_E<0.
\end{cases}
\]
This is an upper bound for the constant term in the scalar closure. The
closed profile inequality is monotone increasing in \(C_*,A,B,K\), so
replacing them by these upper bounds produces an upper bound for its
maximum over the dissipation variable.

Use \(\widehat C_*=1/8\), and define
\[
\widehat Q=\frac{\widehat C_*^4\widehat A^3}{\nu^4}.
\]
Then the conservative upper bound for the maximum is
\[
\boxed{
\widehat F_{\max}=
\begin{cases}
\widehat C_*(\widehat A\widehat B)^{3/4}+\widehat K,
&\widehat Q\le\widehat B,\\[1mm]
\frac14\nu\widehat Q+\frac34\nu\widehat B+\widehat K,
&\widehat Q>\widehat B.
\end{cases}
}\tag{5}
\]
If \(\widehat F_{\max}<0\), then the exact \(F_{\max}\) from the weighted
Korn closure is also negative. This contradicts the necessary condition
\(F_{\max}\ge0\), excluding every profile covered by the supplied enclosures.

For a fully rational implementation, enclose
\((\widehat A\widehat B)^{3/4}\) from above by a dyadic rational. Given
\(x=p/q\ge0\), choose the least integer \(n\) such that
\[
n^4q^3\ge p^3\,2^{4m}.
\]
Then \(n/2^m\ge x^{3/4}\), with the comparison performed using integers only.

## 4. Monotonicity and interval handling

For fixed \(\nu>0\), the maximum of
\[
C A^{3/4}(D+B)^{3/4}-\frac34\nu D+K,\qquad D\ge0,
\]
is nondecreasing in each of \(C,A,B,K\). Thus upper bounds on the
Korn remainders, Talenti coefficient, and constant term give a valid
one-sided upper bound for the profile-exclusion test.

The enstrophy interval is handled endpoint-wise because \(A\) and \(B\)
increase with \(E_\alpha\), while the \(E_\alpha\)-coefficient in \(K\)
can have either sign. The script below chooses the correct endpoint for
that coefficient. Viscosity is treated as an exact positive rational input;
if it is itself interval-valued, a separate outward-rounded interval
evaluation is required.

## 5. Scope

- The beta bounds are rigorous but deliberately conservative.
- The rational evaluator is a sufficient exclusion test, not a sufficient
  existence criterion.
- A negative result is meaningful only if \(C_W,C_1,E_\pm,\rho_+\) are
  certified enclosures for the same profile and the same maximum time.
- This does not construct a profile or prove blow-up. It makes the weighted
  necessary condition usable with rational/interval certificate data.
