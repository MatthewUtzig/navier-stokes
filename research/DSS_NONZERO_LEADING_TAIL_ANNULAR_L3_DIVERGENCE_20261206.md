# Nonzero DSS leading-tail coefficient forces logarithmically divergent critical L3 mass

**Date:** 2026-12-06  
**Status:** conditional analytic lemma; exact algebraic regression checker passes. This is neither a profile construction nor a blow-up theorem.

## 1. Hypotheses

Let (W(s,y)) be a backward-similarity profile on (mathbb R^3). Write (y=romega), (omegain S^2). Suppose on a positive-measure set of similarity phases (E), there are constants (a_0>0), (R_0>0), and a leading angular coefficient (a(s,omega)) satisfying
[
|a(s,cdot)|_{L^3(S^2)}ge a_0,qquad sin E,
]
and the uniform angular remainder estimate
[
sup_{sin E, rge R_0}
|rW(s,rcdot)-a(s,cdot)|_{L^3(S^2)}
le rac{a_0}{2}.
]
This is a quantitative, phase-uniform version of
(W(s,romega)=r^{-1}a(s,omega)+o_{L^3(S^2)}(r^{-1})).
If (a) is continuous in (s) and nonzero at one phase, a positive-measure phase interval with some positive (a_0) follows after shrinking the interval and choosing a uniform tail radius.

## 2. Annular lower bound

The reverse triangle inequality gives
[
|rW(s,rcdot)|_{L^3(S^2)}
ge |a(s,cdot)|_3-|rW(s,rcdot)-a(s,cdot)|_3
ge a_0/2.
]
For every dyadic annulus (A_k={2^kR_0le |y|le 2^{k+1}R_0}), polar coordinates imply
[
egin{aligned}
int_{A_k}|W(s,y)|^3,dy
&=int_{2^kR_0}^{2^{k+1}R_0}
  |rW(s,rcdot)|_{L^3(S^2)}^3,rac{dr}{r}\
&ge rac{a_0^3}{8}log2
> rac{a_0^3}{12}.
end{aligned}
]
Here (log2>2/3): the convex function (1/x) lies strictly above its tangent at (x=3/2); integrating that tangent over ([1,2]) gives (2/3), strictly below (int_1^2dx/x).

Summing over disjoint annuli, for every integer (Nge1),
[
int_{R_0le|y|le2^NR_0}|W(s,y)|^3,dy
> rac{Na_0^3}{12}.
]
Thus (W(s,cdot)
otin L^3(mathbb R^3)) for every (sin E). Each dyadic scale contributes a fixed positive amount to the cube of the critical norm.

## 3. Consequence for the ESS endpoint route

For
[
u(x,t)=(T-t)^{-1/2}
W!left(-log(T-t),x/sqrt{T-t}ight),
]
the critical norm is scale invariant:
[
|u(t)|_{L^3_x}=|W(-log(T-t))|_{L^3_y}.
]
If the profile phase traverses (E) on a positive-measure set and the profile-to-solution representation holds, the physical field cannot have a finite (L^infty_tL^3_x) bound near (T). Therefore the Escauriaza--Seregin--Šverák endpoint criterion cannot be invoked by asserting a uniform strong-(L^3) bound for this profile.

For exact DSS recurrence, including recurrence up to an orthogonal transformation, the strong-(L^3) norm is invariant under the recurrence; positive-measure bad phases recur at arbitrarily late similarity times.

## 4. Scope and proof obligations

- This strengthens an upper-tail integrability test with an explicit lower bound on every dyadic annulus.
- It gives a certificate-facing discriminator: prove the leading coefficient vanishes, or verify a nonzero coefficient and a uniform angular remainder estimate.
- It does **not** show that the Alpöge--Buckmaster profile has a nonzero (r^{-1}) coefficient.
- An upper envelope of order (r^{-1}) alone does not imply divergence.
- Failure of the ESS hypothesis is compatible with singularity; it neither proves nor refutes the proposed blow-up theorem.
- The phase-uniform remainder, profile representation, and smooth-data/energy hypotheses must be verified independently from the actual paper and certificate.

## 5. Reproducibility

Run `python3 -B -W error research/check_dss_nonzero_leading_tail_annular_l3.py`.

The checker uses exact rational arithmetic for the (Na_0^3/12) coefficient and linear accumulation. It does not verify a PDE profile or an external certificate.
