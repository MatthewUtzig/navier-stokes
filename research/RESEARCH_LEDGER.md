

## 2026-12-05 late session — D19 resonance and vector coupling

- Derived the exact D19 plus half-period screw selection rule for the Alpöge–Buckmaster profile: m=19j, n congruent to j mod 2.
- Proved that the odd pressure mean-resonance subspace is absent through radial order k=18; the first possible mean is k=19, ell=39, |m|=38.
- Corrected the applicability of the unrestricted axisymmetric l=1/L=3 log-resonance example: its l=1 velocity tail and pressure dipole are excluded by the candidate's half-turn symmetry.
- Constructed divergence-free poloidal model modes at (a,ell,m,n)=(9,19,19,1) and (10,20,19,-1). Corrected exact Gaussian-rational differentiation gives cross source (6403/210) cos(theta) sin(theta)^38 exp(i38phi), with a positive exact projection onto (k,ell,m,n)=(19,39,38,0); the earlier stale expected polynomial was caught and replaced.
- Added exact-integer/rational checkers for both the symmetry selection rule and the vector coupling. These verify algebra only, not the actual profile coefficients or the full source sum.
- Hardened Moana admission policy to require aarch64 and .24xlarge instance suffix; dispatch remains disabled because only two physical .24xlarge endpoints are currently identified and the private X48↔X24 route/worker enrollment is unverified.


## 2026-12-05 — phase-averaged vorticity-tail coercivity

Derived the exact identity \(\|r^{-2}B(s-2\log r,\theta)\|_{L^2([0,P]\times\{|y|\ge r_0\})}^2=m^2/r_0\) for a periodic spherical vorticity moment of mass \(m^2>0\). A phase-averaged exterior \(L^2\) remainder bound with \(P\eta_{r_0}^2\le m^2/4\) then yields \(P^{-1}\int_0^P\|\nabla W(s)\|_2^2ds\ge m^2/(4Pr_0)\). Under full-time \(\dot H^1\) profile stability, repeated phases give a quantitative subsequential physical gradient blow-up lower bound. Added an exact-rational checker. This remains conditional on the certified tail, positive period mass, averaged remainder estimate, and stability theorem; none of those external proof inputs is verified by the checker.
