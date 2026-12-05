# DSS critical-L3 distribution tail and exponential-Orlicz obstruction

**Date:** 2026-12-05

**Status:** conditional quantitative corollary of the DSS profile-to-physical L3 transfer. It sharpens the physical-time window floor by optimizing the annulus radius directly as a function of the L3 level.

## 1. Hypotheses and notation

Let \(P,T,R_*,K,C_W,C_e,\kappa>0\), with \(R_*\ge1\). Let \(W(s,y)\) be a smooth DSS profile, periodic up to an orthogonal map \(Q\):
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume the uniform tail bound
\[
|W(s,y)|\le C_W |y|^{-1},\qquad |y|\ge R_*,
\]
and the period-averaged annular lower bound
\[
\int_0^P\int_{R_*<|y|<R}|W(s,y)|^3\,dy\,ds
\ge K\log(R/R_*),\qquad R\ge R_*.
\tag{1}
\]
The phase-set argument in DSS_PROFILE_TO_PHYSICAL_L3_GROWTH_RATE.md gives
\[
|E_R|\ge \delta,\qquad
\|W(s)\|_{L^3(A_R)}^3>
\frac{K}{4P}\log(R/R_*)\quad(s\in E_R),
\tag{2}
\]
where \(A_R=\{R_*<|y|<R\}\), \(E_R\subset[0,P]\), and the conservative rational phase measure is
\[
\delta=\frac{21K}{352C_W^3}>0.
\tag{3}
\]
Here \(\pi<22/7\) was used to replace \(3K/(16\pi C_W^3)\) by a rational lower bound.

Assume the localized physical solution has similarity rescaling
\[
u(t,x)=(T-t)^{-1/2}
U\!\left(s,\frac{x-x_0}{\sqrt{T-t}}\right),
\qquad s=\log\frac{T}{T-t},
\tag{4}
\]
and the global tracking estimate
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
\le C_e e^{-\kappa s},\qquad s\ge s_0.
\tag{5}
\]
The L6 estimate is the form obtained from the homogeneous H1 stability estimate by the three-dimensional Sobolev inequality; it remains an upstream theorem hypothesis to audit.

Define
\[
a_R=\left(\frac{K}{4P}\log\frac R{R_*}\right)^{1/3},
\qquad C_0=C_e(4\pi/3)^{1/6}.
\tag{6}
\]

## 2. Uniform phase-set transfer at a radius-dependent onset

Hölder on \(A_R\), whose volume is at most \((4\pi/3)R^3\), gives
\[
\|U(s)-W(s)\|_{L^3(A_R)}
\le C_0R^{1/2}e^{-\kappa s}.
\tag{7}
\]
Set
\[
S_R=\max\left\{s_0,\,
\frac1\kappa\log\frac{2C_0R^{1/2}}{a_R}\right\}.
\tag{8}
\]
For \(s\ge S_R\), the right-hand side of (7) is at most \(a_R/2\). The DSS return map is orthogonal and preserves the centered annulus, so
\[
F_R=(E_R+P\mathbb Z)\cap[S_R,S_R+P]
\]
has measure at least \(\delta\). On \(F_R\),
\[
\|U(s)\|_{L^3(A_R)}\ge a_R/2.
\tag{9}
\]
The critical L3 norm is invariant under (4). With
\[
I_R=\left\{T(1-e^{-s}):s\in F_R\right\},
\]
we therefore have
\[
\|u(t)\|_3\ge a_R/2\quad(t\in I_R),
\qquad
|I_R|\ge T\delta e^{-(S_R+P)}.
\tag{10}
\]

For all sufficiently large \(R\), the logarithmic branch in (8) is active. Thus
\[
e^{-S_R}
=\left(\frac{a_R}{2C_0R^{1/2}}\right)^{1/\kappa}
\]
and
\[
|I_R|\ge
T\delta e^{-P}
\left(\frac{a_R}{2C_0}\right)^{1/\kappa}
R^{-1/(2\kappa)}.
\tag{11\}
\]

## 3. Choose the radius from the target norm level

For a prescribed large \(\lambda>0\), choose
\[
R_\lambda=R_*
\exp\left(\frac{32P}{K}\lambda^3\right).
\tag{12}
\]
Then (6) gives \(a_{R_\lambda}=2\lambda\), so (9) yields
\[
\|u(t)\|_3\ge\lambda\qquad(t\in I_{R_\lambda}).
\]
Substituting (12) into (11) gives
\[
\begin{aligned}
|I_{R_\lambda}|
&\ge T\delta e^{-P}
\left(\frac{\lambda}{C_0}\right)^{1/\kappa}
R_*^{-1/(2\kappa)}
\exp\left(-\frac{16P}{K\kappa}\lambda^3\right).
\end{aligned}
\tag{13}
\]
Define
\[
C_{\rm tail}
=T\delta e^{-P}C_0^{-1/\kappa}R_*^{-1/(2\kappa)},
\qquad
A_{\rm tail}=\frac{16P}{K\kappa}.
\tag{14}
\]
For every terminal interval \((T-\epsilon,T)\), the onset \(S_{R_\lambda}\) tends to infinity with \(\lambda\). Hence, for all sufficiently large \(\lambda\) (depending on \(\epsilon\)),
\[
\boxed{
\left|\left\{t\in(T-\epsilon,T):
\|u(t)\|_3>\lambda\right\}\right|
\ge
C_{\rm tail}\lambda^{1/\kappa}
e^{-A_{\rm tail}\lambda^3}.
}
\tag{15}
\]
To obtain the strict inequality in the level set, first apply (13) at \(\lambda+\eta\), which gives \(\|u(t)\|_3\ge\lambda+\eta>\lambda\), and then let \(\eta\downarrow0\). The right-hand side is continuous in \(\lambda\).

## 4. Exponential-Orlicz nonintegrability

Let \(X(t)=\|u(t)\|_3\) and \(J=(T-\epsilon,T)\). For \(\theta>0\), the layer-cake identity gives
\[
\int_J e^{\theta X(t)^3}\,dt
=|J|+\int_0^\infty
3\theta\lambda^2e^{\theta\lambda^3}
|\{t\in J:X(t)>\lambda\}|\,d\lambda.
\tag{16}
\]
Using (15), the tail of the integral is bounded below by
\[
3\theta C_{\rm tail}
\int_{\lambda_\epsilon}^\infty
\lambda^{2+1/\kappa}
e^{(\theta-A_{\rm tail})\lambda^3}\,d\lambda.
\tag{17}
\]
This diverges whenever \(\theta\ge A_{\rm tail}\), including the endpoint \(\theta=A_{\rm tail}\), because the remaining polynomial power \(2+1/\kappa\) is positive. Therefore
\[
\boxed{
\int_{T-\epsilon}^T
\exp\left(\theta\|u(t)\|_3^3\right)\,dt=\infty
\quad\text{for every }\theta\ge\frac{16P}{K\kappa}.
}
\tag{18}
\]

The polynomial factor \(\lambda^{1/\kappa}\) strengthens the distribution-tail estimate. At the Orlicz endpoint, the layer-cake factor \(\lambda^2\) already suffices for divergence; the new point is that the radius-dependent onset attains \(A_{\rm tail}\) exactly, rather than only approaching it through a strict radius-growth constraint.

## 5. Comparison with the integer-period estimate

The earlier radius choice \(R_n=R_*e^{\rho nP}\), \(0<\rho<2\kappa\), yields a per-period lower bound \(\|u\|_3^3\ge K\rho n/32\) on sets of measure at least \(T\delta e^{-(n+1)P}\). Summing those disjoint windows gives an exponential distribution lower bound and an Orlicz obstruction for every \(\theta\ge32P/(K\rho)\). Letting \(\rho\uparrow2\kappa\) yields every \(\theta>16P/(K\kappa)\), but not the endpoint by that argument alone.

The radius-dependent onset (8) retains the logarithmic correction in \(a_R\), produces the factor \(\lambda^{1/\kappa}\), and reaches the endpoint in (18).

## 6. Scope and limitations

- This is conditional on the profile tail lower bound (1), the phase-set estimate (2), relative-periodicity, and the global L6 tracking estimate (5).
- It does not construct the DSS profile, recover the missing numerical certificate, verify the external interval-arithmetic computation, or independently prove the stability theorem.
- It does not establish the unforced blow-up theorem without those upstream hypotheses.
- It does **not** imply divergence of any finite polynomial time moment \(\int\|u(t)\|_3^q\,dt\). An exponential lower tail is compatible with finite polynomial moments.
- For \(\theta<A_{\rm tail}\), this lower bound gives no conclusion about finiteness or divergence of the exponential moment.

**Classification:** conditional distribution-tail theorem and endpoint exponential-Orlicz obstruction; not an independent blow-up proof.
