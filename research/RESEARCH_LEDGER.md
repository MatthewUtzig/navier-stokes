

## 2026-12-05 late session — D19 resonance and vector coupling

- Derived the exact D19 plus half-period screw selection rule for the Alpöge–Buckmaster profile: m=19j, n congruent to j mod 2.
- Proved that the odd pressure mean-resonance subspace is absent through radial order k=18; the first possible mean is k=19, ell=39, |m|=38.
- Corrected the applicability of the unrestricted axisymmetric l=1/L=3 log-resonance example: its l=1 velocity tail and pressure dipole are excluded by the candidate's half-turn symmetry.
- Constructed divergence-free poloidal model modes at (a,ell,m,n)=(9,19,19,1) and (10,20,19,-1). Corrected exact Gaussian-rational differentiation gives cross source (6403/210) cos(theta) sin(theta)^38 exp(i38phi), with a positive exact projection onto (k,ell,m,n)=(19,39,38,0); the earlier stale expected polynomial was caught and replaced.
- Added exact-integer/rational checkers for both the symmetry selection rule and the vector coupling. These verify algebra only, not the actual profile coefficients or the full source sum.
- Hardened Moana admission policy to require aarch64 and .24xlarge instance suffix; dispatch remains disabled because only two physical .24xlarge endpoints are currently identified and the private X48↔X24 route/worker enrollment is unverified.


## 2026-12-05 — D19 pressure stress-multipole improvement

- Derived the divergence-free stress identity (\partial_iU_j\partial_jV_i+\partial_iV_j\partial_jU_i=\partial_i\partial_j(U_jV_i+V_jU_i)).
- Proved that at the resonant homogeneity (\lambda_1+\lambda_2=L+1), the annular harmonic projection equals a logarithmic radial factor times a stress-Hessian moment; the boundary flux terms cancel exactly between the two spheres.
- Extended the identity to opposite logarithmic-radius Fourier modes, giving a gradient-free representation of the complete D19 order-19, (L=39), (m=38), zero-frequency pressure coefficient.
- Added a separate exact-rational stress-Hessian checker, sharing the existing polynomial arithmetic helpers but using a different contraction identity from the gradient-matrix calculation. It recovers (C=6403/210) from the stress moment for the (9,10) poloidal model pair and computes the associated pressure-log coefficient (C/79=6403/16590).
- This improves the certificate-facing computation by replacing profile-gradient contractions with profile-value/stress-Hessian contractions. It does not evaluate the actual certificate coefficients or prove that the full resonant sum is nonzero.


## 2026-12-05 — D19 stress-multipole spectral truncation theorem

- Computed the Cartesian Hessian of \(H_{39,38}=z(x+iy)^{38}\) and proved the uniform bound \(\sup_{S^2}\|D^2H\|_F\leq76\sqrt{1370}\).
- Derived explicit \(O((N+1)^{-\alpha})\) angular spectral-tail and \(O((1+\xi_{M+1}^2)^{-\alpha/2})\) log-periodic Fourier-tail bounds for the ordered stress-multipole coefficient.
- Combined the bounds over all 20 ordered radial splits \(a+b=19\) to obtain a finite approximation plus certified tail \(E_{N,M}\).
- Established the exact nonvanishing criterion \(|\mathcal R_{N,M}|>E_{N,M}\Rightarrow\mathcal R_{39,38}^{(0)}\neq0\).
- Added an exact-integer checker for the Hessian constant. The theorem is conditional on profile-coefficient Sobolev norms; those norms and the finite truncated coefficient remain to be extracted from the certificate.
