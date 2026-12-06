## 2. Sufficient threshold for resonant dominance

The resonant response contribution is
\[
R_{\rm res}=\frac{\chi}{m^2}.
\]
A sufficient condition for it to dominate the entire nonresonant response is that it dominate the upper bound (1.2):
\[
\frac{\chi}{m^2}
\ge
\frac{1-\chi}{m^2+\alpha^2q_{\min}^2}.
\]
Solving gives
\[
\boxed{
\chi\ge
\chi_*(m,S,q_{\min})
:=
\frac{m^2}{2m^2+(2\pi q_{\min}/S)^2}.
}
\tag{2.1}
\]
This condition is sufficient, not necessary. If \(\chi<\chi_*\), the worst-case nonresonant bound is larger than the resonant contribution, but the actual nonresonant response may still be smaller because its energy can be concentrated at \(|q|\gg q_{\min}\).

For a source supported on \(|q|\ge q_{\min}\), the threshold decreases as \(q_{\min}\) increases. Thus any additional, rigorously established symmetry that removes low nonzero Floquet modes strengthens the nonresonant estimate and lowers the resonant fraction needed for dominance.

## 3. Interpretation for the candidate profile

The threshold identifies how accurately the stationary forcing must be controlled before the Floquet gap can materially improve the full response. A small stationary mean can dominate because the resonant inverse has size \(1/m\), whereas the first nonzero oscillatory inverse has size at most
\[
\frac1{\sqrt{m^2+(2\pi q_{\min}/S)^2}}.
\]
Therefore compute the fixed-frame mean first, then inspect the nonzero-frequency spectrum. Do not infer that the oscillatory channel dominates merely because the source has zero mean to coarse numerical precision.

For orientation only, taking the manuscript's approximate \(S\approx0.36\) and \(q_{\min}=1\) gives thresholds of roughly:
- \(m=1:\ \chi_*\approx0.00326\) (about \(0.33\%\));
- \(m=2:\ \chi_*\approx0.0128\) (about \(1.28\%\));
- \(m=3:\ \chi_*\approx0.0279\) (about \(2.79\%\)).

These are not proof constants: a rigorous application must use the exact period \(S\), the actual support \(q_{\min}\), and a certified estimate of \(\chi\).

## 4. Algebraic verification and scope

At the threshold (2.1), both comparison terms equal
\[
\frac{\chi_*}{m^2}
=
\frac{1-\chi_*}{m^2+\alpha^2q_{\min}^2}
=
\frac{1}{2m^2+\alpha^2q_{\min}^2}.
\]
This is an exact algebraic identity for every \(m\ge1\), \(\alpha>0\), and integer \(q_{\min}\ge1\).

This is a diagnostic derived from the transport-drift operator. It is not an inverse estimate for the full nonlinear profile linearization and does not establish the profile period, the forcing mean, or any additional symmetry that might increase \(q_{\min}\). It does not establish existence of a singular profile or finite-time blowup.
