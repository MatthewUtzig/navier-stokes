# Explicit Sobolev constant and fully explicit DSS enstrophy floor

**Date:** 2026-12-05  
**Status:** conditional analytic strengthening of the DSS profile enstrophy floor. It removes the unspecified Sobolev constant by proving a conservative universal value. It does not prove profile existence or blow-up.

## 1. A nonsharp Sobolev constant of four

For compactly supported smooth scalar f on R³, define
\[
A_1(x_2,x_3)=\int_{\mathbb R}|\partial_1f(x_1,x_2,x_3)|\,dx_1
\]
and cyclically A₂, A₃. The one-dimensional fundamental theorem of calculus gives |f(x)|≤A_i for each i, hence
\[
|f(x)|^{3/2}\le(A_1A_2A_3)^{1/2}.
\]
The Loomis–Whitney integral inequality yields
\[
\int_{\mathbb R^3}(A_1A_2A_3)^{1/2}
\le\prod_{i=1}^3\left(\int_{\mathbb R^2}A_i\right)^{1/2}
=\prod_{i=1}^3\|\partial_i f\|_1^{1/2}.
\]
Taking the power 2/3 gives the L1 Sobolev inequality
\[
\|f\|_{3/2}\le\prod_{i=1}^3\|\partial_i f\|_1^{1/3}.
\]

Apply this to f=|W|⁴ for a smooth compactly supported vector field W. Since
\[
|\partial_i(|W|^4)|\le4|W|^3|\partial_iW|,
\]
Hölder gives
\[
\|\partial_i(|W|^4)\|_1
\le4\|W\|_6^3\|\partial_iW\|_2.
\]
Therefore
\[
\|W\|_6^4
\le4\|W\|_6^3\prod_{i=1}^3\|\partial_iW\|_2^{1/3}
\le4\|W\|_6^3\|\nabla W\|_2.
\]
If W is nonzero, divide by \(\|W\|_6^3\); the zero case is immediate. By density in the homogeneous Sobolev space,
\[
\boxed{\|W\|_6\le4\|\nabla W\|_2.}
\]
This is intentionally nonsharp but explicit. For a profile with W∈L⁶ and ∇W∈L², the inequality follows by cutoff approximation.

## 2. Fully explicit global enstrophy floor

Let a>0 be a lower bound for |W(s*,y*)| at one witness point, let L>0 satisfy \(\|\nabla W(s)\|_\infty\le L\), and let P>0 be a relative period. The pointwise ball argument gives
\[
\|W(s_*)\|_6^2\ge\frac{a^3}{8L}\left(\frac{4\pi}{3}\right)^{1/3}.
\]
The divergence-free homogeneous identity \(\|\nabla W\|_2=\|\operatorname{curl}W\|_2\), the Sobolev constant 4, and \((4\pi/3)^{1/3}>3/2\) imply
\[
B(s_*)=\|\Omega(s_*)\|_2^2\ge\frac{3a^3}{256L}.
\]
If the enstrophy inequality is \(B'\le2LB\) and B is P-periodic (including relative periodicity under O(3)), Gronwall between any phase and a representative of s* within one period gives
\[
\boxed{B_*:=\inf_sB(s)\ge
B_0:=\frac{3a^3}{256L(1+2LP)}.}
\]
No unspecified Sobolev constant remains.

## 3. Compose with the vorticity tail

If \(|\Omega(s,y)|\le C_\Omega|y|^{-2}\) for \(|y|\ge R_0\), then the previous tail integration gives
\[
\int_{|y|>R}|\Omega|^2dy\le\frac{4\pi C_\Omega^2}{R}.
\]
Using π<22/7, choose
\[
R_{\rm int}=\left\lceil
\max\left\{R_0,
\frac{45056}{21}\frac{LC_\Omega^2(1+2LP)}{a^3}
\right\}\right\rceil.
\]
Then
\[
\boxed{
\|\nabla W(s)\|_{L^2(B_{R_{\rm int}})}
\ge\frac{\sqrt{B_0}}2
\ge\sqrt{\frac{3a^3}{1024L(1+2LP)}}.
}
\]
The rightmost expression admits a downward dyadic rational enclosure using integer square root.

## 4. Evidence boundary

The analytic input still needs to be established for the actual candidate profile:
- a certified lower bound a at a point;
- a uniform gradient upper bound L;
- a relative-periodic enstrophy identity and the decay needed for integrations by parts;
- a vorticity-tail bound CΩ with onset R0.

The profile's qualitative nontriviality implies the existence of some positive a, and its stated derivative decay implies some finite L. However, numerical certificate-ready values are not supplied by this abstract argument. The checker below validates only rational propagation from supplied bounds.

**Classification:** explicit conditional functional-analytic estimate; no profile construction or blow-up theorem claimed.
