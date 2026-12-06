# Axisymmetric backward-DSS Type-I weak-L3 no-go

**Date:** 2026-12-06  
**Status:** conditional no-go theorem under the explicit classical-solution and uniform-tail hypotheses below. This excludes one candidate class; it is not a general Navier--Stokes regularity theorem or a blow-up construction.

## 1. Candidate class and hypotheses

Let T>0, tau=T-t, s=-log(tau/T), y=x/sqrt(tau), and

$$u(t,x)=tau^{-1/2}W(s,y).$$

Assume:
1. u is a classical **unforced** 3D Navier--Stokes solution on [t0,T), axisymmetric as a vector field; swirl is allowed.
2. W is nonzero and backward discretely self-similar with period P>0. An axial rotation twist is immaterial for an axisymmetric vector field because the axial rotation action is trivial.
3. Uniformly in similarity time and space, $$|W(s,y)| <= C/(1+|y|).$$
4. The profile is regular enough that the represented physical solution is classical for every t<T, and the hypotheses of Ożanski--Palasek's axisymmetric weak-L3 theorem apply.

This tests the proposed axisymmetric toroidal-core / 1/|y|-tail Type-I ansatz.

## 2. Exact weak-L3 scaling

Use $$||f||_{L^{3,infty}}=sup_{alpha>0} alpha |{x:|f(x)|>alpha}|^{1/3}.$$ For u(t,x)=tau^(-1/2)W(s,x/sqrt(tau)), set alpha=tau^(-1/2)b and x=sqrt(tau)y. Then

$$|{x:|u(t,x)|>alpha}|=tau^{3/2}|{y:|W(s,y)|>b}|,$$

so

$$||u(t)||_{L^{3,infty}_x}=||W(s)||_{L^{3,infty}_y}.$$

This is exact by the Navier--Stokes critical scaling.

The pointwise envelope implies $$ {|W(s,y)|>b} subset {|y|<C/b} $$ for 0<b<C, and the superlevel set is empty for b>=C. Thus

$$||W(s)||_{L^{3,infty}} <= (4 pi/3)^{1/3} C$$

uniformly in s. Hence sup over t0<=t<T of ||u(t)||_(L^{3,infty}) is finite.

## 3. Nonzero periodic profile forces unbounded physical velocity

Choose s0 and y0 with |W(s0,y0)|=c0>0. Periodicity gives W(s0+nP,y0)=W(s0,y0). Put

$$tau_n=T exp(-(s0+nP)),   t_n=T-tau_n.$$

Then t_n increases to T, and at x_n=sqrt(tau_n)y0,

$$||u(t_n)||_infty >= |u(t_n,x_n)|=c0 tau_n^(-1/2) -> infinity.$$

Thus the assumed classical solution would blow up at T.

## 4. Contradiction with the axisymmetric weak-L3 theorem

Ożański and Palasek, *Quantitative Control of Solutions to the Axisymmetric Navier-Stokes Equations in Terms of the Weak L3 Norm*, Annals of PDE 9 (2023), Article 15, DOI 10.1007/s40818-023-00156-7, prove quantitative regularity for classical axisymmetric solutions under a bounded L-infinity_t L^(3,infinity)_x hypothesis (Theorem 1.1). Their Corollary 1.2 states that if a classical axisymmetric solution blows up at T0, then for some c>0,

$$limsup_{t->T0-} ||u(t)||_(L^{3,infty})/[log log (T0-t)^(-1)]^c=+infty.$$

This is incompatible with the uniform weak-L3 bound from Section 2.

Therefore:

**No nontrivial classical axisymmetric backward-DSS profile can satisfy a uniform Type-I envelope |W(s,y)|<=C/(1+|y|).**

This obstruction is stronger than a strong-L3 endpoint argument: a 1/|y| profile need not belong to strong L3, but it is uniformly in weak L3, which is exactly the norm controlled by the axisymmetric theorem.

## 5. Necessary Type-II escape condition

For a general axisymmetric blow-up, let M(s)=||W(s)||_(L^(3,infinity)). Exact scaling and Corollary 1.2 imply

$$limsup_{s->infty} M(s)/(log s)^c=+infty$$

for some c>0, with harmless additive constants inside the logarithms depending on the normalization of s.

Consequently, any viable axisymmetric route must leave every uniformly bounded weak-L3 similarity regime. In particular:
- a periodic profile with finite weak-L3 norm is impossible;
- a uniform 1/|y| tail is impossible;
- an axisymmetric candidate must develop increasing rescaled weak-L3 concentration at least along a sequence.

This is a necessary condition, not a construction.

## 6. Scope and research disposition

- Mark the axisymmetric DSS torus-profile ansatz as **NO-GO under its current uniform Type-I / weak-L3 tail hypotheses**.
- Do not spend Galerkin or certificate-search compute on this excluded class.
- Retain axisymmetric research only as a genuinely non-periodic Type-II diagnostic branch, with the necessary weak-L3 growth condition explicit.
- Keep the primary unforced blow-up effort on non-axisymmetric profile/certificate work. The axisymmetric theorem does not apply to general non-axisymmetric flows.
- Do not interpret this as a refutation of general 3D Navier--Stokes blow-up.

## References

1. W. S. Ożanski and S. Palasek (2023), *Quantitative Control of Solutions to the Axisymmetric Navier-Stokes Equations in Terms of the Weak L3 Norm*, Annals of PDE 9, Article 15. DOI: 10.1007/s40818-023-00156-7. Theorem 1.1 and Corollary 1.2.
2. B. Pineau and V. Vicol (2026), *On rotated backwards self-similar solutions of the incompressible 3D Navier-Stokes equations*, arXiv:2607.09619. This gives additional, parameter-restricted Liouville results for rotated DSS profiles; it does not cover all DSS periods or rotation parameters.
