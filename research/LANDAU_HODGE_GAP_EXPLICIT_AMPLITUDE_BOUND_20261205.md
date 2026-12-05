# Explicit amplitude-dependent Hodge gap for Landau tails

**Date:** 2026-12-05  
**Status:** exact corollary for the Landau family; DSS use remains conditional on differentiated far-field convergence and stationary classification.

Let (x=a^{-1}\in(0,1)). From the Landau series,
[
I_L=\sum_{n\ge1}\ell_nx^{2n},\qquad
I_M-\frac43I_L=\sum_{n\ge2}d_nx^{2n},
]
where
[
\ell_n=\frac{16}{2n+1}+\frac{32}{3},\qquad
d_n=\frac{256}{45}\frac{(n-1)(9n+7)}{2n+1}.
]
A direct rational simplification gives, for every (n\ge2),
[
d_n-\frac{16}{9}\ell_{n-1}
=\frac{256(n-2)(54n^2+29n-8)}
{135(2n-1)(2n+1)}\ge0.
]
Therefore
[
I_M-\frac43I_L
\ge\frac{16}{9}x^2 I_L,
\qquad
\frac{I_M}{I_L}\ge\frac43+\frac{16}{9}x^2.
\tag{1}
]
The inequality is strict for every finite (a>1), because the coefficient comparison is strict for (n\ge3).

Also, (\ell_n\le16), so
[
I_L\le16\sum_{n\ge1}x^{2n}
=\frac{16x^2}{1-x^2}.
]
Rearranging yields
[
x^2\ge\frac{I_L}{16+I_L}.
]
Combining with (1) gives the explicit amplitude-dependent estimate
[
\boxed{
\frac{M_a}{L_a}
\ge\frac43+
\frac{16}{9}\frac{I_L(a)}{16+I_L(a)}.
}
\tag{2}
]
Here (L_a=2\pi I_L(a)) and (M_a=2\pi I_M(a)) for viscosity one. For viscosity (\nu), both masses scale by (\nu^2). If (\mathcal L=L_a/(2\pi\nu^2)), the same bound reads
[
\frac{M_a}{L_a}
\ge\frac43+
\frac{16}{9}\frac{\mathcal L}{16+\mathcal L}.
]
For a stationary coefficient over DSS period (P), replace (L_a) and (M_a) by (P L_a) and (P M_a); the ratio is unchanged.

This gives a concrete positive Hodge gap in terms of the Landau-tail kinetic amplitude, not merely a nonquantitative compactness gap. The lower bound tends to (4/3) as the amplitude tends to zero, consistent with the sharp asymptotic expansion.

**Scope:** the estimate is exact for the Landau family. It applies to a DSS far-field coefficient only after proving that the coefficient is stationary, smooth on (S^2), and belongs to the classified homogeneous stationary solution class. It does not establish those properties for any proposed blow-up profile.
