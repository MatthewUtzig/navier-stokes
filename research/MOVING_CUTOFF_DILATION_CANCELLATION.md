# Fixed-physical-radius solenoidal cutoff: exact similarity-dilation cancellation

**Date:** 2026-12-05  
**Status:** exact kinematic identity plus a conditional tail-corrector estimate.  
**Scope:** advances the localization bookkeeping; does not establish the full perturbation theorem or unforced blow-up.

## 1. Similarity equation and transport generator

For the velocity profile, write the similarity transport operator as
\[
\mathcal L_{\rm sim}=\partial_s+\frac12(I+y\cdot\nabla_y).
\]
The projected profile equation has the schematic form
\[
\mathcal L_{\rm sim}W+
\mathbb P\nabla\cdot(W\otimes W)=\nu\Delta W,
\qquad \nabla\cdot W=0.
\tag{1}
\]

A fixed physical-space cutoff radius corresponds to a growing similarity-space radius. Set
\[
R(s)=R_0e^{s/2},\qquad z=y/R(s),\qquad
\chi_R(s,y)=\chi(z),
\]
where \(\chi\) is a fixed smooth radial cutoff. Since
\[
\partial_s\chi_R=-\frac12 z\cdot\nabla_z\chi,
\qquad
y\cdot\nabla_y\chi_R=z\cdot\nabla_z\chi,
\]
we obtain the exact identity
\[
\boxed{\partial_s\chi_R+\frac12y\cdot\nabla_y\chi_R=0.}
\tag{2}
\]
Consequently, for every sufficiently regular field \(W\),
\[
\boxed{\mathcal L_{\rm sim}(\chi_RW)
=\chi_R\mathcal L_{\rm sim}W.}
\tag{3}
\]
Thus the moving cutoff creates no extra similarity-dilation commutator. This identity does not require homogeneity or a tail expansion for \(W\).

The physical radius is constant:
\[
\sqrt{T-t}\,R(s)
=\sqrt{T}e^{-s/2}R_0e^{s/2}
=R_0\sqrt T.
\tag{4}
\]

## 2. Scale-covariant divergence correction

Let \(A=\{1<|z|<2\}\) contain the support of \(\nabla\chi\). Define the scaled velocity on this fixed annulus by
\[
\widetilde W_R(s,z)=R(s)W(s,R(s)z).
\]
The source is automatically mean-zero: since \(\nabla_z\cdot\widetilde W_R=0\) and \(\chi\) is compactly supported,
\[
\int_A f_R\,dz=\int_A\nabla_z\chi\cdot\widetilde W_R\,dz
=\int_A\nabla_z\cdot(\chi\widetilde W_R)\,dz=0.
\]
It therefore admits a Bogovskii correction \(b_R(s,\cdot)\in H_0^1(A)\) satisfying
\[
\nabla_z\cdot b_R=-f_R.
\tag{5}
\]
Set
\[
B_R(s,y)=R(s)^{-1}b_R(s,y/R(s)).
\tag{6}
\]
A direct change of variables gives
\[
\boxed{\nabla_y\cdot B_R
=-\nabla_y\chi_R\cdot W.}
\tag{7}
\]
Therefore \(V_R=\chi_RW+B_R\) is exactly divergence-free.

For a general radius speed \(\alpha(s)=\partial_s\log R(s)\), differentiation of (6) gives
\[
\mathcal L_{\rm sim}B_R
=R^{-1}\left[
\partial_s b_R+
\left(\frac12-\alpha(s)\right)
(b_R+z\cdot\nabla_z b_R)
\right].
\tag{8}
\]
At the fixed-physical-radius choice \(\alpha=1/2\), this simplifies to
\[
\boxed{\mathcal L_{\rm sim}B_R
=R^{-1}\partial_s b_R(s,z).}
\tag{9}
\]
The large dilation term of a fixed-shape annular correction is exactly canceled by its time derivative. The remaining issue is only the time variation of the scaled Bogovskii profile.

## 3. Stationarity of a leading homogeneous tail

The cancellation becomes especially useful if the leading \(1/r\) tail is independent of similarity time.

Assume a smooth profile solves (1) and, uniformly in \(s\) and angle,
\[
W(s,r\theta)=r^{-1}w(s,\theta)+O(r^{-1-\sigma}),
\qquad \sigma>0,
\tag{10}
\]
with derivative bounds sufficient to make the remainder in \(\partial_sW\) also \(O(r^{-1-\sigma})\), while
\[
W\cdot\nabla W=O(r^{-3}),\quad
\nabla P=O(r^{-3}),\quad
\Delta W=O(r^{-3}).
\tag{11}
\]
The homogeneous degree \(-1\) leading term obeys
\[
\frac12(W_\infty+y\cdot\nabla W_\infty)=0.
\]
Substitution into the unprojected profile equation and multiplication by \(r\), followed by \(r\to\infty\), gives
\[
\boxed{\partial_s w(s,\theta)=0.}
\tag{12}
\]
Thus, under the stated pressure and tail hypotheses, the leading homogeneous tail is stationary in similarity time. This conclusion is conditional: in particular, the pressure decay in (11) must be established, not inferred from the velocity tail alone.

Let \(W_\infty(z)=|z|^{-1}w(\widehat z)\) denote this stationary leading tail. Let \(b_\infty\) solve
\[
\nabla_z\cdot b_\infty
=-\nabla_z\chi\cdot W_\infty.
\tag{13}
\]
Then \(b_\infty\) is independent of \(s\), so its scale-covariant correction has
\[
\mathcal L_{\rm sim}(R^{-1}b_\infty(y/R))=0.
\tag{14}
\]

## 4. Remainder-rate estimate

Assume the scaled tail and its similarity-time derivative satisfy, on the fixed annulus,
\[
\|\widetilde W_R-W_\infty\|_{L^2(A)}
+\|\partial_s\widetilde W_R\|_{L^2(A)}
\le C R^{-\sigma},
\tag{15}
\]
uniformly in \(s\). Let \(\mathcal B\) be a fixed Bogovskii operator on \(A\), bounded from mean-zero \(L^2(A)\) into \(H_0^1(A)\), and take
\[
b_R=\mathcal B[-\nabla\chi\cdot\widetilde W_R].
\]
Linearity and boundedness imply
\[
\|b_R-b_\infty\|_{H^1(A)}
+\|\partial_s b_R\|_{H^1(A)}
\le C R^{-\sigma}.
\tag{16}
\]
Using (9) and the volume scaling \(dy=R^3dz\),
\[
\boxed{
\|\mathcal L_{\rm sim}B_R\|_{L^2_y}
=R^{1/2}\|\partial_s b_R\|_{L^2_z}
\le C R^{1/2-\sigma}.
}
\tag{17}
\]
Therefore the time-varying correction residual tends to zero in \(L^2\), and hence in inhomogeneous \(H^{-1}\), whenever
\[
\boxed{\sigma>\frac12.}
\tag{18}
\]
At \(\sigma=1/2\) this estimate is only bounded; below that threshold it does not imply decay.

The other scale estimates for uniformly bounded \(b_R\) are
\[
\|B_R\|_2=O(R^{1/2}),\qquad
\|\nabla B_R\|_2=O(R^{-1/2}),\qquad
\|\Delta B_R\|_2=O(R^{-3/2}),
\tag{19}
\]
where the last estimate assumes a uniform scaled \(H^2\) bound. In particular,
\[
\|\nu\Delta B_R\|_{H^{-1}}
\le\nu\|\nabla B_R\|_2=O(R^{-1/2}).
\tag{20}
\]

## 5. Residual estimates and what they close

Assume \(|W(y)|\le C|y|^{-1}\), \(|\nabla W(y)|\le C|y|^{-2}\), and that \(b_R\) is uniformly bounded in \(H_0^1(A)\). Write \(U_R=\chi_RW\), so \(V_R=U_R+B_R\).

The omitted tail stress satisfies
\[
\|(1-\chi_R^2)W\otimes W\|_2=O(R^{-1/2}),
\]
because its squared norm is bounded by \(C\int_R^\infty r^2r^{-4}\,dr=O(R^{-1})\). On the correction annulus, \(\|U_R\|_\infty=O(R^{-1})\) and \(\|B_R\|_2=O(R^{1/2})\), hence
\[
\|U_R\otimes B_R\|_2=O(R^{-1/2}).
\]
Also, by interpolation and Sobolev for the zero extension of \(B_R\),
\[
\|B_R\otimes B_R\|_2=\|B_R\|_4^2
\le \|B_R\|_2^{1/2}\|B_R\|_6^{3/2}
\le C\|B_R\|_2^{1/2}\|\nabla B_R\|_2^{3/2}
=O(R^{-1/2}).
\]
Consequently,
\[
\|\mathbb P\nabla\cdot(V_R\otimes V_R-W\otimes W)\|_{H^{-1}}
\le C\|V_R\otimes V_R-W\otimes W\|_2=O(R^{-1/2}).
\tag{21}
\]
The Leray projection is bounded on \(H^{-1}\).

Similarly, \(\|\nabla[(\chi_R-1)W]\|_2=O(R^{-1/2})\) and \(\|\nabla B_R\|_2=O(R^{-1/2})\), so
\[
\|\nu\Delta(V_R-W)\|_{H^{-1}}=O(R^{-1/2}).
\tag{22}
\]
If \(\mathcal L_{\rm sim}W=O(r^{-3})\), the remaining tail transport term satisfies
\[
\|(\chi_R-1)\mathcal L_{\rm sim}W\|_2=O(R^{-3/2}).
\tag{23}
\]
The correction transport term is exactly (17), and vanishes if \(\sigma>1/2\). Thus, under the stated uniform tail and Bogovskii bounds, the projected residual pieces above all tend to zero. The pressure is absent from the Leray-projected equation; the pressure asymptotic is still needed independently to justify leading-tail stationarity (12) and any unprojected pressure reconstruction.

This is a useful localization improvement: the apparent \(O(R^{1/2})\) annular dilation term is not an independent obstruction when the cutoff radius follows a fixed physical radius and the leading tail is stationary.

## 6. Remaining proof obligations

1. Establish the asymptotic expansion (10) and the differentiated remainder estimate (15) for the actual profile, uniformly over similarity time.
2. Derive the stationarity (12) from the exact profile equation with a justified pressure asymptotic; the pressure bound in (11) is a separate nonlocal issue.
3. Verify the mean-zero condition and uniform Bogovskii bounds for the exact scaled source.
4. Control the tail term \((\chi_R-1)\mathcal L_{\rm sim}W\), pressure reconstruction, and every projected nonlinear commutator in the norm required by the actual localization theorem.
5. Verify that the complete localized solution retains the required smooth, divergence-free, finite-energy initial data and exactly zero forcing.

**Conclusion.** A cutoff whose similarity radius grows as \(e^{s/2}\), equivalently whose physical radius is fixed, commutes exactly with the similarity transport generator. Its scale-covariant divergence correction has no dilation residual when the leading \(1/r\) tail is stationary. A remainder decaying faster than \(r^{-3/2}\) in the stated scaled \(L^2\) sense makes the remaining correction-time residual vanish. This closes a specific localization bookkeeping gap, but not the pressure, profile-existence, or full perturbation arguments.


## 7. Compatibility and self-contained stress estimate

The Bogovskii source in (5) is automatically mean-zero:
\[
\int_A \nabla\chi\cdot\widetilde W_R\,dz
=\int_A\nabla\cdot(\chi\widetilde W_R)\,dz=0,
\]
because \(\nabla\cdot\widetilde W_R=0\) and \(\chi\) is compactly supported. Thus the standard fixed-annulus Bogovskii operator is applicable.

For completeness, the nonlinear-stress estimate can be obtained directly. Let \(U_R=\chi_RW\) and \(V_R=U_R+B_R\). Under \(|W(y)|\le C|y|^{-1}\),
\[
\|(1-\chi_R^2)W\otimes W\|_2=O(R^{-1/2}),
\]
since its squared norm is bounded by \(C\int_R^\infty r^2r^{-4}\,dr=O(R^{-1})\). On the correction annulus, \(\|U_R\|_\infty=O(R^{-1})\) and \(\|B_R\|_2=O(R^{1/2})\), so
\[
\|U_R\otimes B_R\|_2=O(R^{-1/2}).
\]
Interpolation and Sobolev for the zero extension of \(B_R\) give
\[
\|B_R\otimes B_R\|_2=\|B_R\|_4^2
\le \|B_R\|_2^{1/2}\|B_R\|_6^{3/2}
\le C\|B_R\|_2^{1/2}\|\nabla B_R\|_2^{3/2}
=O(R^{-1/2}).
\]
Therefore
\[
\|\mathbb P\nabla\cdot(V_R\otimes V_R-W\otimes W)\|_{H^{-1}}
\le C\|V_R\otimes V_R-W\otimes W\|_2
=O(R^{-1/2}).
\]

Likewise, \(\|\nabla[(\chi_R-1)W]\|_2=O(R^{-1/2})\) and \(\|\nabla B_R\|_2=O(R^{-1/2})\), hence
\[
\|\nu\Delta(V_R-W)\|_{H^{-1}}=O(R^{-1/2}).
\]
If \(\mathcal L_{\rm sim}W=O(r^{-3})\), then
\[
\|(\chi_R-1)\mathcal L_{\rm sim}W\|_2=O(R^{-3/2}).
\]
Together with (17), these estimates show that the projected residual pieces decay under the stated assumptions and \(\sigma>1/2\). The pressure is absent from the Leray-projected equation; pressure asymptotics are still required independently for the leading-tail stationarity argument (12) and any unprojected pressure reconstruction.

This supplement supplies the stress and compatibility details referred to in Section 5; it does not remove the tail, pressure, or full-localization hypotheses listed in Section 6.
