# Log-radial transport law and asymptotic tail for backward DSS profiles

**Task:** NS-07-S6 (asymptotic trace extraction)  
**Date:** 2026-12-06  
**Status:** conditional asymptotic theorem under second-derivative and pressure-gradient envelopes. It identifies a log-radial travelling tail, not a fixed angular coefficient. It does not establish the envelopes from the Navier–Stokes equations.

## 1. Similarity profile equation

Use the backward similarity profile convention
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
\tag{1.1}
\]
Write \(r=|y|=e^\sigma\), \(\theta=y/r\), and define the rescaled spherical trace
\[
Z(s,\sigma,\theta)=e^\sigma W(s,e^\sigma\theta).
\tag{1.2}
\]
The identity
\[
\partial_\sigma Z=Z+r^2\partial_rW
\]
shows that the two similarity-drift terms combine exactly:
\[
\boxed{
\partial_s Z+\frac12\partial_\sigma Z
=r\big(\Delta W-(W\cdot\nabla)W-\nabla q\big).
}
\tag{1.3}
\]

## 2. Conditional characteristic limit

Assume, for \(r\ge R_0\), uniformly in \(s,\theta\),
\[
|W|\le C_0r^{-1},\quad
|\nabla W|\le C_1r^{-2},\quad
|\Delta W|\le C_2r^{-3},\quad
|\nabla q|\le C_3r^{-3}.
\tag{2.1}
\]
Then the right-hand side of (1.3) is bounded by \(Cr^{-2}=Ce^{-2\sigma}\). The characteristic curves of \(\partial_s+\frac12\partial_\sigma\) are
\[
\sigma(s)=\xi+s/2.
\]
For each fixed \((\xi,\theta)\), define
\[
F(\xi,\theta)=\lim_{s\to\infty}Z(s,\xi+s/2,\theta).
\tag{2.2}
\]
The limit exists because the derivative along the characteristic is bounded by
\[
C e^{-2(\xi+s/2)}=C e^{-2\xi-s},
\]
which is integrable in \(s\). Integrating from \(s\) to infinity gives the quantitative remainder
\[
|Z(s,\sigma,\theta)-F(\sigma-s/2,\theta)|
\le C e^{-2\sigma}.
\tag{2.3}
\]
Equivalently,
\[
\boxed{
W(s,r\theta)=r^{-1}F(\log r-s/2,\theta)+O(r^{-3}).
}
\tag{2.4}
\]
The leading tail is therefore generally a travelling wave in log-radius, not a phase-only coefficient \(A(s,\theta)\).

## 3. Discrete self-similarity forces a log-periodic tail

Suppose the DSS return is
\[
W(s+P,y)=QW(s,Q^{-1}y)
\]
for a fixed orthogonal map \(Q\). Passing to the characteristic limit in (2.2) gives
\[
F(\xi,\theta)=QF(\xi+P/2,Q^{-1}\theta).
\tag{3.1}
\]
Consequently
\[
G(\xi)=\int_{\mathbb S^2}|F(\xi,\theta)|^2\,d\theta
\]
is \(P/2\)-periodic in \(\xi\). The leading tail is thus log-periodic, with the half-period shift accompanied by the DSS rotation.

This is the natural asymptotic structure for a rotating or spiralling \(r^{-1}\) tail. A fixed angular coefficient is only the special case in which the log-radial dependence is absent (up to the rotation symmetry).

## 4. The positive trace is the log-periodic tail energy

Using (2.3), boundedness of \(Z,F\), and the periodicity of \(G\),
\[
\begin{aligned}
S(e^\sigma)
&=\int_0^P\int_{\mathbb S^2}|Z(s,\sigma,\theta)|^2\,d\theta\,ds\\
&= \int_0^P G(\sigma-s/2)\,ds+O(e^{-2\sigma})\\
&=2\int_{\sigma-P/2}^{\sigma}G(\xi)\,d\xi+O(e^{-2\sigma})\\
&=2\int_0^{P/2}G(\xi)\,d\xi+O(e^{-2\sigma}).
\end{aligned}
\]
Therefore the positive trace limit exists under these stronger envelopes and is
\[
\boxed{
L=2\int_0^{P/2}\int_{\mathbb S^2}|F(\xi,\theta)|^2\,d\theta\,d\xi.
}
\tag{4.1}
\]
In particular \(L>0\) exactly when the log-periodic leading tail is nonzero in \(L^2([0,P/2]\times\mathbb S^2)\).

## 5. Solenoidal constraint on the leading tail

For
\[
T(s,r,\theta)=r^{-1}F(\log r-s/2,\theta),
\]
the polar-coordinate divergence is
\[
\nabla\cdot T
=r^{-2}\left((1+\partial_\xi)F_r+
\operatorname{div}_{\mathbb S^2}F_{\tan}\right),
\qquad \xi=\log r-s/2.
\tag{5.1}
\]
Thus the leading log-radial corrector is divergence-free precisely when
\[
\boxed{
(1+\partial_\xi)F_r+
\operatorname{div}_{\mathbb S^2}F_{\tan}=0.
}
\tag{5.2}
\]
To infer (5.2) from the divergence-free property of \(W\), one additionally needs a differentiated version of the remainder estimate, for example \(|\nabla(W-T)|=O(r^{-4})\). The zeroth-order estimate (2.4) alone is not enough to pass divergence through the asymptotic limit.

If (5.2) holds, \(T\) is a natural divergence-free leading-tail corrector. Its spatial cutoff still requires the Bogovskii construction from NS-07-S2.

## 6. Consequence for tail-subtracted stability

The tail-subtracted norm criterion in NS-07-S5 can use this more general corrector:
\[
T(s,r,\theta)=r^{-1}F(\log r-s/2,\theta),
\]
rather than assuming a fixed angular-phase tail. If the remainder has the \(O(r^{-3})\) decay in (2.4) and a matching differentiated estimate, then it has \(\delta=2\) in the tail-subtracted criterion. One may choose any \(A_2\) weight with
\[
\frac12<\beta<\frac32,
\]
and the residual weighted kinetic energy is finite while the asymptotic similarity-drift coefficient is positive (hence dissipative in the energy identity).

This is the key potential bridge between the positive-trace tail and a dissipative residual norm. It is conditional on (2.1), the differentiated solenoidal limit, and a suitable equation-defect estimate for \(T\).

## 7. Evidence boundary and next obligations

The characteristic identity (1.3) is exact. The limit and \(O(r^{-3})\) remainder follow from the stated second-derivative and pressure-gradient envelopes. The DSS log-periodicity and trace formula follow by the orthogonal return.

Still outstanding:
- derive the second-derivative and pressure-gradient envelopes from the profile equations and admissible hypotheses;
- establish differentiated convergence sufficient for (5.2);
- verify the tail corrector's equation defect and its Bogovskii cutoff;
- close nonlinear stability for the tail-subtracted residual up to the candidate singular time;
- verify the external Appendix B certificate and construct finite-energy blow-up data.

No profile existence, finite-energy blow-up theorem, or P=NP implication is claimed.
