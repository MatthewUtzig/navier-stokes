# DSS Gaussian vorticity matrix gate — 2026-12-05

Status: conditional derivation, local exact-rational algebra checks only. No profile constructed, no Lean or interval certificate replay, no claim of blow-up. Initially staged on X48 scratch. Related workstreams NS-04/NS-06. Publication branch base: 784961766accec1704ac9578ce1a8609f5ce3714, verified via GitHub GraphQL. No shared checkout modified.

## Hypotheses and definitions

Let nu>0 and s=-log(T-t), y=x/sqrt(T-t), u=(T-t)^(-1/2) U(y,s). Let U be a smooth divergence-free L-periodic profile, Omega=curl U, S=sym grad U. Assume polynomial growth of all fields and derivatives used below, or sufficient integrability/decay to justify the Gaussian integrations by parts and differentiation. Let c(s) be an L-periodic C1 center satisfying c'=c/2+U(c,s); existence of such a center is a hypothesis, not a result. In moving coordinates r=y-c(s), put V(r,s)=Omega(c+r,s), W=U(c+r,s)-U(c,s). Allow a vorticity equation residual R:
V_s+V+(r/2+W) dot grad V = S V + (skew grad U)V + nu Delta V + R.
For an exact profile R=0. All gradients are spatial.

Let A(s) be a C1, L-periodic symmetric positive definite 3x3 matrix. Define rho=exp(-r^T A r), E=int rho |V|^2, D=int rho |grad V|^2, and
delta_A(r,s)=r^T A W + r^T(A/2-2nu A^2+A'/2)r.
Let sigma(s) be any finite upper bound on lambda_max(S) (a global cap is optional if the actual weighted stretch integral is used).

## Exact identity

Multiply the moving vorticity equation by rho V and integrate. The skew term vanishes. Since div(r/2+W)=3/2,
(1/2)E'+E+nu D = int rho V dot S V + int rho V dot R
 + (1/2)int [rho_s+nu Delta rho+div((r/2+W)rho)] |V|^2.
The bracket equals rho[(3/2-2nu tr A)-2 delta_A].
Therefore
(1/2)E'+(1/4+nu tr A)E+nu D+int rho delta_A |V|^2
 = int rho V dot S V + int rho V dot R.
Equivalently, add int rho V dot (sigma I-S)V to the left and replace the first right term by sigma E. This is exact, not a closure assumption. The matrix A' term is essential for a varying width or orientation.

## Isotropic consequence

Assume r dot W >= -kappa |r|^2, 0<=kappa<1/2. Let d=1/2-kappa, a=d/(2nu), A=aI. Then delta_A=a(r dot W+kappa |r|^2)>=0. Define beta=|int rho V|^2/(E int rho), whenever E>0. Gaussian Poincare gives nu D>=d(1-beta)E. Consequently:
(1/2)E'+[1/4+3d/2+d(1-beta)]E <= sigma E + int rho V dot R.
For R=0 and E(s)>0 at every phase, integrate E'/E over the period to obtain
mean_s sigma >= 1/4+(5/2-mean_s beta)d.
If beta=0 the threshold is 1/4+5d/2. An odd V in any fixed coordinate with a symmetric weight has zero mean; no such parity is assumed for actual DSS profiles.
The identity int rho curl U = 2a int rho r cross U provides a velocity-side way to evaluate the isotropic Gaussian mean.

## Anisotropic/directional consequence

At each phase use any orthonormal eigenbasis of A with eigenvalues a_i>0. Let Pi_i denote conditional averaging over coordinate i with normalized Gaussian measure exp(-a_i r_i^2), holding the other coordinates fixed, and beta_i=||Pi_i V||^2_{L2(rho)}/E. One-dimensional Gaussian Poincare applied on each coordinate line, then integrated in the others, gives nu D >= 2nu sum_i a_i(1-beta_i) E. The Gaussian Poincare constant 1/(2a_i) follows, e.g., from the Hermite basis, and is attained on linear coordinate functions. In particular the constant matrix choice diag(a_i), d_i=1/2-kappa_i>0, a_i=d_i/(2nu), works whenever r^T A W >= -sum_i a_i kappa_i r_i^2 (this explicit condition is not inferred merely from eigenvalues of S). Then delta_A>=0 and the necessary threshold is
mean_s sigma >= 1/4 + sum_i [d_i/2 + d_i(1-mean_s beta_i)].
In a trace-free affine strain test with kappa_i=(k,k,-2k), and rotation around the third axis, the weighted compression condition holds exactly and the base term is 1, rather than 1-3k/2 from the isotropic bound.

## Residual-aware rejection gate

No sign condition on delta_A is needed if a signed weighted debt is retained. Set N(s)=int rho max(-delta_A,0)|V|^2 and F(s)=||R||_{L2(rho)}. Define
G(s)=1/4+nu tr A+2nu sum_i a_i(1-beta_i).
Then
(1/2)E'+[G(s)-sigma(s)]E <= N(s)+F(s)sqrt(E(s)).
For positive periodic E, mean_s[G-sigma-N/E] <= mean_s F/sqrt(E).
Alternatively, integrate without dividing by E (valid even at zero phases, interpreting (1-beta_i) E as E-||Pi_i V||^2):
||R||_{L2(ds rho dr)} >= [int_0^L (G-sigma)E ds - int_0^L N ds]_+ / sqrt(int_0^L E ds)
if int E>0. This follows by time-space Cauchy-Schwarz. The actual weighted stretching integral can replace sigma E for a stronger directly computable test. A positive lower bound on the residual rejects an asserted residual tolerance for a candidate. It does not exclude profiles outside the verified hypotheses or prove an exact profile exists. For an interval implementation, bound all weighted tail integrals and use outward-rounded interval bounds; never treat point samples as global certificates.

## Validation / limitations

The accompanying Python Fraction checker independently exercises the algebra for 100 scalar width choices, 20 affine-vorticity/Poincare parameter sets, 60 directional cases and 81 varying-width adjoint coefficient cases. The exact checker ran in local analysis, not on the fleet (PASS scalar=100, affine=20, directional=60, moving=81; SHA-256 d4711722f49b3bf77a0540caa1a983f4cef4d5cdd97769931ed24576e4d223b1 matched the staged bytes). No remote build or worker compute was launched. The affine example uses nondecaying velocity only as an algebraic test, not admissible finite-energy initial data. The Gaussian assumption does not replace the smooth finite-energy reconstruction obligation. The related main-branch files DSS_VORTICITY_ENSTROPHY_BALANCE.md, RESIDUAL_AWARE_DSS_VORTICITY_ENSTROPHY.md, and DSS_WEIGHTED_PERIODIC_PROFILE_INTEGRAL_20261205.md were inspected at a subsequent remote checkpoint. This note specializes the localized and residual identities to a moving matrix Gaussian and introduces a directional Poincare budget; the last cited file concerns time-weighted physical norm integrals instead. This is a targeted overlap check, not an exhaustive audit. No formal verification or complete PDE certificate was performed.
