# Log-periodic critical tails exclude every finite-q L^{3,q} class

**Date:** 2026-12-06 UTC
**Status:** conditional theorem; exact measure-theoretic consequence of a uniform nonzero log-periodic tail. Not a profile existence theorem or a Navier–Stokes blow-up result.

## Theorem

Let $W(s,\cdot)$ be a measurable vector field on $\mathbb R^3$ for each phase $s$ in a compact period. Assume there are constants $C,a,d,m,\lambda,R_*>0$, a measurable angular patch $\Gamma\subset S^2$ with surface measure $m$, and a phase-uniform family of disjoint radial shells
\[
S_k(s)=\{r\theta:\ \log r-s/2\in I+k\lambda,\ \theta\in\Gamma\},\qquad |I|=d,
\]
for all $k\ge k_*$, such that
\[
|W(s,r\theta)|\le C/r\quad(r\ge R_*),\qquad
|W(s,r\theta)|\ge a/r\quad(r\theta\in S_k(s)).
\]
Then, uniformly in phase:
1. $W(s,\cdot)$ belongs to weak $L^3=L^{3,\infty}$ on the exterior;
2. $W(s,\cdot)$ belongs to no Lorentz space $L^{3,q}$ with $0<q<\infty$;
3. in particular, $W(s,\cdot)\notin L^3$.

The second assertion is stronger than the usual infinite strong-$L^3$ conclusion: the tail is at the weak-$L^3$ endpoint and fails every finite Lorentz refinement.

## Proof

The upper bound gives
\[
\{|W|>t\}\cap\{r\ge R_*\}\subseteq\{R_*\le r<C/t\},
\]
hence
\[
\sup_{t>0}t^3|\{|W|>t\}\cap\{r\ge R_*\}|
\le (4\pi/3)C^3.
\]
This is the weak-$L^3$ bound.

For the lower bound, write the radial interval of $S_k(s)$ as $[R_k,R_ke^d]$, where successive $R_k$ have ratio $e^\lambda$. For sufficiently small $t>0$, choose the largest $k\ge k_*$ such that
\[
R_ke^d\le a/(2t).
\]
Then $|W|\ge a/r\ge 2t$ throughout this shell. Maximality gives
\[
R_k>\frac{a}{2t}e^{-(\lambda+d)}.
\]
The volume of the shell restricted to $\Gamma$ is
\[
|S_k(s)|=\frac m3 R_k^3(e^{3d}-1).
\]
Consequently
\[
t^3|\{|W|>t\}|
\ge \frac{ma^3}{24}(e^{3d}-1)e^{-3(\lambda+d)}
=:c_*>0
\]
for all sufficiently small $t$, with $c_*$ independent of phase.

Using the standard Lorentz distribution-function quasi-norm (up to an equivalent normalization),
\[
\|W\|_{L^{3,q}}^q\asymp
\int_0^\infty
\left[t\,|\{|W|>t\}|^{1/3}\right]^q\frac{dt}{t},
\qquad 0<q<\infty.
\]
The lower bound makes the integrand in brackets at least $c_*^{1/3}$ for every sufficiently small $t$. Thus the integral dominates a positive multiple of $\int_0^{t_0}dt/t=\infty$. This proves failure of every finite-$q$ Lorentz class. The $q=3$ case includes strong $L^3$.

## Consequences for Navier–Stokes endpoint arguments

- An $r^{-1}$ tail with a nonzero log-periodic leading coefficient is compatible with weak-$L^3$ control but cannot satisfy any finite-$q$ $L^{3,q}$ bound.
- Therefore any continuation argument using a finite Lorentz refinement of $L^3$ is obstructed by this tail, not only the strong-$L^3$ endpoint.
- This is a statement about a candidate profile's spatial tail. It does not show that the profile solves the nonlinear similarity equations, meets pressure matching, or can be tracked by a localized finite-energy physical solution.
- A physical localization theorem must separately quantify the annuli on which the lower tail persists, the cutoff errors, and the energy/pressure transfer. It is invalid to transfer this infinite-domain profile norm directly to the physical solution without those estimates.

## Verification

The proof uses only spherical-coordinate volume, geometric spacing of logarithmic shells, and the Lorentz distribution-function characterization. The constant $c_*$ is explicit. The assumptions must be checked uniformly in phase and on one fixed positive-area angular patch for the actual profile before applying the theorem.

## Relation to existing project result

This strengthens the conditional weak-$L^3$/not-strong-$L^3$ classification in `DSS_CRITICAL_TAIL_WEAK_L3_STRONG_L3_GAP_20261206.md`. It does not remove any of that document's profile-existence, pressure-compatibility, or physical-localization proof obligations.

## Reference

Escauriaza, Seregin and Šverák (2003), “$L_{3,\infty}$-solutions of Navier–Stokes equations and backward uniqueness,” *Russian Mathematical Surveys* 58(2), 211–250.
