# No gain from mixing strain-energy and enstrophy measures

**Date:** 2026-12-05  
**Status:** exact conditional inequality; negative result narrowing the search for stronger DSS profile constraints.  
**Scope:** smooth, divergence-free, spatially decaying, similarity-time-periodic profiles for the unforced 3D Navier–Stokes similarity system. This is not a profile construction or a blow-up theorem.

## 1. Assumptions and notation

Let (S=(\nabla W+\nabla W^T)/2), (Omega=\nabla\times W), and (lambda=\lambda_{\max}(S)). Let an overbar denote averaging over a similarity-time period. Assume the averaged enstrophy balance
[
\overline{\int \Omega\cdot S\Omega}
=\nu A+\tfrac14 B,
\qquad A=\overline{\|\nabla\Omega\|_2^2}>0,
\quad B=\overline{\|\Omega\|_2^2}>0,
\tag{1}
]
the Betchov identity
[
\overline{\int \operatorname{tr}(S^3)}
=-\tfrac34\overline{\int \Omega\cdot S\Omega},
\tag{2}
]
and the divergence-free norm identity
[
\overline{\int |S|_F^2}=\tfrac12 B.
\tag{3}
]
All integrals are over space. Boundary terms in (2)–(3) are assumed justified by the profile decay class.

For every symmetric matrix (S), (Omega\cdot S\Omega\leq\lambda|\Omega|^2). Also, for trace-free symmetric (3\times3) matrices,
[
-\operatorname{tr}(S^3)\leq\lambda|S|_F^2.
\tag{4}
]

## 2. The two separate lower bounds

Combining (1) with the Rayleigh inequality gives
[
\overline{\int\lambda|\Omega|^2}
\geq \nu A+\tfrac14B.
\tag{5}
]
Combining (1)–(4) gives
[
\overline{\int\lambda|S|_F^2}
\geq \tfrac34(\nu A+\tfrac14B).
\tag{6}
]

The strain-energy mean bound (6), after division by (3), is
[
\mathbb E_{\mu_S}[\lambda]
\geq \tfrac38+\frac{3\nu A}{2B},
\qquad d\mu_S=\frac{2|S|_F^2}{PB}\,dy\,ds.
\tag{7}
]
The enstrophy-weighted mean from (5) is
[
\mathbb E_{\mu_\Omega}[\lambda]
\geq \tfrac14+\frac{\nu A}{B},
\qquad d\mu_\Omega=\frac{|\Omega|^2}{PB}\,dy\,ds.
\tag{8}
]

## 3. Mixture calculation

For any fixed (\alpha\geq0), define the mixed measure with unnormalized density
[
(|S|_F^2+\alpha|\Omega|^2)\,dy\,ds.
]
The denominator per period, divided by period length, is (B(\alpha+1/2)). Adding (5) and (\alpha) times (6) yields the rigorous lower bound
[
\boxed{
\mathbb E_{\mu_\alpha}[\lambda]
\geq
\frac{\alpha+3/4}{\alpha+1/2}
\left(\frac14+\frac{\nu A}{B}\right).
}
\tag{9}
]
The prefactor is strictly decreasing:
[
\frac{d}{d\alpha}
\frac{\alpha+3/4}{\alpha+1/2}
=-\frac{1}{4(\alpha+1/2)^2}<0.
\tag{10}
]
Consequently the best lower bound in this one-parameter family occurs at (\alpha=0), i.e. the pure strain-energy measure. Adding any positive enstrophy weight weakens, rather than improves, the guaranteed mixed-mean bound.

At (\alpha=0), (9) is exactly (7). As (\alpha\to\infty), it tends to (8).

## 4. Research consequence

This rules out a simple strategy: one cannot strengthen the strain-energy mean-strain lower bound merely by taking a positive linear mixture of the two already-known scalar inequalities (5) and (6). A genuinely stronger joint estimate would need additional information, for example a covariance constraint linking (\lambda\), ( |S|^2 ), and ( |\Omega|^2 ), a higher moment, or a pointwise geometric relation not contained in the two identities above.

The result is useful as a search filter: do not spend effort optimizing (\alpha\) in this mixture family. Prioritize a new cross-moment or spectral-alignment inequality instead.

## 5. Limitations

- The statement is conditional on the profile identities and their decay justifications.
- It gives no existence result and no contradiction for a general DSS profile.
- The two probability measures are different; (9) is a bound for the specified mixed measure, not an assertion that their expectations are interchangeable.
- No numerical profile or global strain cap is certified here.
- It does not prove finite-time blow-up.

