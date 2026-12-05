# Endpoint-optimal physical critical-L3 growth from DSS profile tracking

**Status:** conditional quantitative corollary; not an independent blow-up construction.

**Dependencies:** \`DSS_PROFILE_TO_PHYSICAL_L3_GROWTH_RATE.md\` and \`DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md\`.

## Hypotheses

Let \(P,K,R_*,C_W,C_e,\kappa>0\). Assume a profile \(W(s,y)\) and a localized solution in similarity variables \(U(s,y)\) satisfy:

1. Relative discrete self-similarity:
   \[
   W(s+P,y)=QW(s,Q^{-1}y)
   \]
   for a fixed orthogonal map \(Q\).
2. A period-averaged critical-tail lower bound, for every \(R\ge R_*\):
   \[
   \int_0^P\int_{R_*<|y|<R}|W(s,y)|^3\,dy\,ds
   \ge K\log(R/R_*).
   \]
3. A uniform tail envelope \(|W(s,y)|\le C_W/|y|\) for \(|y|\ge R_*\).
4. Profile-to-solution stability \(\|U(s)-W(s)\|_{L^6(\mathbb R^3)}\le C_e e^{-\kappa s}\) for all sufficiently large \(s\).

Use \(t=1-e^{-s}\), \(\tau=e^{-s}\), and
\[
u(t,x)=\tau^{-1/2}U\left(s,\frac{x}{\sqrt\tau}\right).
\]
The physical \(L^3\) norm is invariant under this similarity scaling.

## Endpoint radii with polynomial slack

Fix
\[
R_n=R_*\frac{e^{2\kappa nP}}{n^2},
\qquad
\ell_n=\log(R_n/R_*)=2\kappa nP-2\log n.
\]
For all sufficiently large \(n\), \(R_n>R_*\), \(\ell_n>0\), and
\[
\frac{\ell_n}{Pn}=2\kappa-\frac{2\log n}{Pn}\longrightarrow 2\kappa.
\]
Let \(A_n=\{R_*<|y|<R_n\}\) and
\[
f_n(s)^3=\int_{A_n}|W(s,y)|^3\,dy.
\]
The envelope gives the phasewise cap
\[
f_n(s)^3\le 4\pi C_W^3\ell_n.
\]

## Phase-set tradeoff

For any \(0<\theta<1\), define
\[
E_{n,\theta}
=\left\{s\in[0,P]:
f_n(s)^3>\theta\frac{K}{P}\ell_n\right\}.
\]
The period-average lower bound and the pointwise envelope imply
\[
K\ell_n
\le\int_0^P f_n(s)^3\,ds
\le\theta K\ell_n+
4\pi C_W^3\ell_n|E_{n,\theta}|.
\]
Consequently,
\[
|E_{n,\theta}|\ge
\delta_\theta:=
\frac{(1-\theta)K}{4\pi C_W^3}>0,
\tag{1}
\]
uniformly in \(n\). On this set,
\[
\|W(s)\|_{L^3(A_n)}>
\left(\theta K\frac{\ell_n}{P}\right)^{1/3}.
\tag{2}
\]
The annulus is rotation invariant, so relative DSS transports the same lower bound to \(s+nP\).

## Stability error at the endpoint radius

Hölder and the \(L^6\) stability estimate give, uniformly for \(s\in E_{n,\theta}\),
\[
\begin{aligned}
\|U(s+nP)-W(s+nP)\|_{L^3(A_n)}
&\le |A_n|^{1/6}C_e e^{-\kappa(s+nP)}\\
&\le C_e\left(\frac{4\pi}{3}\right)^{1/6}
R_n^{1/2}e^{-\kappa nP}\\
&=\frac{C_*}{n},
\end{aligned}
\]
where \(C_*=C_e(4\pi/3)^{1/6}R_*^{1/2}\). Therefore
\[
\|u(t(s+nP))\|_{L^3(\sqrt{e^{-(s+nP)}}A_n)}
\ge
\left(\theta K\frac{\ell_n}{P}\right)^{1/3}
-\frac{C_*}{n}.
\tag{3}
\]
The physical annulus in (3) may depend on \(n\) and \(s\); the global \(L^3\) norm dominates its local norm.

## Asymptotically optimal coefficient

For fixed \(\theta\), divide (3) by \((2\kappa K n)^{1/3}\). Since
\[
\frac{\ell_n}{2\kappa Pn}\to1,
\qquad
\frac{C_*/n}{(2\kappa K n)^{1/3}}\to0,
\]
we obtain
\[
\liminf_{n\to\infty}
\frac{
\operatorname*{ess\,sup}_{s\in[nP,(n+1)P]}
\|u(1-e^{-s})\|_{L^3(\mathbb R^3)}
}{
(2\kappa K n)^{1/3}
}
\ge\theta^{1/3}.
\]
Letting \(\theta\uparrow1\) yields the endpoint coefficient
\[
\boxed{
\liminf_{n\to\infty}
\frac{
\operatorname*{ess\,sup}_{s\in[nP,(n+1)P]}
\|u(1-e^{-s})\|_3
}{
(2\kappa K n)^{1/3}
}
\ge1.}
\tag{4}
\]

More explicitly, for every \(0<\eta<1\), choose
\[
\theta=\left(\frac{1+\eta}{2}\right)^3.
\]
Then \(\theta^{1/3}=(1+\eta)/2>\eta\), and (3) implies, for all sufficiently large \(n\), that the physical \(L^3\) norm is at least \(\eta(2\kappa K n)^{1/3}\) on a similarity-time set of measure at least \(\delta_\theta\). Its physical-time measure is at least \(\delta_\theta e^{-(n+1)P}\).

## Interpretation and limitations

- The fixed-growth-rate choice \(R_n=R_*e^{a nP}\), \(a<2\kappa\), gives coefficient \(a\). The polynomially slack choice \(R_n=R_*e^{2\kappa nP}/n^2\) reaches the limiting coefficient \(2\kappa\), while the stability error falls as \(n^{-1}\).
- The coefficient \(1\) in (4) is endpoint-optimal for this mean-lower-bound plus uniform-envelope argument. As \(\eta\uparrow1\), the guaranteed phase-set measure tends to zero; no uniform positive measure at the endpoint coefficient is claimed.
- This is a conditional transfer theorem. It does not establish the profile tail lower bound, the missing numerical certificate, the stability estimate, or a new Navier–Stokes solution. It does not independently prove blow-up.
