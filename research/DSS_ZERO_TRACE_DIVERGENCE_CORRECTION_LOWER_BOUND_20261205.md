# Correction: negative-Sobolev lower bound for radial-cutoff corrections

**Date:** 2026-12-05 19:05 UTC  
**Status:** corrected conditional functional-analytic lemma; not a profile construction or blow-up theorem.

## Erratum to the 18:35 version

The earlier proposed estimate
\[
\|z\|_{L^3(A)}\geq (\sqrt{3}C_A)^{-1}\|f\|_{L^{3/2}(A)}
\]
was not proved and is false in general. A pointwise trace inequality gives a lower bound for \(\|\nabla z\|_{3/2}\), while Sobolev gives \(\|z\|_3\leq C_A\|\nabla z\|_{3/2}\); these inequalities do not give a lower bound for \(\|z\|_3\).

A high-frequency counterexample on any bounded open annulus \(A\) is obtained by choosing nonzero \(\eta\in C_c^\infty(A)\) and setting
\[
z_n(x)=n^{-1}\sin(nx_1)\eta(x)e_1.
\]
Then \(\|z_n\|_3=O(n^{-1})\), whereas
\[
\operatorname{div}z_n
=\cos(nx_1)\eta+n^{-1}\sin(nx_1)\partial_1\eta
\]
has an \(L^{3/2}\) norm bounded away from zero for large \(n\), by periodic averaging and the triangle inequality. Thus no universal lower bound of \(\|z\|_3\) by \(\|\operatorname{div}z\|_{3/2}\) is available.

The corrected result below uses the correct negative-Sobolev dual norm and a test function adapted to the fixed radial-cutoff source.

## 1. General duality inequality

Let \(A\subset\mathbb R^3\) be a bounded Lipschitz annulus, \(z\in L^3(A;\mathbb R^3)\), and \(f=\operatorname{div}z\) in distributions. For every \(\psi\in W_0^{1,3/2}(A)\),
\[
\left|\int_A f\psi\,dx\right|
=\left|\int_A z\cdot\nabla\psi\,dx\right|
\leq \|z\|_{L^3(A)}\|\nabla\psi\|_{L^{3/2}(A)}.
\]
Consequently,
\[
\|z\|_{L^3(A)}
\geq
\sup_{\substack{\psi\in W_0^{1,3/2}(A)\\
\|\nabla\psi\|_{3/2}\leq1}}
\left|\langle f,\psi\rangle\right|
=:\|f\|_{\dot W^{-1,3}(A)}.
\]
This is the appropriate lower bound. It is a duality statement, not an \(L^{3/2}\)-to-\(L^3\) estimate.

## 2. Scale-invariant radial-tail lower bound

Let
\[
W(r,\omega)=r^{-1}A(\omega)+E(r,\omega),\qquad
|E(r,\omega)|\leq C r^{-1-\delta},\quad \delta>0,
\]
on an exterior region. Write \(A_r(\omega)=A(\omega)\cdot\omega\), and assume \(A_r\in C^1(S^2)\) is not identically zero.

Let \(\chi\) be a smooth radial cutoff whose derivative is nonzero and compactly supported in a fixed interval \((a,b)\subset(0,\infty)\). Put
\[
\chi_R(r)=\chi(r/R),\qquad
f_R=\nabla\chi_R\cdot W
\]
on \(A_R=\{aR<|x|<bR\}\). In similarity coordinates \(s=r/R\),
\[
f_R(Rs,\omega)
=R^{-2}s^{-1}\chi'(s)A_r(\omega)+O(R^{-2-\delta}).
\]

Use the admissible test
\[
\psi_R(Rs,\omega)=\chi'(s)A_r(\omega).
\]
It is compactly supported in the transition annulus. Direct integration in spherical coordinates gives
\[
\int_{A_R} f_R\psi_R\,dx
=R I_\chi\|A_r\|_{L^2(S^2)}^2+O(R^{1-\delta}),
\qquad
I_\chi=\int_a^b s|\chi'(s)|^2\,ds>0.
\]
Also,
\[
\|\nabla\psi_R\|_{L^{3/2}(A_R)}=R D_{\chi,A_r},
\]
where
\[
D_{\chi,A_r}
=
\left[
\int_a^b s^2\int_{S^2}
\left(
|\chi''(s)|^2|A_r|^2
+s^{-2}|\chi'(s)|^2|\nabla_{S^2}A_r|^2
\right)^{3/4}d\omega\,ds
\right]^{2/3}.
\]
The constant \(D_{\chi,A_r}\) is finite and strictly positive. Applying duality to any \(z_R\in L^3(A_R)\) satisfying \(\operatorname{div}z_R=f_R\) yields
\[
\boxed{
\liminf_{R\to\infty}\|z_R\|_{L^3(A_R)}
\geq
\frac{I_\chi\|A_r\|_{L^2(S^2)}^2}{D_{\chi,A_r}}>0.
}
\]
The lower bound is independent of \(R\). It applies to every \(L^3\) correction solving this same divergence equation; zero trace is not needed for the duality step. Zero-mean compatibility is still required if one specifically wants the standard zero-trace Bogovskii right inverse to exist.

## 3. Explicit degree-one harmonic example

Take \(\phi(\omega)=\omega_3\), so \(\Delta_{S^2}\phi=-2\phi\), and
\[
A_r=2\phi,\qquad A_T=\nabla_{S^2}\phi,\qquad
W=r^{-1}(2\phi\,\omega+\nabla_{S^2}\phi).
\]
This field is divergence-free on \(r>0\), has zero total flux, and has nonzero radial coefficient.

For an explicit transition on \(1\leq s\leq2\), let \(t=s-1\) and
\[
\chi(s)=1-10t^3+15t^4-6t^5,
\]
extended by \(1\) for \(s\leq1\) and \(0\) for \(s\geq2\). This is \(C^2\), with
\[
\chi'=-30t^2(1-t)^2,\qquad
\chi''=-60t(1-t)(1-2t).
\]
Choose \(\psi_R(Rs,\omega)=\chi'(s)\phi(\omega)\). Exact integration gives
\[
\int_1^2 s|\chi'(s)|^2\,ds=\frac{15}{7},
\qquad
\int_{S^2}\phi^2\,d\omega=\frac{4\pi}{3}.
\]
Since the leading source is \(2R^{-2}s^{-1}\chi'(s)\phi\),
\[
\int_{A_R}f_R\psi_R\,dx=\frac{40\pi}{7}R.
\]

For a simple explicit upper bound on the test-gradient norm, use
\[
|\chi'|\leq\frac{15}{8},\qquad |\chi''|\leq15,\qquad
s^{-2}\leq1,\qquad |\phi|,|\nabla_{S^2}\phi|\leq1.
\]
The pointwise gradient identity gives
\[
|\nabla\psi_R|^2
=R^{-2}\left(|\chi''|^2|\phi|^2
+s^{-2}|\chi'|^2|\nabla_{S^2}\phi|^2\right)
\leq R^{-2}\frac{14625}{64}.
\]
The annulus volume is at most \(16\pi R^3\), hence
\[
\|\nabla\psi_R\|_{3/2}
\leq R(16\pi)^{2/3}\sqrt{\frac{14625}{64}}
=R(16\pi)^{2/3}\frac{15\sqrt{65}}8.
\]
Therefore every \(z_R\in L^3(A_R)\) with \(\operatorname{div}z_R=f_R\) satisfies the verified non-sharp bound
\[
\boxed{
\|z_R\|_3\geq
\frac{64}{21\sqrt{65}}\,
\frac{\pi^{1/3}}{16^{2/3}}>0.
}
\]
A smooth approximation of the displayed \(C^2\) cutoff preserves a positive bound by continuity of the test pairing and gradient norm.

## 4. Interpretation and limitations

1. The corrected lower bound is a statement about the negative-Sobolev size of this particular radial-cutoff source. It does not follow from the \(L^{3/2}\) norm of the source alone.
2. The bound is conditional on a nonzero leading radial coefficient \(A_r\), a fixed nontrivial radial transition, and the stated uniform tail remainder.
3. It does not establish that the Alpöge–Buckmaster profile has \(A_r\neq0\). The actual far-field coefficient must be extracted from the paper and certificate.
4. It does not establish that the paper's stability theorem requires the correction to be small in \(L^3\). Its stated stability topology is \(\dot H^1\); see the companion energy-space note.
5. It does not rule out a different localization source, a coupled cancellation, or a stability theorem formulated in the energy topology.
6. The earlier false \(L^{3/2}\)-to-\(L^3\) lower bound is superseded by the duality statement in Sections 1–3.

## 5. Reproducibility

Run:

~~~sh
python3 -B -W error research/check_zero_trace_divergence_lower_bound.py
~~~

The companion checker verifies the exact quintic-cutoff polynomial identities, the radial pairing integral, and the scaling powers. The duality inequality itself is the displayed Hölder argument; the checker does not verify an actual profile tail, Bogovskii implementation, or Navier–Stokes theorem.
