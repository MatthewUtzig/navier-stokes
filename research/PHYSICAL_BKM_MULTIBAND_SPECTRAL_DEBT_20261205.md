# Sharp fixed-mean multiband spectral debt and uniform certificates

Date: 2026-12-05. Classification: conditional theorem for abstract
spectral probability measures, exact rational checker. Strengthens the
spectral-separation receipt in PR #556; uses the same physical BKM
identity. Does not construct a Navier-Stokes trajectory.

## 1. Exact spectral moment problem

Let mu be a probability measure on [0,infinity) with finite second
moment and positive mean q. For disjoint closed bands I_i=[L_i,H_i]
(with H_i possibly infinity), assume mu(I_i)>=alpha_i>0 and let
gamma=1-sum alpha_i>=0.

Select a submeasure of mass alpha_i in each band, by restricting mu
there and scaling down. Disjointness ensures that their sum is a
submeasure of mu; the remainder has mass gamma. For any z>=0 put
p_i(z)=projection of z onto I_i. On each band (lambda-z)^2 is bounded
below by (p_i(z)-z)^2, and the remainder has nonnegative squared
distance. Integration gives the exact dual inequality

    Var_mu(lambda)/q >= Phi(q,z)
    Phi(q,z) = [sum alpha_i*(p_i(z)-z)^2 - (q-z)^2]/q.

Taking the positive part is sound. Define

    F(z)=gamma*z+sum alpha_i*p_i(z).

F is continuous, nondecreasing and piecewise affine. Its image for
z>=0 is precisely the feasible mean range: the minimum is
sum alpha_i*L_i, and the upper endpoint is infinity if gamma>0 or
some H_i is infinity, otherwise sum alpha_i*H_i. This range is also
necessary by the selected-submeasure mean bounds.

For feasible q>0 choose any z>=0 satisfying F(z)=q. Such z can be
found by piecewise linear interpolation through the finite endpoints
and a final affine ray. Put mass alpha_i at p_i(z) and gamma at z.
This measure has the required mean and band masses at least alpha_i.
It attains equality in every quadratic lower bound. Therefore

    min Var_mu(lambda)/q = Phi(q,z) if F(z)=q.

The minimization is over the abstract probability class only; the
atomic optimizer may not be the spectral measure of a smooth PDE
solution on the chosen domain. This does not invalidate the lower
bound for an actual spectral measure. Flat segments of F are allowed.

## 2. Time-uniform debt with an uncertain mean

Suppose on a physical interval of duration d>0 the same band lower
bounds hold and q in [q_lo,q_hi], where 0<q_lo<=q_hi. For any fixed z>=0,

    Phi(q,z)=2*z-q+K/q,
    K=sum alpha_i*(p_i(z)-z)^2-z^2.

If K>=0, Phi is decreasing in q. If K<0, Phi is concave in q.
In either case its minimum on the closed positive interval occurs
at an endpoint. Thus

    integral (P/Z-Z/E) dt >=
       d*max(0,min(Phi(q_lo,z),Phi(q_hi,z))).

This is an exact rational lower certificate for rational inputs.
It avoids optimizing an irrational critical point or using approximate
interval arithmetic. Choose z from the exact-mean optimizer at a
convenient representative mean; no assumption that this is the
optimal uniform shift is required. Independently verified bounds
on the same spectral debt may be combined by maximum, not addition.

## 3. Examples of strict improvement

For 10% of the mass in [0,1] and 10% in [5,infinity), with mean q=2,
the earlier two-band bound gives debt >= (1/20)*16/2 = 2/5.
The exact fixed-mean optimizer has z=7/4, band atoms 1 and 5,
remainder mass 4/5 at 7/4. Its variance is 21/20, so the sharp
abstract debt is 21/40, a factor 21/16 improvement.

With q only known to lie in [19/10,21/10], the same fixed shift gives
uniform debt >=33/70. The earlier bound using the upper mean gives
only 8/21. The improvement factor is 693/560.

For three bands with fractions 1/5 in [0,1], 1/5 in [3,4], and 1/10
in [8,infinity), and q=4, the exact optimizer has z=22/5 and atoms
1,4,8. The variance is 87/25 and debt is 87/100. These examples are
abstract regression fixtures, not empirical PDE results.

## 4. Implementation and relation to the blow-up objective

multiband_spectral_debt.py implements:
- sharp fixed-mean abstract optimizer with matching primal/dual values;
- exact uniform debt lower bound for a supplied rational shift;
- fail-closed validation for overlapping bands, malformed rationals,
  infeasible fixed means, invalid probabilities and oversized inputs.

The uniform integrated bound can be provided as the debt_lower input
to frequency_bkm_receipt.py (PR #556) and encoded as a lower physical
BKM receipt for the common-grid adapter (PR #550). The source spectral
enclosures must be independently verified on the same trajectory.
The checker does not create that evidence or authenticate it.

Run from research/:

    python3 -B -m unittest -v test_multiband_spectral_debt

No worker dispatch, deployment, external traffic between workers and
the hub, or claim of unforced blow-up is made.
