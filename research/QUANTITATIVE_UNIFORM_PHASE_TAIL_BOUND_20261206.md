# Quantitative uniform phase-tail bound from an L2 time modulus

Date: 2026-12-06
Status: rigorous abstract corollary; conditional DSS application; not a Navier–Stokes blow-up result.

## Theorem

Let H be a Hilbert space, let Q_R:H->H be contractions, and let G:[0,P]->H satisfy
\[
\sup_s\|G(s)\|_H\le M,\qquad
\|G(t)-G(s)\|_H\le\omega(|t-s|),
\]
where omega is a common modulus of continuity. Define
\[
E_R=\int_0^P\|Q_RG(s)\|_H^2\,ds.
\]
For every 0<h<=P/2,
\[
\boxed{\sup_{s\in[0,P]}\|Q_RG(s)\|_H^2
\le \frac{E_R}{h}+2M\omega(h).}
\]
Consequently, if E_R->0 as R->infinity, then the tails converge uniformly in phase.

## Proof

Put f_R(s)=||Q_RG(s)||^2. For any s,t,
\[
|f_R(s)-f_R(t)|
\le (||Q_RG(s)||+||Q_RG(t)||)||Q_R(G(s)-G(t))||
\le 2M\omega(|s-t|).
\]
Choose s_0 where f_R attains its maximum S_R (or use an approximating maximizer). On the intersection of [0,P] with [s_0-h,s_0+h], whose length is at least h,
\[
f_R(s)\ge S_R-2M\omega(h).
\]
Integrating gives E_R>=h(S_R-2M omega(h)), proving the estimate. Taking first R->infinity at fixed h and then h->0 proves uniform phase-tail convergence.

## Why this quantitative form is useful

The bound exposes the two competing errors: integrated tail mass E_R/h and temporal-modulus loss 2M omega(h). The optimal h can be selected from available PDE estimates, rather than merely invoking a qualitative compactness contradiction. If omega(h)<=C h^alpha, balancing the terms gives
\[
S_R\le \inf_{0<h\le P/2}\{E_R/h+2MC h^\alpha\}
\lesssim (MC)^{1/(\alpha+1)}E_R^{\alpha/(\alpha+1)}
\]
when the balancing h lies in (0,P/2]; otherwise use h=P/2.

## Navier–Stokes application boundary

For a DSS candidate, G must be the exact field entering the tail estimate (for example, vorticity or strain), not merely velocity. The required uniform L2 time modulus must be derived under the candidate's actual hypotheses, with constants independent of late similarity periods. Velocity continuity alone does not supply a vorticity or strain modulus. Weak energy bounds and finite spacetime norms alone do not establish it.

The next proof obligation is to derive omega(h) for the selected profile quantity from its evolution equation, parabolic smoothing, pressure reconstruction, and uniform profile bounds. If the required modulus fails, retain only the positive-measure-in-phase conclusion and do not use this corollary to claim uniform localization.

## Verification classification

RIGOROUS_ABSTRACT_LEMMA: proved above.
CONDITIONAL_DSS_APPLICATION: requires a separately established uniform L2 time modulus for the same field and integrated tail decay.
NOT_ESTABLISHED: no such Navier–Stokes vorticity/strain modulus is claimed here.
NOT_A_BLOWUP_RESULT: this is a quantitative compactness estimate, not a singularity construction.
