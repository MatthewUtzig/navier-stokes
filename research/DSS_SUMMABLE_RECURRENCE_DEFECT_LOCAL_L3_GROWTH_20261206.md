# Robust local L3 growth under summably defective DSS recurrence

**Date:** 2026-12-06  
**Status:** conditional sequence lemma extending the exact relative-periodicity hypothesis; not a profile construction or blow-up theorem.

## 1. Approximate recurrence of the leading angular coefficient

Let \(X=L^3(S^2;\mathbb R^3)\). For each \(n\), let \(\mathcal R_n:X\to X\) be the pullback/action induced by an orthogonal spatial transformation and the corresponding vector transformation. Then \(\mathcal R_n\) is an isometry:
\[
\|\mathcal R_n f\|_X=\|f\|_X.
\]
Suppose the leading coefficients \(a_n\in X\) satisfy
\[
\|a_{n+1}-\mathcal R_n a_n\|_X\le d_n,
\qquad d_n\ge0.
\]
The reverse triangle inequality gives
\[
\|a_{n+1}\|_X
\ge\|\mathcal R_n a_n\|_X-d_n
=\|a_n\|_X-d_n.
\]
Iterating,
\[
\|a_n\|_X\ge\|a_0\|_X-\sum_{k=0}^{n-1}d_k.
\]
Consequently, if \(A_0:=\|a_0\|_X>0\) and
\[
D:=\sum_{k=0}^{\infty}d_k<A_0,
\]
then
\[
\inf_{n\ge0}\|a_n\|_{L^3(S^2)}\ge A_0-D>0.
\]
No exact DSS or exact periodicity is required; summable recurrence error suffices.

## 2. Transfer to the physical local critical norm

Suppose at recurrence phases \(s_n\to\infty\) the profile has
\[
rW(s_n,r\omega)=a_n(\omega)+e_n(r,\omega),
\]
with a uniform exterior remainder bound
\[
\sup_n\sup_{r\ge R_0}\|e_n(r,\cdot)\|_{L^3(S^2)}\le\eta
\]
for some \(\eta<A_0-D\). Set \(c=A_0-D-\eta>0\). Then
\[
\|rW(s_n,r\cdot)\|_{L^3(S^2)}\ge c
\qquad(r\ge R_0).
\]
For the backward similarity map \(u(x,T-\tau_n)=\tau_n^{-1/2}W(s_n,x/\sqrt{\tau_n})\), with \(\tau_n=e^{-s_n}\), polar integration yields, whenever \(\delta/\sqrt{\tau_n}>R_0\),
\[
\int_{B_\delta}|u(x,T-\tau_n)|^3\,dx
\ge c^3\log\!\left(\frac{\delta}{R_0\sqrt{\tau_n}}\right).
\]
Thus the exact-periodicity lemma remains valid with the explicit positive coefficient \(c=A_0-D-\eta\), even when recurrence is only summably accurate.

## 3. Why the summability threshold matters

The estimate uses only the triangle inequality, so it is sharp at the level of information supplied: if \(\sum d_n\ge A_0\), the lower bound can reach zero and this argument alone cannot prevent the angular coefficient from decaying to zero. Nonsummable defects do not prove decay; they merely defeat this particular persistence estimate.

A stronger alternative could use blockwise recurrence: if every block of \(m\) steps has total defect at most \(\rho<A_0\) and the block-start coefficient norm is independently bounded below, the same argument applies block by block. Such a lower bound must be separately proved and is not assumed here.

## 4. Scope

- The result is an abstract \(L^3(S^2)\) stability estimate plus the exact similarity scaling identity.
- It does not derive summable recurrence defects from Navier–Stokes.
- It does not show that the Alpöge–Buckmaster profile has a nonzero leading coefficient or a uniform angular remainder.
- It does not establish blow-up; it rules out a uniformly bounded local critical \(L^3\) norm under the stated hypotheses.
- The recurrence maps must genuinely be isometries of the angular measure and vector norm. General non-orthogonal transformations require their operator norms and Jacobians to be included.

## 5. Certificate-facing data

A verifier applying this lemma needs: an interval lower bound for \(A_0\); certified upper bounds \(d_n\) with a certified tail bound for \(\sum d_n\); and a uniform upper bound \(\eta\) for the angular remainder. The strict gap \(A_0-D-\eta>0\) must be interval-certified. Finite samples of \(d_n\) do not certify the infinite tail.
