# Axisymmetric potential-vortex outer model

**Status:** exact local model and scaling diagnostic; not a finite-energy blowup construction.

## 1. Exact potential vortex away from the axis

In cylindrical coordinates (r, theta, z), consider an axisymmetric pure swirl

\[
u(r)=f(r)e_\theta,\qquad u_r=u_z=0.
\]

It is divergence-free. The nonlinear and viscous terms are

\[
(u\cdot\nabla)u=-\frac{f(r)^2}{r}e_r,
\]

\[
\Delta u=\left(f''(r)+\frac{f'(r)}r-\frac{f(r)}{r^2}\right)e_\theta.
\]

For the potential vortex \(f(r)=c/r\),

\[
f''+\frac{f'}r-\frac{f}{r^2}
=\frac{2c}{r^3}-\frac{c}{r^3}-\frac{c}{r^3}=0.
\]

The pressure

\[
p(r)=-\frac{c^2}{2r^2}
\]

satisfies \(p'(r)=c^2/r^3=f(r)^2/r\), so the centripetal nonlinear term is exactly balanced by pressure. This is a stationary unforced Navier–Stokes solution on the complement of the axis.

It is not an admissible Clay counterexample: the axis is singular, the vorticity is distributionally concentrated there, and the z-independent field has infinite three-dimensional energy. The identity is useful only as an exact outer model.

## 2. Smooth-core regularization

Use

\[
f_a(r)=\frac{cr}{r^2+a^2},\qquad a>0.
\]

The velocity is smooth at the axis and has a c/r tail. The pressure

\[
p_a(r)=-\frac{c^2}{2(r^2+a^2)}
\]

still cancels the radial nonlinear term exactly. However,

\[
f_a''+\frac{f_a'}r-\frac{f_a}{r^2}
=-\frac{8ca^2r}{(r^2+a^2)^3}.
\]

Thus the regularized core has a nonzero azimuthal viscous residual. At r comparable to a, its magnitude is of order nu*c/a^3.

If a=a(t), then

\[
\partial_t f_a
=-\frac{2car\dot a}{(r^2+a^2)^2},
\]

whose core scale is c*|a_dot|/a^2. Balancing time variation against viscosity suggests

\[
\frac{|\dot a|}{a}\,a^2\sim\nu,
\qquad \sigma a^2\sim\nu,
\qquad \sigma=\frac{|\dot a|}{a}.
\]

This is a critical diffusion-versus-contraction balance, not a proof that the unforced flow can generate the required contraction.

## 3. Relation to a possible blowup mechanism

An incompressible local axial strain

\[
u_r=-\frac{\sigma(t)}2r,\qquad u_z=\sigma(t)z
\]

has zero divergence and contracts radial scales while stretching axially. In a vortex core, axial stretching can amplify axial vorticity. The scale condition sigma*a^2 comparable to nu identifies where stretching and viscous diffusion compete.

The hard unforced problem is to generate this strain from the global velocity field, control pressure and the outer matching, and maintain finite energy without inserting a source term. The local linear strain field itself is not finite-energy and cannot be used as a global solution.

## 4. Important distinction from the spherical 1/r tail

The potential vortex is cylindrical: its magnitude decays like 1/r_perp around an axis and it is independent of z in the exact model. Its integrability is therefore different from a spherical three-dimensional tail |W(y)|~1/|y|.

Do not transfer the spherical L^p or critical-norm calculations to this cylindrical model without integrating with the cylindrical measure r dr dz and specifying the axial cutoff.

## 5. Reproducibility

The symbolic identities are checked by research/verify_potential_vortex.py using SymPy. Run:

    python3 -B research/verify_potential_vortex.py
    python3 -B -m unittest discover -s research -p 'test_potential_vortex.py' -v

The checker verifies the pressure balance and vector-Laplacian formulas. It does not solve the time-dependent core equation or produce a Navier–Stokes blowup solution.


## 6. Vorticity concentration and circulation

For the smooth core, the axial vorticity is

\[
\omega_z(r)=\frac1r\frac{d}{dr}(r f_a(r))
=\frac{2ca^2}{(r^2+a^2)^2}.
\]

Its peak is \(2c/a^2\), while its total circulation is independent of core radius:

\[
\int_0^\infty \omega_z(r)\,2\pi r\,dr=2\pi c.
\]

Thus shrinking a(t) concentrates a fixed circulation into a thinner core. At the critical diffusion balance a(t)^2 comparable to nu*(T-t), the vorticity peak scales like 1/(T-t). This is a dimensional target, not a dynamically established solution.

The unforced two-dimensional Lamb–Oseen vortex spreads its core under viscosity. A three-dimensional blowup mechanism would need an endogenous axial-stretching flow to overcome this spreading while controlling the global pressure, energy, and cutoff residuals.
