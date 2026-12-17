# u10-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

## Worked solution

**Physics.** A parallel-plate capacitor with the gap completely filled by a dielectric has $C=\dfrac{\kappa\varepsilon_0A}{d}$. With $A$ fixed, $C$ is proportional to $1/d$, with slope $\kappa\varepsilon_0A$.

**A.** *Example procedure:* Measure the side length of a plate with the meterstick and calculate the area $A$. Place $n=1$ sheet between the plates, set the wooden block on the top plate so the plates press flat against the plastic, and measure the total plastic thickness $d$ with the caliper (or measure the plate-sheet-plate sandwich and subtract the two plate thicknesses). Record $C$ from the meter. Repeat with $n=2,3,\dots,6$ sheets, so $d$ is the only quantity that changes.
*Reducing uncertainty:* use many different numbers of sheets (at least five) and fit a line; measure $d$ at several places with the caliper and average; press the stack with the block to squeeze out air gaps between sheets; record the meter reading with the leads connected but the plates far apart and subtract it (or use a graph whose slope is unaffected by it).

**B.** Plot $C$ (vertical) against $1/d$ (horizontal). Draw the best-fit line. Its slope is $\kappa\varepsilon_0A$, so
$$\kappa=\frac{\text{slope}}{\varepsilon_0A}.$$
(Using the slope, not individual points, means a constant extra capacitance from the leads only shifts the intercept.)

**C (i).** Vertical: $C$ (pF). Horizontal: $1/d$ (m$^{-1}$).

**C (ii)–(iii).** Calculated values:

| $1/d$ (m$^{-1}$) | 1000 | 667 | 500 | 333 | 250 |
|---|---|---|---|---|---|
| $C$ (pF) | 386 | 265 | 209 | 147 | 119 |

![Graph of C (pF) versus 1/d (1/m): five points on a straight line with a positive intercept near 29 pF; best-fit line; two points read off the line marked at (200, 101) and (1000, 385)](figures/u10-wp-10_graph_solution.svg)

**D.** Slope from two points on the line (not data points):
$$\text{slope}=\frac{385\ \text{pF}-101\ \text{pF}}{1000\ \text{m}^{-1}-200\ \text{m}^{-1}}=0.355\ \text{pF·m}=3.55\times10^{-13}\ \text{F·m}$$
$$C=\frac{\varepsilon_0A}{d}+C_{\text{leads}}\ \Rightarrow\ \text{slope}=\varepsilon_0A\ \Rightarrow\ \varepsilon_0=\frac{\text{slope}}{A}=\frac{3.55\times10^{-13}\ \text{F·m}}{(0.200\ \text{m})^2}$$
$$\boxed{\varepsilon_0\approx8.9\times10^{-12}\ \text{F/m}}$$
(Least-squares fit: slope $3.56\times10^{-13}$ F·m, $\varepsilon_0=8.90\times10^{-12}$ F/m, intercept $29$ pF, which is the lead capacitance. The accepted value is $8.85\times10^{-12}$ F/m.)

**Units check.** F·m / m² = F/m ✓ (and F/m = C²/(N·m²)).
**Sanity / limiting case.** As $1/d\to0$ (plates far apart), the plate capacitance vanishes and only the leads remain: the intercept, about 29 pF, is positive and small, as expected ✓. A student who computes $\varepsilon_0=Cd/A$ from a single row gets values too high by 9–34%, largest at large $d$, because of the leads; the slope method removes this.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For a procedure in which the capacitance is measured with the meter for several different plastic thicknesses (numbers of sheets), and the thickness and the plate area are determined. *Note: saying an instrument "calculates" a quantity does not earn this point.* |
| | A2 | For a sensible step that lowers uncertainty, for example: many different thicknesses; averaging several caliper readings; pressing the stack to remove air gaps; repeating and averaging readings. |
| B | B1 | For indicating quantities that can be graphed to determine $\kappa$, consistent with Part A, such as $C$ as a function of $1/d$. *Note: swapped axes or other equivalent graphs (e.g. $1/C$ vs $d$, ignoring lead capacitance) are accepted, and this point does not depend on Part A.* |
| | B2 | For a correct analysis of the graph, e.g. $\kappa=\dfrac{\text{slope}}{\varepsilon_0A}$. |
| C | C1 | For naming quantities whose graph is linear and gives $\varepsilon_0$, e.g. $C$ vs $1/d$. *Note: swapped axes or other equivalent graphs are accepted.* |
| | C2 | For labelled axes with units and an equal-increment scale. |
| | C3 | For correctly plotting the data points consistent with C(i), the table, or the axes in C(ii). |
| | C4 | For drawing a straight line that approximates the trend of the plotted data. |
| D | D1 | For correctly relating the slope of the best-fit line to $\varepsilon_0$ (e.g. $\text{slope}=\varepsilon_0A$). |
| | D2 | For a value of $\varepsilon_0$ between $8.3\times10^{-12}$ F/m and $9.4\times10^{-12}$ F/m. |
| | | **Total: 10 points** |

## Typical errors (items tagged CR are from Chief Reader notes in the Chief Reader reports)
- "Use the caliper to calculate the thickness": instruments measure, students calculate (CR 2025 Q3 A).
- Changing the plate area and the thickness in the same series.
- Plotting $C$ vs $d$ and drawing a straight line through a curve; linearize first.
- Forcing the line through the origin: here the leads add a constant, so the line should not pass through zero. Use the slope.
- Axis labels without units, or a scale built from the data values instead of equal increments (CR 2025 Q3 C).
- Using data points for the slope, or forgetting to convert pF to F and mm$^{-1}$ to m$^{-1}$ (or using $A=0.200$ instead of $0.0400$ m²).
