# Sharp nonnegative periodic supremum bound from one-sided differential control

**Date:** 2026-12-05
**Status:** exact envelope lemma and sharp inverse bound; application to a conditional DSS-profile estimate.

## 1. Problem

The periodic H1 vorticity estimate in
\`PERIODIC_PROFILE_H1_VORTICITY_DISSIPATION_BOUND.md\` obtains
\[
D'(s)\leq \alpha D(s)+\beta,\qquad D(s)\geq0,
\]
where \(D(s)=\|\nabla\Omega(s)\|_2^2\), \(\alpha,\beta\geq0\), and \(D\)
is \(T\)-periodic. Its first supremum estimate integrates the backward
comparison profile over the entire period, even after that lower
comparison becomes negative. Since \(D\geq0\), the negative portion
should be replaced by zero.

The resulting positive-part envelope is strictly stronger whenever
the comparison profile crosses zero inside the period.

## 2. Exact positive-part envelope

Let \(M=\max_sD(s)\), attained at \(s_*\). For \(\alpha>0\), the
differential inequality integrated backwards gives
\[
D(s_*-r)\geq
e^{-\alpha r}\left(M+\frac{\beta}{\alpha}\right)
-\frac{\beta}{\alpha},\qquad 0\leq r\leq T.
\]
For \(\alpha=0\), it gives \(D(s_*-r)\geq M-\beta r\).
Combining with nonnegativity,
\[
D(s_*-r)\geq
\begin{cases}
\left[e^{-\alpha r}(M+\beta/\alpha)-\beta/\alpha\right]_+,
&\alpha>0,\\
[M-\beta r]_+,&\alpha=0.
\end{cases}
\]
Define the exact envelope integral
\[
\Phi_{\alpha,\beta,T}(M)
=\int_0^T
\begin{cases}
[e^{-\alpha r}(M+\beta/\alpha)-\beta/\alpha]_+,
&\alpha>0,\\
[M-\beta r]_+,&\alpha=0
\end{cases}
\,dr.
\]
Periodicity and the definition of \(\bar D=T^{-1}\int_0^T D(s)\,ds\)
therefore imply
\[
\boxed{T\bar D\geq\Phi_{\alpha,\beta,T}(M).}
\tag{1}
\]
The function \(\Phi\) is continuous and strictly increasing for
\(M>0\). Thus (1) gives a unique sharp upper envelope
\(M\leq\Phi^{-1}(T\bar D)\).

## 3. Explicit piecewise formula

### Case \(\alpha=0\)

If \(\beta=0\), periodicity and \(D'\leq0\) force \(D\) to be constant,
so \(M=\bar D\).

If \(\beta>0\), the comparison reaches zero at \(r=M/\beta\).
Consequently
\[
\Phi_{0,\beta,T}(M)=
\begin{cases}
M^2/(2\beta),&0\leq M\leq\beta T,\\
MT-\beta T^2/2,&M\geq\beta T.
\end{cases}
\]
Inverting gives
\[
\boxed{
M\leq
\begin{cases}
\sqrt{2\beta T\bar D},&\bar D\leq\beta T/2,\\
\bar D+\beta T/2,&\bar D\geq\beta T/2.
\end{cases}}
\tag{2}
\]
At the transition both branches equal \(\beta T\). The first branch
can be substantially smaller than the untruncated estimate
\(\bar D+\beta T/2\).

### Case \(\alpha>0,\ \beta=0\)

There is no zero crossing, and
\[
\Phi_{\alpha,0,T}(M)
=\frac{M(1-e^{-\alpha T})}{\alpha}.
\]
Hence
\[
\boxed{M\leq\frac{\alpha T\bar D}{1-e^{-\alpha T}}.}
\tag{3}
\]

### Case \(\alpha>0,\ \beta>0\)

Set
\[
M_c=\frac{\beta}{\alpha}(e^{\alpha T}-1),\qquad
\bar D_c=\frac{\beta}{\alpha^2T}
(e^{\alpha T}-1-\alpha T).
\]
For \(M\leq M_c\), the backward comparison reaches zero before the
end of the period, and
\[
\Phi_{\alpha,\beta,T}(M)
=\frac{M}{\alpha}
-\frac{\beta}{\alpha^2}
\log\left(1+\frac{\alpha M}{\beta}\right).
\tag{4}
\]
For \(M\geq M_c\), it remains positive throughout the period, and
\[
\Phi_{\alpha,\beta,T}(M)
=\frac{(M+\beta/\alpha)(1-e^{-\alpha T})}{\alpha}
-\frac{\beta T}{\alpha}.
\tag{5}
\]
Inverting the untruncated branch (5) gives the previous estimate.
In the truncated regime, set
\[
\eta=\frac{\alpha^2T\bar D}{\beta},\qquad
z=\frac{\alpha M}{\beta}.
\]
Equation (4) and (1) give
\[
z-\log(1+z)\leq\eta.
\]
The unique nonnegative root of \(z-\log(1+z)=\eta\) is
\[
z_\eta=-1-W_{-1}(-e^{-1-\eta}),
\]
where \(W_{-1}\) is the lower real branch of Lambert \(W\).
Therefore the exact inverse is
\[
\boxed{
M\leq\frac{\beta}{\alpha}
\left[-1-W_{-1}(-e^{-1-\eta})\right],
\quad \bar D\leq\bar D_c.}
\tag{6}
\]
For \(\bar D\geq\bar D_c\), the inverse is
\[
\boxed{
M\leq
\frac{\alpha T\bar D+\beta T}{1-e^{-\alpha T}}
-\frac{\beta}{\alpha}.}
\tag{7}
\]
The two expressions agree at \(\bar D=\bar D_c\).

## 4. Elementary algebraic upper bound

For users of the estimate who need an explicit algebraic expression
instead of Lambert \(W\), define \(f(z)=z-\log(1+z)\). The elementary
inequality
\[
f(z)\geq\frac{3z^2}{2(3+2z)},\qquad z\geq0,
\tag{8}
\]
follows by differentiating the difference: its derivative is
\[
\frac{z^3}{(1+z)(3+2z)^2}\geq0,
\]
and the difference vanishes at zero.

Thus \(f(z)\leq\eta\) implies
\(3z^2-4\eta z-6\eta\leq0\), and hence
\[
z\leq\frac{2\eta+\sqrt{4\eta^2+18\eta}}{3}.
\]
In the truncated regime this yields the fully explicit bound
\[
\boxed{
M\leq\frac{\beta}{3\alpha}
\left(2\eta+\sqrt{4\eta^2+18\eta}\right).}
\tag{9}
\]
It is a conservative algebraic upper bound for the exact Lambert-\(W\)
inverse. Rational interval enclosure of the square root gives a
machine-checkable upper endpoint when the inputs are rational.

## 5. Sharpness of the positive-part envelope

The comparison profile is the smallest backward trajectory allowed
by \(D'\leq\alpha D+\beta\). Before it reaches zero, it solves the
equality \(D'=\alpha D+\beta\) in forward time. After it reaches zero,
nonnegativity supplies the exact lower bound zero.

For fixed \(M\), periodic nonnegative absolutely-continuous functions
can approach this envelope in mean: follow the equality trajectory
from zero to \(M\), then make a rapid downward reset near the end of
the period. The downward reset is unrestricted by an upper bound on
\(D'\). Smooth periodic approximations preserve the one-sided
derivative inequality and approach the envelope integral. Thus
\(\Phi\) is the optimal lower bound on the period integral obtainable
from only nonnegativity, periodicity, the maximum, and
\(D'\leq\alpha D+\beta\). The inverse in (1) is sharp in this
one-sided differential-inequality class (with equality approached
when a reset is smoothed over a vanishing interval).

## 6. Consequence for the DSS strain second moment

The H1 estimate from PR #141 gives
\[
\alpha=\max\{2M_S-\tfrac32,0\},\qquad
\beta=\frac{M_S^2B_*}{\nu},
\]
where \(M_S=\sup_{s,y}\|S(s,y)\|_{\rm op}\) and
\(B_*=\sup_s\|\Omega(s)\|_2^2\). It also supplies the mean
\(\bar D=T^{-1}\int_0^T\|\nabla\Omega(s)\|_2^2\,ds\).

Replace the previous bound on \(D_*=\sup_sD_s\) by (2), (3), (6),
or (7), as appropriate. In the conditional strain second-moment
estimate this gives
\[
Q\leq
\frac{C_S^2C_\Omega^2}{3B}
B_*^{1/2}T\bar D\,\sqrt{D_*},
\qquad B=\int_0^T B_s\,ds.
\]
Because the positive-part envelope is never smaller than the
untruncated comparison integral, this bound is never worse than the
earlier periodic estimate and is strictly better in the zero-crossing
regime.

## 7. Scope

This is an improvement to a scalar periodic differential inequality
and to a conditional profile estimate. It does not prove that a
Navier–Stokes DSS profile exists, does not provide the certificate
bounds \(M_S,B_*,\bar D\), and does not establish blow-up. Its value is
to make the temporal dissipation closure sharper using only the
nonnegativity already present in the PDE quantity.


## 8. Scalar illustration (not a PDE profile)

Take \(\alpha=0\), \(\beta=1\), \(T=4\), and \(\bar D=0.1\).
The untruncated estimate gives
\[
M\leq\bar D+\frac{\beta T}{2}=2.1,
\]
whereas the positive-part estimate gives
\[
M\leq\sqrt{2\beta T\bar D}=\sqrt{0.8}\approx0.89443.
\]
This is a 57% reduction in the allowed peak for the same
one-sided derivative and mean data. It illustrates the scalar lemma
only; it is not data from a Navier–Stokes profile.
