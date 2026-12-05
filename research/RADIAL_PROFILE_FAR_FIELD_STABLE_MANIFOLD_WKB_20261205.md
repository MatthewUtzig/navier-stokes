# Radial-profile far-field WKB modes and shooting codimension

**Date:** 2026-12-05
**Status:** formal dominant-balance analysis with exact coefficient checks; not a global profile theorem or a Navier–Stokes blow-up result.

## Scope and hypotheses

This note studies only the reduced fourth-order symmetry-plane ODE used by the radial-profile branch. It does not establish that a solution of this ODE extends to a full three-dimensional Navier–Stokes profile, satisfies the off-plane pressure equation, or yields a physical solution.

Assume the positive parameters \(\lambda,s,h,\mu,\kappa_r^2\) and a tail \(F(X)\to0\) as \(X\to\infty\). Set
\[
K=-\frac{3F}{h}+\frac2s(2F'+XF''),\qquad
K_Y=\frac{5F}{h}-\frac2s(2F'+XF''),\qquad
M=F+XF'.
\]
The reduced equation is
\[
-4\lambda K-2\lambda XK'
+\mu(FXK'-MK)
+\frac4s(2K'+XK'')
+\frac6hK_Y+S(X)=0,
\]
where the source used in the current shooting model is
\[
S(X)=\frac{4\gamma^2}{\mu\kappa_l^2(1+sX)^2}
\exp\!\left(-\frac{2sX}{\kappa_r^2}\right).
\]
For an algebraically decaying or stretched-exponentially decaying tail, the nonlinear term is quadratic in \(F\), while \(S(X)\) decays exponentially in \(X\). Both are lower order than the linear tail balances below.

## 1. Linearized far-field operator

Dropping the quadratic term and the exponentially small source gives \(\mathcal L F=0\), with
\[
\begin{aligned}
\mathcal L F={}&\frac{8X^2}{s^2}F^{(4)}
+\left(-\frac{4\lambda X^2}{s}+\frac{48X}{s^2}\right)F^{(3)}\\
&+\left(-\frac{20\lambda X}{s}-\frac{24X}{hs}
+\frac{48}{s^2}\right)F''\\
&+\left(\frac{6\lambda X}{h}-\frac{16\lambda}{s}
-\frac{48}{hs}\right)F'
+\left(\frac{12\lambda}{h}+\frac{30}{h^2}\right)F.
\end{aligned}
\]
This expression is obtained by expanding \(K,K',K''\) before taking the far-field limit; in particular, the \(48X F^{(3)}/s^2\) term must be retained when computing the fast-mode prefactor.

## 2. Algebraic decaying mode

Substitute
\[
F_a(X)=C X^{-p}\left(1+\frac bX+O(X^{-2})\right).
\]
The coefficients at orders \(X^{-p}\) and \(X^{-p-1}\) give
\[
p=2+\frac{5}{\lambda h},\qquad
b=\frac{2p(p-1)(\lambda h-1)}{3s\lambda}.
\]
Thus \(p>2\) for positive \(\lambda h\). Since \(2p>p+1\), the quadratic term is lower order than the first algebraic correction. The companion exact-rational verifier from PR #408 checks these two balances.

## 3. Stretched-exponential pair

Use the logarithmic derivative ansatz
\[
\frac{F'}F=\pm cX^{-1/2}+\frac{\alpha}{X}
+o(X^{-1}).
\]
The coefficient of \(X^{1/2}\) in \(\mathcal L F/F\) gives
\[
c^2=\frac{3s}{2h}.
\]
The constant coefficient then gives
\[
\alpha=-\frac34+\frac{1}{\lambda h}.
\]
The two formal modes are therefore
\[
F_{\mathrm{st},\pm}(X)
\sim X^{-3/4+1/(\lambda h)}
\exp\!\left(\pm2\sqrt{\frac{3s}{2h}}\sqrt X\right).
\]
The negative-sign mode decays and the positive-sign mode grows. The source \(S(X)=O(X^{-2}e^{-c_0X})\) and the quadratic term are smaller than this \(e^{-c_1\sqrt X}\) scale.

## 4. Fast exponential growing mode

For the remaining fast direction, set
\[
\frac{F'}F=a+\frac{\beta}{X}+o(X^{-1}).
\]
The coefficient of \(X^2\) gives \(a=\lambda s/2\). The coefficient of \(X\), including the \(48X F^{(3)}/s^2\) term in the operator, gives
\[
\beta=-1+\frac{3}{\lambda h}.
\]
The formal fast mode is
\[
F_{\mathrm{fast}}(X)
\sim X^{-1+3/(\lambda h)}
\exp\!\left(\frac{\lambda s}{2}X\right).
\]
For positive \(\lambda s\), this is a growing direction. Its linearized form describes departure from the small-tail regime; it is not asserted to be a global nonlinear solution.

## 5. Stable-mode count and consequence for shooting

The formal far-field mode count is:

| Mode | Leading behavior | Direction |
|---|---|---|
| Algebraic | \(X^{-p}(1+b/X+\cdots)\) | Decaying |
| Stretched exponential | \(X^{\alpha}e^{-2c\sqrt X}\) | Decaying |
| Stretched exponential | \(X^{\alpha}e^{+2c\sqrt X}\) | Growing |
| Fast exponential | \(X^{\beta}e^{\lambda sX/2}\) | Growing |

This suggests a two-dimensional stable manifold at infinity for the decaying-tail problem. The axis Taylor recurrence has two free regular data, \(f_0=F(0)\) and \(f_1=F'(0)\). Fixing \(f_0=1\) and varying only \(f_1\) explores a one-dimensional curve; generically, that curve cannot satisfy both far-field decay constraints.

This is a dimension-counting guide, not yet a theorem: the existence and smoothness of the asymptotic stable manifold must be proved for the singular, variable-coefficient fourth-order equation. The nonlinear terms must also be controlled in the chosen weighted spaces.

## 6. Numerical interpretation

The earlier one-parameter scan fixed \(f_0=1\). A slope chosen to match the algebraic effective exponent at one finite radius subsequently departed from the tail and crossed zero. Agreement at one radius is therefore not a reliable shooting criterion. The formal two-stable-mode count explains why: a correct far-field match must suppress two independent growing directions, not merely set one scalar exponent.

The exploratory scan is not included as certified numerical evidence here. Its shooter and Taylor module were in separate uncommitted worktrees, and the missing import was an integration defect. The exact-rational algebraic and WKB coefficient checks in this change are reproducible; they do not reproduce the RK4 scan.

## 7. Critical-norm compatibility gate

The algebraic exponent \(p>2\) describes the reduced scalar profile \(F\), not directly the full three-dimensional velocity. The radial branch's reconstruction estimates on bounded axial coordinate suggest faster-than-\(r^{-1}\) velocity decay, but a global uniform-in-axial-variable estimate has not been established here.

If a completed reconstruction did give a uniformly bounded global profile \(L^3(\mathbb R^3)\) norm and an exact self-similar physical solution, the Escauriaza–Seregin–Šverák endpoint criterion would rule out a first singularity. Any proposed blow-up use of this radial ansatz must therefore compute the actual velocity's global critical norm and explicitly pass the endpoint-regularity gate.

## 8. Decisive next steps

1. Prove an asymptotic exponential-dichotomy/stable-manifold theorem for \(\mathcal L\) at infinity, including the two decaying modes and remainder estimates.
2. Construct two independent decaying basis solutions with validated error bounds.
3. Match both free axis Taylor data \((f_0,f_1)\) to the far-field stable manifold; do not fix \(f_0\) without a separate normalization argument.
4. Check the nonlinear and source perturbations in the same weighted spaces.
5. Verify the complete off-plane similarity equations, pressure compatibility, divergence constraint, and physical initial-data class.
6. Compute the reconstructed velocity's global \(L^3\) behavior and apply the endpoint criterion before claiming blow-up.

## Evidence boundary

The exact coefficient identities establish formal dominant balances and correct the shooting parameter count suggested by the linearized far-field modes. They do **not** prove that any global positive profile exists, that the stable manifold exists with the stated dimension, or that the reduced ODE corresponds to a solution of the original unforced Navier–Stokes equations.
