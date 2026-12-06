# Resonant forcing projection and two-channel DSS resolvent estimate

**Date:** 2026-12-06

**Status:** exact operator decomposition, conditional on the C19/half-period symmetries and the transport-drift coefficient equation. This is not a full profile theorem.

## 1. Setup

Use the rotation representation and co-moving frame from
\`DSS_C19_FLOQUET_INDEX_CONVERSION_AND_RESOLVENT_20261206.md\`.
Thus
\[
\Omega=\frac{2\pi}{19S},\qquad D=\partial_s+\Omega A,
\]
on the half-periodic co-moving space
\[
\mathscr H=L^2(\mathbb R/(S/2)\mathbb Z;L^2(S^2;\mathbb C^3)).
\]
Assume the source \(F_{\rm co}\) is both half-periodic and C19-invariant, as is the case for equivariant source terms formed from a profile with those symmetries.

For angular weight \(n=19j\) and co-moving temporal index \(k\),
\[
D\longmapsto i\alpha q,\qquad
\alpha=\frac{2\pi}{S},\quad q=2k+j\in\mathbb Z.
\]
The integer \(q\) is exactly the full-period fixed-frame temporal index. Let \(P_q\) be the orthogonal projection onto the eigenspace of \(D\) with eigenvalue \(i\alpha q\), and set
\[
P_{\rm res}=P_0,\qquad P_{\rm nr}=I-P_0.
\]
The resonant sector is the stationary fixed-frame sector; the nonresonant sector contains all nonzero fixed-frame temporal frequencies.

## 2. Exact mode-by-mode solution

For \(m\ge1\), consider
\[
L_m=D-mI.
\]
For any \(F\in\mathscr H\), the equation \(L_mV=F\) has the unique solution
\[
V=\sum_{q\in\mathbb Z}\frac{1}{-m+i\alpha q}P_qF.
\]
Therefore
\[
P_{\rm res}V=-\frac1mP_{\rm res}F,
\qquad
\|P_{\rm nr}V\|_{\mathscr H}
\le\frac{\|P_{\rm nr}F\|_{\mathscr H}}{\sqrt{m^2+\alpha^2}}.
\]
Parseval gives the sharper two-channel estimate
\[
\boxed{
\|L_m^{-1}F\|_{\mathscr H}^2
\le
\frac{\|P_{\rm res}F\|_{\mathscr H}^2}{m^2}
+
\frac{\|P_{\rm nr}F\|_{\mathscr H}^2}{m^2+(2\pi/S)^2}.
}
\]
More precisely, the exact squared response is
\[
\|L_m^{-1}F\|_{\mathscr H}^2
=
\frac{\|P_0F\|_{\mathscr H}^2}{m^2}
+
\sum_{q\ne0}
\frac{\|P_qF\|_{\mathscr H}^2}{m^2+(2\pi q/S)^2}.
\]
No small-denominator estimate is needed for the resonant channel: its response is algebraic. The oscillatory channel receives the strict Floquet-gap improvement.

## 3. Resonant projection as a fixed-frame time average

Define \(F_{\rm fix}(s)=U_{\Omega s}F_{\rm co}(s)\). The C19-invariance assumption ensures that \(F_{\rm fix}\) is S-periodic; it also has the relative half-period return. Its stationary component is
\[
\overline F=\frac1S\int_0^S F_{\rm fix}(\tau)\,d\tau.
\]
Then
\[
\boxed{
(P_{\rm res}F_{\rm co})(s)
=U_{-\Omega s}\overline F
=U_{-\Omega s}\left(\frac1S\int_0^S
U_{\Omega\tau}F_{\rm co}(\tau)\,d\tau\right).
}
\]
The integral retains exactly the modes \(q=2k+j=0\). The fixed-frame mean is invariant under the half-period rotation, so its allowed angular weights satisfy \(n\in38\mathbb Z\).

## 4. Quadratic mean transfer

For smooth fields on \(\mathbb R^3\), let
\[
\mathcal B(u,v)=\mathbb P[(u\cdot\nabla)v],
\]
where \(\mathbb P\) is the Leray projector. This is bilinear, autonomous, and rotation-equivariant. Write the fixed-frame profile as
\[
W(s)=a+\widetilde W(s),\qquad
a=\frac1S\int_0^S W(s)\,ds,\qquad
\frac1S\int_0^S\widetilde W(s)\,ds=0.
\]
Whenever the bilinear terms and time averages are defined in the chosen function spaces,
\[
\boxed{
\overline{\mathcal B(W,W)}
=
\mathcal B(a,a)+\overline{\mathcal B(\widetilde W,\widetilde W)}.
}
\]
The cross terms vanish by bilinearity and the zero-mean condition. For a finite Fourier sum
\[
\widetilde W(s)=\sum_{q\ne0}e^{2\pi iqs/S}\widetilde W_q,
\]
the oscillatory contribution is exactly
\[
\overline{\mathcal B(\widetilde W,\widetilde W)}
=
\sum_{q\ne0}\mathcal B(\widetilde W_q,\widetilde W_{-q}).
\]
For infinite sums this identity requires convergence in a topology where \(\mathcal B\) is continuous.

Thus opposite-frequency oscillatory pairs can feed the stationary resonant channel. The resonant forcing is not generally just \(\mathcal B(a,a)\). This is a Reynolds-stress-type transfer into the zero fixed-frame frequency and must be measured rather than assumed to vanish.

## 5. A scalar resonant-forcing diagnostic

Define the resonant fraction
\[
\chi(F)=\frac{\|P_{\rm res}F\|_{\mathscr H}^2}{\|F\|_{\mathscr H}^2}
=\frac{S\|\overline F\|_{L^2(S^2)}^2}
{\int_0^S\|F_{\rm fix}(s)\|_{L^2(S^2)}^2\,ds},
\qquad 0\le\chi(F)\le1.
\]
Then
\[
\frac{\|L_m^{-1}F\|_{\mathscr H}^2}{\|F\|_{\mathscr H}^2}
\le
\frac{\chi(F)}{m^2}
+
\frac{1-\chi(F)}{m^2+(2\pi/S)^2}.
\]
A stationary fixed-frame source has \(\chi=1\), so the Floquet gap gives no gain. A zero-mean fixed-frame source has \(\chi=0\), so the full source receives the improved gap estimate. The quantity \(\chi\) is therefore a useful numerical and analytic diagnostic for each subleading source term.

## 6. Zero-drift leading level and research implications

At \(m=0\), the operator is \(D\), which has the resonant kernel. The equation
\[
DV=F
\]
can be solvable only if \(P_{\rm res}F=0\). When this compatibility condition holds, the resonant component of \(V\) is not determined by \(D\) and must be fixed by another equation or normalization. This is consistent with treating the stationary degree \(-1\) leading tail as a separate resonant unknown.

For \(m\ge1\), the drift removes the kernel. The next profile-audit task is to compute or rigorously bound the fixed-frame mean \(\overline F\) of each subleading source:
1. Terms generated solely by the stationary leading coefficient belong to the resonant channel.
2. Oscillatory pairs can also generate a resonant mean through opposite-frequency interactions.
3. Apply the algebraic formula \(P_{\rm res}V=-P_{\rm res}F/m\) to the mean.
4. Apply the sharper Floquet-gap estimate only to the zero-mean remainder.
5. Check that pressure projection and all other operators preserve the symmetry and function spaces.

## 7. Scope and limitations

The two-channel estimate is exact for \(D-mI\). It is not an inverse estimate for the full nonlinear profile linearization and does not control mode-coupling terms without separate bounds. The quadratic mean identity is an algebraic consequence of bilinearity and time independence; applying it to the Navier--Stokes nonlinearity requires the indicated regularity and convergence. This note does not validate the upstream numerical certificate, prove existence of the exact profile, or establish finite-time blowup.

## 8. Exact regression

Run:
\`python3 -B research/check_dss_c19_resonant_forcing_split_20261206.py\`

The checker verifies the resonance lattice, the rational mode-energy inequality, and the zero-frequency convolution rule. It does not verify the functional-analytic continuity assumptions or the Navier--Stokes profile.
