# Global pressure multipoles: power divergences, resonant logarithms, and finite parts

**Date:** 2026-12-05
**Status:** exact radial scaling for a homogeneous profile expansion; angular coefficients remain profile-dependent.

## 1. Multipole moment for the free pressure mode

The free axisymmetric pressure harmonic
\[
q_n^{\rm free}(r,c)=\gamma_n(R)r^{-2n}P_{2n-1}(c)
\]
has angular degree \(l=2n-1\). Its Newtonian stress multipole has moment order \(m=l-2=2n-3\). Up to the conventional nonzero STF normalization, the truncated coefficient is
\[
M_n(R)=\int_{1<|y|<R}|y|^{2n-3}
\,\mathcal Y_{2n-1}(\widehat y):
(W\otimes W)(y)\,dy,
\]
where \(\mathcal Y_l\) is the rank-l STF angular tensor.

## 2. Expansion by profile order

Suppose
\[
W(y)\sim\sum_{j\ge0}W_j(y),\qquad W_j(ry)=r^{-2j-1}W_j(y).
\]
The stress pair \(W_i\otimes W_j\) has radial degree \(-2(i+j)-2\). Its contribution to \(M_n(R)\) has radial integrand
\[
r^{2n-3}\,r^{-2(i+j)-2}\,r^2dr
= r^{2n-2(i+j)-3}dr.
\]
Writing \(k=i+j\), the radial integral is
\[
I_{n,k}(R)=\int_1^R r^{2n-2k-3}dr
=\begin{cases}
\dfrac{R^{2n-2k-2}-1}{2n-2k-2},&k\le n-2,\\
\log R,&k=n-1,\\
\dfrac{1-R^{2n-2k-2}}{2k+2-2n},&k\ge n.
\end{cases}
\]
Therefore the global coefficient has the asymptotic structure
\[
\boxed{
M_n(R)=\sum_{k=0}^{n-2}C_{n,k}R^{2n-2k-2}
+B_n\log R+M_n^{\rm ren}+o(1).
}
\]
The constants are angular STF projections of the corresponding profile-order pairs. The leading \(R^{2n-2}\) term comes from \(W_0\otimes W_0\); the next power comes from \(W_0\otimes W_1+W_1\otimes W_0\), and so on.

## 3. The logarithmic coefficient is the local resonance

The logarithm occurs precisely at \(i+j=n-1\). That is the same profile order that generates the local pressure source at radial degree \(r^{-2n-2}\). Its projection onto \(P_{2n-1}\) is the resonant coefficient in the local Poisson equation. The resonance is exact because, for \(l=2n-1\),
\[
-\Delta\left(r^{-2n}\log r\,P_{2n-1}(c)\right)
=(4n-1)r^{-2n-2}P_{2n-1}(c).
\]
Therefore a source coefficient \(S_{n,l}\) forces the local logarithm with coefficient \(S_{n,l}/(4n-1)\). The same angular STF projection multiplies the \(\log R\) term in the global stress moment. Thus:

- a nonzero local resonant projection produces \(B_n\ne0\) and a logarithmically divergent global stress moment;
- cancellation of the local resonance is exactly the condition \(B_n=0\), removing this logarithm;
- the remaining power divergences are not resonance logarithms. They encode the outer cutoff and global matching scale;
- after subtracting the power terms, the finite part \(M_n^{\rm ren}\) is additional global data.

At \(n=2\), the rank-three logarithmic coefficient is proportional to the first \(P_3\) source coefficient. The exact first-correction calculation gives
\[
B_2\propto\alpha\left(45\sigma^2-\frac{93}{4}\alpha^2\right),
\]
so for \(\alpha\ne0\) the logarithm is removed at \(\sigma^2=31\alpha^2/60\).

For \(n\ge3\), the Clebsch-Gordan degree bound \(L\le2(n-1)<2n-1\) excludes the resonant angular projection in the filtered generated branch. This removes \(B_n\) there, while leaving the power coefficients \(C_{n,k}\) and finite part undetermined.

## 4. Physical cutoff scaling

For a fixed physical outer scale \(L\), the similarity cutoff is \(R=L/\sqrt\tau\), \(\tau=T-t\). The leading power term transforms as
\[
\tau^{n-1}R^{2n-2k-2}
=\tau^k L^{2n-2k-2}.
\]
In particular, the leading outer-matching term \(k=0\) remains order \(L^{2n-2}\) in physical pressure. Terms with \(k\ge1\) decay like \(\tau^k\). The logarithmic term, if present, becomes \(\tau^{n-1}\log(L/\sqrt\tau)\), but in similarity variables it signals the local resonant logarithm and cannot be ignored before the cancellation condition is imposed.

This explains why free harmonic coefficients can remain nonzero even when the local logarithmic resonance cancels. The resonance condition removes the logarithmic divergence; it does not set the global power-law matching coefficients to zero.

## 5. Consequence for the blow-up program

The finite-energy cutoff problem should not ask whether every free harmonic coefficient vanishes. It should:
1. compute the power-divergent STF coefficients \(C_{n,k}\) from the full cutoff profile, including its annulus;
2. verify the local resonance cancellation \(B_n=0\);
3. determine the finite renormalized moments \(M_n^{\rm ren}\);
4. match the resulting harmonic pressure terms to the inner profile's free coefficients.

The \(P_5\) coefficient is not eliminated by the conditional parity argument for the actual viscous swirl profile; its leading power term can be nonzero. The local no-forced-log result and the global free-multipole problem are distinct.

## 6. Scope

This is a scaling and matching decomposition for a homogeneous asymptotic expansion. It does not construct a global profile, control the cutoff residual, or prove finite-time blow-up. The angular selection rule remains conditional on the generated angular filtration.

## 7. Reproducibility

Run:

    python3 -B research/check_dss_pressure_multipole_renormalization.py
    python3 -B research/test_dss_pressure_multipole_renormalization.py

The exact-rational checker verifies every radial exponent and the physical scaling for \(n\le12\). It does not calculate the angular STF coefficients.
