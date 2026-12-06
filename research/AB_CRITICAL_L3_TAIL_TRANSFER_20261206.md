# Critical L3 tail transfer from strong DSS tracking

**Date:** 2026-12-06  
**Status:** conditional consequence of the paper's torus H1 tracking estimate and a nonzero profile tail.  
**Related:** AB_THEOREM_1_1_STRONG_H1_TRACKING_AUDIT_20261206.md.

## 1. Motivation

The Escauriaza–Seregin–Šverák endpoint criterion excludes a finite-time singularity when the relevant finite-energy solution remains bounded in L-infinity time with values in L3. The Alpöge–Buckmaster profile is bounded at the weak-L3 scale by its stated 1/r upper decay, but this alone does not determine whether its strong L3 norm is finite or infinite.

The paper's torus theorem supplies a local H1 tracking estimate. Combined with a sufficiently nonzero 1/r profile tail, that estimate transfers a growing critical L3 norm from the similarity profile to the actual torus solution.

## 2. Scaling and error estimate

Let \(\tau=T-t\), \(s=\log(T/\tau)\), and

\[
u_T^*(t,x)=\tau^{-1/2}W(s,x/\sqrt\tau).
\]

For every R with \(R\sqrt\tau<1/16\), exact scaling gives

\[
\|u_T^*(t)\|_{L^3(B_{R\sqrt\tau})}
=\|W(s)\|_{L^3(B_R)}.
\]

Theorem 1.1 gives

\[
\|u_{\rm per}(t)-u_T^*(t)\|_{H^1(B_{1/16})}
\le C\tau^{\kappa-1/4},\qquad \kappa>0.
\]

By the bounded-domain Sobolev embedding and Hölder,

\[
\begin{aligned}
\|u_{\rm per}-u_T^*\|_{L^3(B_{R\sqrt\tau})}
&\le |B_{R\sqrt\tau}|^{1/6}
\|u_{\rm per}-u_T^*\|_{L^6(B_{1/16})}\\
&\le C(R\sqrt\tau)^{1/2}\tau^{\kappa-1/4}\\
&\le C R^{1/2}\tau^\kappa.
\end{aligned}
\]

Choose \(R(\tau)=\tau^{-\alpha}\), with

\[
0<\alpha<\min\{1/2,2\kappa\}.
\]

Then the physical ball remains inside \(B_{1/16}\), while the error obeys

\[
\|u_{\rm per}-u_T^*\|_{L^3(B_{R(\tau)\sqrt\tau})}
\le C\tau^{\kappa-\alpha/2}\to0.
\]

Therefore

\[
\boxed{
\|u_{\rm per}(t)\|_{L^3(B_{\tau^{1/2-\alpha}})}
\ge
\|W(s)\|_{L^3(B_{\tau^{-\alpha}})}
-C\tau^{\kappa-\alpha/2}.
}
\]

## 3. Nonzero leading tail implies logarithmic L3 growth

Assume the stronger asymptotic statement

\[
W(s,r\omega)=r^{-1}a(s,\omega)+O(r^{-1-\delta}),
\qquad \delta>0,
\]

uniformly in s and \(\omega\), with a nonzero leading coefficient on a set of positive spherical measure. More precisely, assume there exist a measurable \(\Omega\subset S^2\) of positive measure, \(c_0>0\), and \(R_0\) such that

\[
|W(s,r\omega)|\ge c_0r^{-1}
\quad(r\ge R_0,\ \omega\in\Omega,\ \text{all }s).
\]

Then

\[
\int_{B_R}|W(s,y)|^3dy
\ge c\int_{R_0}^R r^{-1}dr
=c\log(R/R_0).
\]

Consequently,

\[
\|W(s)\|_{L^3(B_R)}
\ge c'(\log R)^{1/3}.
\]

With \(R=\tau^{-\alpha}\), the tracking estimate gives

\[
\boxed{
\|u_{\rm per}(t)\|_{L^3(B_{\tau^{1/2-\alpha}})}
\ge c''(\alpha\log(1/\tau))^{1/3}
-o(1).
}
\]

Thus a nonzero 1/r leading tail, together with the published strong H1 tracking rate, forces at least logarithmic-cube-root growth of the solution's critical L3 norm on a shrinking physical ball. This is consistent with the endpoint regularity obstruction: the constructed singular solution cannot remain uniformly bounded in L3.

## 4. What is and is not established

Established conditionally:
- the exact L3 scaling on similarity balls;
- the error-transfer estimate for every \(0<\alpha<\min(1/2,2\kappa)\);
- logarithmic-cube-root growth if a uniform nonzero 1/r leading coefficient exists.

Not established from the paper's displayed upper bound alone:
- existence of a nonzero leading coefficient a(s,omega);
- a uniform lower 1/r tail on a positive-measure angular set;
- the resulting explicit L3 growth rate for the actual candidate.

The paper's upper bound \(|W|\le C(1+|y|)^{-1}\) gives weak-L3 control but does not by itself give the lower tail assumed above. The certificate/profile audit must determine whether the leading tail is nonzero, vanishes, or has a more complicated asymptotic structure.

## 5. Next verification target

Extract or rigorously bound the leading angular tail coefficient from the candidate profile/certificate. If it is nonzero, this lemma gives a quantitative critical-norm consequence of Theorem 1.1. If it vanishes, determine the first nonzero asymptotic order and whether that order still produces L3 divergence.
