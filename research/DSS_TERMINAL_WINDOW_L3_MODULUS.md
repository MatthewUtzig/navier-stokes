# Quantitative terminal-window L3 blow-up modulus from a DSS inverse-radius tail

**Date:** 2026-12-05

**Status:** Conditional corollary of the local DSS L3 endpoint estimate. It strengthens essential unboundedness to a lower bound on a set occupying a fixed positive fraction of every sufficiently small terminal time window.

## 1. Hypotheses

Let \(T<\infty\), and define the backward similarity variables
\[
s=-\log(T-t),\qquad
v_u(s,y)=e^{-s/2}u(T-e^{-s},e^{-s/2}y).
\]
Assume a profile \(V(s,y)\) is discretely self-similar with period \(P>0\), up to an orthogonal spatial isometry. Assume that on a phase interval
\[
J=[s_*,s_*+\delta],\qquad \delta>0,
\]
there are \(r_0>0\), \(a_0>0\), and a measurable angular patch \(\Omega\subset S^2\) with \(|\Omega|>0\) such that
\[
|V(s,r\omega)|\ge \frac{a_0}{r}
\quad(s\in J,\ r\ge r_0,\ \omega\in\Omega).
\tag{1}
\]
The DSS isometry transports \(\Omega\) without changing its surface measure, so (1) recurs on every \(J_n=J+nP\).

Assume also that, for some \(m\in[3,\infty]\),
\[
\|v_u(s)-V(s)\|_{L^m(\mathbb R^3)}
\le C e^{-\kappa s},
\tag{2}
\]
where
\[
\kappa\ge \frac12\left(1-\frac3m\right)
\quad (3\le m<\infty),
\qquad
\kappa\ge\frac12\quad(m=\infty).
\tag{3}
\]
For \(m=6\), the threshold is \(\kappa\ge1/4\).

These are hypotheses, not conclusions about the Alpöge–Buckmaster certificate. In particular, the actual profile must be shown to have the inverse-radius tail and the actual solution-to-profile theorem must supply (2) at the rate (3).

## 2. Local critical-norm lower bound

Set \(L(s)=R_*e^{s/2}\) for a fixed \(R_*>0\). For sufficiently large \(s\),
\[
\begin{aligned}
\|V(s)\|_{L^3(B_{L(s)})}^3
&\ge a_0^3|\Omega|\int_{r_0}^{L(s)}\frac{dr}{r}\\
&=a_0^3|\Omega|\log\frac{L(s)}{r_0}\\
&\ge \frac{a_0^3|\Omega|}{4}s.
\end{aligned}
\]
Thus \(\|V(s)\|_{L^3(B_{L(s)})}\ge A s^{1/3}\) for \(A=(a_0^3|\Omega|/4)^{1/3}\).

By Hölder,
\[
\|v_u(s)-V(s)\|_{L^3(B_{L(s)})}
\le |B_{L(s)}|^{1/3-1/m}Ce^{-\kappa s}
\]
for finite \(m\), with the corresponding \(L^\infty\) estimate when \(m=\infty\). The exponent condition (3) makes this error uniformly bounded. Therefore there are constants \(A>0\), \(C_0<\infty\), and \(s_1\) such that
\[
\|u(T-e^{-s})\|_{L^3(B_{R_*})}
=\|v_u(s)\|_{L^3(B_{L(s)})}
\ge A s^{1/3}-C_0
\tag{4}
\]
for all sufficiently large \(s\) in the recurrent phase windows \(J_n\). The equality is the scale invariance of \(L^3\).

## 3. Terminal-window measure theorem

**Theorem.** Under the hypotheses above, there are constants \(c_*>0\), \(A>0\), \(C_0<\infty\), and \(\epsilon_0>0\) such that for every \(0<\epsilon<\epsilon_0\),
\[
\left|\left\{t\in(T-\epsilon,T):
\|u(t)\|_{L^3(B_{R_*})}
\ge A\big(\log(1/\epsilon)\big)^{1/3}-C_0
\right\}\right|
\ge c_*\epsilon,
\tag{5}
\]
where
\[
c_*=e^{-P}(1-e^{-\delta})>0.
\]

**Proof.** Write \(S=\log(1/\epsilon)\), and choose the first recurrent phase-window start
\[
s_n=s_*+nP\ge S.
\]
For \(S\ge s_*\), the ceiling construction gives
\[
S\le s_n<S+P.
\tag{6}
\]
The physical-time image of \(J_n=[s_n,s_n+\delta]\) is
\[
I_n=(T-e^{-s_n},\ T-e^{-(s_n+\delta)}).
\]
Since \(s_n\ge S\), \(I_n\subset(T-\epsilon,T)\). Its length is
\[
|I_n|=e^{-s_n}(1-e^{-\delta})
>e^{-(S+P)}(1-e^{-\delta})
=c_*\epsilon.
\]
For every \(s\in J_n\), (4) and \(s\ge S\) give the lower bound in (5). Thus the superlevel set contains \(I_n\), up to endpoints, and has measure at least \(c_*\epsilon\). \(\square\)

## 4. Consequences and interpretation

1. The local critical norm does not merely become unbounded along a sequence: in every terminal interval \((T-\epsilon,T)\), it exceeds a logarithmic lower bound on a set of times whose measure is at least a fixed fraction \(c_*\) of \(\epsilon\).
2. In particular,
   \[
   \operatorname*{ess\,sup}_{t\in(T-\epsilon,T)}
   \|u(t)\|_{L^3(B_{R_*})}
   \ge A(\log(1/\epsilon))^{1/3}-C_0.
   \]
   A solution smooth through \(T\) cannot satisfy this.
3. This is an endpoint obstruction, not by itself a construction of a solution or a proof that the required tail and transfer estimate hold.
4. The lower bound is on a time set of size comparable to \(\epsilon\); it does not imply divergence of every finite time integral of the \(L^3\) norm.

**Research value:** if a proposed DSS profile certificate establishes (1), and the solution-to-profile theorem establishes (2)–(3), this gives a quantitative, scale-invariant obstruction to smooth continuation that is stronger than a bare limsup statement.
