# Algebraic far-field asymptotics for the radial profile ODE

**Status:** dominant-balance calculation through the first correction, verified with exact rational arithmetic. This is conditional on an algebraic-tail expansion and does not establish a global profile.

## 1. Reduced equation

For the separable streamfunction profile \(\Phi(X,Y)=F(X)e^{-Y}\), the necessary symmetry-plane equation is

\[
\begin{aligned}
0={}&-4\lambda K-2\lambda X K_X
+\mu(FXK_X-MK)\\
&+\frac4s(2K_X+XK_{XX})
+\frac6hK_Y
+\frac{4\gamma^2}{\mu\kappa_l^2(1+sX)^2}
e^{-2sX/\kappa_r^2},
\end{aligned}
\]

where

\[
K=-\frac{3F}{h}+\frac2s(2F'+XF''),\quad
K_Y=\frac{5F}{h}-\frac2s(2F'+XF''),\quad
M=F+XF',
\]

and \(s=\kappa_s^2,\ h=\kappa_h^2\). Assume \(\lambda>0\), with all cutoffs finite and positive.

## 2. Leading algebraic exponent

Assume a nonzero algebraic tail

\[
F(X)\sim C X^{-p},\qquad C\ne0.
\]

Then

\[
K\sim-\frac{3C}{h}X^{-p},\qquad
XK_X\sim\frac{3pC}{h}X^{-p},\qquad
K_Y\sim\frac{5C}{h}X^{-p}.
\]

The nonlinear term is \(O(X^{-2p})\), the radial diffusion term is \(O(X^{-p-1})\), and the finite-cutoff swirl source is exponentially small. Since the balance below gives \(p>2\), both nonlinear and radial-diffusion terms are lower order than \(X^{-p}\).

The coefficient at order \(X^{-p}\) is

\[
\frac{C}{h}\left(12\lambda-6\lambda p+\frac{30}{h}\right).
\]

Setting it to zero forces

\[
\boxed{p=2+\frac{5}{\lambda h}>2.}
\]

Thus any nonzero algebraic tail of this separable profile family has a decay exponent above two.

## 3. First asymptotic correction

Assume the sharper expansion

\[
F(X)=C X^{-p}\left(1+\frac bX+O(X^{-2})\right).
\]

Write

\[
K=C\left(k_0X^{-p}+k_1X^{-p-1}+O(X^{-p-2})\right),
\]

where

\[
k_0=-\frac3h,\qquad
k_1=-\frac{3b}{h}+\frac{2p(p-1)}s.
\]

At order \(X^{-p-1}\), the reduced ODE gives

\[
2\lambda(p-1)k_1
+\frac{4p(p-1)}s k_0
+\frac6h\left(\frac{5b}{h}
-\frac{2p(p-1)}s\right)=0.
\]

Using \(p=2+5/(\lambda h)\), this determines

\[
\boxed{
b=\frac{2p(p-1)}{3s\lambda}(\lambda h-1).
}
\]

The exact-rational verifier checks that both the leading and first-correction balances vanish for several rational parameter sets.

## 4. Finite-energy implication

For bounded \(Y\), the meridional velocity satisfies

\[
u_r=O(\rho F)=O(\rho^{1-2p}),\qquad
u_z=O(F)=O(\rho^{-2p})
\]

as \(\rho\to\infty\). The radial kinetic-energy integral for \(u_r\) behaves like

\[
\int^\infty \rho^{3-4p}\,d\rho,
\]

which converges for \(p>1\). The predicted \(p>2\) therefore gives an integrable meridional velocity tail. This is only a tail calculation; the core, swirl and full three-dimensional energy still require separate control.

## 5. Research consequence

The Gaussian trial is not the right far-field shape for this reduced profile equation. A viable radial profile should instead connect its axis Taylor series to an algebraic tail with

\[
p=2+\frac{5}{\lambda\kappa_h^2}.
\]

The free axis slope \(f_1=F'(0)\) is the natural shooting parameter. The next task is to determine whether any \(f_1\) makes the exact Taylor solution continue smoothly and match this far-field asymptotic.

## 6. Reproducibility

~~~sh
python3 -B research/verify_radial_profile_algebraic_tail.py
python3 -B -m unittest discover -s research -p 'test_radial_profile_algebraic_tail.py' -v
~~~

The calculation is a formal dominant-balance expansion. It does not prove the existence of a global solution to the reduced ODE or to Navier–Stokes.
