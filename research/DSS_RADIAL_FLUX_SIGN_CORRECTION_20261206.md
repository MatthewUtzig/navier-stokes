# DSS radial flux identity: viscous-sign correction

Date: 2026-12-06  
Status: exact integration-by-parts correction and conditional consequence.  
Scope: audits commit e4f73e3c71783363b105e77c01834540c55b7fbb, file
research/DSS_ENSTROPHY_TO_QUANTITATIVE_POSITIVE_TRACE.md. This corrects an
auxiliary trace argument; it does not refute or verify the upstream DSS profile
construction or the Alpöge–Buckmaster blowup claim.

## 1. Equation and notation

Use the backward DSS profile equation, with the sign convention in the source:

\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,\qquad \nabla\cdot W=0.
\]

Assume smoothness sufficient for the following integrations and relative
periodicity over s in [0,P], with an orthogonal spatial isometry allowed.
Define

\[
E(R)=\int_0^P\int_{B_R}|W|^2,\quad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2,\quad
S(R)=E'(R).
\]

Keep the boundary remainder convention from the audited note:

\[
\operatorname{Rem}(R)=
\int_0^P\int_{\partial B_R}
\left(2|W|^2W\cdot n+4(q-c(s))W\cdot n
      -4\nu W\cdot\partial_nW\right).
\]

Here c(s) is any spatial pressure gauge. Its contribution vanishes since
the divergence theorem gives integral over the sphere of W dot n equal to zero.

## 2. Correct integration by parts

The period integral of partial_s W dot W is zero. Orthogonal relative
periodicity preserves the spatial L2 norm.

The drift term is

\[
\begin{aligned}
&\int_0^P\int_{B_R}
 \left(\frac12W+\frac12(y\cdot\nabla)W\right)\cdot W\\
&\qquad=\frac12E(R)+\frac14\int_0^P\int_{B_R}y\cdot\nabla|W|^2\\
&\qquad=\frac{R}{4}S(R)-\frac14E(R).
\end{aligned}
\]

Incompressibility gives the two nonlinear boundary terms

\[
\int_0^P\int_{B_R}(W\cdot\nabla)W\cdot W
 =\frac12\int_0^P\int_{\partial B_R}|W|^2W\cdot n,
\]

\[
\int_0^P\int_{B_R}\nabla q\cdot W
 =\int_0^P\int_{\partial B_R}(q-c(s))W\cdot n.
\]

For viscosity, integration by parts gives

\[
\nu\int_0^P\int_{B_R}\Delta W\cdot W
=\nu\int_0^P\int_{\partial B_R}W\cdot\partial_nW-\nu G(R).
\]

The viscous term is on the right-hand side of the profile equation.
Moving it to the left therefore contributes

\[
-\nu\int_{\partial B_R}W\cdot\partial_nW+\nu G(R).
\]

Combining all terms and multiplying by four yields

\[
0=RS-E+\operatorname{Rem}+4\nu G.
\]

Consequently the correct identity is

\[
\boxed{E(R)-4\nu G(R)=R E'(R)+\operatorname{Rem}(R).}
\tag{2.1}
\]

The sign of the bulk enstrophy term is negative on the left, not positive.

## 3. Correct radial derivative

For F(R)=E(R)/R, (2.1) implies

\[
\boxed{
F'(R)=\frac{R E'(R)-E(R)}{R^2}
     =\frac{-4\nu G(R)-\operatorname{Rem}(R)}{R^2}.
}
\tag{3.1}
\]

Thus positive enstrophy contributes negatively to F'. The audited note's
formula with +4 nu G - Rem has the wrong viscous sign.

## 4. What the finite-radius enstrophy witness actually implies

Suppose G(R) is at least g_star > 0 for all R at least R1, and

\[
|\operatorname{Rem}(R)|\le C_R\frac{\log(2+R)}{R},\qquad R\ge1.
\]

Set

\[
R_2=\max\left\{R_1,1,\frac{C_R^2}{2\nu^2g_*^2}\right\}.
\]

Using log(2+R) <= sqrt(2R) for R>=1, we have
|Rem(R)| <= 2 nu g_star for R >= R2. Hence

\[
F'(R)\le\frac{-4\nu g_*+|\operatorname{Rem}(R)|}{R^2}
       \le-\frac{2\nu g_*}{R^2}.
\]

Since F is nonnegative, it is decreasing on this tail and its finite
nonnegative limit Lambda=lim F(R) exists. Integration from R to infinity gives

\[
\boxed{F(R)-\Lambda\ge\frac{2\nu g_*}{R},\qquad R\ge R_2,}
\]

or equivalently

\[
\boxed{E(R)-\Lambda R\ge2\nu g_*,\qquad R\ge R_2.}
\tag{4.1}
\]

In particular E(R2) >= 2 nu g_star. This is a finite-radius energy/enstrophy
compatibility condition. It is not a positive lower bound for Lambda.

## 5. Why the claimed positive trace does not follow

At the level of the scalar flux identity and enstrophy-witness assumptions,
take, for R >= R2,

\[
G(R)=g_*,\quad \operatorname{Rem}(R)=0,\quad
E(R)=4\nu g_*+\Lambda R,\quad S(R)=\Lambda.
\]

Then (2.1) holds exactly for every Lambda >= 0, while
F(R)=Lambda+4 nu g_star/R. In particular Lambda=0 is compatible with
the scalar identity and a strictly positive enstrophy witness.

This is a scalar countermodel to the inference from the displayed flux and
witness assumptions; it is not asserted to be a vector field or a Navier–Stokes
profile. Additional PDE information may still establish Lambda>0, but the
finite-radius enstrophy argument alone cannot.

The phase-measure estimate in the audited note remains valid conditional on
an independently established Lambda>0. It is no longer obtained from the
finite-ball enstrophy witness by the argument given there.

## 6. Finite-part rearrangement: second sign correction

Let G_infinity=lim G(R), when finite, and let L be a candidate limit for
S(R). From (2.1),

\[
\boxed{
S(R)-L=
\frac{E(R)-LR-4\nu G_\infty
      -4\nu(G(R)-G_\infty)-\operatorname{Rem}(R)}{R}.
}
\]

The constant term is -4 nu G_infinity, not +4 nu G_infinity.
If

\[
|E-LR-4\nu G_\infty|\le C_E/R,\quad
|G-G_\infty|\le C_G/R,\quad
|\operatorname{Rem}|\le C_R/R,
\]

then

\[
|S-L|\le\frac{C_E+4\nu C_G+C_R}{R^2}.
\]

The finite-part constant must be recomputed with this sign.

## 7. Disposition and next proof gate

The exact-rational regression accompanying this correction checks the
integration-by-parts sign, the derivative sign, the finite-part rearrangement,
and the Lambda=0 scalar countermodel.

Still valid independently of the sign correction: the stated pointwise decay
can bound the boundary remainder, and the reverse-triangle step can turn a
certified profile-gradient norm minus a certified correction error into an
enstrophy lower bound.

Withdraw the claimed implication
finite-radius enstrophy witness implies Lambda>0.
To recover a positive trace, supply a genuinely independent lower bound on
the r^-1 far-field coefficient (or another PDE argument that excludes
Lambda=0). Do not describe this correction as a blowup theorem or as a
refutation of the upstream profile construction.
