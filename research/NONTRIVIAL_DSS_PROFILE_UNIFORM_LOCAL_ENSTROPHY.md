# Nontrivial DSS profiles have a uniform local enstrophy floor

**Date:** 2026-12-05
**Status:** conditional lemma derived from the profile vorticity equation, relative periodicity, and compactness in \(L^2\).
**Purpose:** reduce the profile-to-blow-up lower-bound obligation to nontriviality at one similarity phase.

## 1. Hypotheses

Let \(W(s,y)\) be a smooth divergence-free solution of the unforced backward self-similar profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12 y\cdot\nabla W+\tfrac12 W+\nabla P=0,
\qquad \nabla\cdot W=0
\]
on \(\mathbb R\times\mathbb R^3\). Let
\[
\Omega=\nabla\times W,\qquad
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}).
\]
Assume:

1. \(W\) is relatively periodic in similarity time: for some \(P>0\) and orthogonal \(R\),
   \[
   W(s+P,y)=R\,W(s,R^{\mathsf T}y).
   \]
   (The usual DSS case is \(R=I\).)
2. \(\Omega\in C(\mathbb R;L^2(\mathbb R^3))\), and the enstrophy identity below is justified by the spatial decay.
3. \(S\) is bounded in \(L^\infty_y\), uniformly on each compact similarity-time interval.
4. \(W(s,\cdot)\in L^6(\mathbb R^3)\) for each \(s\), so a curl-free, divergence-free profile must vanish.

These are explicit hypotheses; if the candidate profile class supplies weaker decay or time regularity, the lemma must be adjusted rather than silently applied.

## 2. Enstrophy identity and forward non-extinction

The profile vorticity equation is
\[
\partial_s\Omega-\nu\Delta\Omega
+(W+\tfrac12y)\cdot\nabla\Omega
-(\Omega\cdot\nabla)W+\Omega=0.
\]
Pairing with \(\Omega\), integrating over \(\mathbb R^3\), and using incompressibility and decay gives
\[
\frac12 B'(s)+\nu A(s)-G(s)+\frac14B(s)=0,
\]
where
\[
B(s)=\|\Omega(s)\|_2^2,\quad
A(s)=\|\nabla\Omega(s)\|_2^2,\quad
G(s)=\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy.
\]
The coefficient \(1/4\) comes from combining the similarity drift
\(\frac12y\cdot\nabla\Omega\) with the \(+\Omega\) term.

Since
\[
|G(s)|\leq\|S(s)\|_\infty B(s),
\]
we obtain on any compact time interval
\[
B'(s)\leq
\left(2\|S(s)\|_\infty-\frac12\right)B(s).
\tag{1}
\]
If \(B(s_0)=0\), Gronwall applied forward from \(s_0\) gives
\(B(s)=0\) for every \(s\geq s_0\).

Relative periodicity preserves the global enstrophy:
\[
B(s+P)=B(s).
\]
For any \(s<s_0\), choose an integer \(n\) with \(s+nP\geq s_0\). Then
\[
B(s)=B(s+nP)=0.
\]
Thus \(B\equiv0\) on all similarity times.

It follows that \(\Omega\equiv0\). Since \(\nabla\cdot W=0\) as well,
\[
\Delta W=\nabla(\nabla\cdot W)-\nabla\times(\nabla\times W)=0.
\]
Each component of \(W(s,\cdot)\) is harmonic and belongs to \(L^6(\mathbb R^3)\); Liouville's theorem forces \(W\equiv0\).

Therefore a nonzero profile cannot have zero vorticity at even one similarity phase:
\[
W\not\equiv0\quad\Longrightarrow\quad B(s)>0
\quad\hbox{for every }s.
\tag{2}
\]

## 3. Uniform local enstrophy from compactness

By relative periodicity, \(B(s)\) is \(P\)-periodic. By continuity and (2),
\[
B_*:=\min_{s\in[0,P]}B(s)>0.
\]
The image
\[
\mathcal K=\{\Omega(s):0\leq s\leq P\}
\]
is compact in \(L^2(\mathbb R^3)\), because \(s\mapsto\Omega(s)\) is continuous on a compact interval.

Compact subsets of \(L^2(\mathbb R^3)\) are uniformly tight: for every \(\varepsilon>0\), there exists \(R<\infty\) such that
\[
\sup_{0\leq s\leq P}
\int_{|y|>R}|\Omega(s,y)|^2\,dy<\varepsilon.
\]
Choose \(\varepsilon=B_*/2\). Then
\[
\inf_{s\in\mathbb R}
\int_{B_R}|\Omega(s,y)|^2\,dy
\geq \frac{B_*}{2}.
\]
Since \(|\nabla\times W|^2\leq2|\nabla W|^2\) pointwise,
\[
\boxed{
\inf_{s\in\mathbb R}
\|\nabla W(s)\|_{L^2(B_R)}
\geq \frac{\sqrt{B_*}}{2}>0.
}
\tag{3}
\]
The radius \(R\) and positive constant in (3) are existential consequences of compactness. This argument does not by itself give a numerical value for either one.

## 4. Consequence for the self-similar blow-up profile

Set \(\tau=T-t\), \(s=-\log\tau\), \(y=x/\sqrt\tau\), and
\[
u^*(t,x)=\tau^{-1/2}W(s,y).
\]
Then
\[
\nabla_xu^*(t,x)=\tau^{-1}\nabla_yW(s,y),
\]
and a change of variables on \(B_{R\sqrt\tau}\) gives
\[
\begin{aligned}
\|\nabla u^*(t)\|_{L^2(B_{R\sqrt\tau})}
&=\tau^{-1}\tau^{3/4}
  \|\nabla W(s)\|_{L^2(B_R)}\\
&\geq \frac{\sqrt{B_*}}{2}\,(T-t)^{-1/4}.
\end{aligned}
\tag{4}
\]
Thus a nonzero relatively periodic profile in the stated class automatically has a fixed similarity ball carrying a uniform positive gradient norm. No separate phase-by-phase lower-bound certificate is needed for existence of such an \(R\) and \(c_*>0\).

If an exact smooth-data solution \(u\) is constructed with
\[
\|\nabla(u-u^*)(t)\|_{L^2(B_{R\sqrt{T-t}})}
\leq \theta c_*(T-t)^{-1/4},
\qquad 0\leq\theta<1,
\]
then the triangle inequality and (4) give
\[
\|\nabla u(t)\|_{L^2(B_{R\sqrt{T-t}})}
\geq(1-\theta)c_*(T-t)^{-1/4}\longrightarrow\infty.
\]
This isolates the exact stability estimate needed in the profile-to-blow-up step.

## 5. What this lemma saves, and what remains

It saves a separate quantitative search for a local gradient lower bound at every DSS phase, provided the profile satisfies the hypotheses above. A certificate proving only that the profile is nonzero (and the analytic construction proving the stated regularity, decay, and relative periodicity) is enough to obtain an existential uniform local lower bound.

It does **not**:
- prove existence of a nonzero profile;
- replace the finite numerical certificate or its interval verification;
- provide an explicit numerical \(R\) or \(c_*\);
- prove the smooth-data perturbation estimate;
- prove finite-time blow-up without the final stability argument.

The next verification task is to compare the exact profile regularity/decay assumptions in the paper and Lean declarations with the hypotheses above, especially continuity into \(L^2\), uniform \(L^\infty\) strain on one DSS period, and the \(L^6\) Liouville condition.

**Classification:** conditional non-extinction lemma, compactness-based local lower bound, and a profile-to-blow-up stability criterion. No new profile existence theorem.
