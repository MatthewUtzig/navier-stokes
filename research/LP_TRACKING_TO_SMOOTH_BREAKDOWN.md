# Local \(L^p\) tracking is sufficient for smooth breakdown

**Date:** 2026-12-05  
**Status:** proved conditional rescaling lemma; application to the published unforced construction remains to be checked.  
**Purpose:** close the gap between nonzero \(L^2\) profile-gradient mass and physical gradient blow-up without requiring pointwise \(L^\infty\) tracking.

## 1. Rescaled variables

Let \(T>0\), \(\tau=T-t\), \(s=-\log(\tau/T)\), and \(y=x/\sqrt{\tau}\). Write the exact rescaled solution as
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad U=W+E,
\]
where \(W\) is the candidate discretely self-similar profile and \(E\) is the tracking error. Then
\[
\nabla_xu(t,x)=\tau^{-1}\nabla_yU(s,y).
\]
For \(1\le p<\infty\) and a fixed ball \(B_R\), change of variables gives
\[
\boxed{
\|\nabla_xu(t)\|_{L^p(B_{R\sqrt{\tau}})}
=\tau^{-1+\frac{3}{2p}}
\|\nabla_yU(s)\|_{L^p(B_R)}.
}
\]
For \(p=\infty\), the same identity holds with \(3/(2p)=0\).

## 2. Local \(L^p\)-tracking criterion

Let \(1\le p\le\infty\), let \(K\Subset B_R\) have positive measure, and let \(s_n\to\infty\), \(\tau_n=Te^{-s_n}\), \(t_n=T-\tau_n\). Suppose
\[
c_W:=\liminf_{n\to\infty}
\|\nabla W(s_n)\|_{L^p(K)}>0,
\]
and
\[
e_E:=\limsup_{n\to\infty}
\|\nabla E(s_n)\|_{L^p(K)}<c_W.
\]
Then for every \(0<c<c_W-e_E\), all sufficiently large \(n\) satisfy
\[
\|\nabla U(s_n)\|_{L^p(B_R)}
\ge \|\nabla U(s_n)\|_{L^p(K)}
\ge c.
\]
Consequently,
\[
\boxed{
\|\nabla_xu(t_n)\|_{L^p(B_{R\sqrt{\tau_n}})}
\ge c\,\tau_n^{-1+\frac{3}{2p}}.
}
\]
This is a local statement: no global \(L^p\) assumption on \(\nabla U\) is needed. The error need not converge to zero; a uniform bound strictly smaller than the profile's nondegeneracy constant is sufficient.

### Smooth-extension contradiction

If \(u\) extended as a \(C^1\) solution to a neighborhood of \((T,0)\), then \(|\nabla u|\le M\) on all sufficiently small balls \(B_{R\sqrt{\tau_n}}\). For finite \(p\),
\[
\|\nabla_xu(t_n)\|_{L^p(B_{R\sqrt{\tau_n}})}
\le M|B_R|^{1/p}\tau_n^{\frac{3}{2p}}.
\]
For \(p=\infty\), the same upper bound is simply \(M\). Multiplying the lower bound by \(\tau_n^{1-\frac{3}{2p}}\), the tracking criterion gives a positive lower limit, whereas a \(C^1\) extension gives an upper bound \(O(\tau_n)\to0\). This is a contradiction.

Thus the local tracking criterion rules out a smooth extension for every \(1\le p\le\infty\). For \(p>3/2\), it additionally proves divergence of the physical \(L^p\) gradient norm itself.
## 3. The energy-space case \(p=2\)

For \(p=2\),
\[
\boxed{
\|\nabla_xu(t_n)\|_{L^2(B_{R\sqrt{\tau_n}})}
\ge c\,\tau_n^{-1/4}\longrightarrow\infty.
}
\]
Since the global \(L^2\) norm dominates the local norm,
\[
\|\nabla_xu(t_n)\|_{L^2(\mathbb R^3)}
\ge c\,\tau_n^{-1/4}.
\]
This is precisely the lower blow-up rate claimed for the Alpöge–Buckmaster construction. The criterion requires only local \(L^2\) tracking of the gradient error, not \(L^\infty\) tracking and not a global \(L^2\) norm for the rescaled exact solution.

The distinction between norm divergence and smooth breakdown is useful:

| Exponent | Physical lower-bound power | Consequence |
|---|---:|---|
| \(p=2\) | \(\tau^{-1/4}\) | \(L^2\) gradient diverges |
| \(p=3/2\) | \(\tau^0\) | positive scale-invariant lower bound; no \(C^1\) extension |
| \(p=1\) | \(\tau^{1/2}\) | norm decays, but too slowly for a smooth extension |
| \(p=\infty\) | \(\tau^{-1}\) | pointwise-gradient norm diverges |

For every finite \(p\), the smooth-extension upper bound decays as \(\tau^{3/(2p)}\), exactly one power of \(\tau\) faster than the tracking lower bound.

## 4. Discrete self-similarity supplies profile nondegeneracy

Suppose
\[
W(s+S,y)=QW(s,Q^{-1}y)
\]
for an orthogonal matrix \(Q\). Then
\[
\nabla W(s+S,y)
=Q(\nabla W)(s,Q^{-1}y)Q^{-1},
\]
so the Frobenius norm is preserved. On a rotation-invariant ball \(K=B_R(0)\),
\[
\|\nabla W(s_0+nS)\|_{L^p(K)}
=\|\nabla W(s_0)\|_{L^p(K)}.
\]
If \(W\) is smooth, nonzero, and decays at spatial infinity, its gradient cannot vanish identically. Choose a phase \(s_0\) and point \(y_0\) where \(\nabla W(s_0,y_0)\ne0\); continuity gives positive \(L^p\) mass on a small ball. Enlarge to a rotation-invariant ball \(K\). The profile nondegeneracy constant \(c_W\) is then positive and repeats along \(s_n=s_0+nS\).

Thus, for a nontrivial smooth decaying DSS profile, the only additional hypothesis needed by the \(p=2\) criterion is that the exact rescaled solution tracks the profile in local gradient \(L^2\) with asymptotic error smaller than this positive profile norm.
