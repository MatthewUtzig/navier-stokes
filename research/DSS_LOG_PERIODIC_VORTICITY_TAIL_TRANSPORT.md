# DSS log-periodic vorticity-tail transport

**Status:** conditional asymptotic lemma; not a blow-up proof  
**Target:** backward discretely self-similar (DSS) Navier–Stokes profiles in three dimensions

## 1. Profile and vorticity equations

Let \(W(s,y)\) be a smooth divergence-free profile satisfying
\[
\partial_s W+\frac12 W+\frac12(y\cdot\nabla)W
-\nu\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with viscosity \(\nu>0\). Assume the DSS relation
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in SO(3).
\]
For \(\Omega=\nabla\times W\), taking curl gives
\[
\partial_s\Omega+\Omega+\frac12(y\cdot\nabla)\Omega
-\nu\Delta\Omega+(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W=0.
\tag{1}
\]
The pressure disappears. Since \(Q\) is a proper rotation,
\[
\Omega(s+S,y)=Q\Omega(s,Q^{-1}y).
\tag{2}
\]

## 2. Exact logarithmic-coordinate transport equation

Write \(r=|y|=e^\tau\), \(\theta=y/r\in S^2\), and define
\[
B(s,\tau,\theta)=r^2\Omega(s,r\theta).
\]
At fixed \(\theta\),
\[
r^2\left(\Omega+\frac12 y\cdot\nabla\Omega\right)
=B+\frac12(\partial_\tau B-2B)
=\frac12\partial_\tau B.
\]
Consequently (1) is exactly
\[
\left(\partial_s+\frac12\partial_\tau\right)B
=\mathcal E(s,\tau,\theta),
\tag{3}
\]
where
\[
\mathcal E(s,\tau,\theta)
=r^2\left[\nu\Delta\Omega-(W\cdot\nabla)\Omega
+(\Omega\cdot\nabla)W\right](s,r\theta).
\tag{4}
\]

A sufficient set of uniform far-field bounds for the remainder estimate is
\[
\begin{aligned}
|W|&\le C r^{-1},&
|\nabla W|&\le C r^{-2},\\
|\Omega|&\le C r^{-2},&
|\nabla\Omega|&\le C r^{-3},&
|\Delta\Omega|&\le C r^{-4}.
\end{aligned}
\tag{5}
\]
Under (5), every term in (4) is \(O(r^{-2})\), hence
\[
|\mathcal E(s,\tau,\theta)|\le C e^{-2\tau}.
\tag{6}
\]

For clarity, the three estimates are
\[
r^2|\Delta\Omega|=O(r^{-2}),\quad
r^2|W||\nabla\Omega|=O(r^{-2}),\quad
r^2|\Omega||\nabla W|=O(r^{-2}).
\]

## 3. Characteristic limit and twisted log-periodicity

Set \(\xi=\tau-s/2\) and
\[
b(s,\xi,\theta)=B(s,\xi+s/2,\theta).
\]
Equation (3) becomes
\[
\partial_s b(s,\xi,\theta)
=\mathcal E(s,\xi+s/2,\theta).
\]
By (6),
\[
|\partial_s b(s,\xi,\theta)|\le C e^{-2\xi-s}.
\]
The right-hand side is integrable as \(s\to+\infty\). Thus the limit
\[
F(\xi,\theta)=\lim_{s\to+\infty}B(s,\xi+s/2,\theta)
\tag{7}
\]
exists, and
\[
B(s,\tau,\theta)
=F(\tau-s/2,\theta)+O(e^{-2\tau})
=F(\log r-s/2,\theta)+O(r^{-2}).
\tag{8}
\]
The error is uniform in \(s,\theta\) under the uniform bounds in (5).

The DSS rotation (2) implies the *twisted* period relation
\[
\boxed{
F(\xi+S/2,\theta)=Q^{-1}F(\xi,Q\theta).
}
\tag{9}
\]
Indeed, in (7) replace \(s\) by \(t-S\), use
\(B(t-S,\tau,\theta)=Q^{-1}B(t,\tau,Q\theta)\), and let \(t\to\infty\).

When \(Q=I\), \(F\) is periodic in log-radius with period \(S/2\). For nontrivial rotation, it is periodic modulo the corresponding rotation. This is the natural tail structure allowed by DSS; a radius-independent angular coefficient is only a special case.

## 4. Consequence for the averaged similarity-drift flux

The following is a separate conditional corollary. Suppose the velocity has a compatible leading tail
\[
W(s,r\theta)
=r^{-1}A(\xi,\theta)+O(r^{-1-\epsilon}),
\qquad \xi=\log r-s/2,
\tag{10}
\]
with enough differentiated control to differentiate the remainder, and with the same twist
\[
A(\xi+S/2,\theta)=Q^{-1}A(\xi,Q\theta).
\tag{11}
\]
Define
\[
G(\xi)=\int_{S^2}|A(\xi,\theta)|^2\,d\theta.
\]
Because rotations preserve surface measure and Euclidean norm, (11) gives
\(G(\xi+S/2)=G(\xi)\).

For the leading term in (10),
\[
y\cdot\nabla W
=r^{-1}\left(-A+\partial_\xi A\right),
\]
so
\[
|W|^2+W\cdot(y\cdot\nabla W)
=r^{-2}A\cdot\partial_\xi A+O(r^{-2-\epsilon}).
\tag{12}
\]
After angular integration,
\[
\int_{S^2}A\cdot\partial_\xi A\,d\theta
=\frac12G'(\xi).
\]
At fixed \(r\), averaging over one \(s\)-period sweeps \(\xi\) across one interval of length \(S/2\). Therefore the leading term in (12) has zero period-and-angle average:
\[
\frac1S\int_0^S\int_{S^2}
A(\log r-s/2,\theta)\cdot
\partial_\xi A(\log r-s/2,\theta)\,d\theta\,ds=0.
\tag{13}
\]
Thus the \(O(R)\) leading divergence in the *combined* similarity-drift contribution
\[
\frac12\int\left(|W|^2+W\cdot(y\cdot\nabla W)\right)\chi_R\,dy
\]
cancels for a log-periodic DSS tail, just as it does for a homogeneous \(r^{-1}\) tail.

This cancellation alone does **not** prove convergence of the full cutoff energy identity. The remainder in (12), after multiplication by the volume element \(r^2dr\,d\theta\), is \(O(r^{-\epsilon})dr\). Its radial integral is automatically finite only when \(\epsilon>1\), or when a further cancellation is established. Pressure, viscous, and convective boundary terms also require separate estimates.

## 5. What this does and does not establish

**Established conditionally by this note:**

1. The vorticity equation has the exact transport form (3).
2. Under (5), the rescaled vorticity has the asymptotic form (8).
3. DSS rotation forces the twisted log-periodicity (9).
4. A compatible velocity tail of the form (10) has the leading averaged drift cancellation (13).

**Not established:**

- The third-derivative decay implicit in \(|\Delta\Omega|=O(r^{-4})\) from the weaker published first-derivative bound alone.
- Existence of the velocity expansion (10) from the vorticity expansion (8); a Biot–Savart reconstruction and control of any curl-free harmonic remainder are needed.
- Integrability of every residual cutoff term.
- Existence of the DSS profile or finite-time blow-up.

In particular, the assumptions \(|\nabla\Omega|=O(r^{-3})\) and
\(|\Delta\Omega|=O(r^{-4})\) are additional hypotheses, not consequences of
\(|W|=O(r^{-1})\), \(|\nabla W|=O(r^{-2})\) by themselves.

## 6. Next proof obligations

1. Derive the required higher derivative bounds from the profile equation using weighted parabolic/elliptic estimates, or obtain them from the validated profile certificate.
2. Reconstruct the leading velocity tail from \(F\) and control the curl-free remainder.
3. Establish an integrable remainder in (12), or identify a second cancellation.
4. Insert the twisted log-periodic tail into the complete cutoff energy identity and audit pressure, viscosity, convection, and cutoff-flux terms independently.

The result is a conditional asymptotic structure theorem and a route to a sharper cutoff audit, not a claim that the blow-up construction has been independently verified.
