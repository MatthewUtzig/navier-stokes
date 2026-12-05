# DSS enstrophy cutoff-flux certificate bounds

This reference tool propagates pointwise profile envelopes into explicit bounds for the three cutoff errors in the localized DSS enstrophy identity.

## Assumptions

On the shell \(R\leq |y|\leq2R\), assume

\[
|W(y)|\leq C_W |y|^{-1},\qquad
|\Omega(y)|\leq C_\Omega |y|^{-2},\qquad
|\nabla\Omega(y)|\leq C_{\nabla\Omega}|y|^{-3}.
\]

Let \(\chi_R\) equal one on \(B_R\), vanish outside \(B_{2R}\), and satisfy

\[
|\nabla\chi_R|\leq c_\chi/R,\qquad
|y\cdot\nabla\chi_R|\leq2c_\chi.
\]

The viscosity is \(\nu>0\).

## Cutoff-error bounds

The dilation error is bounded by

\[
\left|\frac14\int(y\cdot\nabla\chi_R)|\Omega|^2\right|
\leq \frac{13c_\chi C_\Omega^2}{R}.
\]

The transport error satisfies

\[
\left|\frac12\int(W\cdot\nabla\chi_R)|\Omega|^2\right|
\leq \frac{39}{8}\frac{c_\chi C_W C_\Omega^2}{R^3}.
\]

The viscous cutoff error satisfies

\[
\nu\left|\int\nabla\chi_R\cdot(\Omega\cdot\nabla\Omega)\right|
\leq \frac{39}{8}\frac{c_\chi\nu C_\Omega C_{\nabla\Omega}}{R^3}.
\]

The constants use only rational upper bounds \(4\pi<13\) and \(3\pi/2<39/8\). Thus the total cutoff error is bounded by

\[
\frac{13c_\chi C_\Omega^2}{R}
+\frac{39c_\chi}{8R^3}
\left(C_WC_\Omega^2+\nu C_\Omega C_{\nabla\Omega}\right),
\]

which tends to zero as \(R\to\infty\).

## Spherical boundary-flux bounds

The corresponding boundary terms at radius \(R\) satisfy

\[
R\int_{\partial B_R}|\Omega|^2
\leq\frac{13C_\Omega^2}{R},
\]

\[
\int_{\partial B_R}|W||\Omega|^2
\leq\frac{13C_WC_\Omega^2}{R^3},
\]

\[
\nu\int_{\partial B_R}|\Omega||\nabla\Omega|
\leq\frac{13\nu C_\Omega C_{\nabla\Omega}}{R^3}.
\]

## Implementation

- dss_cutoff_flux_bounds.py computes exact rational upper bounds.
- test_dss_cutoff_flux_bounds.py checks the constants, radius decay, and invalid-input rejection.

Run:

    python3 research/test_dss_cutoff_flux_bounds.py
    python3 research/dss_cutoff_flux_bounds.py --Cw 1 --COmega 2 --Cgrad 3 --nu 1 --chi-slope 2 --R 10

## Crucial scope boundary

This tool does not prove the pointwise envelopes. In particular, a bound \(W=O(|y|^{-1})\) does not imply \(\Omega=O(|y|^{-2})\) or \(\nabla\Omega=O(|y|^{-3})\). Those derivative estimates, or alternative integral tail estimates, must be established independently for the actual profile.

The output is a conditional cutoff-flux certificate: if the input envelopes and cutoff assumptions are proved, then the cutoff errors vanish and the whole-space enstrophy identity follows under the remaining integrability and periodicity hypotheses. The tool does not evaluate the authors' unavailable profile or certificate.
