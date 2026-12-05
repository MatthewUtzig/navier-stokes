

## 2026-12-05 — D19 candidate-specific pressure channel

**Established exact algebra:** the candidate's D19 spatial symmetry plus half-period screw law imposes m=19j and n congruent to j modulo 2. In the odd resonant pressure hierarchy ell=2k+1, the zero-log-frequency invariant subspace vanishes through k=18. The first possible mean resonance is k=19, ell=39, |m|=38, n=0.

**Established exact model calculation:** a divergence-free poloidal pair at radial orders a=9 and b=10, angular modes (19,19) and (20,19), and logarithmic frequencies +1 and -1 has exact cross source \\( (6403/210)\cos\theta\sin^{38}\theta e^{i38\phi} \\), with a positive exact projection onto (ell,m,n)=(39,38,0). The corrected Gaussian-rational checker verifies both divergence constraints, the source polynomial, and the beta integral. An earlier stale expected polynomial was caught by running the checker and replaced; see DSS_D19_FIRST_ALLOWED_VECTOR_PRESSURE_COUPLING_20261205.md.

**Classification:** proved selection rule and proved nonzero model-pair coefficient. Not a theorem about the exact Alpöge–Buckmaster profile: actual coefficient amplitudes and the complete order-19 source sum remain unverified. No blow-up conclusion follows from this calculation.


## 2026-12-05 — D19 resonant pressure stress-multipole identity

**Established exact identity:** for divergence-free homogeneous fields (U=r^{-\lambda_1}F), (V=r^{-\lambda_2}G), and a harmonic solid polynomial (H_L), when (\lambda_1+\lambda_2=L+1), the annular resonant pressure moment equals the logarithmic radial factor times the stress-Hessian integral (\int_{S^2}(F_jG_i+G_jF_i)\partial_{ij}\overline{H_L}\,d\omega). Boundary fluxes cancel because they are radius-independent. The identity extends to opposite log-periodic Fourier modes.

**Established exact model evaluation:** the (a,b)=(9,10), (ell,m)=(19,19),(20,19), (n,-n)=(1,-1) model pair gives polar stress moment (J=60474625179628676606590976/550302524703764553262917375), target-harmonic polar norm (N), and (J/N=6403/210). For (-\Delta p=S), the corresponding unnormalized L=39 pressure-log coefficient is (6403/16590). The separate stress-Hessian checker (sharing exact polynomial arithmetic helpers) verifies the trace-free target Hessian, stress polynomial, exact beta-moment integral, and coefficient.

**Classification:** exact stress-multipole identity and exact model-pair coefficient only. The actual profile coefficients and complete order-19 sum remain unknown; no blow-up conclusion follows.

Companion files: `DSS_D19_RESONANT_PRESSURE_STRESS_MULTIPOLE_IDENTITY_20261205.md` and `check_dss_d19_pressure_stress_multipole.py`.
