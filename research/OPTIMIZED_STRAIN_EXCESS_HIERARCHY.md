# Backward-DSS strain-excess moment hierarchy

## 1. Profile convention and hypotheses

This note uses the **backward blow-up** similarity convention
\[
u(t,x)=(T-t)^{-1/2}W(s,y),\qquad
s=-\log(T-t),\quad y=x/\sqrt{T-t}.
\]
The corresponding profile equation is
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla P=\nu\Delta W,
\qquad \nabla\cdot W=0.
\]
Assume a smooth discretely self-similar profile
\[
W(s+P,y)=R W(s,R^{-1}y),
\]
where \(P>0\) and \(R\) is orthogonal. Assume enough spatial decay and
regularity that the integrations by parts below are justified, with
\(\Omega=\nabla\times W\in L^2\) and
\(\nabla\Omega\in L^2\) over one similarity period.

Write
\[
S=\tfrac12(\nabla W+\nabla W^T),\qquad
\lambda(s,y)=\lambda_{\max}(S(s,y)),
\]
and define the period averages
\[
A=\frac1P\int_0^P\!\int_{\mathbb R^3}|\nabla\Omega|^2\,dy\,ds,
\qquad
B=\frac1P\int_0^P\!\int_{\mathbb R^3}|\Omega|^2\,dy\,ds.
\]
For a nontrivial decaying profile, take \(A,B>0\).

## 2. Correct period-averaged enstrophy identity

Taking curl of the profile equation gives
\[
\partial_s\Omega+\frac12\Omega+\frac12(y\cdot\nabla)\Omega
 +(W\cdot\nabla)\Omega
 =(\Omega\cdot\nabla)W+\nu\Delta\Omega.
\]
Pair with \(\Omega\) and integrate over space. The transport term
vanishes, and
\[
\frac12\frac{d}{ds}\|\Omega(s)\|_2^2
 +\frac12\|\Omega(s)\|_2^2
 +\frac14\int y\cdot\nabla|\Omega|^2\,dy
 =\int\Omega\cdot S\Omega\,dy
  -\nu\|\nabla\Omega(s)\|_2^2.
\]
Since \(\int y\cdot\nabla|\Omega|^2=-3\|\Omega\|_2^2\),

the identity becomes
\[
\frac12\frac{d}{ds}\|\Omega(s)\|_2^2
 -\frac14\|\Omega(s)\|_2^2
 =\int\Omega\cdot S\Omega\,dy
  -\nu\|\nabla\Omega(s)\|_2^2.
\]
Discrete self-similarity and orthogonality of \(R\) make
\(\|\Omega(s)\|_2^2\) periodic, so its derivative averages to zero.
Consequently,
\[
\boxed{
\overline{\int}\Omega\cdot S\Omega
 =\nu A-\frac14B.
}
\]
The sign is important: for the backward blow-up convention written
above, the dilation terms produce \(-B/4\), not \(+B/4\).

## 3. Strain-excess hierarchy

Pointwise, the largest eigenvalue bounds the Rayleigh quotient:
\[
\Omega\cdot S\Omega\leq\lambda|\Omega|^2.
\]
Combining this with the averaged identity yields
\[
\nu A
=\overline{\int}\left(\Omega\cdot S\Omega
                 +\frac14|\Omega|^2\right)
\leq\overline{\int}
       (\lambda+\tfrac14)|\Omega|^2
\leq H_1,
\]
where, for real \(q\geq1\),
\[
H_q=\overline{\int}
       (\lambda+\tfrac14)_+^q|\Omega|^2.
\]
Use the finite measure
\(d\mu=P^{-1}|\Omega|^2\,dy\,ds\), whose total mass is \(B\).
Jensen's inequality gives
\[
H_q=\int (\lambda+\tfrac14)_+^q\,d\mu
\geq B^{1-q}
       \left(\int(\lambda+\tfrac14)_+\,d\mu\right)^q.
\]
Since \(H_1\geq\nu A\), the full necessary moment hierarchy is
\[
\boxed{
H_q\geq\frac{(\nu A)^q}{B^{q-1}},
\qquad q\geq1.
}
\]
This follows directly from the enstrophy identity and convexity; no
separate cap optimization is needed.

## 4. Consequence of a pointwise strain cap

If \(\lambda\leq M\) almost everywhere, set
\(\delta=M+\tfrac14\). Then
\[
H_1\leq\delta B.
\]
Together with \(H_1\geq\nu A\), this forces
\[
\boxed{\delta\geq\frac{\nu A}{B}.}
\]
Thus, if \(M+\tfrac14<\nu A/B\), the assumed profile cannot exist.

The threshold/tangent inequality
\[
x^q\geq qd^{q-1}x-(q-1)d^q,
\qquad x\geq0,\ d>0,
\]
also gives
\[
H_q\geq q\nu A\,d^{q-1}-(q-1)B\,d^q.
\]
Its unconstrained maximizer is
\(d_* = \nu A/B\). The cap consistency condition above shows
\(d_*\leq\delta\) for every profile satisfying the hypotheses.
Therefore the optimizer is always inside the allowed cap interval.
The formerly proposed cap-limited branch \(\delta<d_*\) is not a
second feasible case: it contradicts the averaged identity and the
pointwise eigenvalue cap before the higher-moment estimate is applied.
At \(d=d_*\), the tangent bound equals
\((\nu A)^q/B^{q-1}\), exactly the Jensen bound.

## 5. Scope and limitations

- This is a conditional necessary estimate for a smooth backward-DSS
  profile. It does not construct a profile or prove finite-time blowup.
- The pointwise bound \(\lambda\leq M\) is an additional hypothesis,
  not a known consequence of the energy inequality.
- The enstrophy identity requires finite \(A,B\), sufficient decay,
  and vanishing boundary fluxes. If these fail, the identity must be
  replaced by a justified truncated estimate.
- If \(B=0\), the nontrivial-vorticity hierarchy is inapplicable and
  the irrotational case must be handled separately.
- The opposite similarity orientation changes the dilation sign.
  The identity \(\nu A+B/4\) and threshold \(\lambda-1/4\) must
  not be mixed with the backward blow-up convention specified here.
- Even a strong lower bound on \(H_q\) is not a contradiction without
  an independent upper bound on the same moment.

## 6. Verification status

The companion exact-rational checker verifies the tangent-bound
optimization, the Jensen lower-bound value, and the cap-consistency
logic for representative rational inputs. It checks arithmetic only;
the enstrophy identity and PDE hypotheses are established analytically
above and must be audited separately for any concrete profile.