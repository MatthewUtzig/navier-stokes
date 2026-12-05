

## 2026-12-05 — D19 candidate-specific pressure channel

**Established exact algebra:** the candidate's D19 spatial symmetry plus half-period screw law imposes m=19j and n congruent to j modulo 2. In the odd resonant pressure hierarchy ell=2k+1, the zero-log-frequency invariant subspace vanishes through k=18. The first possible mean resonance is k=19, ell=39, |m|=38, n=0.

**Established exact model calculation:** a divergence-free poloidal pair at radial orders a=9 and b=10, angular modes (19,19) and (20,19), and logarithmic frequencies +1 and -1 has exact cross source \\( (6403/210)\cos\theta\sin^{38}\theta e^{i38\phi} \\), with a positive exact projection onto (ell,m,n)=(39,38,0). The corrected Gaussian-rational checker verifies both divergence constraints, the source polynomial, and the beta integral. An earlier stale expected polynomial was caught by running the checker and replaced; see DSS_D19_FIRST_ALLOWED_VECTOR_PRESSURE_COUPLING_20261205.md.

**Classification:** proved selection rule and proved nonzero model-pair coefficient. Not a theorem about the exact Alpöge–Buckmaster profile: actual coefficient amplitudes and the complete order-19 source sum remain unverified. No blow-up conclusion follows from this calculation.


## 2026-12-05 — phase-averaged DSS vorticity-tail coercivity

- **Classification:** conditional quantitative lemma, not an unconditional blow-up result.
- **Statement:** if a DSS profile has a nonzero periodic leading vorticity tail of period mass \(m^2\), and its exterior remainder satisfies \(P^{-1}\int_0^P\|\mathcal R(s)\|_{L^2(r\ge r_0)}^2ds\le\eta_{r_0}^2/r_0\) with \(P\eta_{r_0}^2\le m^2/4\), then \(P^{-1}\int_0^P\|\nabla W(s)\|_2^2ds\ge m^2/(4Pr_0)\).
- **Stability consequence:** under full-time \(\dot H^1\) convergence of the rescaled solution to the profile, repeated phases give \(\limsup_{t\uparrow T}(T-t)^{1/4}\|\nabla u(t)\|_2\ge m/(4\sqrt{Pr_0})\).
- **Not established here:** existence of the profile, positivity/computation of \(m\), the averaged remainder bound, or the numerical certificate.
