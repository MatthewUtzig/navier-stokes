# DSS pressure estimate: profile versus physical scaling audit

**Date:** 2026-12-05
**Status:** exact change-of-variables and scaling clarification, conditional on the similarity ansatz; not a profile-existence or blow-up theorem.
**Parent:** DSS_L3_TIME_INTEGRATED_PRESSURE_VARIATION.md.

## 1. Similarity variables and notation

Let \(\tau=T-t>0\), \(s=-\log\tau\), and \(y=x/\sqrt{\tau}\). Write
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad
p(t,x)=\tau^{-1}q(s,y).
\]
Throughout this audit, \(W\) and \(q\) are profile fields in \((s,y)\). Their time norms are similarity-time norms, not physical-time norms.

The canonical profile pressure satisfies
\[
-\Delta_y q=\partial_{y_i}\partial_{y_j}(W_iW_j).
\]
For the fixed vector-valued Calderón--Zygmund operator norm \(C_{p,3}\),
\[
\|\nabla_y q(s)\|_{L^3_y}
\le 2C_{p,3}\|W(s)\|_{L^\infty_y}
                 \|\nabla_y W(s)\|_{L^3_y}.
\]

## 2. The period estimate and the role of conjugate exponents

For \(1\le a,b\le\infty\) with \(1/a+1/b=1\), time Hölder on a similarity-time interval gives
\[
\int_0^P\|\nabla_y q(s)\|_3\,ds
\le 2C_{p,3}
\|W\|_{L^a(0,P;L^\infty_y)}
\|\nabla_yW\|_{L^b(0,P;L^3_y)}.
\]
The conjugacy condition is needed for this \(L^1_s\) product estimate. It is not the reason that a full-period profile norm is invariant under physical Navier--Stokes dilation.

## 3. How physical dilation acts on a similarity profile

Use the physical Navier--Stokes scaling
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t).
\]
If the original blow-up time is \(T\) (with initial time zero), the scaled blow-up time is \(T_\lambda=T/\lambda^2\). Set
\[
\tau_\lambda=T_\lambda-t,\quad
s_\lambda=-\log\tau_\lambda,\quad
y_\lambda=x/\sqrt{\tau_\lambda}.
\]
Since \(T-\lambda^2t=\lambda^2\tau_\lambda\), the original similarity variables at \((\lambda x,\lambda^2t)\) satisfy
\[
s=s_\lambda-2\log\lambda,\qquad y=y_\lambda.
\]
Substitution therefore gives the induced profile transformation
\[
\boxed{W_\lambda(s,y)=W(s-2\log\lambda,y),\qquad
q_\lambda(s,y)=q(s-2\log\lambda,y).}
\]

Thus physical dilation is a translation in similarity time for the profile. If \(W\) is \(P\)-periodic, or relative-periodic up to a fixed norm-preserving orthogonal map, every full-period profile \(L^r_sL^m_y\) norm is unchanged by this translation, for every admissible \(r,m\). This invariance does not require conjugate time exponents.

For comparison, the physical-field scaling laws are
\[
\|u_\lambda\|_{L^a_tL^\infty_x}
=\lambda^{1-2/a}\|u\|_{L^a_tL^\infty_x},\qquad
\|\nabla u_\lambda\|_{L^b_tL^3_x}
=\lambda^{1-2/b}\|\nabla u\|_{L^b_tL^3_x}.
\]
Their product is scale-invariant when \(1/a+1/b=1\). These are statements about physical fields \(u,\nabla u\), not the transformation law of the profile fields \(W,\nabla_yW\).

## 4. Exact physical-time/profile identities

The spatial Jacobian is \(dx=\tau^{3/2}dy\), and \(dt=\tau\,ds\). Directly,
\[
\|u(t)\|_{L^\infty_x}=\tau^{-1/2}\|W(s)\|_{L^\infty_y},
\qquad
\|\nabla_xu(t)\|_{L^3_x}=\tau^{-1/2}\|\nabla_yW(s)\|_{L^3_y},
\]
and
\[
\|\nabla_xp(t)\|_{L^3_x}
=\tau^{-1}\|\nabla_yq(s)\|_{L^3_y}.
\]
Consequently, for \(t(s)=T-e^{-s}\),
\[
\int_{t(s_0)}^{t(s_1)}\|\nabla_xp(t)\|_3\,dt
=\int_{s_0}^{s_1}\|\nabla_yq(s)\|_3\,ds,
\]
and
\[
\int_{t(s_0)}^{t(s_1)}
\|u(t)\|_\infty\|\nabla_xu(t)\|_3\,dt
=\int_{s_0}^{s_1}
\|W(s)\|_\infty\|\nabla_yW(s)\|_3\,ds.
\]
These identities are the precise scale-invariant link between the profile pressure estimate and the physical pressure-gradient integral.

## 5. Physical mixed norms are not single-period profile norms

For finite \(a,b\), the exact change of variables gives
\[
\int_{t(s_0)}^T\|u(t)\|_\infty^a\,dt
=\int_{s_0}^\infty e^{(a/2-1)s}\|W(s)\|_\infty^a\,ds,
\]
\[
\int_{t(s_0)}^T\|\nabla_xu(t)\|_3^b\,dt
=\int_{s_0}^\infty e^{(b/2-1)s}\|\nabla_yW(s)\|_3^b\,ds.
\]
The exponential weights are absent only at exponent \(2\). In particular, for a periodic profile, the physical terminal-time \(L^2_tL^\infty_x\) velocity-supremum integral and \(L^2_tL^3_x\) velocity-gradient integral each diverge whenever its corresponding profile period mass is positive and finite. This is compatible with a possible singularity; it is not a regularity contradiction.

Likewise, a finite pressure-variation bound on one similarity period does not imply a finite physical \(L^1_tL^3_x\) pressure-gradient integral all the way to \(T\). If the profile pressure-gradient period mass is positive, the latter accumulates over infinitely many periods. A period bound controls one phase cycle; a uniform phase window across a family still needs the uniform-integrability or quantitative-modulus hypothesis stated in the parent note.

## 6. Corrections and verification boundary

- The exponents \(1-2/a\) and \(1-2/b\) belong to physical mixed norms of \(u\) and \(\nabla u\). They must not be assigned directly to \(W\) and \(\nabla_yW\).
- The profile mixed norms in the phase estimate are \(L^a_sL^\infty_y\) and \(L^b_sL^3_y\), over one similarity period.
- Conjugacy is required by Hölder; profile full-period dilation invariance follows from the similarity-time shift.
- The identities above assume the stated similarity representation and enough regularity for the norms and changes of variables. They do not prove that a profile exists, that a numerical certificate is valid, or that a physical solution blows up.

**Classification:** exact scaling audit and conditional change-of-variables lemma; no profile construction or blow-up theorem.
