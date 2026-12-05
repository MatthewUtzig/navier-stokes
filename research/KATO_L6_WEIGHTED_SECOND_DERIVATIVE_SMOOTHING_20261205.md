# A self-contained \(L^6\) mild fixed point with weighted \(D^2\) smoothing

**Date:** 2026-12-05
**Classification:** R1 analytic theorem; exact-rational time-integral checker.
**Target:** the Kato/Giga lifespan and interior \(D^2L^6\) input in PR #597.

## 1. Theorem

Let \(u_0\in L^6_\sigma(\mathbb R^3)\), \(M=\|u_0\|_6>0\), and \(\nu>0\).
There are dimension-only constants \(C_B\in(0,\infty)\), defined below from
Oseen-kernel norms, such that the unforced incompressible Navier--Stokes
equation has a mild solution on
\[
0<t\leq T_{\rm loc},\qquad
T_{\rm loc}=c_0\nu^3M^{-4},\qquad c_0=(32C_B)^{-4},
\tag{1}
\]
satisfying
\[
\begin{aligned}
\sup_{0<t\leq T_{\rm loc}}\|u(t)\|_6&\leq 8M,\\
\sup_{0<t\leq T_{\rm loc}}(\nu t)^{1/2}\|\nabla u(t)\|_6&\leq 8M,\\
\sup_{0<t\leq T_{\rm loc}}\nu t\|D^2u(t)\|_6&\leq 8M.
\end{aligned}
\tag{2}
\]
The Hessian uses the Frobenius norm. In particular,
\[
\boxed{\|D^2u(t)\|_6\leq \frac{8M}{\nu t}\quad(0<t\leq T_{\rm loc}).}
\tag{3}
\]
The constants are explicit in terms of finite kernel norms; no numerical
evaluation of those norms is claimed here.

## 2. Oseen-kernel operator bounds

Write \(G_t(x)=(4\pi t)^{-3/2}\exp(-|x|^2/(4t))\). The kernel of the Stokes
semigroup \(e^{t\Delta}\mathbb P\) is
\[
\mathcal O_{ij}(x,t)=\delta_{ij}G_t(x)
+\partial_i\partial_j\int_t^\infty G_\sigma(x)\,d\sigma,
\tag{4}
\]
as follows by taking the Fourier transform:
\[
\widehat{\mathcal O}_{ij}(\xi,t)
=e^{-t|\xi|^2}\left(\delta_{ij}-\frac{\xi_i\xi_j}{|\xi|^2}\right).
\]
For fixed \(t>0\), this kernel is smooth near \(x=0\); at infinity
\(\mathcal O(x,t)=O(|x|^{-3})\), and every derivative of positive order
\(m\) is \(O(|x|^{-3-m})\). Thus all the derivative kernels below belong
to \(L^{6/5}(\mathbb R^3)\).

For (j=1,2,3), let (mathcal T_j=(mathbb R^3)^{otimes j})
with its Euclidean/Frobenius norm. Thus (mathcal T_1=mathbb R^3),
(mathcal T_2=mathbb R^{3	imes3}), and
(mathcal T_3=mathbb R^{3	imes3	imes3}). Define the finite unit-time
operator norms
[
A_k=|D^k e^Deltamathbb P
abla!cdot|_
{L^3(mathbb R^3;mathcal T_2)	o L^6(mathbb R^3;mathcal T_{k+1})},
quad k=0,1,2.
]
For the first derivative of the Stokes semigroup, define
[
B_1=maxleft{
|
abla e^Deltamathbb P|_
{L^3(mathbb R^3;mathcal T_1)	o L^6(mathbb R^3;mathcal T_2)},
|(
abla e^Deltamathbb P)_{
m col}|_
{L^3(mathbb R^3;mathcal T_2)	o L^6(mathbb R^3;mathcal T_3)}

ight}.
]
Here the columnwise operator acts separately on the three vector columns:
if (F=(F_1,F_2,F_3)), then
((
abla e^Deltamathbb P)_{
m col}F
=(
abla e^Deltamathbb P F_1,
abla e^Deltamathbb P F_2,

abla e^Deltamathbb P F_3)). This is the extension used when the
source is (
abla(ucdot
abla v)). All these norms are finite by
Young's inequality with the (L^{6/5}) derivative kernels.

Parabolic scaling gives
[
|D^k e^{
u tDelta}mathbb P
abla!cdot F|_6
leq A_k(
u t)^{-3/4-k/2}|F|_3,quad k=0,1,2,
	ag{6}
]
and, for vector or columnwise tensor inputs respectively,
[
|
abla e^{
u tDelta}mathbb P g|_6
leq B_1(
u t)^{-3/4}|g|_3,qquad
|(
abla e^{
u tDelta}mathbb P)_{
m col}F|_6
leq B_1(
u t)^{-3/4}|F|_3.
	ag{7}
]

## 3. Linear heat bounds

At unit time,
\[
\|\partial_iG_1\|_1=\pi^{-1/2}<1,\quad
\|\partial_{ii}G_1\|_1\leq1,\quad
\|\partial_{ij}G_1\|_1=\pi^{-1}<1/3\ (i\ne j).
\]
The last estimate uses the classical \(\pi>3\). Applying Young componentwise
with Frobenius norms gives
\[
\|e^{\nu t\Delta}u_0\|_6\leq M,\quad
(\nu t)^{1/2}\|\nabla e^{\nu t\Delta}u_0\|_6\leq3M,
\quad
\nu t\|D^2e^{\nu t\Delta}u_0\|_6\leq\sqrt{11}M<4M.
\tag{8}
\]
Thus the linear heat flow has weighted norm at most \(4M\).

## 4. Bilinear estimates

For divergence-free \(u\), define
\[
B(u,v)(t)=\int_0^t e^{\nu(t-s)\Delta}
\mathbb P\nabla\!\cdot(u\otimes v)(s)\,ds.
\]
Let \(X_T\) be the completion of smooth solenoidal fields in
\(C([0,T];L^6)\cap C((0,T];W^{2,6})\) under the following norm, retaining
the strong \(L^6\) trace at \(t=0\). The bilinear estimates below extend
\(B\) continuously to this Banach space. Use the norm
\[
N_T(u)=\max\left\{
\sup_{0<t\leq T}\|u(t)\|_6,\
\sup_{0<t\leq T}(\nu t)^{1/2}\|\nabla u(t)\|_6,\
\sup_{0<t\leq T}\nu t\|D^2u(t)\|_6
\right\}.
\tag{9}
\]
For the late-time half of each integral, use
\(\nabla\!\cdot(u\otimes v)=u\cdot\nabla v\) and
\[
|\nabla(u\cdot\nabla v)|
\leq |\nabla u|\,|\nabla v|+|u|\,|D^2v|.
\tag{10}
\]

The zeroth-order estimate from (6) is
\[
\|B(u,v)(t)\|_6
\leq4A_0(\nu^{-3}t)^{1/4}N_T(u)N_T(v).
\tag{11}
\]
For the gradient, split the integral at \(s=t/2\). On \(0\leq s\leq t/2\)
use \(A_1\) and \(u\otimes v\in L^3\); on \(t/2\leq s\leq t\)
use \(B_1\) and \(u\cdot\nabla v\in L^3\). This yields
\[
\begin{aligned}
(\nu t)^{1/2}\|\nabla B(u,v)(t)\|_6
\leq \big[4(2^{1/4}-1)A_1+B_1I_1\big]
(\nu^{-3}t)^{1/4}N_T(u)N_T(v),\\
I_1=\int_{1/2}^1(1-r)^{-3/4}r^{-1/2}\,dr.
\end{aligned}
\tag{12}
\]
For the Hessian, on the late half move one derivative from the heat kernel
onto (ucdot
abla v). The matrix (
abla(ucdot
abla v)) is handled
by the columnwise tensor extension of (B_1) in (5); (10) puts it in
(L^3). The result is
\[
\begin{aligned}
\nu t\|D^2B(u,v)(t)\|_6
\leq\left[\frac43(2^{3/4}-1)A_2+2B_1I_2\right]
(\nu^{-3}t)^{1/4}N_T(u)N_T(v),\\
I_2=\int_{1/2}^1(1-r)^{-3/4}r^{-1}\,dr.
\end{aligned}
\tag{13}
\]

## 5. Exact time-integral bounds and contraction

The elementary substitutions \(z=(1-r)^{1/4}\) give
\[
I_1=4\int_0^{2^{-1/4}}(1-z^4)^{-1/2}\,dz
\leq4\,2^{1/4}<5,
\]
and
\[
I_2=4\int_0^{2^{-1/4}}(1-z^4)^{-1}\,dz
\leq8\,2^{-1/4}<7.
\tag{14}
\]
Also
\[
4(2^{1/4}-1)<1,\qquad
\frac43(2^{3/4}-1)<1.
\tag{15}
\]
These follow from the rational comparisons
\[
2<(5/4)^4,\qquad 8<(7/4)^4,\qquad 2>(8/7)^4.
\tag{16}
\]
Consequently, with
\[
C_B=\max\{4A_0,\ A_1+5B_1,\ A_2+14B_1\}<\infty,
\tag{17}
\]
equations (11)--(15) imply
\[
N_T(B(u,v))\leq
C_B(T/\nu^3)^{1/4}N_T(u)N_T(v).
\tag{18}
\]

The Banach fixed-point argument is now explicit. The heat term has norm
at most \(4M\). Work in the closed ball \(N_T(u)\leq8M\) and choose
\[
(T/\nu^3)^{1/4}=\frac{1}{32C_BM}.
\tag{19}
\]
Then
\[
N_T(e^{\nu t\Delta}u_0-B(u,u))
\leq4M+C_B\frac{1}{32C_BM}(8M)^2
=6M\leq8M,
\]
while the Lipschitz constant on the ball is at most
\[
2C_B\frac{1}{32C_BM}(8M)=\frac12.
\]
This proves (1)--(3) by contraction. The solution is the unique fixed
point in this ball of the weighted mild-solution space. The usual local
uniqueness in \(C([0,T];L^6_\sigma)\) identifies it with any classical
solution having the same data on their common interval.

## 6. Application to the similarity-time window in PR #597

Let \(\tau_n=T_*-t_n\), \(s_n=-\log\tau_n\), and suppose
\[
\|u(t_n)\|_6\leq M\tau_n^{-1/4}.
\tag{20}
\]
The local theorem gives a lifespan at least
\(c_0\nu^3M^{-4}\tau_n\). At similarity time \(s=s_n+h\), the physical
elapsed time is \(\tau_n(1-e^{-h})\). Choose \(\delta>0\), additionally
\(\delta\leq P\), such that
\[
1-e^{-\delta}<c_0\nu^3M^{-4}.
\tag{21}
\]
Then the whole window \(h\in[\delta/2,\delta]\) lies inside the mild
existence interval, and (3) gives
\[
\|D^2u(t_n+\tau_n(1-e^{-h}))\|_6
\leq\frac{8M\tau_n^{-1/4}}{\nu\tau_n(1-e^{-h})}.
\]
For the similarity field \(U(y,s)=\sqrt{\tau}\,u(x,t)\), with \(y=x/\sqrt{\tau}\),
\(\|D^2_yU(s)\|_6=\tau^{5/4}\|D^2_xu(t)\|_6\). Therefore
\[
\boxed{
\|D^2U(s_n+h)\|_6
\leq\frac{8M}{\nu}\frac{e^{-5h/4}}{1-e^{-h}}
\leq\frac{8M}{\nu}
\frac{e^{-5\delta/8}}{1-e^{-\delta/2}},
\quad \delta/2\leq h\leq\delta.}
\tag{22}
\]
The last function is decreasing in \(h>0\). Thus the Kato-type interior
smoothing input in PR #597 is obtained with \(C_2=8\) and the explicit
positive lifespan constant \(c_0=(32C_B)^{-4}\).

The same fixed-point estimate also gives the first-derivative bound.
For local elapsed time (sigma=t-t_n) and
(|u(t_n)|_6le M	au_n^{-1/4}),
[
|
abla_xu(t)|_6
le
rac{8M	au_n^{-1/4}}{sqrt{
usigma}}.
]
On the interior similarity window (s=s_n+h), where
(sigma=	au_n(1-e^{-h})) and (	au=	au_ne^{-h}), this becomes
[
|
abla_yU(s_n+h)|_6
le
rac{8M}{sqrt{
u}},

rac{e^{-3h/4}}{sqrt{1-e^{-h}}}.
]
Since (|operatorname{curl}U|lesqrt2|
abla U|), Hölder on
(B_{2R}) gives the uniform local curl bound
[
oxed{
sup_{hin[delta/2,delta]}
|operatorname{curl}U(s_n+h)|_{L^2(B_{2R})}
le

rac{8sqrt2,M}{sqrt{
u}}
left(
rac{32pi}{3}
ight)^{1/3}R,

rac{e^{-3delta/8}}{sqrt{1-e^{-delta/2}}}.
}
]
The right-hand side is independent of (n). The scalar factor
(e^{-3h/4}(1-e^{-h})^{-1/2}) is decreasing for (h>0), so its
maximum on the window occurs at (h=delta/2). This is the explicit
(C_R) used in the companion local curl-energy/BKM transfer.

## 7. Scope and remaining obligations

This proves a local \(L^6\) mild fixed point and its weighted second-derivative
smoothing estimate. The constants \(A_0,A_1,A_2,B_1\) are finite, explicitly
defined Oseen-kernel norms, but are not numerically evaluated here.

It does **not** prove the existence or nontriviality of a DSS profile, the
exponential \(L^6\) tracking hypothesis (20), the interval certificate, or
finite-time blow-up. It supplies the local PDE estimate needed by the
conditional interpolation and BKM argument; it does not close that argument
without its other hypotheses.

The proof is an independent quantitative fixed-point derivation in the
classical local \(L^p\) mild-solution setting studied by Kato and Giga.

## References

- T. Kato, “Strong \(L^p\)-solutions of the Navier--Stokes equation in
  \(\mathbb R^m\), with applications to weak solutions,” Math. Z. 187
  (1984), 471--480.
- Y. Giga, “Solutions for semilinear parabolic equations in \(L^p\) and
  regularity of weak solutions of the Navier--Stokes system,” J. Differential
  Equations 62 (1986), 186--212.

The estimates (1)--(22), including the constants used in the fixed-point
argument, are derived in this note rather than imported from either source.
