# Finite-dimensional Woodbury certification for the DSS monodromy spectrum

**Date:** 2026-12-06  
**Status:** rigorous operator-theoretic reduction conditional on a validated finite-rank approximation; not a profile or blow-up proof.

## 1. Purpose

The monodromy decomposition is
\[
\mathcal M=\mathcal F+\mathcal C,\qquad
\|\mathcal F\|_{X\to X}\leq q:=\lambda^{1/4}<1,
\]
with compact correction \(\mathcal C\). The finite-rank approximation results developed in the preceding DSS monodromy notes provide \(G_N\) of rank at most \(N\) and a certified target error
\[
\|\mathcal C-G_N\|_{X\to X}\leq\delta_N.
\]
This note reduces exterior spectral verification to an \(N\times N\) matrix and gives explicit error bounds for evaluating the free resolvent.

## 2. Finite-rank factorization and Woodbury formula

Factor the finite-rank operator as
\[
G_N=UV^*,
\]
where \(U,V:\mathbb C^N\to X\). For \(|z|>q\), the free resolvent exists:
\[
R_F(z)=(zI-\mathcal F)^{-1}
=\sum_{k=0}^{\infty}z^{-k-1}\mathcal F^k,
\qquad
\|R_F(z)\|\leq\frac{1}{|z|-q}.
\]
Define the finite-dimensional matrix
\[
Q_N(z)=I_N-V^*R_F(z)U.
\]
Then
\[
\boxed{
zI-\mathcal F-G_N\text{ is invertible}
\quad\Longleftrightarrow\quad
Q_N(z)\text{ is invertible}.
}
\tag{1}
\]
Whenever it is invertible, the Woodbury identity gives
\[
\boxed{
(zI-\mathcal F-G_N)^{-1}
=R_F+R_FUQ_N(z)^{-1}V^*R_F.
}
\tag{2}
\]
Thus the candidate eigenvalues of \(\mathcal F+G_N\) in \(|z|>q\) are exactly the zeros of \(\det Q_N(z)\), with algebraic multiplicity.

For any \(z\) with \(|z|>q\), set \(r(z)=(|z|-q)^{-1}\). Equation (2) yields
\[
\|(zI-\mathcal F-G_N)^{-1}\|
\leq r(z)+r(z)^2\|U\|\|Q_N(z)^{-1}\|\|V\|.
\tag{3}
\]

## 3. Validated Neumann truncation of the free resolvent

For an integer \(m\geq0\), define
\[
R_{F,m}(z)=\sum_{k=0}^{m}z^{-k-1}\mathcal F^k.
\]
The remainder is bounded geometrically:
\[
\boxed{
\|R_F(z)-R_{F,m}(z)\|
\leq
\eta_m(z):=
\frac{q^{m+1}}{|z|^{m+2}(1-q/|z|)}.
}
\tag{4}
\]
This follows by summing the norm-convergent tail of the Neumann series. The bound is uniform on a contour \(\Gamma\) with \(\inf_{z\in\Gamma}|z|=\Theta>q\), by replacing \(|z|\) with \(\Theta\).

Define the computable finite matrix
\[
Q_{N,m}(z)=I_N-V^*R_{F,m}(z)U.
\]
Then
\[
\|Q_N(z)-Q_{N,m}(z)\|
\leq \|V\|\|U\|\eta_m(z)=:\epsilon_{N,m}(z).
\tag{5}
\]
If a validated matrix inverse for \(Q_{N,m}(z)\) is available and
\[
\|Q_{N,m}(z)^{-1}\|\epsilon_{N,m}(z)<1,
\tag{6}
\]
then \(Q_N(z)\) is invertible and
\[
\boxed{
\|Q_N(z)^{-1}\|
\leq
\frac{\|Q_{N,m}(z)^{-1}\|}
{1-\|Q_{N,m}(z)^{-1}\|\epsilon_{N,m}(z)}.
}
\tag{7}
\]
This separates the infinite-dimensional free-resolvent tail from the finite-dimensional interval-matrix calculation.

## 4. Transfer from the finite-rank model to the true monodromy

Let \(E_N=\mathcal C-G_N\), so \(\|E_N\|\leq\delta_N\). If \(zI-\mathcal F-G_N\) is invertible and
\[
\boxed{
\delta_N\,
\|(zI-\mathcal F-G_N)^{-1}\|<1,
}
\tag{8}
\]
then \(zI-\mathcal M\) is invertible by the Neumann perturbation lemma. Moreover,
\[
\|(zI-\mathcal M)^{-1}\|
\leq
\frac{\|(zI-\mathcal F-G_N)^{-1}\|}
{1-\delta_N\|(zI-\mathcal F-G_N)^{-1}\|}.
\tag{9}
\]

If (8) holds uniformly on a closed contour \(\Gamma\), the homotopy
\[
\mathcal M_s=\mathcal F+G_N+sE_N,\qquad 0\leq s\leq1,
\]
has no spectrum on \(\Gamma\). The Riesz projection ranks inside \(\Gamma\) are therefore equal for \(\mathcal F+G_N\) and \(\mathcal M\). For contours and enclosed regions lying wholly in \(|z|>q\), the eigenvalue count of the finite-rank model is the winding number of \(\det Q_N(z)\) around zero.

Combining (3), (7), and (8) gives a fully finite-dimensional sufficient test:
1. Enclose \(Q_{N,m}(z)\) and its inverse with interval arithmetic.
2. Verify (6), giving an enclosure for \(Q_N(z)^{-1}\).
3. Use (3) to bound the resolvent of \(\mathcal F+G_N\).
4. Verify (8) using the finite-rank approximation error \(\delta_N\).
5. Use a validated winding-number computation to count eigenvalues and transfer that count to \(\mathcal M\).

## 5. Practical implications

- The free operator is the explicit composition of heat evolution, dilation and rotation; its norm bound \(q\) gives a uniform geometric resolvent tail.
- The finite-rank factors \(U,V\) can be obtained from a validated singular-value decomposition of \(G_N\).
- Matrix entries \(V^*\mathcal F^kU\), the finite matrix inverse, and the winding number must all be enclosed with outward-rounded interval arithmetic.
- The \(N^{-1/8}\) monodromy approximation estimate supplies \(\delta_N\) once its profile-dependent constants are certified.
- This method can certify an exterior Floquet eigenvalue count without discretizing the entire infinite-dimensional monodromy operator.

## 6. Limits and outstanding obligations

- The result is an operator-theoretic certification framework, not evidence that the required profile exists.
- The profile certificate and validated construction of \(G_N\) remain unavailable.
- A numerical approximation to \(G_N\) is not sufficient: its factorization, matrix entries, resolvent bounds and approximation residual must all have rigorous enclosures.
- The contour must lie in the resolvent domain of the free operator, and the region used for the argument principle must remain in \(|z|>q\).
- No eigenvalue, unstable dimension or blow-up conclusion is asserted here.

## References

Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, version 20 November 2026, monodromy decomposition and essential spectral radius argument.

DSS monodromy effective compactness note merged in MatthewUtzig/navier-stokes PR #882, and the follow-up smooth-coefficient cutoff estimate.

**Research classification:** rigorous finite-rank resolvent reduction; conditional on a validated operator approximation; no profile certificate and no complete blow-up proof.
