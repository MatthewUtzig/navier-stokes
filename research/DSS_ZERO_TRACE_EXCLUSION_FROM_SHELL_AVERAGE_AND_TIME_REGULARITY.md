# DSS zero-trace exclusion from shell-average decay and annular time regularity

**Status:** conditional theorem closing the strict-positivity gap for the radial critical-tail coefficient. It assumes the shell-average closure, the annular time-modulus estimate, canonical pressure, and the standard \(L^3\) mild-solution continuation criterion. It does not construct a DSS profile.

## 1. Profile hypotheses and companion receipts

Let \(W(s,y)\) be a nonzero smooth divergence-free similarity profile, periodic or relatively periodic with period \(P>0\) and an orthogonal spatial rotation. Assume
\[
|W(s,y)|\le \frac{C_W}{1+|y|},
\qquad
|\nabla W(s,y)|\le \frac{C_\nabla}{(1+|y|)^2}.
\]
Use the canonical whole-space Leray pressure.

Set
\[
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta),
\qquad \rho=\log r,\quad \theta\in S^2.
\]
The first-order tail gives the uniform angular Lipschitz bound
\[
\|\nabla_\theta Z(s,\rho,\cdot)\|_{L^\infty(S^2)}
\le C_\nabla.
\]

Two companion estimates are used.

1. The C1 pressure-value estimate and weak radial-flux closure give
\[
N(\rho):=\frac1P\int_0^P\int_{S^2}|Z(s,\rho,\theta)|^2\,d\theta\,ds
=\Lambda_{\rm tr}+O(e^{-2\rho}),
\]
where
\[
L=\lim_{R\to\infty}\frac{E(R)}R\ge0,
\qquad
\Lambda_{\rm tr}:=\frac{L}{P}.
\]
See DSS_PRESSURE_VALUE_DECAY_FROM_C1_PROFILE.md and WEAK_RADIAL_ENERGY_FLUX_CLOSURE.md.

2. The annular \(H^{-1}\) time-derivative estimate and uniform spatial Lipschitz control give constants \(C_t<\infty\), independent of the annulus, such that for \(|s-s'|\le1\),
\[
\|Z(s,\rho,\cdot)-Z(s',\rho,\cdot)\|_{L^\infty(S^2)}
\le C_t |s-s'|^{1/5}.
\]
This is the fixed-radius consequence of DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md. The canonical pressure is important in that estimate.

Relative periodicity rotates the angular variable but preserves \(|Z|\), its angular Lipschitz bound, and the period integral.

## 2. Anisotropic peak-to-mass lemma

Let \(f:[0,P]\times S^2\to\mathbb R^3\) be continuous, with
\[
M=\|f\|_{L^\infty},\qquad
\operatorname{Lip}_\theta(f)\le \Lambda,\qquad
|f(s,\theta)-f(s',\theta)|\le H|s-s'|^{1/5}.
\]
For \(M\) sufficiently small relative to \(P,\Lambda,H\), so that \(a\le1\) and \(b\le\min(1,P/2)\), choose an angular cap of radius
\[
a=\frac{M}{4\max(1,\Lambda)}
\]
around a point where \(|f|=M\), and a time interval of half-width
\[
b=\left(\frac{M}{4\max(1,H)}\right)^5.
\]
On their product, the triangle inequality gives \(|f|\ge M/2\). For \(a\le1\), the cap area satisfies
\[
|C_a|=2\pi(1-\cos a)\ge \frac32 a^2,
\]
using \(1-\cos a\ge a^2/4\) and \(\pi>3\). For \(b\le P/2\), the period measure of the time interval is at least \(b\). Therefore
\[
\boxed{
\int_0^P\int_{S^2}|f|^2\,d\theta\,ds
\ge
\frac{3}{131072}
\frac{M^9}{\max(1,\Lambda)^2\max(1,H)^5}.
}
\]
The smallness conditions are automatic along a sequence on which the left-hand side tends to zero: otherwise a fixed positive peak would force a fixed positive cap-time mass.

## 3. Excluding \(L=0\)

Assume for contradiction that \(L=0\). The shell-average estimate gives, for all sufficiently large \(\rho\),
\[
0\le
A(\rho):=\int_0^P\int_{S^2}|Z(s,\rho,\theta)|^2\,d\theta\,ds
=P N(\rho)
\le C_A e^{-2\rho}.
\]
Apply the peak-to-mass lemma at each large \(\rho\), with
\[
\Lambda=\max(1,C_\nabla),\qquad H=\max(1,C_t).
\]
It follows that
\[
\|Z(\cdot,\rho,\cdot)\|_{L^\infty([0,P]\times S^2)}
\le C A(\rho)^{1/9}
\le C e^{-2\rho/9}.
\]
Since \(W=e^{-\rho}Z\), this yields the uniform improved tail
\[
\boxed{|W(s,y)|\le C(1+|y|)^{-11/9}.}
\]

In particular,
\[
\sup_s\|W(s)\|_{L^3(\mathbb R^3)}
+\sup_s\|W(s)\|_{L^4(\mathbb R^3)}<\infty,
\]
because \(11/9>1\), and the radial integrals for the third and fourth powers converge. Smoothness on compact sets and the uniform integrable tail also give continuity of \(s\mapsto W(s)\) in \(L^3\); relative periodicity acts by an isometry.

## 4. Physical reconstruction and \(L^3\) continuation

Reconstruct the physical DSS solution
\[
u^*(t,x)=(T-t)^{-1/2}
W\!\left(-\log(T-t),\frac{x-x_0}{\sqrt{T-t}}\right),
\]
with the corresponding orthogonal rotation in the relatively periodic case. Scale invariance of \(L^3\) gives
\[
\sup_{t<T}\|u^*(t)\|_3
=\sup_s\|W(s)\|_3<\infty.
\]

On every compact interval \([t_0,t_1]\subset[0,T)\), the reconstructed solution is smooth and has bounded \(L^3\cap L^4\) norms. Its projected Duhamel formula is therefore valid in \(L^3\): the bilinear term is estimated from \(L^2\) to \(L^3\) by
\[
\|\nabla e^{(t-s)\nu\Delta}F\|_3
\le C_\nu(t-s)^{-3/4}\|F\|_2,
\]
and \((t-s)^{-3/4}\) is integrable at \(s=t\). Thus \(u^*\) belongs to the \(L^3\) mild-solution class on every compact preterminal interval.

The standard \(L^3\) mild-solution continuation criterion says that a finite maximal time requires the \(L^3\) norm to become unbounded (Kato's \(L^p\) mild-solution theory, in particular \(p=3\)). The uniform \(L^3\) bound above therefore rules out a singularity at \(T\).

But a nonzero discretely self-similar profile has a sequence \(t_n\uparrow T\) and points \(x_n\) for which
\[
|u^*(t_n,x_n)|=(T-t_n)^{-1/2}|W(s_0,y_0)|\longrightarrow\infty
\]
at any chosen point \((s_0,y_0)\) with \(W(s_0,y_0)\ne0\). This contradicts continuation.

Hence \(L\ne0\). Since \(L\ge0\),
\[
\boxed{L>0.}
\]

## 5. Consequence and audit boundary

Combining this theorem with the corrected finite-part trace estimate gives
\[
S_{\rm av}(R):=N(\log R)\longrightarrow L_{\rm av},
\qquad
S_{\rm int}(R):=P S_{\rm av}(R)\longrightarrow P L_{\rm av}.
\]
Consequently,
\[
S_{\rm int}(R)\ge \frac{P L_{\rm av}}2
\quad\text{for all sufficiently large }R.
\]
Here \(S_{\rm av}\) is the period-averaged spherical trace and \(S_{\rm int}\)
is the period-integrated trace used in the critical \(L^3\) lower bound.

The result is conditional on the stated profile class, canonical pressure, shell-average closure, annular time modulus, and \(L^3\) mild continuation criterion. It proves strict positivity of the radial trace coefficient for a nonzero profile in that class. It does **not** prove that such a profile exists, validate any external numerical certificate, or by itself establish an unforced Navier–Stokes blow-up solution.


## Reference for the continuation criterion

T. Kato, “Strong \(L^p\)-solutions of the Navier–Stokes equation in \(\mathbb R^m\), with applications to weak solutions,” *Mathematische Zeitschrift* 187 (1984), 471–480. The use here is the \(p=3\) mild-solution continuation criterion, after verifying the preterminal mild class on every compact time interval.
