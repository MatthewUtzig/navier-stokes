# Automatic log-radial tail for a backward DSS Navier–Stokes profile

**Date:** 2026-12-06  
**Status:** conditional theorem from the profile PDE and its standard decay hypotheses. It gives a nonzero log-radial leading coefficient and a uniform shellwise strong-\(L^3\) lower bound. It does not construct a profile or verify the numerical certificate.

## Hypotheses

Let \((W,q)\) be a nonzero smooth profile on \(\mathbb R_s\times\mathbb R^3_y\), with period \(S>0\) and orthogonal isometry \(R\in O(3)\):
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,\qquad \operatorname{div}W=0,
\]
\[
W(s+S,y)=R\,W(s,R^{-1}y).
\]
Assume uniformly in \(s\), for \(r=|y|\ge r_0\),
\[
|W|\le Cr^{-1},\quad |\nabla W|\le Cr^{-2},\quad
|\nabla^2W|\le Cr^{-3},\quad |\nabla q|\le Cr^{-3}.
\]
The first three bounds are the standard profile bounds discussed in Remark 1.2 of Alpöge–Buckmaster; the last is an explicit profile pressure-gradient hypothesis (or must be established in the canonical pressure gauge by the separate Riesz-kernel estimate).

## Step 1: isolate the transport remainder

Rearrange the profile equation as
\[
\partial_sW+\tfrac12(W+y\cdot\nabla W)=G,
\qquad
G:=\Delta W-(W\cdot\nabla)W-\nabla q.
\]
The stated bounds imply, uniformly in \(s\),
\[
|G(s,r\omega)|\le Cr^{-3}.
\]

## Step 2: renormalize the radial variable

For \(\rho=\log r\), define
\[
Z(s,\rho,\omega):=e^\rho W(s,e^\rho\omega).
\]
A direct differentiation gives
\[
\partial_s Z+\tfrac12\partial_\rho Z
=e^\rho G(s,e^\rho\omega),
\qquad
|e^\rho G(s,e^\rho\omega)|\le Ce^{-2\rho}.
\]
Along the characteristic \(\rho=\eta+s/2\),
\[
\frac{d}{ds}Z(s,\eta+s/2,\omega)
=e^{\eta+s/2}G(s,e^{\eta+s/2}\omega),
\]
whose magnitude is at most \(Ce^{-2\eta-s}\). It is integrable as \(s\to+\infty\).

Consequently the limit
\[
A(\eta,\omega):=\lim_{s\to+\infty}Z(s,\eta+s/2,\omega)
\]
exists. The convergence is uniform on compact \(\eta\)-sets and on \(S^2\), and
\[
|A(\eta,\omega)|\le C,\qquad
|Z(s,\rho,\omega)-A(\rho-s/2,\omega)|\le Ce^{-2\rho}.
\]
Returning to \(r=e^\rho\),
\[
\boxed{
W(s,r\omega)=r^{-1}A(\log r-s/2,\omega)+E(s,r,\omega),
\quad |E(s,r,\omega)|\le Cr^{-3}.
}
\]
In particular \(A\) is continuous.

## Step 3: DSS recurrence becomes a log-radial orthogonal cocycle

The profile recurrence implies
\[
Z(s+S,\rho,\omega)=R\,Z(s,\rho,R^{-1}\omega).
\]
Passing to the characteristic limit gives, with \(L=S/2\),
\[
\boxed{A(\eta-L,\omega)=R\,A(\eta,R^{-1}\omega).}
\]
Equivalently,
\[
A(\eta+L,\omega)=R^{-1}A(\eta,R\omega).
\]
Thus \(A\) is periodic in log-radius up to the orthogonal cocycle \(Q=R^{-1}\). This includes rotations and orientation-reversing isometries.

## Step 4: the leading coefficient cannot vanish

If \(A\equiv0\), the expansion gives \(|W(s,y)|\le C|y|^{-3}\) uniformly for large \(|y|\). Smoothness on the core then gives uniform \(L^2\) and \(L^3\) bounds for \(W(s)\). The physical DSS solution has
\[
\|u_T^*(t)\|_2^2=(T-t)^{1/2}\|W(s)\|_2^2,
\qquad
\|u_T^*(t)\|_3=\|W(s)\|_3.
\]
Its dissipation is locally integrable up to \(T\), since
\[
\int_{t_0}^T\|\nabla u_T^*(t)\|_2^2\,dt
=\int_{t_0}^T(T-t)^{-1/2}\|\nabla W(s)\|_2^2\,dt<\infty
\]
by the uniform profile gradient bound. Moreover \(\|u_T^*(t)\|_2\to0\) as \(t\uparrow T\). Extend \(u_T^*\) by zero for \(t\ge T\). The weak formulation passes across \(T\): the terminal \(L^2\) boundary term vanishes, \(u\otimes u\) is time-integrable in \(L^1_x\) because \(\|u(t)\|_2^2=O((T-t)^{1/2})\), and the pressure flux is locally integrable since the canonical Riesz pressure satisfies \(p\in L^\infty_tL^{3/2}_x\) under the uniform \(L^3\) bound. The smooth local energy equality on \(t<T\) passes to the local energy inequality because the dissipation is integrable and the terminal local kinetic energy tends to zero. Thus the zero extension is a suitable finite-energy weak solution. The Escauriaza–Seregin–Šverák endpoint criterion then makes it regular at \((T,0)\).

This contradicts the nonzero DSS profile: Lemma 4.2 of the paper gives \(\|\nabla W(s)\|_2\ge c_0>0\) uniformly in \(s\), while \(|\nabla W|\le Cr^{-2}\) makes the gradient tail outside \(B_R\) at most \(C/R\) in squared \(L^2\). Choosing a fixed large \(R\), we obtain \(\|\nabla W(s)\|_{L^2(B_R)}\ge c_1>0\). Consequently
\[
\|\nabla u_T^*(t)\|_{L^2(B_{R\sqrt{T-t}})}
=(T-t)^{-1/4}\|\nabla W(s)\|_{L^2(B_R)}
\ge c_1(T-t)^{-1/4},
\]
which diverges inside every fixed neighborhood of the origin, contradicting regularity at \((T,0)\).

Hence \(A\not\equiv0\). Since \(A\) is continuous and bounded, its mass over one log-period is finite and strictly positive:
\[
M:=\int_0^L\int_{S^2}|A(\eta,\omega)|^3\,d\omega\,d\eta>0.
\]
This step uses the classical ESS endpoint regularity theorem and the suitability/mild-solution properties of the physical profile solution; it is not a Lean derivation in the current companion repository.

## Step 5: uniform shellwise \(L^3\) lower bound

Let
\[
S_k=\{y:e^{kL}<|y|<e^{(k+1)L}\}.
\]
For the leading field \(V_s(r\omega)=r^{-1}A(\log r-s/2,\omega)\), polar coordinates give
\[
\int_{S_k}|V_s|^3\,dy
=\int_{kL}^{(k+1)L}\int_{S^2}
|A(\rho-s/2,\omega)|^3\,d\omega\,d\rho=M.
\]
The equality follows from the orthogonal cocycle, which makes the angularly integrated \(|A|^3\) periodic with period \(L\). The remainder satisfies
\[
\|E(s,\cdot)\|_{L^3(S_k)}\le C e^{-2kL}.
\]
Reverse Minkowski therefore yields
\[
\boxed{
\liminf_{k\to\infty}\int_{S_k}|W(s,y)|^3\,dy\ge M>0,
}
\]
uniformly in similarity time \(s\). Thus every nonzero profile under the stated hypotheses has a quantitatively non-strong-\(L^3\) tail: each sufficiently distant geometric shell carries a fixed positive amount of \(L^3\) mass.

## Consequences and limits

1. The log-radial leading term is not an additional ansatz: it follows from the profile PDE once the \(r^{-3}\) bound on \(G\) is available.
2. The DSS period and isometry force the leading coefficient to repeat in log-radius up to an orthogonal cocycle.
3. The nonzero coefficient follows by contradiction with the ESS endpoint criterion if the leading coefficient vanished.
4. The result is consistent with the paper's statement that the physical DSS field is bounded in weak \(L^3\), but not in strong \(L^3\).
5. The result does not verify the certificate. The certificate must still produce a nonzero profile satisfying the profile hypotheses, and the pressure-gauge bound must be checked.

## Audit points

- [x] Characteristic derivative and \(r^{-3}\) remainder computed explicitly.
- [x] Orthogonal DSS cocycle derived with the correct half-period \(S/2\).
- [x] Shell integral uses the logarithmic radial Jacobian exactly.
- [x] Nonzero leading coefficient reduced to the ESS endpoint obstruction.
- [ ] Independently formalize the characteristic-limit argument and uniformity in \(s\).
- [ ] Verify the suitable/mild-solution hypotheses needed to apply ESS in the exact profile setting.
- [ ] Verify the pressure gauge for the certificate's profile.
- [ ] Obtain and independently check the missing numerical certificate.

**Conclusion:** under the standard profile decay and pressure hypotheses, the DSS PDE itself generates a log-periodic \(r^{-1}\) tail with a nonzero coefficient. This upgrades the earlier conditional shellwise obstruction to a consequence of the profile assumptions, subject to the stated ESS suitability bridge.