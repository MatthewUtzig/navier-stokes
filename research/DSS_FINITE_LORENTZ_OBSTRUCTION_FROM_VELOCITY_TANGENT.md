# Finite-Lorentz obstruction from a nonzero DSS velocity tangent

**Date:** 2026-12-05  
**Status:** conditional theorem. It strengthens the log-annular \(L^3\) lower bound to non-membership in every finite Lorentz \(L^{3,q}\) on a positive-measure set of similarity phases. It does not prove that the required tangent is nonzero.

## 1. Hypotheses

Let \(W(s,y)\) be a smooth backward discretely self-similar velocity profile with period \(S>0\) and rotation \(Q\in SO(3)\):
\[
W(s+S,y)=QW(s,Q^{-1}y).
\]
For a sequence \(\tau_n\to\infty\), define
\[
A_n(s,\sigma,\theta)
=e^{\tau_n+\sigma}W(s,e^{\tau_n+\sigma}\theta),
\qquad \theta\in\mathbb S^2.
\]
Assume
\[
A_n\rightharpoonup^* A_\infty
\quad\text{locally in }L^\infty,
\qquad
A_\infty(s,\sigma,\theta)=G(\sigma-s/2,\theta),
\]
where \(A_\infty\not\equiv0\), and the tangent satisfies the twisted log-periodicity
\[
G(\xi+S/2,\theta)=Q^{-1}G(\xi,Q\theta).
\tag{1}
\]
Assume also the uniform tail bound
\[
|W(s,y)|\leq C|y|^{-1}
\quad\text{for }s\in I,\ |y|\geq R_0,
\tag{2}
\]
for every bounded phase interval \(I\) under consideration. Smoothness supplies a uniform bound on compact spatial sets.

## 2. Theorem

There exists a bounded interval \(I\) of positive length and a measurable subset \(I_*\subset I\) with positive measure such that
\[
\boxed{
W(s,\cdot)\in L^{3,\infty}(\mathbb R^3)
\setminus\bigcup_{0<q<\infty}L^{3,q}(\mathbb R^3)
\quad\text{for every }s\in I_*.
}
\tag{3}
\]
The positive-measure set \(I_*\) is common to all finite Lorentz exponents \(q\).

Thus, conditional on a nonzero DSS velocity tangent and the uniform \(1/r\) tail, the profile is exactly weak-\(L^3\), but not in any finite Lorentz refinement, on a positive-measure set of similarity phases.

## 3. Proof

### 3.1 Repeated log bands carry uniform tangent mass

Since \(A_\infty\) is a nonzero local \(L^\infty\) equivalence class, choose bounded intervals \(I\) and \(J=(a,b)\), with
\[
0<\ell=b-a<S/2,
\]
such that
\[
m=\int_I\int_J\int_{\mathbb S^2}|A_\infty|^3
\,d\theta\,d\sigma\,ds>0.
\tag{4}
\]
By (1), rotation invariance and invariance of spherical measure,
\[
\int_{I\times(J+kS/2)\times\mathbb S^2}|A_\infty|^3=m
\qquad(k=0,1,\ldots).
\tag{5}
\]
Local weak-* convergence implies weak convergence in \(L^3\) on each finite-measure shifted band. Lower semicontinuity therefore gives, for each fixed \(k\),
\[
\int_{I\times(J+kS/2)\times\mathbb S^2}|A_n|^3
\geq m/2
\tag{6}
\]
for all sufficiently large \(n\).

Pass to a subsequence and choose increasing indices \(n_k\) so that (6) holds on the \(k\)-th shifted band, \(\tau_{n_k}\) is increasing, and all corresponding radii exceed \(R_0\).

### 3.2 A positive measure set of high tangent values

Let
\[
K=I\times J\times\mathbb S^2,\qquad |K|=4\pi|I|\ell.
\]
The tail bound gives \(|A_{n_k}|\leq C\) on each shifted band. The weak-* limit has the same essential bound. Choose
\[
\eta=\left(\frac{m}{4|K|}\right)^{1/3}>0.
\]
For the shifted-band high-value set
\[
E_k=\{(s,\sigma,\theta)\in I\times(J+kS/2)\times\mathbb S^2:
|A_{n_k}|\geq\eta\},
\]
(6) implies
\[
\frac m2
\leq \int |A_{n_k}|^3
\leq \eta^3|K|+C^3|E_k|
=\frac m4+C^3|E_k|.
\]
Hence
\[
|E_k|\geq \mu_0:=\frac{m}{4C^3}>0.
\tag{7}
\]

For each \(s\in I\), let \(e_k(s)\) be the \((\sigma,\theta)\)-measure of the section of \(E_k\). Then
\[
0\leq e_k(s)\leq M_0:=4\pi\ell,
\qquad
\int_I e_k(s)\,ds\geq\mu_0.
\]
Set
\[
e_0=\frac{\mu_0}{2|I|},
\qquad
A_k=\{s\in I:e_k(s)\geq e_0\}.
\]
Splitting the integral over \(A_k\) and its complement gives
\[
\mu_0
\leq e_0|I|+M_0|A_k|
=\frac{\mu_0}{2}+M_0|A_k|.
\]
Therefore
\[
|A_k|\geq a_*:=\frac{\mu_0}{2M_0}
=\frac{m}{32\pi C^3\ell}>0.
\tag{8}
\]

### 3.3 Uniform lower bounds for the spatial distribution functions

Define
\[
r_{\min,k}=e^{\tau_{n_k}+a+kS/2},\qquad
r_{\max,k}=e^{\tau_{n_k}+b+kS/2},\qquad
\lambda_k=\frac{\eta}{r_{\max,k}}.
\]
On \(E_k\), \(A_{n_k}=rW(s,r\theta)\) has magnitude at least \(\eta\), so
\[
|W(s,r\theta)|\geq\frac{\eta}{r_{\max,k}}=\lambda_k.
\]
For \(s\in A_k\), the physical spatial set on this annulus where
\(|W|\geq\lambda_k\) has volume at least
\[
e_0r_{\min,k}^3.
\]
Consequently, for the spatial distribution function
\[
d_s(\lambda)=|\{y\in\mathbb R^3:|W(s,y)|>\lambda\}|,
\]
we have
\[
d_s(\lambda)\geq e_0r_{\min,k}^3
\quad\text{whenever }s\in A_k,\quad 0<\lambda<\lambda_k.
\tag{9}
\]

Choose any \(c\) satisfying
\[
1<c<e^{S/2}.
\]
Since \(\tau_{n_k}\) is increasing,
\[
\frac{\lambda_{k+1}}{\lambda_k}
=\exp[-(\tau_{n_{k+1}}-\tau_{n_k})-S/2]
\leq e^{-S/2}<\frac1c.
\]
Thus the intervals
\[
L_k=[\lambda_k/c,\lambda_k)
\tag{10}
\]
are pairwise disjoint and accumulate at zero.

For \(s\in A_k\) and \(\lambda\in L_k\), (9) gives
\[
\begin{aligned}
\lambda d_s(\lambda)^{1/3}
&\geq \frac{\lambda_k}{c}
       e_0^{1/3}r_{\min,k}\\
&=\frac{\eta e^{-\ell}e_0^{1/3}}{c}
=:L_*>0.
\end{aligned}
\tag{11}
\]
The lower bound \(L_*\) is independent of \(k\).

### 3.4 A common positive-measure set of bad phases

Let
\[
I_*=\limsup_{k\to\infty}A_k
=\bigcap_{N=1}^\infty\bigcup_{k\geq N}A_k.
\]
Reverse Fatou for indicators on the finite-measure interval \(I\), together with (8), gives
\[
|I_*|\geq\limsup_{k\to\infty}|A_k|\geq a_*>0.
\tag{12}
\]
For every \(s\in I_*\), infinitely many \(k\) satisfy \(s\in A_k\).
For each such \(k\), (11) holds throughout the corresponding disjoint interval \(L_k\). The Lorentz distribution formula therefore gives, for every finite \(q>0\),
\[
\begin{aligned}
\int_0^\infty
[\lambda d_s(\lambda)^{1/3}]^q\frac{d\lambda}{\lambda}
&\geq
\sum_{k:s\in A_k}
L_*^q\int_{\lambda_k/c}^{\lambda_k}\frac{d\lambda}{\lambda}\\
&=\sum_{k:s\in A_k}L_*^q\log c
=\infty.
\end{aligned}
\]
Thus \(W(s,\cdot)\notin L^{3,q}\) for every finite \(q\), simultaneously for every \(s\in I_*\).

Finally, the uniform \(1/r\) tail and smoothness on compact sets imply
\[
d_s(\lambda)\leq C_I(1+\lambda^{-3}),
\]
so \(\sup_{\lambda>0}\lambda d_s(\lambda)^{1/3}<\infty\). Hence \(W(s,\cdot)\in L^{3,\infty}\). This proves (3). \(\square\)

## 4. Consequences for the Alpöge–Buckmaster profile audit

If the proposed recurrent profile has a certified uniform \(1/r\) velocity tail, then a nonzero velocity tangent has a strong consequence: on a positive-measure set of similarity phases the profile cannot belong to any finite Lorentz refinement \(L^{3,q}\) of the critical \(L^3\) space.

This supplies a sharper compatibility test for any claimed critical-Lorentz regularity of the profile. It also explains why a finite strong-\(L^3\) annular norm can grow logarithmically even while the weak-\(L^3\) bound remains finite.

The result remains conditional. It does not prove that the velocity tangent is nonzero, construct the profile, or establish finite-time blow-up.

## 5. Numerical and formal verification boundary

The accompanying exact-rational checker verifies the log-band separation, the rational lower-bound algebra, the positive time-section measure, and finite-\(q\) accumulation over disjoint logarithmic intervals. It does not prove weak-* compactness, nonvanishing of the tangent, spherical measure theory, or the PDE Liouville lemma.