# Unforced Navier–Stokes blowup: certificate and verifier audit

**Date:** 2026-12-05  
**Status:** proof-verification audit; not a proof of blowup and not a disproof.

## 1. Scope

This note audits the reproducibility of the Buckmaster–Alpöge unforced three-dimensional Navier–Stokes construction and the public independent-verifier scaffold. It separates the paper's analytic tracking implication from the numerical/profile certificate needed to establish the construction.

Target equations:
\[
\partial_t u+(u\cdot\nabla)u-\nu\Delta u+\nabla p=0,
\qquad \nabla\cdot u=0,\quad \nu>0.
\]

The zero-forcing condition is essential. Forced blowup constructions, weak-solution nonuniqueness, Euler blowup, and modified models do not substitute for this target.

## 2. The paper's tracking estimate already implies the claimed gradient blowup

Set \(\tau=T-t\), \(s=-\log\tau\), \(y=x/\sqrt{\tau}\), and write
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad
u_T^*(t,x)=\tau^{-1/2}W(s,y).
\]
Since \(dx=\tau^{3/2}dy\) and \(\nabla_x=\tau^{-1/2}\nabla_y\) on the similarity profiles,
\[
\|\nabla_x u(t)\|_{L^2_x}
=\tau^{-1/4}\|\nabla_y U(s)\|_{L^2_y}.
\]

The whole-space estimate in Theorem 1.1,
\[
\|\nabla_x(u-u_T^*)\|_{L^2(\mathbb R^3)}
\le C\tau^{\kappa-1/4},\qquad \kappa>0,
\]
therefore gives
\[
\|\nabla_y(U-W)\|_{L^2_y}\le C\tau^\kappa.
\]
If the profile has a uniform nondegeneracy bound
\[
c_W:=\inf_s\|\nabla W(s)\|_{L^2_y}>0,
\]
then, for sufficiently small \(\tau\),
\[
\|\nabla_x u(t)\|_2
\ge \tau^{-1/4}(c_W-C\tau^\kappa)
\ge \frac{c_W}{2}\tau^{-1/4}.
\]

Thus the stated gradient-\(L^2\) tracking estimate is sufficient for the whole-space blowup inference. A stronger \(C^1(K)\) tracking estimate is not needed for this particular implication.

For the periodic construction, Theorem 1.1 gives a local \(H^1(B_{1/16})\) estimate in physical variables. Under the same similarity change, its gradient component becomes a comparison on the expanding ball
\[
B_{1/(16\sqrt{\tau})}
\]
with similarity-coordinate error bounded by \(C\tau^\kappa\). If the profile gradient has a uniform \(L^2\) tail bound, its norm on these expanding balls approaches the full profile norm uniformly in phase. The same lower-bound argument then yields local physical gradient growth of order \(\tau^{-1/4}\).

**Separate lemma obligation:** justify \(c_W>0\) from the precise profile hypotheses. A suitable route is: spatial decay plus \(\|\nabla W(s_0)\|_2=0\) forces \(W(s_0)=0\); uniqueness for the smooth profile evolution then forces the profile to vanish identically, contradicting nontriviality. Continuity and periodicity up to an orthogonal transformation then give a positive minimum over one phase period. The exact uniqueness class and decay hypotheses must be stated.

This is a conditional deduction from the paper's tracking estimates and profile nondegeneracy. It does **not** independently establish existence of the profile or validate the numerical certificate.
## 6. Next research actions

1. Obtain the certificate payload from the authors or an official release and verify its hash before trusting any result.
2. If it remains unavailable, reconstruct the numerical profile and certificate inputs from the paper's algorithm, recording every missing parameter rather than guessing.
3. Extend an independent verifier so that it recomputes the B.1–B.4 quantities instead of checking supplied assertions.
4. Formalize the tracking-to-blowup reduction as a separate conditional theorem, including the exact profile nondegeneracy and tail hypotheses.
5. Keep the unforced claim classified as **unverified** until the exact certificate and the complete analytic-to-numerical argument have been independently checked.

## 7. Evidence classification

- **Paper claim:** finite-time blowup for smooth unforced data, with the stated similarity-profile tracking estimates.
- **Conditional deduction:** the paper's gradient-`L^2` tracking estimate plus uniform positive profile gradient norm implies a `(T-t)^(-1/4)` lower bound for the physical gradient norm.
- **Repository fact:** the public upstream repository does not currently publish the certificate payload corresponding to the stated hash.
- **Verifier audit:** the public independent-verifier code implements useful structural and partial interval checks, but does not yet independently recompute the central B.3 cell and matrix obligations.
- **Unresolved:** existence and certification of the required profile, the complete finite-dimensional inequalities, and full correspondence between the written theorem and its formalization.

## Sources checked (2026-12-05)

- Buckmaster–Alpöge paper and Appendix B: https://github.com/tristanbuckmaster/navier-stokes/blob/main/paper/finite-time-blow-up-navier-stokes.pdf
- Upstream repository and README: https://github.com/tristanbuckmaster/navier-stokes
- Comparator theorem-name manifests: https://github.com/tristanbuckmaster/navier-stokes/tree/main/lean
- Independent verifier README: https://github.com/JCMax1A1/ns-cert-verifier
- Independent verifier implementation: https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py

**Conclusion:** The L2 tracking step is a tractable conditional reduction. The decisive remaining bottleneck is the missing, hash-committed numerical certificate and a verifier that independently recomputes every central Appendix B inequality. No claim is made here that the Clay problem is settled.
