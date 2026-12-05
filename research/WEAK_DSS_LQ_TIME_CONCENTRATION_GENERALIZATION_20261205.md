# Weak DSS positive-trace time concentration: L^q generalization

**Status:** conditional analytic lemma; no profile existence or certificate claim.

Let W(s,y) be P-periodic in s, P>0, and suppose for all sufficiently large R
\[
\int_0^P\int_{B_R}|W(s,y)|^3\,dy\,ds\ge c_1\log R,
\tag{1}
\]
with c_1>0. Assume
\[
\sup_{s\in[0,P]}\|W(s)\|_{L^q(\mathbb R^3)}\le M_q,
\qquad 3\le q\le\infty.
\tag{2}
\]
Set h_R(s)=∫_{B_R}|W(s,y)|^3dy and E_R={s:h_R(s)>c_1 log(R)/(2P)}.

## Phase-time estimate

Hölder gives h_R(s)≤C_qM_q^3 R^{3(1-3/q)}. Splitting (1) over E_R and its complement gives
\[
\boxed{|E_R|\ge
\frac{c_1}{2C_qM_q^3}
\frac{\log R}{R^{3(1-3/q)}}.}
\tag{3}
\]

## Physical-time transfer

Use normalized backward similarity variables
\[
s=-\log((T-t)/T),\quad y=x/\sqrt{T-t},\quad
u(t,x)=(T-t)^{-1/2}W(s,y).
\]
For a fixed physical ball B_A choose
\[
n_R=\left\lceil\frac{2}{P}\log\frac{R\sqrt T}{A}\right\rceil,
\quad t_R(s)=T-Te^{-(s+n_RP)}.
\]
For sufficiently large R, n_R≥0 and
\[
A^2e^{-2P}/R^2\le T-t_R(s)\le A^2/R^2
\quad(0\le s\le P).
\]
Also t'_R(s)=T exp(-(s+n_RP)). DSS periodicity and the L^3 scaling yield, for s∈E_R,
\[
\int_{B_A}|u(t_R(s),x)|^3dx
=\int_{B_{A/\sqrt{T-t_R(s)}}}|W(s+n_RP,y)|^3dy
\ge h_R(s)>\frac{c_1}{2P}\log R.
\]
With F_R=t_R(E_R), (3) and the derivative lower bound imply
\[
\boxed{|F_R|\ge c_{A,T,P,q,M_q}
\frac{\log R}{R^{5-9/q}}.}
\tag{4}
\]
Furthermore F_R⊂[T-A^2/R^2, T-A^2e^{-2P}/R^2].

For q=6 this recovers exponent 7/2. For q=3, (3) grows like log R and contradicts |E_R|≤P for large R: positive trace is incompatible with a uniform global L^3 bound.

## Limitations

This is a conditional distribution-in-time estimate, not a pointwise blowup rate. It neither constructs W nor establishes positive trace nor supplies the missing numerical certificate. q>6 requires a genuinely uniform global L^q bound and cannot be inferred from the weak DSS predicate's L^6 control. The q=3 conclusion is a consistency obstruction under the stated uniform-in-slice hypothesis. Constants depend on ball and similarity normalizations.

The accompanying Python checker tests exponent identities and the physical-time map on a deterministic grid; it is not a proof of the analytic hypotheses.
