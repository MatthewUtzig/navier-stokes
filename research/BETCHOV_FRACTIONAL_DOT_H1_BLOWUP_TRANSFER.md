# Fractional-Betchov profile floor transfers to physical \dot H^1 blow-up

**Date:** 2026-12-05  
**Status:** conditional quantitative corollary; no profile construction or tracking theorem is claimed.

## 1. Profile amplitude input

For a smooth, decaying, unforced similarity-periodic profile satisfying the period-averaged enstrophy identity and the hypotheses of the fractional-Betchov estimate, the time-supremum closure gives
\[
X_*:=\operatorname*{ess\,sup}_s\|\nabla W(s)\|_2
\ge \frac{12\pi}{3^{1/4}}\nu^{3/4}=:K.
\]
If \(W\) is continuous in \(s\) with period \(P\), the essential supremum is attained or approximated at a phase \(s_*\); for the smooth periodic setting used here take a phase with \(\|\nabla W(s_*)\|_2\ge K\). Orthogonal relative-periodicity preserves this norm, so the same lower bound recurs at \(s_n=s_*+nP\).

## 2. Exact physical scaling

Let \(\tau=T-t\), \(s=-\log(\tau/T)\), \(y=x/\sqrt\tau\), and write
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad U=W+E.
\]
Then
\[
\|\nabla_xu(t)\|_{L^2(\mathbb R^3)}
=\tau^{-1/4}\|\nabla_yU(s)\|_2.
\]
Assume the exact unforced classical solution has global homogeneous-Sobolev tracking
\[
\|\nabla E(s)\|_2\longrightarrow0\quad(s\to\infty).
\]
For all sufficiently large \(n\), \(\|\nabla E(s_n)\|_2\le K/2\). The reverse triangle inequality therefore gives
\[
\|\nabla U(s_n)\|_2
\ge \|\nabla W(s_n)\|_2-\|\nabla E(s_n)\|_2
\ge K/2.
\]
Consequently, at \(t_n=T-Te^{-s_n}\),
\[
\boxed{
\|\nabla_xu(t_n)\|_2
\ge \frac{6\pi}{3^{1/4}}\nu^{3/4}(T-t_n)^{-1/4}
\longrightarrow\infty.
}
\]
Thus global \dot H^1 tracking of a nonzero smooth recurrent profile satisfying the fractional-Betchov hypotheses forces finite-time physical \dot H^1 blow-up, with an explicit viscosity-dependent lower coefficient.

## 3. Scope

This is a conditional transfer theorem. Its independent inputs are: (i) existence of the smooth decaying similarity-periodic unforced profile; (ii) validity of the period enstrophy identity and fractional-Betchov estimate; (iii) a classical unforced physical solution with the stated similarity representation; and (iv) global \dot H^1 convergence of the tracking error. The result does not construct the profile, prove its stability, provide the missing numerical certificate, or establish that the Alpöge–Buckmaster construction meets these hypotheses. It does not imply an \(L^\infty\) gradient blow-up rate or a BKM-integral conclusion.

## 4. Exact coefficient check

The profile floor is \(K=12\,3^{-1/4}\pi\nu^{3/4}\); the tracking loss halves it. Fourth powers of the numerical coefficients are \(12^4/3=6912\) and \(6^4/3=432\). The time exponent follows directly from \(\nabla_xu=\tau^{-1}\nabla_yU\) and \(dx=\tau^{3/2}dy\).
