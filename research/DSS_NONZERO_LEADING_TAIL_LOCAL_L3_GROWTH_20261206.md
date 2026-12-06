# Quantitative local critical-L3 growth from a nonzero DSS leading tail

**Date:** 2026-12-06  
**Status:** conditional asymptotic lemma; no profile construction and no blow-up theorem.

## 1. Setup

Let a backward similarity representation be
\[
u(x,t)=\tau^{-1/2}W(s,y),\qquad
\tau=T-t,\quad s=-\log\tau,\quad y=x/\sqrt{\tau}.
\]
Assume that for all sufficiently large \(r\), the angular trace has a leading tail
\[
rW(s,r\omega)=a(s,\omega)+e(s,r,\omega),
\qquad \omega\in S^2,
\]
where the remainder is uniformly small in angular \(L^3\): for every \(\varepsilon>0\), there is \(R_\varepsilon\) such that
\[
\sup_s\|e(s,r,\cdot)\|_{L^3(S^2)}\le\varepsilon
\quad(r\ge R_\varepsilon).
\]
Suppose the leading coefficient is relatively periodic: for some period \(P>0\) and orthogonal map \(Q\) preserving the relevant angular measure,
\[
a(s+P,\omega)=Q a(s,Q^{-1}\omega).
\]
It is enough for the lower bound below that there is one phase \(s_0\) with
\(A:=\|a(s_0,\cdot)\|_{L^3(S^2)}>0\). Relative periodicity gives the same value \(A\) at \(s_n=s_0+nP\).

## 2. Annular lower bound

By the reverse triangle inequality in \(L^3(S^2)\), for \(r\ge R_\varepsilon\),
\[
\|rW(s_n,r\cdot)\|_{L^3(S^2)}
\ge A-\varepsilon.
\]
For any physical radius \(\delta>0\), change variables \(x=\sqrt{\tau_n}y\), where \(\tau_n=e^{-s_n}\). The critical cubic norm is scale invariant:
\[
\int_{|x|<\delta}|u(x,T-\tau_n)|^3dx
=\int_{|y|<\delta/\sqrt{\tau_n}}|W(s_n,y)|^3dy.
\]
Writing the right-hand side in polar coordinates and restricting to the annulus
\(R_\varepsilon\le r\le\delta/\sqrt{\tau_n}\) gives
\[
\begin{aligned}
\int_{|x|<\delta}|u(x,T-\tau_n)|^3dx
&\ge\int_{R_\varepsilon}^{\delta/\sqrt{\tau_n}}
\frac{(A-\varepsilon)^3}{r}\,dr\\
&=(A-\varepsilon)^3
\log\!\left(\frac{\delta}{R_\varepsilon\sqrt{\tau_n}}\right),
\end{aligned}
\]
whenever the annulus is nonempty. Since \(\tau_n=e^{-s_0-nP}\), the lower bound grows linearly in \(nP/2\), up to an additive constant.

Thus a nonzero relatively periodic \(r^{-1}\) leading coefficient with a uniform angular \(L^3\) remainder forces
\[
\|u(T-\tau_n)\|_{L^3(B_\delta)}^3
\gtrsim nP,
\qquad
\|u(T-\tau_n)\|_{L^3(B_\delta)}
\gtrsim (nP)^{1/3}.
\]
This is a quantitative local critical-norm obstruction, not merely the observation that the profile's full-space \(L^3\) integral is logarithmically divergent.

## 3. Endpoint-regularity interpretation

If the represented solution belongs to the class required by the Escauriaza–Seregin–Šverák endpoint criterion, a uniform global \(L^3(\mathbb R^3)\) bound up to \(T\) would imply a uniform local bound on every ball. The lower bound above rules out that endpoint hypothesis along the sequence \(t_n=T-e^{-s_n}\).

This does **not** by itself prove singularity, nor does it contradict finite energy: local \(L^3\) growth is compatible with finite \(L^2\) energy. It identifies precisely which critical-norm alternative a candidate with a nonzero \(r^{-1}\) tail must take.

## 4. What this does and does not establish

- It upgrades the borderline \(r^{-1}\) tail discussion from a non-integrability heuristic to a quantitative lower bound, provided the angular remainder is uniformly controlled in \(L^3(S^2)\).
- It uses only one nonzero recurrence phase; relative periodicity transports that phase to an infinite sequence.
- It does not establish that any proposed certificate has a nonzero leading coefficient.
- It does not derive the required uniform angular remainder from the profile PDE.
- It does not infer blow-up solely from failure of the endpoint \(L^3\) condition.
- It does not replace the separate proof of smooth finite-energy initial data and the profile-to-solution theorem.

## 5. Certificate-facing next check

For any released profile certificate, extract interval enclosures for the angular leading coefficient at one phase and for the angular \(L^3\) remainder on all exterior radii. A strictly positive lower enclosure for \(A\), together with a uniform remainder enclosure \(\varepsilon<A\), yields the explicit annular lower bound above. If only a pointwise \(O(r^{-1})\) upper bound is available, this conclusion does not follow.
