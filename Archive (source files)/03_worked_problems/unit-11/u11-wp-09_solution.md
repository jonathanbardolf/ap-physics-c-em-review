# u11-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

## Worked solution

**A.** The resistor and capacitor are the only elements in the loop, so $\Delta V_R=\Delta V_C=q/C$ and
$$P=\frac{(\Delta V_R)^2}{R}=\frac{q^2}{RC^2}\ \propto\ q^2.$$
- $t=t_1$: $q=Q_0/2$, so $P=P_0/4$ → **2 grid units**.
- $t=2t_1$: the charge halves again in each equal interval $t_1$ (exponential decay; see B), so $q=Q_0/4$ and $P=P_0/16$ → **0.5 grid unit**.
- $t\to\infty$: $q\to0$ → **"0"**.

![Solution bar chart: t = 0 bar 8 units, t1 bar 2 units, 2t1 bar 0.5 unit, t to infinity column marked 0](figures/u11-wp-09_bars_solution.svg)

**B.** Loop rule around the circuit, with $I=-dq/dt$ (the charge on the capacitor decreases as current flows):
$$\sum\Delta V=0:\quad \frac{q}{C}-IR=0\ \Rightarrow\ \frac{q}{C}+R\frac{dq}{dt}=0$$
$$\int_{Q_0}^{q}\frac{dq'}{q'}=-\int_0^t\frac{dt'}{RC}\ \Rightarrow\ \ln\frac{q}{Q_0}=-\frac{t}{RC}\ \Rightarrow\ \boxed{q(t)=Q_0e^{-t/RC}}$$
(So $t_1=RC\ln2$, and $q(2t_1)=Q_0/4$, confirming Part A.)

**C.** $P=I^2R$ with $I=\dfrac{Q_0}{RC}e^{-t/RC}$:
$$P(t)=\frac{Q_0^2}{RC^2}e^{-2t/RC}=P_0e^{-2t/RC}$$
The curve starts at $P_0$, decreases, is concave up, and approaches zero asymptotically; it drops faster than $q$ does (to $P_0/e^2\approx0.14P_0$ at $t=RC$).

![Solution: solid curve P0 e^(-2t/RC) from P0 decaying toward zero (resistance R); dashed curve starting at P0/2 decaying more slowly, P0/2 e^(-t/RC) (resistance 2R); the areas under the two curves are equal, Q0^2/2C](figures/u11-wp-09_P-vs-t_solution.svg)

**D(i).** With $2R$: the initial current halves, so $P_0'=\dfrac{(Q_0/C)^2}{2R}=\dfrac{P_0}{2}$, and the time constant doubles to $2RC$, so the power decays as $e^{-t/RC}$. Dashed curve: starts at $P_0/2$, decays more slowly, and crosses above the solid curve at later times.

**D(ii).** $\boxed{\text{Equal.}}$ The area under a $P$–$t$ graph is the energy dissipated. The dashed curve starts at half the height but decays at half the rate, so its area equals the solid curve's area. Both equal the energy the capacitor stored initially, $\dfrac{Q_0^2}{2C}$, because in each case the capacitor ends with no charge and all of that energy has gone into the resistor; the resistance only changes how quickly it is dissipated.

**Units check.** $\dfrac{\text{C}^2}{\Omega\,\text{F}^2}=\dfrac{\text{V}^2}{\Omega}=\text{W}$ ✓; area $P_0\cdot RC/2=\dfrac{Q_0^2}{2C}$ in J ✓.
**Limiting cases.** $t=0$: $q=Q_0$ ✓. $R\to\infty$: the capacitor never discharges ($\tau\to\infty$) and $P_0\to0$, yet the area stays $Q_0^2/2C$ (spread over an infinitely long time) ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For drawing a bar at $t_1$ that is one-fourth the height of the bar at $t=0$ (2 units). |
| | A2 | For drawing a bar at $2t_1$ that is one-fourth the height of the bar at $t_1$ (0.5 unit). *Scoring note: earned for consistency if the $t_1$ bar is incorrect but $2t_1$ is one-fourth of it, or if both bars follow a consistent factor greater than 2.* |
| | A3 | For writing "0" (or no bar) at $t\to\infty$. |
| B | B1 | For a multistep derivation that includes Kirchhoff's loop rule, $\dfrac{q}{C}-IR=0$ or equivalent ($\sum\Delta V=0$). |
| | B2 | For relating the current to the rate of change of charge with the correct sign, $I=-\dfrac{dq}{dt}$, giving $\dfrac{dq}{dt}=-\dfrac{q}{RC}$. |
| | B3 | For separating variables and integrating with limits $Q_0$ to $q$ and $0$ to $t$. |
| | B4 | For a correct expression, $q=Q_0e^{-t/RC}$. |
| C | C1 | For a curve that starts at $P_0$ at $t=0$ and decreases. |
| | C2 | For a curve that is concave up and approaches $P=0$ asymptotically. |
| | C3 | For a curve consistent with $e^{-2t/RC}$: well below $P_0/2$ at $t=RC$ (between about $0.1P_0$ and $0.2P_0$) and very near zero by $t=3RC$. *Scoring note: earned for consistency with an exponential $q(t)$ from Part B other than the correct one.* |
| D | D1 | For a dashed curve that starts at $P_0/2$ and decays more slowly than the solid curve (above the solid curve at late times), AND for indicating that the energies are equal. |
| | D2 | For a justification that references the areas under the two curves (smaller initial power but slower decay) and that, in both cases, the energy dissipated equals the energy initially stored in the capacitor, $\dfrac{Q_0^2}{2C}$. |
| | | **Total: 12 points** |

**Example response for D(ii):** "Equal. The energy dissipated is the area under each $P$–$t$ curve. With $2R$ the power starts at half the value but takes twice as long to decay, so the areas are the same. Either way the capacitor loses all its stored energy $Q_0^2/2C$ to the resistor."

## Common mistakes (drawn from Chief Reader commentary)
- Bars at $t_1$ drawn at half height (treating $P$ like $q$). The 2025 Chief Reader report (Q2, bar chart of emf) stressed reading functional dependence such as $P\propto\mathcal E^2$ before drawing bars; here $P\propto q^2$.
- Typical error: writing $I=+dq/dt$ and getting a growing exponential.
- Sketches not built from the derived expression (2025 report, Q2 C): the curve must follow $e^{-2t/RC}$ from Part B.

## Typical errors
- Assuming the charge falls linearly, which puts $q=0$ at $2t_1$ and a "0" bar in that column.
- Sketching $P$ with time constant $RC$ (like $q$) instead of $RC/2$, inconsistent with Part A.
- In D, claiming a larger resistance "dissipates more energy because $P=I^2R$" without noticing that $I$ is smaller, or ignoring that the energy available is fixed by the capacitor.
