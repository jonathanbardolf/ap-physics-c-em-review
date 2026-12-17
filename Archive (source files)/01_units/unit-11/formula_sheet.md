# Unit 11 formula sheet

"Sheet?" = printed on the official reference sheet (`00_course_framework/equation_sheet_notes.md`). Anything marked **no**: memorize or re-derive (see `derivations.md`). On the sheet $\rho$ means resistivity in this unit (charge density in Unit 8).

| Formula | Sheet? | Use when | Don't use when |
|---|---|---|---|
| $I=\dfrac{dq}{dt}$ | yes | current from $q(t)$; RC current | — (discharging: $I=-dq/dt$ for the capacitor's charge) |
| $I=nqv_dA$, $\vec J=nq\vec v_d$ | no (CED) | drift speed, carrier density | — |
| $I=\displaystyle\int\vec J\cdot d\vec A$ | yes | non-uniform $J(r)$: $dA=2\pi r\,dr$ | as $JA$ when $J$ varies |
| $\vec E=\rho\vec J$ | yes | field inside a current-carrying conductor | outside the conductor |
| $R=\dfrac{\rho\ell}{A}$ | yes | uniform wire/bar | $\rho$ varying along length: $R=\int\rho\,d\ell/A$ (CED, not on sheet) |
| $I=\dfrac{\Delta V}{R}$ | yes | ohmic elements (resistors, bulbs) | capacitors, batteries; $I$ vs $\Delta V$ slope is $1/R$ |
| $P=I\Delta V$ | yes | any element; brightness ∝ $P$ | — |
| $P=I^2R=\dfrac{\Delta V^2}{R}$ | no (CED derived) | resistors; $I^2R$ for series comparisons, $\Delta V^2/R$ for parallel | the emf in place of $\Delta V_R$ when other elements share the loop |
| $R_{\text{eq,s}}=\sum R_i$ | yes | same current through each | elements with a junction between them |
| $\dfrac1{R_{\text{eq,p}}}=\sum\dfrac1{R_i}$ | yes | same $\Delta V$ (same two nodes) | forgetting to invert at the end |
| $C_{\text{eq,p}}=\sum C_i$, $\dfrac1{C_{\text{eq,s}}}=\sum\dfrac1{C_i}$ | yes | 11.8; series = same $Q$, parallel = same $\Delta V$ | resistor rules (they're swapped) |
| $\Delta V_{\text{term}}=\mathcal E-Ir$ | no (CED derived) | real battery delivering current $I$ | charging a battery (then $+Ir$) |
| $\sum\Delta V=0$ (loop), $\sum I_{\text{in}}=\sum I_{\text{out}}$ | no (CED) | any circuit; multi-loop | — |
| $\Delta U_E=q\Delta V$ | yes | energy of charge crossing an element | — |
| $\mathcal E=R\dfrac{dq}{dt}+\dfrac qC$ | no (CED derived) | "write the differential equation" for charging | discharging ($R\,dq/dt+q/C=0$) |
| $\tau=R_{\text{eq}}C_{\text{eq}}$ | yes | rate of any RC charge/discharge | $R_{\text{eq}}$ must be the resistance the capacitor sees *in that phase* |
| $q=C\mathcal E(1-e^{-t/\tau})$, $I=\dfrac{\mathcal E}Re^{-t/\tau}$ | no | charging from zero | if the DE is what's asked (derive, don't quote) |
| $q=Q_0e^{-t/\tau}$, $\Delta V_C=\Delta V_0e^{-t/\tau}$, $I=\dfrac{\Delta V_0}Re^{-t/\tau}$ | no | discharging | charging |
| $\ln\Delta V_C=\ln\Delta V_0-t/\tau$ | no | linearize discharge data: slope $-1/\tau$ | plotting $1/V$ or $V^2$ (not linear) |
| $U_C=\tfrac12Q\Delta V=\tfrac12C\Delta V^2=\dfrac{Q^2}{2C}$ | first form only | energy stored; heat in $R$ = $U_i-U_f$ | — |
| $W_{\text{batt}}=Q\mathcal E=C\mathcal E^2$ (charging) | no | half stored, half heat, any $R$ | — |

**Capacitor rules of thumb:** uncharged at $t=0$ → wire; after $t\gg\tau$ → open (no branch current). 63% at $\tau$ (charging), 37% at $\tau$ (discharging), ~99% done at $5\tau$.
