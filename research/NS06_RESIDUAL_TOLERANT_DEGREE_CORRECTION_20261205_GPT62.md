# Residual-tolerant degree correction for finite-codimensional stable slices

**Classification:** R1, conditional topological lemma. This strengthens the finite-dimensional correction argument associated with NS-06; it does not establish the Navier–Stokes obstruction-map hypotheses.

## Setup

Let \(K\) be a normed space and \(E\) a finite-dimensional real Hilbert space. Let \(F:U_K\times U_E\to E\) be continuous, with \(F(0,0)=0\). Fix \(k\in U_K\), write \(\kappa=\|k\|\), and suppose that for \(\|\eta\|<\delta\),
\[
\langle F(k,\eta),\eta\rangle
\ge a\|\eta\|^2-b\kappa\|\eta\|-\varepsilon_k,
\]
where \(a>0\), \(b\ge0\), and \(\varepsilon_k\ge0\).

Define the nonnegative boundary threshold
\[
r_*(k)=
\frac{b\kappa+\sqrt{b^2\kappa^2+4a\varepsilon_k}}{2a}.
\]

## Lemma

If \(r_*(k)<\delta\) and the closed \(E\)-ball of radius \(\delta\) lies in \(U_E\), then there exists \(\eta_k\in E\) such that
\[
F(k,\eta_k)=0,\qquad \|\eta_k\|\le r_*(k).
\]

## Proof

For any \(r\) with \(r_*(k)<r<\delta\), set
\[
m(r)=ar^2-b\kappa r-\varepsilon_k>0.
\]
On the sphere \(\|\eta\|=r\), consider the straight homotopy
\[
H_\theta(\eta)=(1-\theta)\eta+\theta F(k,\eta),
\qquad 0\le\theta\le1.
\]
Its radial pairing obeys
\[
\langle H_\theta(\eta),\eta\rangle
\ge (1-\theta)r^2+\theta m(r)>0.
\]
Thus the homotopy has no boundary zero. Brouwer degree is preserved from the identity, so \(\deg(F(k,\cdot),B_E(0,r),0)=1\). Hence there is a zero \(\eta_r\) with \(\|\eta_r\|<r\).

Choose \(r_n\downarrow r_*(k)\). The zeros \(\eta_{r_n}\) lie in a bounded subset of finite-dimensional \(E\); a subsequence converges. Continuity of \(F\) gives a zero at the limit, and its norm is at most \(r_*(k)\). If \(r_*(k)=0\), the same limiting argument gives the zero at the origin for this fixed \(k\).

## Consequences

- **Zero residual:** if \(\varepsilon_k=0\), then \(r_*(k)=(b/a)\|k\|\). This sharpens the earlier formulation that only stated a bound \(M\|k\|\) for arbitrary \(M>b/a\). The coefficient cannot be improved from this hypothesis alone: in \(E=\mathbb R\), the map \(F(k,\eta)=a\eta-b\|k\|\) has its zero exactly at \(b\|k\|/a\) and satisfies the stated lower bound.
- **Quadratic residual:** if \(\varepsilon_k=c\|k\|^2\), then
  \[
  r_*(k)=\frac{b+\sqrt{b^2+4ac}}{2a}\,\|k\|.
  \]
- **General residual envelope:** the defining quadratic gives
  \[
  \max\!\left\{\frac{b}{a}\|k\|,\sqrt{\frac{\varepsilon_k}{a}}\right\}
  \le r_*(k)
  \le \frac{b}{a}\|k\|+\sqrt{\frac{\varepsilon_k}{a}}.
  \]
  Consequently, \(\varepsilon_k=O(\|k\|^2)\) preserves an \(O(\|k\|)\) correction. If \(b>0\) and \(\varepsilon_k=o(\|k\|^2)\), then \(r_*(k)/\|k\|\to b/a\).
- **Near-identity map:** if \(F(k,\eta)=\eta+G(k,\eta)\) and
  \(\|G(k,\eta)\|\le C(\|k\|+\|\eta\|^2)\), then on a domain with \(\delta\le1/(2C)\) one may take \(a=1/2\), \(b=C\), and \(\varepsilon_k=0\), giving \(\|\eta_k\|\le2C\|k\|\).

The additive residual is useful only when the displayed lower bound is proved for the exact continuous map. A numerical approximation or a sampled boundary check does not establish that hypothesis.

## Navier–Stokes relevance and remaining gap

For a finite-dimensional unstable/obstruction space \(E\), this lemma supplies a correction once the actual obstruction map has the stated radial lower bound. It can tolerate a certified additive residual and gives the limiting correction radius. It does **not** prove that the paper's Floquet/obstruction map satisfies the bound, identify its unstable subspace, or construct the stable manifold. Those remain separate NS-06 obligations.

Related repository work: the finite-codimensional cutoff and compactly supported complement notes, and the earlier quantitative degree-correction PR #126. This note is a conditional extension, not a claim of a completed blow-up argument.
