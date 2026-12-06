# Energy control of the compact radial-cutoff transition term

Date: 2026-12-06 UTC
Status: rigorous weighted estimate for the axisymmetric swirl identity; not a blow-up theorem.

## 1. Setup and identity

For a smooth axisymmetric velocity with swirl, set \(\xi=u^\theta/r\). The radial flux recombination is
\[
-\xi^2-2r\xi\partial_r\xi=-\partial_r(r\xi^2).
\]
For a radial cutoff \(\varphi_R(r)=\chi(r/R)\), integration by parts (with the usual vanishing boundary terms) gives the localized term
\[
\int (r^2\varphi_R)'\,\xi^2\,dr\,dz.
\]
The transition coefficient need not be nonnegative. Instead of discarding it, we estimate its negative part using the physical swirl kinetic energy.

## 2. A concrete plateau cutoff

Let
\[
\chi(s)=
\begin{cases}
1,&s\le1,\\
1-3(s-1)^2+2(s-1)^3,&1<s<2,\\
0,&s\ge2.
\end{cases}
\]
On \(1<s<2\), writing \(\tau=s-1\in(0,1)\),
\[
\chi=1-3\tau^2+2\tau^3=(1-\tau)^2(1+2\tau),
\qquad
\chi'=-6\tau(1-\tau).
\]
Therefore \(0\le\chi\le1\) and
\[
|\chi'|=6\tau(1-\tau)\le\frac32,
\]
where the last inequality follows from \((2\tau-1)^2\ge0\).

For \(R\le r\le2R\),
\[
(r^2\varphi_R)'=2r\chi(r/R)+\frac{r^2}{R}\chi'(r/R).
\]
Using \(r\ge R\), the pointwise estimate is
\[
\frac{|(r^2\varphi_R)'|}{r^3}
\le\frac{2\chi(r/R)}{r^2}
+\frac{|\chi'(r/R)|}{Rr}
\le\frac{2+3/2}{R^2}
=\frac{7}{2R^2}.
\tag{1}
\]

## 3. Convert the transition debt into kinetic energy

Since \((a)_-\le|a|\), (1) yields
\[
\begin{aligned}
\int_R^{2R}( (r^2\varphi_R)')_-\,\xi^2\,dr\,dz
&\le \frac{7}{2R^2}\int_R^{2R}r^3\xi^2\,dr\,dz\\
&=\frac{7}{2R^2}\int_R^{2R}r|u^\theta|^2\,dr\,dz.
\end{aligned}
\]
For an axisymmetric field on \(\mathbb R^3\), the kinetic energy is
\[
E(t)=\frac12\int_{\mathbb R^3}|u|^2\,dx
=\pi\int_{\mathbb R}\int_0^\infty
(|u^r|^2+|u^\theta|^2+|u^z|^2)r\,dr\,dz.
\]
Consequently
\[
\boxed{
\int_R^{2R}( (r^2\varphi_R)')_-\,\xi^2\,dr\,dz
\le \frac{7}{2\pi R^2}E(t).
}
\tag{2}
\]
The same bound holds after integrating in time, with \(E(t)\) retained under the time integral. For a Leray–Hopf solution, the energy inequality supplies the standard uniform kinetic-energy bound, so the integrated transition debt over a finite time interval is at most \(7E(0)T/(2\pi R^2)\), under the corresponding approximation and trace justifications.

## 4. Interpretation and limitations

- The negative transition coefficient is algebraically unavoidable for a compact plateau cutoff.
- Its contribution when paired with \(\xi^2\) is nevertheless bounded by \(O(R^{-2})\) times kinetic energy for this explicit cutoff.
- This removes the sign-only obstruction as a fatal obstacle to sending the cutoff radius to infinity in an energy-class argument, provided the remaining terms and boundary limits are controlled.
- It does **not** establish a closed estimate for the full axisymmetric swirl equation, control the positive core term, or prove regularity or blowup.
- The estimate uses the physical kinetic energy, not enstrophy, and does not assume a bound on \(\xi\) itself.

## 5. Next PDE obligation

Insert (2) into the complete localized \(\xi\)-equation, retain all transport, meridional-strain, and pressure terms, and prove that the other cutoff errors vanish or are controlled uniformly as \(R\to\infty\). Only after that full passage can the global swirl identity be recovered from compactly supported tests.

## 6. Verification

The companion checker uses exact rational identities for the cutoff factorization, derivative bound, and scale-normalized coefficient estimate. It is an algebraic regression; it does not numerically solve Navier–Stokes.
