# Nonzero DSS leading-tail coefficient forces logarithmically divergent critical L3 mass

**Date:** 2026-12-06  
**Status:** conditional analytic lemma; exact algebraic regression checker passes. This is neither a profile construction nor a blow-up theorem.

## 1. Hypotheses

Let \(W(s,y)\) be a backward-similarity profile on \(\mathbb R^3\), smooth away from any explicitly permitted singular set. Write \(y=r\omega\), \(\omega\in S^2\). Suppose that on a measurable set of similarity phases \(E\) of positive measure there are constants \(a_0>0\), \(R_0>0\), and a leading angular coefficient \(a(s,\omega)\) such that

\[
\|a(s,\cdot)\|_{L^3(S^2)}\ge a_0,
\qquad s\in E,
\]

and the remainder obeys the uniform angular estimate

\[
\sup_{s\in E,\ r\ge R_0}
\|rW(s,r\cdot)-a(s,\cdot)\|_{L^3(S^2)}
\le \frac{a_0}{2}.
\]

This is a quantitative, phase-uniform version of the asymptotic expansion
\(W(s,r\omega)=r^{-1}a(s,\omega)+o_{L^3(S^2)}(r^{-1})\).
A pointwise-in-angle remainder is sufficient if it implies the displayed angular norm bound. If \(a\) is continuous in \(s\) and nonzero at one phase, a positive-measure phase interval with some positive \(a_0\) follows after shrinking the interval and choosing a uniform tail radius.

## 2. Annular lower bound

By the reverse triangle inequality in \(L^3(S^2)\),

\[
\|rW(s,r\cdot)\|_{L^3(S^2)}
\ge \|a(s,\cdot)\|_3
 -\|rW(s,r\cdot)-a(s,\cdot)\|_3
\ge \frac{a_0}{2}.
\]

Using polar coordinates, for every dyadic annulus
\(A_k=\{2^kR_0\le |y|\le 2^{k+1}R_0\}\),

\[
\begin{aligned}
\int_{A_k}|W(s,y)|^3\,dy
&=\int_{2^kR_0}^{2^{k+1}R_0}
  \|W(s,r\cdot)\|_{L^3(S^2)}^3r^2\,dr\\
&=\int_{2^kR_0}^{2^{k+1}R_0}
  \|rW(s,r\cdot)\|_{L^3(S^2)}^3\frac{dr}{r}\\
&\ge \frac{a_0^3}{8}\log 2
 > \frac{a_0^3}{12}.
\end{aligned}
\]

The last strict inequality follows from \(\log 2>2/3\). For example, convexity of \(x\mapsto1/x\) puts its graph above its tangent at \(x=3/2\); integrating that tangent over \([1,2]\) gives \(2/3\), strictly below \(\int_1^2 dx/x=\log2\).

Summing over disjoint annuli yields, for every integer \(N\ge1\),

\[
\int_{R_0\le|y|\le2^NR_0}|W(s,y)|^3\,dy
> \frac{N a_0^3}{12}.
\]

Consequently \(W(s,\cdot)\notin L^3(\mathbb R^3)\) for every \(s\in E\). The estimate is quantitative: each dyadic scale contributes a fixed positive amount to the cube of the critical norm.

## 3. Consequence for the ESS endpoint route

For the backward similarity transformation
\[
u(x,t)=(T-t)^{-1/2}
 W\!\left(-\log(T-t),\frac{x}{\sqrt{T-t}}\right),
\]
the critical norm is scale invariant whenever defined:
\[
\|u(t)\|_{L^3_x}
=\|W(-\log(T-t))\|_{L^3_y}.
\]

Thus, if the profile phase traverses \(E\) on a set of positive measure and the profile-to-solution representation holds, the resulting physical field cannot satisfy a finite \(L^\infty_tL^3_x\) bound near \(T\). In particular, the Escauriaza--Seregin--Šverák endpoint criterion cannot be invoked by asserting a uniform strong-\(L^3\) bound for such a profile.

For an exact discretely self-similar profile (including recurrence up to an orthogonal transformation), the strong-\(L^3\) norm is invariant under the recurrence. A positive-measure set of bad phases therefore recurs at arbitrarily late similarity times.

## 4. What this does and does not establish

- It strengthens a mere upper-tail integrability test by giving an explicit lower bound on every dyadic annulus from a nonzero leading coefficient.
- It identifies a concrete certificate-facing discriminator: prove the leading coefficient vanishes, or exhibit a nonzero coefficient and a uniform angular remainder estimate.
- It does **not** show that the Alpöge--Buckmaster profile has a nonzero \(r^{-1}\) coefficient.
- It does **not** infer non-integrability from an upper bound of order \(r^{-1}\); an upper envelope alone has no lower-bound content.
- It does **not** contradict the proposed blow-up theorem. Failure of the ESS hypothesis is compatible with singularity and is not itself evidence that singularity occurs.
- The phase-uniform remainder estimate, the profile representation, and all smooth-data/energy hypotheses remain separate obligations to verify from the actual paper and certificate.

## 5. Reproducibility

Run:

```sh
python3 -B -W error research/check_dss_nonzero_leading_tail_annular_l3.py
```

The checker uses exact rational arithmetic for the \(N a_0^3/12\) lower-bound coefficient and its linear accumulation. It does not numerically integrate the PDE, establish the angular remainder hypothesis, or verify any external certificate.
