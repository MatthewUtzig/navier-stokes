# Parameterized DSS phase-set tradeoff and sharp balanced threshold

**Date:** 2026-12-05
**Parent:** `DSS_L3_QUANTITATIVE_VANISHING_ERROR_SHRINKING_ANNULI.md`
**Status:** exact consequence of the parent hypotheses; not a profile construction or blow-up theorem.

## 1. Parameterized phase-set estimate

Keep the parent hypotheses and notation:
\[
m_R(s)=\int_{R_*<|y|<R}|W(s,y)|^3\,dy,
\quad
\int_0^P m_R(s)\,ds\ge K\log(R/R_*),
\]
and
\[
0\le m_R(s)\le C_U\log(R/R_*).
\]
For any threshold fraction \(0<\theta<1\), define
\[
E_R^{(\theta)}=
\left\{s\in[0,P):
m_R(s)>\frac{\theta K}{P}\log(R/R_*)\right\}.
\]
Splitting the period integral over the complement and this set gives
\[
K\log(R/R_*)\le
\theta K\log(R/R_*)+
C_U|E_R^{(\theta)}|\log(R/R_*),
\]
hence
\[
\boxed{|E_R^{(\theta)}|\ge
\frac{(1-\theta)K}{C_U}.}
\tag{1}
\]
On this phase set,
\[
\boxed{\|W(s)\|_{L^3(A_R)}>
\left(\frac{\theta K}{P}\log(R/R_*)\right)^{1/3}.}
\tag{2}
\]
The fixed choice \(\theta=1/4\) in the parent note is one valid point on this exact tradeoff curve; it is not forced by the argument.

## 2. Balanced choice

The product of the guaranteed phase measure and the cube of the profile L3 lower bound is
\[
\frac{(1-\theta)K}{C_U}
\cdot
\frac{\theta K}{P}\log(R/R_*)
=
\frac{K^2}{P C_U}\theta(1-\theta)\log(R/R_*).
\]
Since \(\theta(1-\theta)\le1/4\), with equality only at \(\theta=1/2\), the balanced threshold maximizes this measure-amplitude product:
\[
\boxed{\theta=\frac12,\quad
|E_R^{(1/2)}|\ge\frac{K}{2C_U},\quad
\|W(s)\|_{L^3(A_R)}>
\left(\frac{K}{2P}\log(R/R_*)\right)^{1/3}.}
\tag{3}
\]
Compared with the parent threshold \(\theta=1/4\), the balanced choice retains two-thirds of the phase-measure guarantee and doubles the cube of the L3 threshold. It improves the invariant product by a factor of \(4/3\) relative to that particular choice.

## 3. Transfer to the physical solution

Use exactly the parent moving-radius choice
\[
\eta_n=\sup_{s\in[nP,(n+1)P]}\|U(s)-W(s)\|_6,
\quad
\epsilon_n=\max\{\eta_n,(n+1)^{-1}\},
\quad
R_n=R_*/\epsilon_n.
\]
For sufficiently large \(n\), finite-volume Hölder gives
\[
\|U(s)-W(s)\|_{L^3(A_{R_n})}
\le (4\pi/3)^{1/6}R_*^{1/2}\epsilon_n^{1/2}\to0.
\]
Thus for each fixed \(0<\theta<1\), eventually the tracking error is at most half the profile lower bound, and
\[
\|U(s)\|_{L^3(A_{R_n})}
\ge\frac12
\left(\frac{\theta K}{P}\log\frac1{\epsilon_n}\right)^{1/3}
\]
on a set of similarity times of measure at least \((1-\theta)K/C_U\) in every sufficiently late period. The physical annuli still shrink to the singular point because \(R_n\le R_*(n+1)\).

The choice \(\theta=1/2\) is therefore a simple balanced default. If an application values phase measure and amplitude differently, any fixed \(\theta\in(0,1)\) remains valid.

## 4. Scope

This is a sharp optimization of constants within the elementary phase-set splitting argument, not a new PDE estimate. It does not strengthen the required profile-tail lower bound, Type-I envelope, DSS symmetry, or global L6 tracking assumptions. No actual DSS profile or Navier–Stokes blow-up solution is produced.
