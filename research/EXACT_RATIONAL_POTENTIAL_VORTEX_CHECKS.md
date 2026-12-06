# Exact-rational regression checks for the cylindrical potential-vortex model

**Status:** independently executable algebraic regression; not a symbolic proof and not a blowup result.

The axisymmetric pure-swirl ansatz `u=f(r)e_theta` has

- radial acceleration `-f^2/r`,
- azimuthal vector Laplacian `f'' + f'/r - f/r^2`,
- axial vorticity `(1/r) d(r f)/dr`.

For `f=c/r`, the vector Laplacian vanishes for `r>0`, and `p=-c^2/(2r^2)` balances the radial acceleration. For the smooth core `f=c r/(r^2+a^2)`, the same pressure balance holds, while

`Delta u = -8 c a^2 r/(r^2+a^2)^3 e_theta`,

`omega_z = 2 c a^2/(r^2+a^2)^2`.

The circulation is independent of the core radius:

`2 pi integral_0^infty r omega_z dr = 2 pi c`.

The regularized core still has infinite energy per unit axial length because its far-field tail is `c/r`. More precisely, for a cylinder of radius `R`,

`E_core(R)/L = 2*pi integral_0^R |f(r)|^2 r dr`

`= pi*c^2*(log((R^2+a^2)/a^2) + a^2/(R^2+a^2) - 1)`,

which grows like `2*pi*c^2*log(R/a)` as `R` tends to infinity. For the singular potential vortex, the annular energy per unit length between `epsilon` and `R` is `2*pi*c^2*log(R/epsilon)`. Thus smoothing the axis does not fix the infinite-energy obstruction; axial localization and a divergence-free matching field remain essential.

The time derivative of the shrinking-core profile is

`partial_t f = -2 c a r a_dot/(r^2+a^2)^2`.

The script `check_potential_vortex_exact.py` evaluates the differential identities at four rational sample points with Python's exact `Fraction` arithmetic. This is useful as a dependency-free regression check on the ARM64 workers, but finite sampling is not a proof of the identities for every `r,a,c`; the displayed derivations are still required. The circulation formula is verified by the elementary antiderivative `integral r/(r^2+a^2)^2 dr = -1/(2(r^2+a^2))`.

The model remains inadmissible as a classical finite-energy 3D blowup example: `c/r` is singular on the axis, and a nonzero z-independent cylindrical field has infinite axial energy. A finite axial cutoff must be accompanied by a divergence-free construction and a full residual/pressure estimate. No such construction is supplied here.

Run:

```sh
python3 -B research/check_potential_vortex_exact.py
python3 -B -m unittest discover -s research -p 'test_potential_vortex_exact.py' -v
```
