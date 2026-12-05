# First-order asymptotic error for the bounded-rate Q5 pulse

Let \(b=m_0-D>0\), \(A=1-\kappa Tb>0\), \(\epsilon=\sqrt{\kappa/L}\), and \(\delta=D/L\). The pulse-end value is
\[
m_\delta=\epsilon^{-1}\tanh(\operatorname{artanh}(m_0\epsilon)-D\epsilon).
\]
Using
\[
\operatorname{artanh}(m_0\epsilon)
=m_0\epsilon+\frac{m_0^3}{3}\epsilon^3+O(\epsilon^5),
\quad
\tanh z=z-\frac{z^3}{3}+O(z^5),
\]
gives
\[
m_\delta=b+\frac{\kappa}{3L}(m_0^3-b^3)+O(L^{-2}).
\]
The terminal map is
\[
F(x,\delta)=\frac{x}{1-\kappa(T-\delta)x}.
\]
At \((b,0)\),
\[
\partial_xF=A^{-2},\qquad \partial_\delta F=-\kappa b^2 A^{-2}.
\]
Therefore
\[
m_L(T)=\frac bA+\frac{C_1}{L}+O(L^{-2}),
\]
where the exact first-order coefficient is
\[
\boxed{C_1=\frac{\kappa}{A^2}
\left(\frac{m_0^3-b^3}{3}-Db^2\right).}
\]
The coefficient need not be positive for all parameter choices; the expansion is an asymptotic statement, not a monotonicity theorem. For \((m_0,D,T,\kappa)=(1,1/5,1/2,1)\), it equals \(13/135\approx0.0962962963\), matching the observed \(L\,|m_L(T)-b/A|\).

This sharpens the scalar approximation error only. It supplies no Navier–Stokes observable or PDE debt estimate.
