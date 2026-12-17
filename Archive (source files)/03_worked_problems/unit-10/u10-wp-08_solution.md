# u10-wp-08 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

## Worked solution

**A.** Between large, close plates the field is uniform and points from the positive (top) plate to the negative (bottom) plate: at Points 1 and 2, $\boxed{\text{equal-length arrows pointing down}}$. Outside the pair, the fields of the two oppositely charged plates cancel: at Point 3, $\boxed{E=0}$. (The whole charge of each plate sits on its inner face.)

**B.** S closed, so $\Delta V=\Delta V_0$ is fixed while $C$ changes.
$$U_C=\tfrac12Q\Delta V,\qquad Q=C\Delta V_0,\qquad C=\frac{\varepsilon_0A}{x}$$
$$U=\tfrac12C\Delta V_0^{\,2}\quad\Rightarrow\quad\boxed{U=\frac{\varepsilon_0A\,\Delta V_0^{\,2}}{2x}}$$

**C.**
- Trial 1 (S closed): $U=U_0\dfrac{d_0}{x}$, decreasing and concave up, from $U_0$ to $U_0/3$ at $3d_0$.
- Trial 2 (S open, so $Q=Q_0=\varepsilon_0A\Delta V_0/d_0$ is fixed): $U=\dfrac{Q_0^2}{2C}=\dfrac{Q_0^2x}{2\varepsilon_0A}=U_0\dfrac{x}{d_0}$, a straight line rising from $U_0$ to $3U_0$.

![Solution: Trial 1 (switch closed) curve falls from U0 at d0 to U0/3 at 3d0, concave up; Trial 2 (switch opened) straight line rising from U0 at d0 to 3U0 at 3d0](figures/u10-wp-08_U-vs-x_solution.svg)

**D.** i. $\boxed{\text{Not consistent}}$: the Trial 1 graph shows $U$ decreasing.
ii. With $\Delta V$ fixed, $Q=C\Delta V_0$ falls as $C=\varepsilon_0A/x$ falls, so charge flows **back through the battery** (into its positive terminal), recharging it. The battery gains more energy than the stored energy lost: for $d_0\to2d_0$, the stored energy falls by $U_0/2$ and the charge $Q_0/2$ is pushed back through $\Delta V_0$, giving the battery $U_0$. The person's work ($+U_0/2$) plus the stored-energy decrease ($U_0/2$) supplies the battery's gain. Equivalently, $E=\Delta V_0/x$ weakens, so the energy density $\tfrac12\varepsilon_0E^2$ falls faster than the volume grows. In Trial 2 no charge can leave, $E$ stays fixed, and the field fills more volume, so there the stored energy does rise by exactly the work done.

**Units check.** $\varepsilon_0A\Delta V^2/x$: (F/m)(m²)(V²)/m = F·V² = J ✓.
**Limiting cases.** At $x=d_0$ both trials give $U_0$ ✓. Trial 2: $U\propto x$ matches $u=\tfrac12\varepsilon_0E^2$ constant times volume $Ax$ ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For drawing arrows at Points 1 and 2 that both point from the top plate toward the bottom plate (downward). |
| | A2 | For drawing the arrows at Points 1 and 2 with approximately equal lengths. |
| | A3 | For indicating that $E=0$ at Point 3 (no arrow, or "$E=0$" written). |
| B | B1 | For a multistep derivation that includes $U_C=\tfrac12Q\Delta V$ (or $\tfrac12C\Delta V^2$) and $C=\dfrac{\varepsilon_0A}{x}$ (or $\kappa\varepsilon_0A/x$ with $\kappa=1$). |
| | B2 | For indicating that the potential difference remains $\Delta V_0$ while $x$ changes (e.g. using $\Delta V_0$ rather than $Q_0$ in $U$). |
| | B3 | For a correct expression, $U=\dfrac{\varepsilon_0A\Delta V_0^2}{2x}$. *Scoring note: an expression in terms of $Q$ does not earn this point.* |
| C | C1 | For a Trial 1 curve that starts at $(d_0,U_0)$ and decreases, concave up, over the whole interval. |
| | C2 | For a Trial 2 graph that is a straight line increasing from $(d_0,U_0)$. |
| | C3 | For curves consistent with the functional dependence: Trial 1 at about $U_0/3$ and Trial 2 at about $3U_0$ when $x=3d_0$. *Scoring note: earned for consistency with incorrect Part B expressions of the form $U\propto x^n$.* |
| D | D1 | For indicating that the statement is not consistent with the Trial 1 graph (stored energy decreases). |
| | D2 | For indicating that the charge on the plates decreases (charge returns to the battery) because $C$ decreases while $\Delta V$ is constant. |
| | D3 | For indicating that the work done by the person and the decrease in stored energy are transferred to the battery. |
| | | **Total: 12 points** |

**Example response for D:** "No. With S closed, $\Delta V$ stays $\Delta V_0$ while $C=\varepsilon_0A/x$ gets smaller, so $Q=C\Delta V_0$ gets smaller. That charge is pushed back into the battery's positive terminal, which takes in energy. Both the work done by the person and the energy lost by the capacitor go into the battery, so the stored energy goes down."

## Common mistakes (drawn from Chief Reader commentary)
- Treating the connected capacitor as isolated (or the reverse) — flagged on the 2025 dielectric part and in earlier capacitor questions; decide what is fixed before writing $U$.
- Arguing "$U$ depends only on $C$": the 2023 report notes students claimed energy tracks capacitance without asking whether $Q$ or $\Delta V$ is fixed.
- Sketches that do not match the derived functional dependence (e.g. a straight line for $1/x$); the 2025 report stresses building a sketch from the expression.
- Field arrows of different lengths between the plates, or a nonzero field drawn outside the plates.
- Saying "energy is conserved, so $U$ increases by the work done" without accounting for the battery.
