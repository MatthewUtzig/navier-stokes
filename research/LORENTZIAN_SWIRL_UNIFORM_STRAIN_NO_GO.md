# Exact obstruction for a Lorentzian swirl core under uniform radial strain

**Branch:** `research/interface-jump-audit`
**Question:** Can the regularized potential-vortex profile (f(r,t)=c r/(r^2+a(t)^2)) remain an exact solution of the axisymmetric swirl equation when coupled to a spatially uniform incompressible radial strain (u_r=-\sigma(t)r/2), with no axial dependence?

## 1. Swirl equation

For axisymmetric flow with no theta dependence, the azimuthal component obeys
[
\partial_t f+u_r\partial_r f+\frac{u_r}{r}f
=\nu\left(\partial_{rr}f+\frac1r\partial_r f-\frac{f}{r^2}\right).
]
The axial velocity does not enter this equation when the fields are z-independent.

Take
[
f(r,t)=\frac{cr}{r^2+a(t)^2},\qquad u_r=-\frac{\sigma(t)}2r.
]
This radial velocity is divergence-free only when paired with (u_z=\sigma z), which is an unbounded affine strain and not a finite-energy global flow.

## 2. Exact derivatives

Writing (D=r^2+a^2),
[
\partial_a f=-\frac{2car}{D^2},\quad
\partial_r f=\frac{c(a^2-r^2)}{D^2}.
]
The vector swirl Laplacian is
[
\partial_{rr}f+\frac1r\partial_r f-\frac{f}{r^2}
=-\frac{8ca^2r}{D^3}.
]
The full material swirl derivative simplifies exactly:
[
\partial_t f+u_r\partial_r f+\frac{u_r}{r}f
=-\frac{cr(2a\dot a+\sigma a^2)}{D^2}.
]
Thus the PDE residual (left side minus right side) is
[
\mathcal R(r,t)
=-\frac{cr(2a\dot a+\sigma a^2)}{D^2}
+\frac{8\nu ca^2r}{D^3}.
]

## 3. No-go statement for this one-parameter ansatz

Assume (c\ne0), (a>0), and (\nu>0). Exact equality for every (r>0) would require
[
(2a\dot a+\sigma a^2)(r^2+a^2)=8\nu a^2
\quad\text{for every }r>0.
]
The left side is affine in (r^2). Its coefficient of (r^2) forces
(2a\dot a+\sigma a^2=0), after which the constant right side remains strictly positive. Contradiction.

**Conclusion:** the Lorentzian regularized potential-vortex core cannot solve the exact unforced swirl equation under uniform radial strain with a single evolving core-radius parameter. Choosing the dimensional balance (sigma a^2\sim\nu) cannot remove the residual at all radii.

This is a rigorous obstruction to this ansatz, not to axisymmetric Navier–Stokes blow-up generally.

## 4. What must change

A viable construction would need at least one additional degree of freedom:
- a time-dependent radial shape beyond (a(t));
- nonuniform radial/axial strain with controlled z-dependence;
- a non-Lorentzian core profile solving a diffusion-stretching eigenprofile equation;
- or a matched inner/outer correction whose residual is controlled in a suitable norm.

The affine strain remains an outer local model only. Any finite-energy construction must generate the strain endogenously and control its pressure and matching errors.

## 5. Reproducibility

Run:
`python3 -B -m unittest discover -s research -p 'test_lorentzian_swirl_strain_obstruction.py' -v`

The checker uses exact rational polynomial identities; it does not numerically solve the PDE or assert a blow-up result.
