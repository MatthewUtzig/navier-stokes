# Quantitative q=2 compressive-strain budget from DSS profile decay

**Status:** proved conditional estimate. This is a quantitative corollary of the finite-`q` relative-energy inequality merged in PR #1035. It does not establish profile existence, stability, or blow-up.

## 1. Hypotheses and notation

Let (W(s,y)) be a smooth divergence-free comparison profile on (mathbb R^3), and write
[
S_W=\tfrac12(\nabla W+\nabla W^T),\qquad
\sigma_-(s,y)=(-\lambda_{\min}(S_W(s,y)))_+.
]
Assume the uniform profile-decay estimate
[
|\nabla W(s,y)|\le C_1(1+|y|)^{-2}
\quad\text{for every }s,y.
]
Let (\nu>0). Use the sharp scalar Sobolev normalization
[
\|f\|_6\le C_S\|\nabla f\|_2,
\qquad C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\qquad C_S^6=\frac{16}{27\pi^4}.
]

## 2. Uniform (L^2) budget for negative strain

For every trace-free symmetric (3\times3) matrix (S),
[
(-\lambda_{\min}(S))_+^2\le\frac23|S|_F^2.
]
Indeed, if (\lambda_{\min}(S)=-a<0), the other two eigenvalues sum to (a), so their squared sum is at least (a^2/2), and hence (|S|_F^2\ge3a^2/2).

Since (|S_W|_F\le|\nabla W|_F),
[
\begin{aligned}
\|\sigma_-(s)\|_2^2
&\le\frac23\|\nabla W(s)\|_2^2\\
&\le\frac23\,4\pi C_1^2
\int_0^\infty\frac{r^2}{(1+r)^4}\,dr
=\frac{8\pi}{9}C_1^2.
\end{aligned}
]
Here the radial integral is exactly (1/3). Consequently,
[
\boxed{\|\sigma_-(s)\|_2^4\le\frac{64\pi^2}{81}C_1^4}
\]
uniformly in similarity time. Also,
[
\boxed{\|\sigma_-(s)\|_\infty\le C_1.}
]

## 3. Exact (q=2) Young coefficient

For a perturbation (v), set (Y=\|v\|_2^2) and (D=\|\nabla v\|_2^2). Sobolev interpolation gives
[
\|v\|_4^2\le\|v\|_2^{1/2}\|v\|_6^{3/2}
\le C_S^{3/2}Y^{1/4}D^{3/4}.
]
Therefore
[
\int\sigma_-|v|^2
\le C_S^{3/2}\|\sigma_-\|_2Y^{1/4}D^{3/4}.
]
Weighted Young with exponents (4/3) and (4), choosing the parameter to spend (\nu D/4), yields
[
C_S^{3/2}\|\sigma_-\|_2Y^{1/4}D^{3/4}
\le\frac\nu4D+
\frac{27}{4}C_S^6\nu^{-3}\|\sigma_-\|_2^4Y.
]
With the stated sharp Sobolev constant, the exact product coefficient is
[
\boxed{C_2^{\rm sharp}=\frac{27}{4}C_S^6=\frac4{\pi^4}.}
]

The additive coefficient used in the merged PR #1035 is a conservative upper bound under this normalization; the product above is the exact weighted-Young coefficient.

## 4. Explicit profile-specific growth budget

In the doubled relative-energy inequality, the (q=2) contribution is (2C_2^{\rm sharp}\nu^{-3}\|\sigma_-\|_2^4). Combining the preceding estimates gives
[
2C_2^{\rm sharp}\nu^{-3}\|\sigma_-\|_2^4
\le\frac{512}{81\pi^2}\,C_1^4\nu^{-3}.
]
Thus, if the remaining relative-energy coefficient is written as
[
a_2(s)=\frac12+2\Lambda_-(s)+2\epsilon(s)
+2C_2^{\rm sharp}\nu^{-3}\|\sigma_-(s)\|_2^4,
\qquad \Lambda_-(s)=\|\sigma_-(s)\|_\infty,
]
then
[
\boxed{
a_2(s)\le
\frac12+2C_1+2\epsilon(s)
+\frac{512}{81\pi^2}C_1^4\nu^{-3}.
}
]
For every (S>0),
[
\int_0^S a_2(s)\,ds
\le S\left(\frac12+2C_1+
\frac{512}{81\pi^2}C_1^4\nu^{-3}\right)
+2\int_0^S\epsilon(s)\,ds.
]

## 5. Research consequence and limitation

This turns the (q=2) compressive-strain part of the long-window shadowing criterion into an explicit function of the profile's decay constant (C_1), viscosity, and residual parameter. If the unforced DSS certificate supplies a usable (C_1), this bound can be evaluated without separately computing the full negative-strain field.

It does **not** by itself prove that the growth exponent is small enough to shadow the profile: the residual decay rate and the remaining terms must still be bounded, and the resulting inequality must be checked over the full similarity-time window.

## 6. Exact-rational regression

The companion checker verifies the rational factors (1/3), (8/9), (64/81), (27/4\cdot16/27=4), and (2\cdot4\cdot64/81=512/81). The factors of (\pi), (C_1), and (\nu) are retained symbolically in the derivation above.
