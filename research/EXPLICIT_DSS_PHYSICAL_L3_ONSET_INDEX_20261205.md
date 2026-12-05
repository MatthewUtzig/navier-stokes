# Explicit onset index for DSS-to-physical critical-\(L^3\) growth

**Status:** rigorous quantitative corollary of the existing DSS phase-set and stability estimates. It does not establish a DSS profile or independently verify the stability theorem.

## 1. Setup

Let the similarity profile have period \(P>0\), and suppose the phase-set argument gives, for every integer \(n\ge1\), a measurable set \(E_n\subset[0,P]\) with
\[
|E_n|\ge\delta_0>0,
\qquad
\|W(s+nP)\|_{L^3(A_n)}^3
\ge \frac{K a n}{4}
\quad(s\in E_n),
\]
where \(A_n\) is the corresponding similarity annulus, \(K>0\), and \(a>0\).

Assume the stability estimate
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
\le C_e e^{-\kappa s}
\qquad(s\ge s_0),
\]
and the annulus-volume bound
\[
|A_n|\le \frac{4\pi}{3}R_n^3,
\qquad
R_n=R_*e^{a nP}.
\]

Set
\[
\lambda=\kappa-\frac a2>0,
\qquad
C_*=C_e\left(\frac{4\pi}{3}\right)^{1/6}R_*^{1/2}.
\]

Hölder's inequality gives, for \(s\in E_n+nP\),
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_*e^{-\lambda nP}.
\]

## 2. Exact sufficient inequality

The reverse triangle inequality shows that the physical annular norm is at least half the profile lower bound whenever
\[
C_*e^{-\lambda nP}
\le \frac12\left(\frac{K a n}{4}\right)^{1/3}.
\]
Cubing and rearranging, this is equivalent to
\[
n e^{3\lambda P n}\ge
\frac{32C_*^3}{Ka}.
\]

The exact real threshold is expressed using the principal Lambert function:
\[
n\ge
\frac{1}{3\lambda P}
W_0\left(\frac{96\lambda P C_*^3}{Ka}\right).
\]

## 3. Elementary explicit integer threshold

For \(x\ge0\), \(e^x\ge1+x\). Therefore it is sufficient that
\[
n(1+3\lambda Pn)\ge
\frac{32C_*^3}{Ka}.
\]
Solving this quadratic gives the explicit sufficient threshold
\[
\boxed{
n_{\rm err}=
\max\left\{
1,
\left\lceil
\frac{
\sqrt{1+384\lambda P C_*^3/(Ka)}-1
}{
6\lambda P
}
\right\rceil
\right\}.
}
\]

The stability estimate is only assumed for \(s\ge s_0\). To ensure every phase in the period \([nP,(n+1)P]\) lies in that regime, also require
\[
nP\ge s_0,
\qquad
n_{\rm stab}=\max\left\{1,\left\lceil\frac{s_0}{P}\right\rceil\right\}.
\]
Thus
\[
\boxed{n_0=\max\{n_{\rm err},n_{\rm stab}\}.}
\]
For every integer \(n\ge n_0\), the desired physical lower bound holds throughout the phase set:
\[
\|U(s)\|_{L^3(A_n)}
\ge \frac12\left(\frac{K a n}{4}\right)^{1/3},
\qquad s\in E_n+nP.
\]

Under the similarity transformation, the same spatial \(L^3\) norm is preserved, so the global physical velocity obeys the same lower bound. With \(t=T(1-e^{-s})\), the corresponding physical-time set has measure at least
\[
T\delta_0 e^{-(n+1)P}.
\]
For the normalization \(T=1\), omit the factor \(T\). If \(P\le P_+\) and \(\delta_0\ge\delta_-\), this is at least \(T\delta_-e^{-(n+1)P_+}\).

## 4. Interval-certified form

Suppose the inputs are supplied as rigorous rational intervals:
\[
P\ge P_->0,\quad
a\in[a_-,a_+],\quad
\kappa\ge\kappa_-,\quad
s_0\le s_{0,+},
\]
\[
K\ge K_->0,\quad
C_e\le C_{e,+},\quad
R_*\le R_{*,+}.
\]
Require
\[
a_->0,\qquad a_+<2\kappa_-.
\]
Then
\[
\lambda_- = \kappa_- -\frac{a_+}{2}>0,
\qquad b_-=3\lambda_-P_-.
\]

Since \(\pi<22/7\),
\[
C_*^3
=C_e^3R_*^{3/2}\sqrt{\frac{4\pi}{3}}
\le
C_{e,+}^3 R_{*,+}\sqrt{R_{*,+}}
\sqrt{\frac{88}{21}}.
\]
Use outward rational upper bounds for the two square roots and call the resulting rational bound \(C_{*,+}^3\). Set
\[
d_+=\frac{32C_{*,+}^3}{K_-a_-}.
\]
An entirely rational sufficient index is
\[
n_{\rm err}=
\max\left\{
1,
\left\lceil
\frac{\sqrt_+(1+4b_-d_+)-1}{2b_-}
\right\rceil
\right\},
\qquad
n_{\rm stab}=
\max\left\{1,\left\lceil\frac{s_{0,+}}{P_-}\right\rceil\right\},
\]
\[
\boxed{n_0=\max\{n_{\rm err},n_{\rm stab}\}.}
\]
Here \(\sqrt_+(x)\) denotes a rational upper enclosure of \(\sqrt{x}\). The verifier checks the defining rational inequality
\[
n_0(1+b_-n_0)\ge d_+
\]
exactly. Since the true \(3\lambda P\ge b_-\) and \(32C_*^3/(Ka)\le d_+\), this proves the sufficient exponential inequality for every \(n\ge n_0\).

## 5. Interpretation and limitations

This removes the phrase “for sufficiently large \(n\)” from the quantitative phase-set-to-physical-solution transfer: once the stability and profile constants have certified interval bounds, the first admissible similarity period is an explicit integer.

It does **not** show that the supplied constants are valid. In particular, the checker does not verify the profile phase-set theorem, the \(L^6\) stability estimate, the annular geometry, or the numerical profile certificate. It verifies only the exact rational arithmetic that combines those hypotheses.

The result is a quantitative continuation-norm consequence of the existing unforced DSS blow-up programme, not a separate proof of blow-up.
