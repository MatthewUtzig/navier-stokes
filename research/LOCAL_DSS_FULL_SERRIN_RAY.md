# Full finite Serrin-ray divergence from a nonzero DSS profile

**Date:** 2026-12-05  
**Status:** conditional analytic strengthening of the local DSS concentration result; not a profile-existence, certificate-verification, or blow-up theorem.

## 1. Result

Assume the profile-orbit and transfer hypotheses used by the repository's **FieldReading**, **IsOrbit**, and **TransferHolds** interfaces:

- \(X\) is the profile space and \(V:X\to L^6(\mathbb R^3)\) is the continuous linear velocity-reading map.
- \(V\) is injective and covariant under the fixed orthogonal symmetry of the orbit.
- \(w:\mathbb R\to X\) is a nonzero relative-periodic orbit with period \(P>0\):
  \[
  w\in C(\mathbb R;X),\qquad w(s+P)=\rho w(s).
  \]
- The transfer estimate holds for \(\mu=1-t\):
  \[
  \|D_\mu u(t)-w(-\log\mu)\|_X\le C\mu^\kappa,\qquad \kappa>0,
  \]
  and the field-reading map intertwines \(D_\mu\) with
  \[
  (\mathcal D_\mu f)(y)=\sqrt{\mu}\,f(\sqrt{\mu}\,y).
  \]
- The physical velocity is represented by \(V(u(t))\).

Then, for every finite \(p\in(3,\infty)\), with the Serrin exponent
\[
q=\frac{2p}{p-3},\qquad \frac2q+\frac3p=1,
\]
the corresponding critical norm diverges:
\[
\boxed{u\notin L^q((t_0,1);L^p(\mathbb R^3)).}
\]
The same recurring concentration gives
\[
\int_{t_0}^1\|u(t)\|_\infty^2\,dt=\infty.
\]
At \(p=3\), the argument gives a positive lower bound for the \(L^3\) norm on recurring bands, not divergence of the \(L^\infty_tL^3_x\) norm.

This strengthens the existing \(p\ge6\) corollary to the entire finite Serrin ray \(3<p<\infty\).

## 2. Why the range \(3<p<6\) is available

Choose \(s_0\) with \(w(s_0)\ne0\). Injectivity of \(V\) implies \(f_0=V(w(s_0))\ne0\) in \(L^6(\mathbb R^3)\). Hence there is a radius \(R>0\) for which
\[
N_6:=\|f_0\|_{L^6(B_R)}>0.
\]

For every finite \(p<6\), restriction to the finite-volume ball gives the bounded embedding
\[
\|g\|_{L^p(B_R)}
\le |B_R|^{\,1/p-1/6}\|g\|_{L^6(B_R)}.
\]
In particular, \(N_p:=\|f_0\|_{L^p(B_R)}>0\): if \(N_p=0\), then \(f_0=0\) almost everywhere on \(B_R\), contradicting \(N_6>0\).

Moreover, for \(s,s'\in\mathbb R\),
\[
\begin{aligned}
|\,\|V(w(s))\|_{L^p(B_R)}-\|V(w(s'))\|_{L^p(B_R)}\,|
&\le \|V(w(s)-w(s'))\|_{L^p(B_R)}\\
&\le |B_R|^{\,1/p-1/6}\|V\|\,\|w(s)-w(s')\|_X.
\end{aligned}
\]
Thus \(F_p(s)=\|V(w(s))\|_{L^p(B_R)}\) is continuous. The continuity is not an extra PDE regularity assumption: the repository's formal **IsOrbit** structure explicitly contains **cont : Continuous w** in **lean/Breakdown/Base/Framework.lean**.

Choose \(0<\delta<P/2\) so that
\[
F_p(s_0+\theta)\ge 3N_p/4\quad (|\theta|\le\delta).
\]
The fixed orthogonal recurrence preserves centered balls and \(L^p\) norms, so the same lower bound holds on every translated phase window \(s_0+nP+[-\delta,\delta]\).

The transfer error is small in local \(L^p(B_R)\), because
\[
\|V(D_\mu u(t)-w(s))\|_{L^p(B_R)}
\le |B_R|^{\,1/p-1/6}\|V\|C\mu^\kappa.
\]
It tends uniformly to zero on each late phase window as \(n\to\infty\). Therefore, for all sufficiently large \(n\),
\[
\|V(D_\mu u(t))\|_{L^p(B_R)}\ge N_p/2
\]
throughout \(s\in[s_0+nP-\delta,s_0+nP+\delta]\).

This is the key improvement over the \(p\ge6\) argument: for \(3<p<6\), the finite-volume embedding supplies continuity and positivity of the local \(L^p\) norm. We do **not** infer a lower \(L^p\) bound from a lower \(L^6\) bound and a lower \(L^\infty\) bound.

## 3. Why the tempting \(L^6\)-\(L^\infty\) interpolation shortcut fails

For a nonzero \(\phi\in C_c^\infty(\mathbb R^3)\), define
\[
f_\varepsilon(x)=\varepsilon^{-1/2}\phi(x/\varepsilon).
\]
Then
\[
\|f_\varepsilon\|_6=\|\phi\|_6,\qquad
\|f_\varepsilon\|_\infty=\varepsilon^{-1/2}\|\phi\|_\infty,
\]
while for \(3<p<6\),
\[
\|f_\varepsilon\|_p
=\varepsilon^{3/p-1/2}\|\phi\|_p\longrightarrow0.
\]
Thus a fixed positive \(L^6\) norm and a growing \(L^\infty\) norm do not force a positive lower bound on \(L^p\) for \(p<6\). An interpolation inequality with an \(L^\infty\) denominator requires an upper bound on that denominator. The local \(L^p\)-positivity-and-continuity argument above avoids this invalid inference.

## 4. The range \(6\le p<\infty\)

The same phase-window argument first gives a local \(L^6\) lower bound. For \(p\ge6\), finite-volume Hölder gives
\[
\|g\|_{L^6(B_R)}
\le |B_R|^{\,1/6-1/p}\|g\|_{L^p(B_R)},
\]
so
\[
\|g\|_{L^p(B_R)}
\ge |B_R|^{\,1/p-1/6}\|g\|_{L^6(B_R)}.
\]
This recovers the existing \(p\ge6\) result.

## 5. Physical-space scaling and the critical time integral

Let \(\mu=1-t=e^{-s}\). The dilation identity is
\[
\|V(u(t))\|_{L^p(B_{R\sqrt{\mu}})}
=\mu^{-1/2+3/(2p)}
 \|V(D_\mu u(t))\|_{L^p(B_R)}.
\]
Combining the preceding phase-window bounds, for every fixed finite \(p>3\) there is \(c_p>0\) such that
\[
\|u(t)\|_{L^p(B_{R\sqrt{1-t}})}
\ge c_p(1-t)^{-1/2+3/(2p)}
\]
on every sufficiently late band
\[
s\in[s_0+nP-\delta,s_0+nP+\delta].
\]

The critical exponent satisfies
\[
q\left(-\frac12+\frac{3}{2p}\right)=-1.
\]
Since \(dt=(1-t)\,ds\), each corresponding physical-time band \(J_n\) obeys
\[
\int_{J_n}\|u(t)\|_{L^p(\mathbb R^3)}^q\,dt
\ge c_p^q\int_{s_0+nP-\delta}^{s_0+nP+\delta}ds
=2\delta c_p^q>0.
\]
The bands are disjoint because \(2\delta<P\), and accumulate at \(t=1\). Summing them proves divergence of the full Serrin norm.

For \(p=3\), the scaling exponent is zero and the same argument gives a nonzero lower bound on recurring bands; this does not contradict boundedness of \(L^\infty_tL^3_x\). For \(p=\infty\), the local \(L^6\)-to-\(L^\infty\) estimate gives a lower bound \(c_\infty(1-t)^{-1/2}\), whose square has a constant positive integral on each logarithmic band. No endpoint continuation theorem is invoked.

## 6. Formal interface audit

The relevant existing definitions were inspected:

- **lean/Breakdown/Base/Framework.lean**: **MildFramework.IsOrbit** has **cont : Continuous w**, **periodic**, and **nonzero**.
- **lean/Breakdown/Uniqueness/Basic.lean**: **FieldReading** uses a continuous linear map \(V:X\to L^6\), with injectivity and rotation/dilation covariance.
- **lean/Breakdown/Uniqueness/LocalBlowup.lean**: the existing discrete-time contradiction already proves that a nonzero orbit phase has positive \(L^6\) mass on some centered ball and that orthogonal recurrence preserves that local norm.

Thus the continuity hypothesis previously written as an additional assumption in **LOCAL_L6_DSS_INTERVAL_LOWER_BOUND.md** is already supplied by the repository's **IsOrbit.cont**. The interval estimate itself is still an analytic corollary, not yet a separately added Lean theorem. A full formalization should explicitly construct the finite-volume restriction map \(L^6(\mathbb R^3)\to L^p(B_R)\) and prove its operator bound.

## 7. Scope and limitations

- This is conditional on the orbit, injective field reading, fixed orthogonal recurrence, and transfer estimate.
- It does not establish that the Alpöge–Buckmaster numerical certificate exists or satisfies its stated conditions.
- It does not derive strong spatial regularity from the weak profile theorem.
- It does not prove nonlinear stability or the existence of the required transfer to smooth compactly supported data.
- It does not establish a new blow-up theorem for the original PDE.

**Classification:** a rigorous conditional strengthening of the profile-to-Serrin-norm implication. It removes an unnecessary continuity assumption and extends the finite critical Serrin divergence from \(p\ge6\) to every \(p>3\).
