# Trace-to-Lorentz obstruction for nonzero backward DSS profiles

**Date:** 2026-12-06
**Status:** conditional theorem; not a profile-existence or Navier–Stokes blow-up theorem.
**Depends on:** \`QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md\` and \`DSS_PDE_TRACE_TO_LOGARITHMIC_L3_LOWER_BOUND_20261206_GPT62.md\`.

## Theorem

Let \(W:[0,P]\times\mathbb R^3\to\mathbb R^3\) be measurable and suppose, for constants \(P,L,C_W>0\) and \(R_*\ge1\),
\[
\int_0^P\int_{\partial B_r}|W(s,y)|^2\,dS\,ds\ge L/2
\quad(r\ge R_*),
\qquad
|W(s,y)|\le C_W/r
\quad(|y|=r\ge R_*).
\]
Then for every finite Lorentz exponent \(q>0\),
\[
W\notin L^{3,q}([0,P]\times\mathbb R^3),
\]
where the rearrangement uses product measure \(ds\,dy\). In particular this holds for every finite Banach Lorentz exponent \(q\ge1\).

## Proof with explicit shell constants

Set
\[
a=\sqrt{\frac{L}{16\pi P}}.
\]
On each sphere of radius \(r\ge R_*\), the subset where \(|W|<a/r\) contributes at most
\[
\frac{a^2}{r^2}(4\pi P r^2)=4\pi P a^2=L/4
\]
to the spherical \(L^2\) integral. Thus the set
\[
H_r=\{(s,y): |y|=r,\ |W(s,y)|\ge a/r\}
\]
has spherical-time measure at least \(Lr^2/(4C_W^2)\), since \(|W|^2\le C_W^2/r^2\).

Choose \(\lambda>1\) so large that
\[
\lambda^3\ge\frac{32\pi P C_W^2}{L}.
\]
For \(R_k=R_*\lambda^k\), define the disjoint measurable shells
\[
E_k=\{(s,y):R_k\le |y|<\lambda R_k,\ |W(s,y)|\ge a/|y|\}.
\]
Coarea gives
\[
V_k:=|E_k|\ge
\frac{L}{12C_W^2}(\lambda^3-1)R_k^3.
\]
The full product-measure shell has volume
\[
V_k\le\frac{4\pi P}{3}(\lambda^3-1)R_k^3.
\]
Combining the lower bound for \(V_k\) with the upper bound for \(V_{k-1}\) yields
\[
\frac{V_k}{V_{k-1}}
\ge\frac{L\lambda^3}{16\pi P C_W^2}\ge2.
\]
On \(E_k\), \(|W|\ge A_k:=a/(\lambda R_k)\), and hence
\[
A_k^3V_k\ge
\frac{a^3L}{12C_W^2}\left(1-\lambda^{-3}\right)=:c_*>0.
\]
The non-geometric finite-Lorentz shell lemma therefore applies with volume ratio \(Q=2\) and scale-neutral lower bound \(c_*\), proving divergence of every finite \(L^{3,q}\) Lorentz quasi-norm.

## Application to the spherical-trace law

The quantitative spherical-trace theorem supplies the first hypothesis for all \(r\ge R_*\), with
\[
R_*=\max\left(1,\sqrt{\frac{2(6\nu C_G+\tfrac32C_{\mathcal R})}{L}}\right).
\]
Its assumed pointwise decay \(|W|\le C_W(1+r)^{-1}\) supplies the second. Thus every nonzero periodic profile in that theorem's class has infinite space-time \(L^{3,q}\) norm for every finite \(q\).

## Scope and caveats

This is a necessary tail obstruction for the *global similarity profile*. It does not imply that a localized physical reconstruction has infinite \(L^3\) norm: localization changes the far field, and the matching error must be analyzed separately. It does not contradict finite-energy localization, establish a profile, or prove blow-up. Its use against a proposed DSS construction requires checking that the actual profile satisfies the spherical-trace theorem's hypotheses with the same pressure normalization, decay constants, period matching and domain.

The proof uses only the spherical \(L^2\) lower bound and pointwise \(r^{-1}\) upper bound; it requires no pointwise angular asymptotic.
