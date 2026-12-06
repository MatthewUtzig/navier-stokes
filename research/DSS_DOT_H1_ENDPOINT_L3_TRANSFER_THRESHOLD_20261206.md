# Sharp \dot H^1-to-physical-\(L^3\) transfer threshold

**Date:** 2026-12-06
**Status:** sharp norm-level transfer lemma; not a Navier–Stokes counterexample or blow-up theorem.
**Purpose:** determine exactly what the Alpöge–Buckmaster Theorem 1.1 convergence rate does and does not imply for the Escauriaza–Seregin–Šverák \(L^\infty_tL^3_x\) endpoint.

## 1. The available stability estimate

Write \(\tau=T-t=e^{-s}\), \(y=x/\sqrt{\tau}\), and let
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad
v(s,y)=U(s,y)-W(s,y),
\]
where \(W\) is the relative-periodic profile.

The whole-space version of Theorem 1.1 supplies constants \(A>0\) and
\(0<\kappa<1/4\) such that
\[
\|\nabla_y v(s)\|_{L^2(\mathbb R^3)}
\leq A e^{-\kappa s}.
\tag{1.1}
\]
By homogeneous Sobolev,
\[
\|v(s)\|_{L^6(\mathbb R^3)}
\leq C_S A e^{-\kappa s}.
\tag{1.2}
\]

The \(L^3\) norm is invariant under the Navier–Stokes velocity dilation.
To transfer a profile \(L^3\) lower bound on the expanding similarity ball
\[
B_{R(s)},\qquad R(s)=\delta e^{s/2},
\]
one needs control of \(\|v(s)\|_{L^3(B_{R(s)})}\).

The direct \(L^6\)-to-\(L^3\) estimate gives
\[
\|v(s)\|_{L^3(B_{R(s)})}
\leq |B_{R(s)}|^{1/6}\|v(s)\|_6
\leq C\delta^{1/2}e^{(1/4-\kappa)s}.
\tag{1.3}
\]
Thus this route gives a uniform error only if \(\kappa\geq1/4\).
The theorem's stated range \(0<\kappa<1/4\) does not meet that threshold.

## 2. A sharper estimate if the physical error has bounded energy

Let
\[
e(t,x)=u(t,x)-\tau^{-1/2}W(s,x/\sqrt{\tau})
       =\tau^{-1/2}v(s,x/\sqrt{\tau}).
\]
For this section only, assume the additional bound
\[
\sup_{t<T}\|e(t)\|_{L^2_x}\leq M.
\tag{2.1}
\]
This is an extra hypothesis, not a consequence asserted here of (1.1).
The profile itself may have a non-\(L^2\) \(r^{-1}\) tail, so the existence
of this global error norm must be checked separately.

The scaling gives
\[
\|v(s)\|_2=\tau^{-1/4}\|e(t)\|_2
\leq M e^{s/4}.
\]
The three-dimensional Gagliardo–Nirenberg inequality and (1.1) then imply
\[
\begin{aligned}
\|e(t)\|_3=\|v(s)\|_3
&\leq C_{GN}\|v(s)\|_2^{1/2}\|\nabla_yv(s)\|_2^{1/2}\\
&\leq C_{GN}M^{1/2}A^{1/2}
       e^{(1/8-\kappa/2)s}.
\end{aligned}
\tag{2.2}
\]
This improves the growth exponent in (1.3), but the uniform-transfer
threshold is still exactly
\[
\boxed{\kappa\geq\frac14.}
\tag{2.3}
\]

## 3. Sharpness below the threshold

The threshold in (2.3) cannot be lowered using only (1.1) and the
additional physical \(L^2\) bound (2.1).

Choose a nonzero divergence-free
\(\phi\in C_c^\infty(\{z:1<|z|<2\};\mathbb R^3)\).
For example, take
\[
\phi(z)=\nabla_z\times\bigl(\chi(|z|)a\bigr),
\]
where \(a\neq0\) is constant and
\(\chi\in C_c^\infty((1,2))\) is chosen nonconstant.

For \(0<\kappa<1/4\), set
\[
\lambda_s=e^{-(\kappa+1/4)s},\qquad
v_s(y)=\varepsilon e^{s/4}\lambda_s^{3/2}
                         \phi(\lambda_s y),
\tag{3.1}
\]
with fixed, arbitrarily small \(\varepsilon>0\). Each \(v_s\) is smooth,
divergence-free, and compactly supported on an annulus.

Direct scaling gives
\[
\begin{aligned}
\|\nabla_yv_s\|_2
  &=\varepsilon e^{-\kappa s}\|\nabla\phi\|_2,\\
\|v_s\|_6
  &=\varepsilon e^{-\kappa s}\|\phi\|_6,\\
\|v_s\|_2
  &=\varepsilon e^{s/4}\|\phi\|_2,\\
\|v_s\|_3
  &=\varepsilon e^{(1/8-\kappa/2)s}\|\phi\|_3.
\end{aligned}
\tag{3.2}
\]

Define its physical rescaling
\[
e_s(x)=e^{s/2}v_s(e^{s/2}x).
\]
Then
\[
\begin{aligned}
\|e_s\|_2&=\varepsilon\|\phi\|_2,\\
\|e_s\|_3&=\varepsilon e^{(1/8-\kappa/2)s}\|\phi\|_3,\\
\|\nabla_xe_s\|_2
  &=\varepsilon e^{(1/4-\kappa)s}\|\nabla\phi\|_2.
\end{aligned}
\tag{3.3}
\]

Consequently, for every \(0<\kappa<1/4\), this family has:

- bounded (and arbitrarily small) physical \(L^2\) norm;
- exponentially decaying similarity-space \(\dot H^1\) and \(L^6\) norms at rate \(e^{-\kappa s}\);
- unbounded physical \(L^3\) norm, growing like
  \(e^{(1/8-\kappa/2)s}\).

Its physical support lies in an annulus of radii comparable to
\[
e^{-(1/4-\kappa)s}.
\]
For \(0<\kappa<1/4\), this annulus shrinks toward the singular point,
but remains asymptotically outside the similarity core of radius
\(O(e^{-s/2})\) and inside any fixed outer physical ball. It is therefore
an intermediate-scale concentration mode on the expanding similarity
annulus.

The family saturates the exponent in (2.2). It proves sharpness of the
norm-transfer threshold, not existence of a Navier–Stokes solution with
this error.

## 4. Consequence for the DSS endpoint audit

A nonzero \(r^{-1}\) profile tail gives logarithmic growth of the profile's
critical \(L^3\) norm. To transfer that lower bound to the exact solution,
one needs the error to be uniformly bounded in \(L^3\) on the expanding
similarity balls (or another estimate that serves the same purpose).

Theorem 1.1's rate \(0<\kappa<1/4\) does not provide that bound by
similarity \(\dot H^1\) convergence alone. Even adding a bounded physical
\(L^2\) error does not close the gap: (3.1)–(3.3) give a divergence-free
norm-level family for which the physical error \(L^3\) norm diverges.

Therefore the profile-tail argument needs at least one additional input:

1. a direct uniform \(L^3\) bound for the solution-to-profile error on the
   expanding annuli;
2. a similarity \(\dot H^1\) convergence rate at least \(e^{-s/4}\);
3. a weighted or annular estimate that excludes the intermediate-scale
   concentration in (3.1); or
4. a PDE-derived structural estimate giving the required transfer without
   a global \(L^3\) error bound.

The stronger uniform physical \(H^1\)-error hypothesis used in
DSS_ESS_NONINTEGRABLE_TAIL_CONSTRAINT_20261206.md is sufficient, but it
must not be inferred from (1.1).

This does **not** refute Theorem 1.1 or the claimed blow-up construction.
It identifies a sharp limitation of this particular \(L^3\)-endpoint
transfer argument. The separate conditional \(L^8_tL^4_x\) and
\(L^4_tL^2_x\) critical-norm accumulation results are unaffected.

## 5. Verification scope

The companion checker verifies the exact scaling exponents and the
sharp threshold \(\kappa=1/4\) using rational arithmetic. It does not
verify the Navier–Stokes equation, the profile certificate, or the
existence of a solution-to-profile error with the model form (3.1).

**Research conclusion:** for the actual theorem range \(0<\kappa<1/4\),
the \(L^3\) transfer gap is real at the level of the stated function
spaces. A direct PDE or weighted-annular estimate is needed to close it.
