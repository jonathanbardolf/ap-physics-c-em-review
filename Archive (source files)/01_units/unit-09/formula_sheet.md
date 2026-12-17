# Unit 9: Electric Potential — formula sheet

"Sheet?" = printed on the official AP reference sheet (checked against the rendered 2026 sheet, CED p. 179). $k=\dfrac{1}{4\pi\varepsilon_0}=9.0\times10^9$ N·m²/C².

| Formula | Sheet? | Use when | Do NOT use when |
|---|---|---|---|
| $U_E=k\dfrac{q_1q_2}{r}$ | yes | energy of a pair; sum over pairs for a system | dropping signs; for one charge alone (U belongs to a pair) |
| $V=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q}{r}$ | no (do $\int dq/r$ with all $dq$ at $r$) | point charge, or outside any spherical charge | inside a charged sphere/shell (use region-by-region) |
| $V=\dfrac{1}{4\pi\varepsilon_0}\sum_i\dfrac{q_i}{r_i}$ | no | several point charges: signed scalar sum | adding as vectors or splitting into components |
| $V=\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\dfrac{dq}{r}$ | yes | rod, ring, arc ($V(\infty)=0$) | infinite line/plane (diverges) |
| $\Delta V=\dfrac{\Delta U_E}{q}$ | no (same as $\Delta U_E=q\Delta V$) | link energy and potential | — |
| $\Delta V=V_b-V_a=-\displaystyle\int_a^b\vec E\cdot d\vec r$ | yes | $E(r)$ known from Gauss; integrate each region separately | with one $E$ formula across several regions |
| $E_x=-\dfrac{dV}{dx}$ | yes | $V(x)$ given as function, graph, or isoline map | reading $E$ from the *value* of $V$ |
| $\Delta U_E=q\,\Delta V$ | yes | energy change of a moving charge | — keep the sign of $q$ |
| $\Delta V=-E\,\Delta x$, $E=\lvert\Delta V\rvert/d$ | no | uniform field (parallel plates) | non-uniform fields |
| $\Delta K+q\,\Delta V=0$ | no | only electric forces do work | other forces do work (add their work) |
| $W_{\text{ext}}=q\,\Delta V$ (slow move) | no | agent moves charge, $\Delta K=0$ | the field's work: that is $-q\,\Delta V$ |
| $V(r)$ solid sphere: $kQ/r$ out; $\dfrac{kQ}{2R^3}(3R^2-r^2)$ in | no | uniform insulating sphere | conducting sphere (inside is flat at $kQ/R$) |
| Shell (radius $R$): $kQ/r$ out; $kQ/R$ in | no | thin shell or conductor | — |
| Line: $V_b-V_a=-\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{b}{a}$ | no | infinite wire/cylinder, outside | setting $V(\infty)=0$ |
| Ring axis: $V=\dfrac{kQ}{\sqrt{x^2+R^2}}$; arc center: $kQ/R$ | no | thin ring on axis; any arc at its center | off-axis points |
| Rod collinear: $k\lambda\ln\dfrac{d+L}{d}$ | no | point on the rod's line, $d$ past an end | point off the line |
| Rod bisector: $2k\lambda\ln\dfrac{L/2+\sqrt{L^2/4+y^2}}{y}$ | no | perpendicular bisector at $y$ | other off-axis points |
| $1\ \text{eV}=1.60\times10^{-19}$ J | yes (constants) | energies of single electrons/protons | — |

Integral not on the sheet that you need here: $\displaystyle\int\frac{du}{\sqrt{u^2+a^2}}=\ln\!\left(u+\sqrt{u^2+a^2}\right)$.
