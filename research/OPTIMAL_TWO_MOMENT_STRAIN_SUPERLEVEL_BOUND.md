# Optimal two-moment lower bound for a strain superlevel set

**Date:** 2026-12-05
**Status:** sharp abstract moment theorem; application to Navier–Stokes profiles is conditional on certified profile moments.
**Motivation:** determine whether the support-cap and Cantelli bounds from the spectral-alignment analysis can be improved using only the same mean, second-moment, and support information.

## 1. Abstract moment problem

Let \(X\) be a random variable on a probability space with
\[
0\leq X\leq M,\qquad \mathbb E X=\kappa,\qquad
\mathbb E X^2\leq Q,
\]
where \(0\leq c<\kappa\leq M\) and \(Q\geq\kappa^2\). Write
\[
p=\mathbb P(X>c),\qquad a=\kappa-c>0.
\]
Then
\[
\boxed{
p\geq p_*:=
\max\left\{
\frac{\kappa-c}{M-c},
\frac{(\kappa-c)^2}{Q-2c\kappa+c^2}
\right\}.
}
\tag{1}
\]
The second denominator is positive because
\[
Q-2c\kappa+c^2
=(Q-\kappa^2)+(\kappa-c)^2>0.
\]
If no finite support cap \(M\) is available, the second term alone remains valid and is optimal among nonnegative random variables with the stated first and second moments.

## 2. Proof of the moment lower bound

The support estimate is immediate:
\[
\kappa=\mathbb E X
\leq c(1-p)+Mp
=c+(M-c)p.
\]
Hence \(p\geq a/(M-c)\).

For the second-moment estimate, the case \(p=1\) is immediate because the right-hand side of the second term is at most one. Suppose \(0<p<1\), and set
\[
m_0=\mathbb E[X\mathbf1_{\{X\leq c\}}],
\qquad
m_1=\mathbb E[X\mathbf1_{\{X>c\}}]=\kappa-m_0.
\]
The threshold condition gives \(0\leq m_0\leq c(1-p)\). Cauchy–Schwarz on the two sets gives
\[
\mathbb E X^2
\geq\frac{m_0^2}{1-p}+\frac{(\kappa-m_0)^2}{p}.
\]
As a function of \(m_0\), the right side is convex and has its unconstrained minimum at \(m_0=\kappa(1-p)\), which is strictly larger than \(c(1-p)\). It is therefore decreasing throughout the admissible interval and is minimized at \(m_0=c(1-p)\). Consequently,
\[
\begin{aligned}
Q&\geq c^2(1-p)+\frac{(\kappa-c(1-p))^2}{p}\\
 &=c^2+2c(\kappa-c)+\frac{(\kappa-c)^2}{p}\\
 &=2c\kappa-c^2+\frac{a^2}{p}.
\end{aligned}
\]
Rearranging proves the second term of (1). This is the Cantelli bound written in threshold-adapted form.

## 3. Sharpness: an extremizing two-point law

The maximum in (1) is not merely a convenient combination of two estimates. It is the exact infimum over all probability laws satisfying the displayed constraints.

Set
\[
p_*=\max\left\{\frac{a}{M-c},
\frac{a^2}{Q-2c\kappa+c^2}\right\},
\qquad
x_*=c+\frac{a}{p_*}.
\]
Both terms defining \(p_*\) lie in \((0,1]\), so \(0<p_*\leq1\). Since \(p_*\geq a/(M-c)\), one has \(c<x_*\leq M\). Consider the two-point law
\[
\mathbb P(X=c)=1-p_*,
\qquad
\mathbb P(X=x_*)=p_*.
\]
Its mean is exactly
\[
(1-p_*)c+p_*x_*=c+a=\kappa,
\]
and its second moment is
\[
\begin{aligned}
\mathbb E X^2
&=(1-p_*)c^2+p_*\left(c+\frac{a}{p_*}\right)^2\\
&=2c\kappa-c^2+\frac{a^2}{p_*}\\
&\leq Q,
\end{aligned}
\]
by the definition of \(p_*\). Its superlevel probability is exactly
\(\mathbb P(X>c)=p_*\). Thus (1) is sharp for the abstract moment class.

The active constraint has a simple interpretation:

- If the support term dominates, \(x_*=M\); the support cap is saturated and the second-moment budget may be slack.
- If the second-moment term dominates, the second moment is saturated and \(x_*<M\) unless the two bounds tie.
- If the bounds tie, both constraints are saturated.
- If \(Q=\kappa^2\), then \(p_*=1\) and \(X=\kappa\) almost surely.

The extremizer is an abstract probability law. It need not be realizable as the strain distribution of a smooth Navier–Stokes profile. The theorem says that no stronger lower bound follows from only these three pieces of information; PDE structure may provide additional constraints.

## 4. Application to the self-similar profile measure

For a smooth decaying similarity-periodic unforced profile, use
\[
d\mu=\mathcal B^{-1}|\Omega|^2\,dy\,ds,
\qquad X=\lambda_{\max}(S).
\]
The alignment-defect identity gives
\[
\kappa=\mathbb E_\mu X
=\frac{\nu\mathcal A+\mathcal B/4+\mathcal D}{\mathcal B}.
\]
The spectral-alignment lemma supplies a conditional second-moment upper bound
\[
\mathbb E_\mu X^2\leq\widehat Q,
\]
where one may use the cap-free local-eigenvalue enclosure
\[
\widehat Q=\frac{\mathcal C+\mathcal E}{\mathcal B},
\]
or the cap-based enclosure
\[
\widehat Q=\frac{\mathcal C+2M\mathcal D}{\mathcal B}.
\]
If a global cap \(X\leq M\) is certified, the sharp profile-measure consequence is
\[
\boxed{
\mu(\lambda_{\max}(S)>c)
\geq
\max\left\{
\frac{\kappa-c}{M-c},
\frac{(\kappa-c)^2}{\widehat Q-2c\kappa+c^2}
\right\}.
}
\tag{2}
\]
Without a certified global cap, the second term remains valid by itself.

The same abstract theorem applies to the enstrophy measures reweighted by a nonnegative time weight \(w(B(s))\) from the existing time-weighted enstrophy identities, provided the weighted measure is normalized to a probability measure and its mean and second moment are rigorously enclosed.

## 5. Research consequence

The combined support/Cantelli bound is already optimal given only \((\kappa,\widehat Q,M)\). Repeated algebraic rearrangements of those same three numbers cannot produce a stronger universal tail-mass estimate.

To improve (2), the research must add genuinely new information, for example:
1. a third or higher moment of \(\lambda_{\max}(S)\);
2. a joint moment involving \(\lambda_3\) and the alignment defect;
3. a time-local or enstrophy-reweighted constraint that is not determined by the same global moments;
4. a PDE estimate or validated profile certificate restricting the admissible strain distributions.

This is useful as a stopping rule: it identifies exactly when the moment-only route is exhausted and where new Navier–Stokes structure must enter.

**Classification:** sharp abstract probability/moment theorem and conditional profile diagnostic. It does not construct a profile, verify the Alpöge–Buckmaster certificate, or prove finite-time blow-up.
