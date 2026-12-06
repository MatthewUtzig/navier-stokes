# Sharp periodic-phase tail bound from a Hölder modulus

**Status:** proved Hilbert-space lemma; conditional DSS application; not a Navier–Stokes blow-up result.

## Theorem

Let $H$ be a Hilbert space and let $Q_R:H\to H$ be orthogonal projections (the same proof works for contractions). Let $G:\mathbb R/P\mathbb Z\to H$ be periodic and satisfy
\[
\sup_s\|G(s)\|_H\le M,\qquad
\|G(s)-G(t)\|_H\le L\,d_P(s,t)^\alpha,
\quad 0<\alpha\le1,
\]
where $d_P$ is geodesic distance on the circle of circumference $P$. Define
\[
F_R(s)=\|Q_RG(s)\|_H^2,\quad
E_R=\int_0^P F_R(s)\,ds,\quad
A_R=\max_s F_R(s).
\]
Then
\[
\boxed{E_R\ge A_R\min\left\{\frac P2,
\left(\frac{A_R}{4ML}\right)^{1/\alpha}\right\}.}
\tag{1}
\]
Consequently, writing $h_*=4ML(P/2)^\alpha$:
- if $A_R\le h_*$, then
\[
A_R\le\left(E_R(4ML)^{1/\alpha}\right)^{\alpha/(\alpha+1)};
\tag{2}
\]
- if $A_R\ge h_*$, then
\[
A_R\le\frac{2E_R}{P}.
\tag{3}
\]
In particular, $E_R\to0$ implies $\max_s\|Q_RG(s)\|_H^2\to0$.

## Proof

The contraction property and the polarization identity give
\[
|F_R(s)-F_R(t)|
\le(\|Q_RG(s)\|+\|Q_RG(t)\|)
\|Q_R(G(s)-G(t))\|
\le2MLd_P(s,t)^\alpha.
\]
Choose $s_R$ with $F_R(s_R)=A_R$ and put
\[
\delta_R=\min\{P/2,(A_R/(4ML))^{1/\alpha}\}.
\]
For every point in the geodesic ball $B_{d_P}(s_R,\delta_R)$, the modulus estimate gives $F_R\ge A_R/2$. Since $\delta_R\le P/2$, this ball has circle measure $2\delta_R$ (the full circle when $\delta_R=P/2$). Therefore
\[
E_R\ge(A_R/2)(2\delta_R)=A_R\delta_R,
\]
which is (1). The two cases in (2) and (3) follow by substituting the corresponding branch of the minimum and rearranging.

## Sharpness of the geometric factor

The factor of two relative to the interval estimate is forced by periodicity: on a circle, a geodesic ball of radius $\delta\le P/2$ has measure $2\delta$, including when the maximum occurs at the identified endpoint. The conclusion is not valid with this stronger constant for a merely defined-on-an-interval field lacking the periodic endpoint identification and circular Hölder control.

## DSS application boundary

A DSS application must establish the stated Hölder modulus for the *same* projected field $Q_RG$ on the similarity-time circle, with $M,L$ independent of $R$ and of the late similarity period. Velocity control does not automatically provide vorticity or strain control. Weak local $L^2$ continuity is insufficient. The integrated tail $E_R$ must vanish for this same projection family.

This lemma supplies only a quantitative functional-analytic implication. It does not establish the required PDE modulus, a candidate profile, a physical Navier–Stokes solution, or finite-time blowup.
