# u11-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

## Worked solution

**Physics.** The voltmeter reads the terminal voltage $\Delta V_T=\mathcal E-Ir$. The internal resistance is simply in series with $R$, so the loop behaves as an RC circuit with total resistance $R+r$.

**A(i).** At $t=0$ the capacitor is uncharged, $\Delta V_C=0$, so it acts like a wire: $I_0=\dfrac{\mathcal E}{R+r}$.
$$\Delta V_T=\mathcal E-I_0r\ \Rightarrow\ \boxed{\Delta V_T(0)=\frac{\mathcal E R}{R+r}}$$
**A(ii).** Long after, the capacitor is fully charged and $I=0$, so there is no drop across $r$: $\boxed{\Delta V_T=\mathcal E}$.

**B.** Kirchhoff's loop rule, with $I=dq/dt$:
$$\sum\Delta V=0:\quad \mathcal E-Ir-IR-\frac{q}{C}=0$$
Differentiate with respect to time ($\mathcal E$ constant, $dq/dt=I$):
$$-(R+r)\frac{dI}{dt}-\frac{I}{C}=0\ \Rightarrow\ \int_{I_0}^{I}\frac{dI'}{I'}=-\int_0^t\frac{dt'}{(R+r)C}$$
$$\ln\frac{I}{I_0}=-\frac{t}{(R+r)C}\ \Rightarrow\ \boxed{I(t)=\frac{\mathcal E}{R+r}\,e^{-t/(R+r)C}}$$

**C.** $\Delta V_T(t)=\mathcal E-I(t)r=\mathcal E-\dfrac{\mathcal E r}{R+r}e^{-t/(R+r)C}$.

![Solution sketch: Delta V_T starts at a nonzero value R E/(R+r) (drawn for R = 3r) at t = 0, increases with decreasing slope (concave down) and approaches E asymptotically; time constant (R+r)C marked](figures/u11-wp-08_VT-vs-t_solution.svg)

Features: starts at a positive value *below* $\mathcal E$; increases; concave down; approaches $\mathcal E$ asymptotically without exceeding it.

**D.** Energy approach. In charging, the battery's emf does work $Q\mathcal E=C\mathcal E^2$ (final charge $Q=C\mathcal E$, since $\Delta V_C\to\mathcal E$); the capacitor stores $\tfrac12C\mathcal E^2$; the remaining $\tfrac12C\mathcal E^2$ is dissipated in $r$ and $R$. The same current passes through both at every instant, so $P_r/P_R=I^2r/I^2R=r/R$ at every instant, and the dissipated energy divides in the same ratio:
$$\boxed{E_r=\frac{r}{R+r}\cdot\frac12C\mathcal E^2=\frac{C\mathcal E^2r}{2(R+r)}}$$
(Integration gives the same: $E_r=\int_0^\infty I^2r\,dt=\dfrac{\mathcal E^2r}{(R+r)^2}\cdot\dfrac{(R+r)C}{2}$.)

**Units check.** $(R+r)C$ in s ✓; $C\mathcal E^2$ in J ✓; A(i) in V ✓.
**Limiting cases.** $r\to0$: $\Delta V_T=\mathcal E$ at all times (flat graph) and $E_r\to0$ ✓. $R\to0$: all of the $\tfrac12C\mathcal E^2$ is dissipated in the battery and $\Delta V_T(0)\to0$ ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For indicating $\Delta V_T(0)=\dfrac{\mathcal E R}{R+r}$ or equivalent (e.g. $\mathcal E-\dfrac{\mathcal E r}{R+r}$). *Scoring note: an answer of $\mathcal E$ earns no credit for A1.* |
| | A2 | For indicating $\Delta V_T=\mathcal E$ a long time after the switch is closed. |
| B | B1 | For a multistep derivation that includes Kirchhoff's loop rule written for this circuit, with the internal resistance included, e.g. $\mathcal E-I(R+r)-\dfrac{q}{C}=0$. |
| | B2 | For correctly separating variables and integrating with appropriate limits (or substituting a trial solution and showing it satisfies the equation and initial condition). |
| | B3 | For an exponential with time constant $(R+r)C$. |
| | B4 | For a correct expression, $I=\dfrac{\mathcal E}{R+r}e^{-t/(R+r)C}$. *Scoring note: a correct answer with no supporting derivation earns B3 and B4 only if B1 is earned.* |
| C | C1 | For a curve that begins at a nonzero value less than $\mathcal E$ at $t=0$ and increases. *Scoring note: earned for consistency with an incorrect answer to A(i) if that answer is nonzero and less than $\mathcal E$.* |
| | C2 | For a curve that is concave down and approaches $\mathcal E$ asymptotically. |
| D | D1 | For indicating that the energy dissipated in both resistances together is $\tfrac12C\mathcal E^2$ (battery work $C\mathcal E^2$ minus stored energy), OR for an integral of $I^2r$ over $0\le t<\infty$ using the current from Part B. |
| | D2 | For a correct expression, $E_r=\dfrac{C\mathcal E^2r}{2(R+r)}$. *Scoring note: earned for consistency with an incorrect exponential current from Part B.* |
| | | **Total: 10 points** |

**Example response for D:** "The battery does work $Q\mathcal E=C\mathcal E^2$ and the capacitor stores $\tfrac12C\mathcal E^2$, so $\tfrac12C\mathcal E^2$ is dissipated. $r$ and $R$ carry the same current, so they share that energy in the ratio $r:R$; the battery gets the fraction $r/(R+r)$."

## Common mistakes (drawn from Chief Reader commentary)
- Writing the memorized charging solution without the loop rule. The 2022 report (Set 1, Q2) found most students did not start from the loop rule and Ohm's law; the 2023 reports (Q3) found many wrote the generic RC solution instead of a differential equation.
- Assuming the battery's work equals the stored energy, or integrating power the long way. The 2023 reports (Q3 e) pointed to "energy dissipated = change in stored energy" as the efficient route.
- Sketches not consistent with the earlier parts; the 2025 report asked for sketches built from derived expressions.

## Typical errors
- Saying the voltmeter always reads $\mathcal E$ because it is "across the battery": it reads the *terminal* voltage, which depends on the current.
- Time constant $RC$ instead of $(R+r)C$: every resistance in the charging loop counts.
- Sketches that start at zero or at $\mathcal E$, or that overshoot $\mathcal E$.
