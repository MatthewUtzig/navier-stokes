# Weak DSS positive-trace time concentration: L^q generalization

**Status:** conditional analytic lemma; no profile existence or certificate claim.  
**Scope:** a weak discretely self-similar profile with period P>0, positive logarithmic annular trace, and a uniform spatial L^q bound.

## Hypotheses

Let W(s,y) be P-periodic in s and suppose that for all sufficiently large R,
\[
\int_0^P\int_{B_R}|W(s,y)|^3\,dy\,ds\ge c_1\log R,
\tag{1}
\]
where c_1>0. Assume also
\[
\sup_{s\in[0,P]}\|W(s)\|_{L^q(\mathbb R^3)}\le M_q,
\qquad 3\le q\le\infty.
\tag{2}
\]
For q=∞ interpret the usual limiting Hölder exponent.

Set h_R(s)=∫_{B_R}|W(s,y)|^3dy and E_R={s:h_R(s)>c_1 log(R)/(2P)}.

## Phase-time estimate

Hölder gives
\[
h_R(s)\le |B_R|^{1-3/q}M_q^3
\le C_qM_q^3 R^{3(1-3/q)}.
\]
Splitting the integral in (1) over E_R and its complement yields
\[
c_1\log R\le \frac{c_1}{2}\log R+
C_qM_q^3R^{3(1-3/q)}|E_R|.
\]
Consequently
\[
\boxed{|E_R|\ge
\frac{c_1}{2C_qM_q^3}
\frac{\log R}{R^{3(1-3/q)}}.}
\tag{3}
\]

## Physical-time transfer

Use backward similarity variables
\[
s=-\log(T-t),\qquad y=x/\sqrt{T-t},
\qquad u(t,x)=(T-t)^{-1/2}W(s,y),
\]
with harmless fixed normalization of T absorbed into s. For a fixed physical ball B_A, choose
\[
n_R=\left\lceil\frac{2}{P}\log\frac{R\sqrt T}{A}\right\rceil,
\quad
t_R(s)=T-Te^{-(s+n_RP)}.
\]
For sufficiently large R, n_R≥0 and
\[
\frac{A^2e^{-2P}}{R^2}
\le T-t_R(s)\le\frac{A^2}{R^2}
\quad(0\le s\le P).
\]
The map is monotone, with t'_R(s)=T exp(-(s+n_RP)). DSS periodicity and the change of variables imply, for s∈E_R,
\[
\int_{B_A}|u(t_R(s),x)|^3dx
=\int_{B_{A/\sqrt{T-t_R(s)}}}|W(s+n_RP,y)|^3dy
\ge h_R(s)>\frac{c_1}{2P}\log R.
\]
Writing F_R=t_R(E_R), the derivative lower bound and (3) give
\[
\boxed{|F_R|\ge c_{A,T,P,q,M_q}
\frac{\log R}{R^{5-9/q}}.}
\tag{4}
\]
Moreover F_R is contained in the terminal parabolic window
\[
[T-A^2/R^2,\;T-A^2e^{-2P}/R^2].
\]

For q=6, (4) recovers the exponent 7/2. For q=3, the phase-time estimate (3) grows like log R, contradicting |E_R|≤P for large R. Thus the positive-trace hypothesis is incompatible with a uniform global L^3 bound.

## Interpretation and limitations

- This is a conditional distribution-in-time estimate, not a pointwise blowup rate.
- It does not construct W, establish positive trace, or supply the missing numerical certificate.
- q>6 improves the profile-space exponent but requires a genuinely uniform global L^q bound; it must not be inferred from the weak DSS predicate's L^6 control.
- The q=3 contradiction is a consistency obstruction under the stated uniform-in-slice hypothesis.
- The exact constants depend on the normalization of the balls and similarity variables.

## Verification

The accompanying Python checker tests the exponent identity and physical-time window/derivative bounds over a deterministic parameter grid. It is a consistency checker for the change of variables, not a proof of the analytic hypotheses.
