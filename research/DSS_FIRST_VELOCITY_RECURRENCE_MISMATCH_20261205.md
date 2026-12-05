# First velocity-recurrence mismatch: the proposed V_1 mode is not the required correction

**Date:** 2026-12-05
**Classification:** exact rejection of one proposed first correction; not a general profile obstruction.

## 1. First coefficient equation

For the backward-similarity expansion
\[
W(x,s)=U(x)+W_1(x,s)+\cdots,\qquad
W_1(\lambda x,s)=\lambda^{-3}W_1(x,s),
\]
the coefficient at radial degree \(-3\) is
\[
(\partial_s-1)W_1
=\nu\Delta U-\mathbb P\big((U\cdot\nabla)U\big),
\]
where \(\mathbb P\) is the Leray projection.

For
\[
U(x)=\frac{e_3}{r}+\frac{zx}{r^3},
\]
exact differentiation gives
\[
\Delta U=2\nabla\left(\frac{z}{r^3}\right),\qquad r>0.
\]
Since \(z/r^3=-\partial_z(1/r)\) is harmonic away from the origin, this viscous term is a pure gradient and
\[
\mathbb P\Delta U=0.
\]
Thus
\[
(\partial_s-1)W_1=-\mathbb P N_{00},\qquad
N_{00}=(U\cdot\nabla)U.
\]

The Leray projection subtracts a gradient, so
\[
\nabla\times(\mathbb P N_{00})=\nabla\times N_{00}.
\]

## 2. The proposed correction fails

The candidate family used
\[
W_1(x,s)=a_1(s)V_1(x),\qquad
V_1=e_2\times\nabla\left(\frac{\operatorname{Re}(x+iy)^2}{r^4}\right).
\]
Substitution into the first coefficient equation requires
\[
(a_1'(s)-a_1(s))\,\nabla\times V_1
=-\nabla\times N_{00}.
\]
Therefore \(\nabla\times N_{00}\) must be a scalar multiple of \(\nabla\times V_1\), independently of the time dependence of \(a_1\).

The exact-rational calculation with common denominator \(r^{10}\) gives:
- the \(x\)-component of \(\nabla\times N_{00}\) contains the monomial \(12x^4yz/r^{10}\);
- the coefficient of the same monomial in \((\nabla\times V_1)_x\) is exactly zero.

Hence the two curl fields are not proportional. No scalar amplitude \(a_1(s)\) can make \(W_1=a_1(s)V_1\) satisfy the first projected recurrence.

This is stronger than a pressure-resonance test: the proposed first correction already fails the velocity recurrence before the \(U\)-\(V_1\) pressure resonance is reached.

## 3. Consequence for construction

For a stationary leading coefficient \(U\), the first correction is fixed by
\[
W_1=\mathbb P N_{00}.
\]
For periodic \(s\)-dependence, the same forcing still determines the required spatial range of \(W_1\); a scalar multiple of the single \(V_1\) mode cannot supply it.

The next constructive step is to compute \(\mathbb P N_{00}\) explicitly, decompose it into vector spherical harmonics, and use that complete \(W_1\) as the input to the \(k=1\) recurrence. The pressure-resonance calculation must then be repeated with all modes of this actual first correction, rather than the selected \(V_1\) component alone.

## 4. Scope

This rejects only the proposed \(W_1=a_1(s)V_1\) correction for the stated leading field \(U\). It does not rule out a richer first correction containing several vector-harmonic modes, a different leading field, or the Alpöge–Buckmaster construction. It proves neither regularity nor blow-up.

\`check_dss_first_recurrence_mismatch.py\` verifies the exact identity \(\Delta U=2\nabla(z/r^3)\), harmonicity of \(z/r^3\), and the non-proportional curl coefficients using rational polynomial/radial-rational arithmetic.
