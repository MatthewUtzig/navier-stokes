# Refined annulus-to-time transfer: a log-log lower bound in every late time period

**Date:** 2026-12-05

**Status:** conditional analytic refinement of the DSS critical-\(L^3\) transfer. It does not construct a profile, verify a numerical certificate, or independently prove Navier–Stokes blow-up.

## 1. Hypotheses

Let \(W(s,y)\) be a smooth backward discretely self-similar profile with period \(P>0\) and orthogonal recurrence
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\]
Assume the Type-I upper bound and positive spherical-trace lower bound that yield constants \(0<b_3\le C_U\) and, for every real \(n\ge1\),
\[
A_n=\{y:R_*<|y|<R_*e^n\},\qquad
g_n(s)=\frac1n\int_{A_n}|W(s,y)|^3\,dy,
\]
\[
0\le g_n(s)\le C_U,\qquad
\frac1P\int_0^P g_n(s)\,ds\ge b_3.
\tag{1.1}
\]
The extension from integer to real \(n\) is legitimate: the spherical-trace lower bound is available for every radius \(R\ge R_*\), and integrating it with \(dR/R\) from \(R_*\) to \(R_*e^n\) gives (1.1) for every real \(n\ge1\).

Assume also that a smooth finite-energy Navier–Stokes solution \(u\), with candidate singular time \(T\), has similarity variables
\[
s=\log\frac{T}{T-t},\qquad
y=\frac{x-x_0}{\sqrt{T-t}},\qquad
u(t,x)=(T-t)^{-1/2}U(s,y),
\]
and the uniform tracking estimate
\[
\|\nabla_y(U(s)-W(s))\|_{L^2(\mathbb R^3)}
\le C_{\rm stab}e^{-\kappa s},
\qquad s\ge s_0,\quad 0<\kappa<\frac14.
\tag{1.2}
\]
All conclusions below are conditional on these profile and stability hypotheses.

## 2. Positive phase measure at every annular scale

Fix \(0<\alpha<b_3\), and define
\[
E_{\alpha,n}=\{s\in[0,P):g_n(s)>\alpha\}.
\]
Writing \(\delta_{\alpha,n}=|E_{\alpha,n}|/P\), (1.1) gives
\[
b_3\le \frac1P\int_0^P g_n(s)\,ds
\le \alpha(1-\delta_{\alpha,n})+C_U\delta_{\alpha,n}.
\]
Hence, for every real \(n\ge1\),
\[
\boxed{
|E_{\alpha,n}|\ge \delta_\alpha P,\qquad
\delta_\alpha=\frac{b_3-\alpha}{C_U-\alpha}>0.
}
\tag{2.1}
\]
For every \(s\in E_{\alpha,n}\),
\[
\|W(s)\|_{L^3(A_n)}>(\alpha n)^{1/3}.
\tag{2.2}
\]

## 3. Finite-annulus tracking error

Sobolev and (1.2) imply
\[
\|U(s)-W(s)\|_{L^6}
\le C_{\rm Sob}C_{\rm stab}e^{-\kappa s}.
\]
Since \(|A_n|\le (4\pi/3)R_*^3e^{3n}\), Hölder gives
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_{\rm ann}e^{n/2-\kappa s},
\tag{3.1}
\]
where
\[
C_{\rm ann}
=C_{\rm Sob}C_{\rm stab}
\left(\frac{4\pi}{3}\right)^{1/6}R_*^{1/2}.
\]
The constant is independent of \(n\) and \(s\).

## 4. Logarithmically earlier synchronization

The usual synchronization \(s\ge n/(2\kappa)\) makes the error in (3.1) bounded. The profile lower bound grows like \(n^{1/3}\), so it is enough to allow an error that is a fixed small fraction of \(n^{1/3}\).

Fix \(0<\varepsilon<1\), and put
\[
\eta_\varepsilon=1-(1-\varepsilon)^{1/3}.
\]
Choose \(C_0\) large enough that
\[
C_{\rm ann}e^{-\kappa C_0}
\le \eta_\varepsilon\alpha^{1/3}.
\tag{4.1}
\]
Define
\[
\phi(n)=\frac{n}{2\kappa}
-\frac{\log n}{3\kappa}+C_0.
\tag{4.2}
\]
For \(n>2/3\),
\[
\phi'(n)=\frac1{2\kappa}-\frac1{3\kappa n}>0,
\]
and \(\phi(n)\to\infty\). Thus, for every sufficiently large integer \(k\), there is a unique real \(n_k\ge1\) such that
\[
\phi(n_k)=kP.
\tag{4.3}
\]

Translate the phase set into the \(k\)-th similarity-time period:
\[
G_k=kP+E_{\alpha,n_k}
\subset[kP,(k+1)P).
\]
Its measure satisfies
\[
|G_k|=|E_{\alpha,n_k}|\ge\delta_\alpha P.
\tag{4.4}
\]
The orthogonal DSS recurrence preserves the \(L^3\) norm on every radial annulus, so (2.2) gives
\[
\|W(s)\|_{L^3(A_{n_k})}>(\alpha n_k)^{1/3}
\qquad(s\in G_k).
\]
For such \(s\), we have \(s\ge kP=\phi(n_k)\). By (3.1) and (4.1),
\[
\begin{aligned}
\|U(s)-W(s)\|_{L^3(A_{n_k})}
&\le C_{\rm ann}e^{n_k/2-\kappa kP}\\
&=C_{\rm ann}e^{-\kappa C_0}n_k^{1/3}\\
&\le\eta_\varepsilon(\alpha n_k)^{1/3}.
\end{aligned}
\]
Consequently, for every sufficiently large \(k\),
\[
\boxed{
\|u(t(s))\|_{L^3(\mathbb R^3)}^3
\ge (1-\varepsilon)\alpha n_k
\quad\text{for every }s\in G_k.
}
\tag{4.5}
\]
Critical Navier–Stokes scaling preserves the \(L^3\) norm.

## 5. The secondary logarithmic correction

For \(s\in G_k\subset[kP,(k+1)P)\), (4.3) implies
\[
s<
\frac{n_k}{2\kappa}
-\frac{\log n_k}{3\kappa}+C_0+P.
\]
Rearranging,
\[
n_k>2\kappa s+\frac23\log n_k-2\kappa(C_0+P).
\tag{5.1}
\]
Also \(s<n_k/(2\kappa)+C_0+P\), so \(n_k\ge\kappa s\) for all sufficiently large \(k\). Therefore
\[
\log n_k\ge\log s+\log\kappa.
\]
Combining this with (5.1), there is a constant
\[
C_1=2\kappa(C_0+P)-\frac23\log\kappa
\]
such that
\[
n_k\ge2\kappa s+\frac23\log s-C_1.
\tag{5.2}
\]
Substituting into (4.5) proves
\[
\boxed{
\|u(t(s))\|_3^3
\ge (1-\varepsilon)\alpha
\left(2\kappa s+\frac23\log s-C_1\right),
\qquad s\in G_k.
}
\tag{5.3}
\]
Since \(s=\log(T/(T-t))\), the second term is a \(\log\log(T/(T-t))\) correction.

In particular, for any
\[
a_1<2(1-\varepsilon)\alpha\kappa,\qquad
a_2<\frac23(1-\varepsilon)\alpha,
\]
all sufficiently late good-time sets satisfy
\[
\|u(t)\|_3^3
\ge a_1\log\frac{T}{T-t}
+a_2\log\log\frac{T}{T-t}.
\tag{5.4}
\]
The constants \(a_1,a_2\) may be chosen simultaneously. By taking \(\alpha\uparrow b_3\), \(\kappa\uparrow1/4\), and \(\varepsilon\downarrow0\), their respective upper limits are \(b_3/2\) and \(2b_3/3\).

## 6. Positive density in every late physical-time slab

The \(k\)-th similarity-time period is
\[
I_k=[kP,(k+1)P),
\]
and its physical-time image is
\[
J_k=[T(1-e^{-kP}),\,T(1-e^{-(k+1)P})).
\]
These physical-time slabs are disjoint and cover a tail approaching \(T\).

By (4.4), the good set \(G_k\subset I_k\) has similarity-time measure at least \(\delta_\alpha P\). Since \(dt/ds=Te^{-s}\),
\[
|t(G_k)|
\ge Te^{-(k+1)P}\delta_\alpha P.
\]
The full slab has length
\[
|J_k|=Te^{-kP}(1-e^{-P}).
\]
Therefore every sufficiently late physical-time slab contains a good-time subset with relative measure at least
\[
\boxed{
\frac{|t(G_k)|}{|J_k|}
\ge \frac{\delta_\alpha P}{e^P-1}>0.
}
\tag{6.1}
\]
The lower density is uniform in \(k\), not merely along a sparse subsequence of windows.

## 7. Pointwise concentration consequence

The same good-time sets yield a pointwise blow-up lower bound. From (4.3),
\[
n_k=2\kappa kP+\frac23\log n_k-2\kappa C_0.
\]
Since \(kP\le s<(k+1)P\), the relation first gives \(n_k=O(s)\), and then
\[
n_k\le 2\kappa s+\frac23\log s+C_2
\tag{7.1}
\]
for a constant \(C_2\). The physical annulus
\[
\widetilde A_k(t)=x_0+\sqrt{T-t}\,A_{n_k}
\]
therefore satisfies
\[
|\widetilde A_k(t)|
=(T-t)^{3/2}|A_{n_k}|
\le C e^{-3s/2}e^{3n_k}
\le C s^2e^{-3(1/2-2\kappa)s}.
\tag{7.2}
\]
On \(G_k\), (4.5) and \(n_k\ge\kappa s\) give
\[
\int_{\widetilde A_k(t)}|u(t,x)|^3\,dx
\ge c s.
\tag{7.3}
\]
Combining (7.2) and (7.3),
\[
\boxed{
\|u(t)\|_{L^\infty(\mathbb R^3)}
\ge c\,s^{-1/3}e^{(1/2-2\kappa)s}
=
c\left(\log\frac{T}{T-t}\right)^{-1/3}
\left(\frac{T}{T-t}\right)^{1/2-2\kappa},
\quad s\in G_k.
}
\tag{7.4}
\]
Because \(\kappa<1/4\), the power \(1/2-2\kappa\) is positive. Thus the conditional construction forces an explicit \(L^\infty\) divergence on a positive fraction of every sufficiently late physical-time slab \(J_k\).

More generally, for every \(3\le q\le\infty\), Hölder on the same annulus gives
\[
\|u(t)\|_{L^q(\widetilde A_k(t))}
\ge c_q\,s^{2/q-1/3}
e^{(1/2-2\kappa)(1-3/q)s},
\qquad s\in G_k,
\tag{7.5}
\]
with the usual \(q=\infty\) interpretation. These are localized norm lower bounds; the global \(L^q\) norm is at least as large whenever defined.

## 8. Interpretation and scope

This refinement preserves the leading \(b_3/2\) coefficient available from the improved positive-measure transfer, adds a secondary positive \(\log\log(T/(T-t))\) term, and places the lower bound on a positive fraction of **every sufficiently late logarithmic-time period**.

The improvement uses two observations:

1. The annular mean lower bound is valid for every real \(n\ge1\), not only integer \(n\).
2. Synchronizing at
   \[
   \frac{n}{2\kappa}-\frac{\log n}{3\kappa}+O(1)
   \]
   is sufficient because the profile \(L^3\) norm grows like \(n^{1/3}\); a bounded fraction of that norm can absorb the finite-annulus tracking error.

The result remains conditional on:
- existence of the smooth DSS profile and its positive spherical trace;
- the uniform Type-I bound and period-averaged annular lower bound;
- the exact orthogonal DSS recurrence;
- the finite-codimension stability estimate (1.2);
- the profile and certificate claims in the source paper.

It does not verify the missing numerical certificate, the Arb/FLINT computation, or the paper-to-Lean correspondence. It does not independently establish an unforced blow-up solution.

**Research status:** proved conditional analytic refinement; no new numerical evidence and no independent proof of the Clay problem.
