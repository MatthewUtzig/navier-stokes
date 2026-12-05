# Sharpness boundary for the profile-energy spectral gap

**Date:** 2026-12-05  
**Status:** Fourier-space sharpness argument for the energy-balance constraint alone; not a profile construction.

Let C=||W||_2^2, B=||grad W||_2^2 and A=||Delta W||_2^2, with the same period-space averaging as in PROFILE_ENERGY_RAYLEIGH_LAPLACIAN_GAP.md. The profile energy identity fixes B/C=m^2=1/(4 nu).

Normalize the spatial Fourier energy measure by dmu(xi)=|What(xi)|^2 dxi/C. Then
\[
\mathbb E_\mu |\xi|^2=m^2,\qquad
\frac AB=\frac{\mathbb E_\mu |\xi|^4}{\mathbb E_\mu |\xi|^2}
=m^2+\frac{\operatorname{Var}_\mu(|\xi|^2)}{m^2}.
\]
Therefore A/B >= m^2=1/(4 nu), and equality would require Fourier energy supported on the sphere |xi|=m. A nonzero L2 function cannot have Fourier support on a measure-zero sphere, so equality is not attained by a nonzero L2 field.

However, the constant is sharp among divergence-free L2 fields satisfying only the energy-balance constraint. To see this, choose smooth Fourier data supported in a narrow annular cap around |xi|=m, away from the axis of a fixed vector a, and set
\[
\widehat W_\epsilon(\xi)=\chi_\epsilon(\xi)(\xi\times a),
\]
with a mirrored cap and conjugate symmetry to make W real. Then xi dot What=0, so W is divergence-free. Normalize its L2 mass and choose the radial thickness tending to zero. The variance of |xi|^2 tends to zero while its mean is fixed at m^2 by a small radial recentering. Hence A/B tends to 1/(4 nu).

This shows the constant in the new Rayleigh gap cannot be improved using only the profile L2 energy identity plus Cauchy/Plancherel. Any stronger lower bound must exploit additional structure from the nonlinear similarity-profile PDE, pressure, periodic-time dynamics, or tail conditions. The Fourier-annulus family is not a solution of that PDE and is not evidence for or against blow-up.

**Logical boundary:** proved sharpness for the relaxed Fourier-moment constraint; not proved sharpness within the class of actual similarity-periodic Navier–Stokes profiles.
