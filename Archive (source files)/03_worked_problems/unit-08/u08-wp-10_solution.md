# u08-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

## Worked solution

**Physics.** With both spheres positive, A repels B downward, so the balance reads more: the electric force is $F_E=\Delta m\,g$ (after zeroing with uncharged spheres). Coulomb's law for small spheres far apart compared with their size: $F_E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_Aq_B}{r^2}$.

**A(i).** Measure the electric force on Sphere B, from the increase in the balance reading ($F_E=\Delta m\,g$; balance); the charges $q_A$ and $q_B$ (charge sensor); and the separation $r$ (meterstick). Keep $r$ fixed and recharge the spheres to several different values (or keep the charges fixed and change $r$), changing only one variable in each series.

*Example procedure:* zero the balance with uncharged Sphere B on the pan; charge both spheres with the wand; read $q_A$ and $q_B$ with the sensor; clamp A at $r=0.10$ m above B and record $\Delta m$; discharge, recharge with a different supply voltage, and repeat for at least five charge combinations.

**A(ii).** Repeat each trial several times and average. Or: read the charges again right after each balance reading, because charge leaks into humid air. Or: use many values of the independent variable and fit a line.

**B(i).** Vertical: $F_E=\Delta m\,g$. Horizontal: $\dfrac{q_Aq_B}{r^2}$. (Or $F_E$ against $q_Aq_B$ at fixed $r$.)

**B(ii).** Coulomb's law predicts a line through the origin with slope $\dfrac{1}{4\pi\varepsilon_0}$, so $\varepsilon_0=\dfrac{1}{4\pi(\text{slope})}$. (For $F_E$ against $q_Aq_B$ at fixed $r$: $\varepsilon_0=\dfrac{1}{4\pi r^2(\text{slope})}$.)

**C(i).** Vertical: $\Delta m$ (g) [or $F_E=\Delta m\,g$ (N)]. Horizontal: $1/r^2$ (m$^{-2}$). Since $\Delta m=\dfrac{kQ_Aq_B}{g}\cdot\dfrac1{r^2}$, this is linear with slope $kQ_Aq_B/g$.

**C(ii)–(iii).** Calculated values:

| $1/r^2$ (m$^{-2}$) | 400 | 278 | 204 | 156 | 100 |
|---|---|---|---|---|---|
| $\Delta m$ (g) | 0.290 | 0.208 | 0.147 | 0.112 | 0.075 |

![Graph of Delta m (g) versus 1/r^2 (m^-2): five points close to a straight line through the origin; best-fit line with slope about 7.3 x 10^-4 g m^2; two points read off the line marked at (100, 0.074) and (400, 0.292)](figures/u08-wp-10_graph_solution.svg)

**D.** Slope from two points on the line (not data points):
$$\text{slope}=\frac{0.292\ \text{g}-0.074\ \text{g}}{400\ \text{m}^{-2}-100\ \text{m}^{-2}}=7.27\times10^{-4}\ \text{g·m}^2=7.27\times10^{-7}\ \text{kg·m}^2$$
$$\text{slope}=\frac{kQ_Aq_B}{g}\quad\Rightarrow\quad Q_A=\frac{(\text{slope})\,g}{k\,q_B}=\frac{(7.27\times10^{-7})(9.8)}{(8.99\times10^9)(25\times10^{-9})}$$
$$\boxed{Q_A\approx3.2\times10^{-8}\ \text{C}=32\ \text{nC}}$$
(A least-squares fit gives slope $7.27\times10^{-4}$ g·m² and $Q_A=31.7$ nC; a line forced through the origin gives 31.8 nC.)

**Units check.** $\text{kg·m}^2\cdot\text{m/s}^2/(\text{N·m}^2/\text{C}^2\cdot\text{C})=\text{N·m}^2/(\text{N·m}^2/\text{C})=\text{C}$. ✓
**Limiting case / sanity.** As $1/r^2\to0$ ($r\to\infty$) the force must vanish, so the line should pass close to the origin; the fitted intercept is $0.001$ g, within the balance and reading uncertainty. ✓ Positive $\Delta m$ means repulsion, so $Q_A$ has the same sign as $q_B$: positive. ✓

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For indicating that the force (from the change in balance reading) and the charges and/or the separation $r$ are measured, with an appropriate instrument for each. *Scoring note: a response saying an instrument "calculates" a quantity does not earn this point.* |
| | A2 | For indicating a reasonable method of reducing experimental uncertainty, for example: repeated trials that are averaged; many values of the independent variable; re-measuring charge to allow for leakage. |
| B | B1 | For indicating quantities that give a linear graph consistent with Part A (e.g. $F$ vs $q_Aq_B/r^2$; $F$ vs $q_Aq_B$ at fixed $r$; $F$ vs $1/r^2$ at fixed charges). *Scoring note: reversed axes and other equivalent graphs also earn this point.* |
| | B2 | For correctly relating $\varepsilon_0$ to a feature of the graph (e.g. $\varepsilon_0=\dfrac{1}{4\pi\,\text{slope}}$). |
| C | C1 | For indicating quantities that yield a linear graph that can be used to determine $Q_A$, e.g. $\Delta m$ (or $F$) vs $1/r^2$. *Scoring note: axes reversed, or equivalent graphs such as $1/\sqrt{\Delta m}$ vs $r$, also earn this point.* |
| | C2 | For labeling both axes, including units where appropriate, with a linear scale. |
| | C3 | For correctly plotting the data points consistent with C(i). |
| | C4 | For drawing a straight line that approximates the trend of the plotted data (not connecting dots, not forced through only the first and last points). |
| D | D1 | For correctly relating the slope of the best-fit line to $Q_A$ (e.g. $\text{slope}=\dfrac{kQ_Aq_B}{g}$). |
| | D2 | For a value of $Q_A$ within the range $29$ nC to $34$ nC. |
| | | **Total: 10 points** |

## Common mistakes (drawn from Chief Reader commentary on LAB questions)
- Saying a tool "calculates" (the 2025 CR: "use the ruler to calculate the length"); instruments **measure**, students **calculate**.
- Varying two quantities at once (both charge and distance in the same series).
- Plotting $\Delta m$ vs $r$ and drawing a straight line through a curve; the CR repeatedly rewards linearizing first.
- Axis labels without units, or scales built from the data values instead of equal increments (2025 CR, Q3 C).
- Using data points instead of points on the best-fit line for the slope; forgetting to convert grams to kilograms or nC to C.
- Writing the slope with no link to the physics ("slope $=Q_A$"); the CR wants the equation relating slope to the unknown.
