# Sobolev regularity needed for similarity-profile tracking

**Date:** 2026-12-05  
**Parent result:** SELF_SIMILAR_TRACKING_BLOWUP_LEMMA.md  
**Status:** exact embedding thresholds and a divergence-free H2 counterexample established.  
**Scope:** identifies what regularity is sufficient to apply the tracking-to-blow-up lemma; does not show that a published construction supplies it.

## 1. The tracking lemma needs pointwise gradient control

The DSS tracking criterion assumes
\[
\|\nabla E(s)\|_{L^\infty(K)}\longrightarrow0
\]
on a fixed compact set \(K\). This is exactly what lets a nonzero recurrent profile gradient survive the perturbation and yield
\[
\|\nabla u(t_n)\|_{L^\infty(B_{R\sqrt{T-t_n}})}
\gtrsim (T-t_n)^{-1}.
\]

A bound on \(E\) in \(H^2\) alone does not provide this pointwise control in three dimensions.

## 2. Sufficient Sobolev hypotheses

Choose bounded Lipschitz domains \(K\Subset K'\subset\mathbb R^3\).

If \(p>3\), Morrey's embedding gives
\[
W^{1,p}(K')\hookrightarrow C^{0,\alpha}(\overline K'),
\qquad \alpha=1-\frac3p>0.
\]
Apply it to \(\nabla E\). Thus
\[
\boxed{\|E(s)\|_{W^{2,p}(K')}\to0,\quad p>3
\ \Longrightarrow\
\|\nabla E(s)\|_{L^\infty(K)}\to0.}
\tag{1}
\]
Likewise, for every \(\epsilon>0\),
\[
\boxed{\|E(s)\|_{H^{5/2+\epsilon}(K')}\to0
\ \Longrightarrow\
\|\nabla E(s)\|_{L^\infty(K)}\to0.}
\tag{2}
\]
The same assumptions imply \(\|\nabla\times E(s)\|_{L^\infty(K)}\to0\), so they also provide the local perturbation control needed by the BKM version of the tracking criterion.

These are sufficient conditions. Other Besov, Hölder or anisotropic embeddings may also suffice, provided they yield uniform convergence of the first derivatives on \(K\).

## 3. A divergence-free counterexample: H2 convergence does not imply gradient tracking

Let \(\chi\in C_c^\infty(\mathbb R^3)\) equal one near the origin, define
\[
\psi(x)=\tfrac12x_1^2\chi(x),\qquad
A(x)=(0,0,\psi(x)),\qquad
v=\nabla\times A.
\]
Then \(v\in C_c^\infty(\mathbb R^3;\mathbb R^3)\) is divergence-free. Near the origin,
\[
v(x)=(0,-x_1,0),
\]
so \(\nabla v(0)\ne0\).

For \(0<\epsilon\ll1\), set
\[
E_\epsilon(x)=\epsilon^{3/4}v(x/\epsilon).
\]
It remains smooth, compactly supported and divergence-free. A change of variables gives, for each derivative order \(k\),
\[
\|D^kE_\epsilon\|_2
=\epsilon^{9/4-k}\|D^kv\|_2.
\]
Consequently
\[
\|E_\epsilon\|_{H^2}=O(\epsilon^{1/4})\to0,
\qquad
\|\nabla E_\epsilon\|_\infty
=\epsilon^{-1/4}\|\nabla v\|_\infty\to\infty.
\tag{3}
\]
Thus even smooth, compactly supported, divergence-free perturbations can converge to zero in \(H^2\) while their gradient supremum diverges. An H2 bound or convergence statement cannot replace the \(C^1(K)\) tracking hypothesis.

## 4. Consequence for the weak-profile-to-blow-up route

The weak profile spaces visible in the upstream Lean development include \(W\in L^6\), \(\nabla W\in L^2\), and second derivatives in \(L^2\). Such an \(H^2\)-level bound is compatible with (3), and by itself does not imply \(W^{1,\infty}_{\rm loc}\) control.

Therefore a proof that starts from a weak periodic profile and aims to invoke the tracking lemma must supply an additional regularity or convergence step, for example:
- a uniform \(W^{2,p}_{\rm loc}\) estimate with \(p>3\);
- convergence in \(H^{5/2+\epsilon}_{\rm loc}\);
- a direct validated \(C^1(K)\) estimate;
- or a different blow-up argument that avoids pointwise gradient tracking.

The paper-to-Lean audit must identify where this upgrade is proved, or whether the formal breakdown theorem uses a separate weak-profile contradiction that does not require it. Do not assume the upgrade follows from H2 alone.

## 5. Exact scaling checker

The companion script verifies the powers of \(\epsilon\) in (3) using rational arithmetic. It checks:
\[
\|D^kE_\epsilon\|_2\sim\epsilon^{9/4-k},
\quad k=0,1,2,
\qquad
\|\nabla E_\epsilon\|_\infty\sim\epsilon^{-1/4}.
\]
This is a scaling check, not a PDE simulation.

## 6. Scope

The embedding implications (1)–(2) and the counterexample (3) are rigorous. They identify a concrete regularity threshold for one route from a DSS profile to blow-up. They do not show that the Alpöge–Buckmaster construction lacks such an estimate, and they do not establish or refute its main theorem.
