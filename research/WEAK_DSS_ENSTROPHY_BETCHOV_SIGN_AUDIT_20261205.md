# Weak DSS enstrophy/Betchov sign and matrix-algebra audit

**Scope:** independently check the pointwise matrix identities and the sign convention connecting the weak enstrophy balance to the Betchov cubic-strain identity. This audit does not replace the separate weak-regularity and cutoff arguments.

## Vorticity equation and enstrophy sign

For the backward self-similar convention used by the repository, the vorticity equation is

\[
\partial_s\Omega+\Omega+\tfrac12(y\cdot\nabla)\Omega+(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W=\Delta\Omega.
\]

Pairing with \(\Omega\), the transport term vanishes by divergence-free integration by parts. The drift term contributes

\[
\tfrac12\int (y\cdot\nabla\Omega)\cdot\Omega=-\tfrac34\|\Omega\|_2^2,
\]

so the linear terms combine to \(+\tfrac14\|\Omega\|_2^2\). The diffusion term is \(\|\nabla\Omega\|_2^2\), and the antisymmetric part of \(\nabla W\) drops out of \(\Omega\cdot(\nabla W)\Omega\). Thus

\[
\tfrac12\frac{d}{ds}\|\Omega\|_2^2+\|\nabla\Omega\|_2^2+\tfrac14\|\Omega\|_2^2-\int\Omega\cdot S\Omega=0.
\]

After the twisted-periodic endpoint cancellation,

\[
\overline{\int\Omega\cdot S\Omega}=A+B/4.
\]

## Pointwise matrix decomposition

Write \(G=\nabla W=S+K\), with \(S^T=S\), \(\operatorname{tr}S=0\), and

\[
K=\tfrac12\begin{pmatrix}0&-\Omega_3&\Omega_2\\\Omega_3&0&-\Omega_1\\-\Omega_2&\Omega_1&0\end{pmatrix}.
\]

Then

\[
K^2=\tfrac14(\Omega\otimes\Omega-|\Omega|^2I),\qquad
\operatorname{tr}(SK^2)=\tfrac14\Omega\cdot S\Omega.
\]

Because the trace of a product of a symmetric and an antisymmetric matrix vanishes, cyclicity gives

\[
\operatorname{tr}(G^3)=\operatorname{tr}(S^3)+3\operatorname{tr}(SK^2)
=\operatorname{tr}(S^3)+\tfrac34\Omega\cdot S\Omega.
\]

The divergence-free Betchov identity \(\int\operatorname{tr}(G^3)=0\), when justified by the weak-class density argument in the separate Betchov note, therefore gives

\[
\overline{\int\operatorname{tr}(S^3)}=-\tfrac34(A+B/4).
\]

Thus the negative sign in the cubic-strain lower bound is consistent with the vorticity/enstrophy convention above.

## Weak-class caveats

- The pointwise matrix identities are algebraic and hold wherever the weak derivatives are defined.
- The enstrophy pairing, transport cancellation, time chain rule, and twisted-periodic endpoint cancellation require the integrability and cutoff arguments in WEAK_DSS_ENSTROPHY_IDENTITY_20261205_GPT62.md and its independent audit.
- The integrated Betchov identity requires the divergence-free Schwartz density/continuity argument in NS_WEAK_DSS_BETCHOV_CUBIC_STRAIN_IDENTITY_20261205T2145Z_GPT62.md.
- This audit verifies signs and factors only; it does not prove either weak identity from scratch, establish profile existence, or prove blow-up.