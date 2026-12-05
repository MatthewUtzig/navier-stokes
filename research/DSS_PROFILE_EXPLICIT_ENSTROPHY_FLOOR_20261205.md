# Explicit enstrophy floor from a nontrivial DSS profile witness

**Date:** 2026-12-05  
**Status:** conditional quantitative lemma combining a pointwise nontriviality witness, a uniform gradient bound, Sobolev, and relative-periodic enstrophy evolution. It does not prove that the profile exists or that the certificate is valid.

## 1. Assumptions

Let W(s,y) be a smooth divergence-free profile on R^3 with vorticity Ω=curl W and relative period P>0:
\[
W(s+P,y)=QW(s,Q^Ty),\qquad Q\in O(3).
\]
Assume the enstrophy identity is justified and
\[
B(s)=\|\Omega(s)\|_2^2,\qquad
B'(s)\le (2\|S(W(s))\|_\infty-\tfrac12)B(s)
\]
for almost every s. Suppose
\[
\|\nabla W(s)\|_\infty\le L
\]
uniformly in s, with L>0, and there is a witness (s_*,y_*) with
\[
|W(s_*,y_*)|\ge a>0.
\]
Use a Sobolev constant C_S satisfying
\[
\|W\|_6\le C_S\|\nabla W\|_2.
\]
For divergence-free decaying fields, \(\|\nabla W\|_2=\|\operatorname{curl}W\|_2\).

## 2. Convert the pointwise witness into an L6 lower bound

By the gradient bound,
\[
|W(s_*,y)-W(s_*,y_*)|\le L|y-y_*|.
\]
Thus on the ball of radius \(a/(2L)\) centered at y_*,
\[
|W(s_*,y)|\ge a/2.
\]
Its volume is \((4\pi/3)(a/(2L))^3\), so
\[
\|W(s_*)\|_6^6\ge
(a/2)^6\frac{4\pi}{3}\left(\frac{a}{2L}\right)^3.
\]
Taking the sixth root and squaring gives
\[
\|W(s_*)\|_6^2\ge
\frac{a^3}{8L}\left(\frac{4\pi}{3}\right)^{1/3}.
\]
Sobolev and the divergence-free curl identity imply
\[
B(s_*)=\|\operatorname{curl}W(s_*)\|_2^2
\ge \frac{a^3}{8LC_S^2}\left(\frac{4\pi}{3}\right)^{1/3}.
\]
Since π>3 and \(4^{1/3}>3/2\), a simple rational lower bound is
\[
\boxed{B(s_*)\ge\frac{3a^3}{16LC_S^2}.}
\]

## 3. Propagate the witness around the relative period

The strain operator norm is bounded by \(\|\nabla W\|_\infty\le L\), hence
\[
B'(s)\le 2L B(s).
\]
For any s, choose an integer n such that t=s_*+nP lies in [s,s+P]. Such an n exists because this interval has length P. Gronwall on [s,t] gives
\[
B(t)\le e^{2L(t-s)}B(s)\le e^{2LP}B(s).
\]
Relative periodicity implies
\[
\Omega(s+P,y)=\det(Q)Q\Omega(s,Q^Ty),
\]
so the L2 enstrophy is genuinely periodic: B(s+nP)=B(s) for every integer n. In particular B(t)=B(s_*), and hence
\[
B(s)\ge e^{-2LP}B(s_*).
\]
Using \(e^{-x}\ge(1+x)^{-1}\) for x≥0, we obtain the explicit period-wide floor
\[
\boxed{
\inf_s B(s)\ge
\frac{3a^3}{16LC_S^2(1+2LP)}.
}
\]
This is a lower bound on the enstrophy of the profile at every similarity time, conditional on the witness and uniform constants.

## 4. Why this is useful

The existing non-extinction argument proves B(s)>0 and then uses compactness of one period to infer a positive minimum. The estimate above replaces that qualitative compactness step by an explicit lower bound once the following data are certified:
- a lower bound a for one nonzero pointwise profile value;
- an upper bound L for the global gradient;
- an upper bound C_S for a valid Sobolev constant;
- an upper bound P for the similarity period.

This floor can be passed into the existing finite-radius local-enstrophy and gradient lower-bound certificates, eliminating one unspecified positive constant from that chain.

## 5. Limitations

The Lean profile nontriviality field currently states only existence of a point where W is nonzero; it does not provide a certified quantitative lower bound a. The profile derivative decay supplies a candidate upper bound L only after matching the exact norm conventions. The numerical profile certificate and the Sobolev constant must still be supplied and verified. The enstrophy identity, relative-periodic curl covariance, and divergence-free curl/gradient equality must also hold under the actual profile hypotheses.

This lemma does not construct a profile, certify the Alpöge–Buckmaster numerical data, prove localization to smooth finite-energy initial data, or establish finite-time blow-up.

**Classification:** conditional explicit lower-bound lemma; no blow-up theorem claimed.
