# Explicit compact divergence-free actuators with exact norm receipts

Classification: constructive analytic lemma and exact rational norm
calculations for a synthetic family, not the actual upstream actuator
data or the full Appendix B certificate.

Source target: ActuatorShapeFacts and IsActuatorInstance in
lean/CellLayerChallenge.lean (upstream ad53419de079eb8f95f60313473374624a348546,
lines 2548ff), with modeVel in lean/CoerciveChallenge.lean lines 191-204.

## Constructive lemma

Let m>=1 be an integer, (i,j) an original label, k=2j-i and ell=mi.
Use cylindrical coordinates (r,theta,z) and time sigma. For a nonzero
smooth compact function psi(r,z), odd in z and supported away from r=0,
define the real axial vector potential

    A_vec = psi(r,z) cos(2*pi*k*sigma) cos(ell*theta) e_z,
    b = curl A_vec.

This is well-defined globally by zero extension near the axis; integer
ell gives single-valued smooth angular functions. Its components are

    b_r     = -(ell/r) psi cos(2*pi*k*sigma) sin(ell*theta),
    b_theta = -psi_r cos(2*pi*k*sigma) cos(ell*theta),
    b_z     = 0.

The divergence vanishes by cancellation of the radial and angular
derivatives, or div curl=0. It is time-periodic, bounded and uniformly
compactly supported. Smoothness and bounded support give measurability,
finite period L2 and spatial-gradient L2 norms, and the classical
gradient is the weak gradient. In fact psi in C2 suffices for the
C1 curl and these stated ActuatorShapeFacts.

Under the screw transform (sigma+1/2, theta+pi/m), the two trigonometric
factors gain signs (-1)^k and (-1)^i. Their product is +1 because
k+i=2j. The cylindrical frame rotates with theta, so the vector field
satisfies exactly the required screw equivariance.

The formal flipPoint is the proper rotation (x,y,z)->(x,-y,-z).
It sends theta to -theta and z to -z. Odd psi and the parity of sine
and cosine give an even radial component and odd azimuthal component
in the reflected frame, exactly the transformation by flipPoint.
Thus both symmetries hold everywhere, not only almost everywhere.

The co-rotating modeVel average removes the change in cylindrical
frame. The products of temporal and angular sine/cosine have Fourier
support contained in {(k,ell),(k,-ell),(-k,ell),(-k,-ell)}. These are
the signed harmonics of the original labels S={(i,j),(-i,j-i)}.
The cutoff max(|j|,|j-i|) is unchanged by this reflection. Hence if
the original label satisfies J, S satisfies it too; the separate
mode exclusion checker of PR #525 applies to the whole signed orbit.

For ell nonzero, a nonzero psi gives a nonzero radial component.
For ell=0, compact radial support and nonzero psi imply psi_r is not
identically zero, so the azimuthal component is nonzero. Any finite
number of such nonzero actuators with disjoint radial support annuli
are mutually orthogonal in period L2 and in gradient energy. Dividing
by their finite positive L2 norms gives orthonormal synthetic
actuators. This does not show that they couple to the unknown unstable
directions of the actual candidate profile.

## Exact rational C1 family and energy computation

For rational 0<a<b, c>0, write s=r^2 and define

    A(s) = ((s-a)(b-s))^3 on a<=s<=b, zero elsewhere;
    B(z) = z(c^2-z^2)^3 on |z|<=c, zero elsewhere;
    psi(r,z) = s A(s) B(z).

The factors vanish to third order at support boundaries, so they are
C2 globally and b is C1. Support is contained in |y|^2<=b+c^2.
For a C-infinity variant replace the polynomial bumps by the usual
exp(-1/u) zero-extended smooth bumps, retaining oddness of B; all
qualitative conclusions persist, although the exact polynomial norm
formulas below specifically apply to the C1 family.

Define polynomials R=-ell*A and T=-2*(A+s*A'), so

    b_r = r R(s) B(z) cos(2*pi*k*sigma) sin(ell*theta),
    b_theta = r T(s) B(z) cos(2*pi*k*sigma) cos(ell*theta).

The divergence polynomial is exactly 2(R+sR')-ell*T=0. Let
Z0=int B^2 dz, Z1=int (B')^2 dz. Let tau=1 for k=0 and 1/2 otherwise;
let S=0,C=2 for ell=0, and S=C=1 otherwise. These are respectively the
time cosine-square integral and the angular sine/cosine-square
integrals divided by pi.

Since r dr=ds/2, the period energy divided by pi is

    E/pi = tau*Z0/2 * int_a^b s*(S*R^2+C*T^2) ds.

For the spatial gradient use the orthonormal cylindrical directions.
The radial derivatives have coefficients R+2sR' and T+2sT'; axial
derivatives have B' instead of B. Differentiating the cylindrical
frame contributes angular coefficients ell*R-T (radial, cosine)
and R-ell*T (azimuthal, sine). Consequently

    G/pi = tau/2 * int_a^b [
      S*(Z0*((R+2sR')^2+(R-ell*T)^2)+Z1*s*R^2)
      + C*(Z0*((T+2sT')^2+(ell*R-T)^2)+Z1*s*T^2)
    ] ds.

An independent receipt comes from the cylindrical curl: its radial and
azimuthal components have coefficients -r*T*B' and r*R*B' respectively;
its axial component has coefficient 2(T+sT')-ell*R times B and the cosine
phase. The period curl energy divided by pi is therefore

    K/pi = tau/2 * int_a^b [
      Z1*s*(S*R^2+C*T^2) + C*Z0*(2(T+sT')-ell*R)^2
    ] ds.

The compact divergence-free H1 identity G=K follows by integration by
parts (or smooth approximation). The exact implementation independently
computes both polynomial integrals and requires equality.

All integrals are polynomial integrals on rational endpoints and
therefore exact rational numbers. The implementation checks the
divergence identity and computes the two positive receipts with
Fraction arithmetic. No finite differencing or floating-point
quadrature is used.

    python3 -B -m unittest discover -s research -p test_actuator_compact_shape_audit.py -v

These are mathematical constructions and exact norm receipts, not
a formal Lean build. The actual certificate still needs its specific
actuator shapes, their support/mode correspondence, their coupling
matrix and all subsequent coercivity and nonlinear inequalities.
No blow-up claim is made.
