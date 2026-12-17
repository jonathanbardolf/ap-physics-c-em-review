# u09-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

## Worked solution

**Physics.** In a uniform field, $V$ changes linearly with distance: taking $V=0$ at the negative electrode and $x$ measured from it toward the positive electrode, $V=Ex$ ($E_x=-dV/dx$, and the field points from the positive electrode toward the negative one). Near a long line charge $\lambda$, $E=\dfrac{2k\lambda}{r}$, so $V(r)=-2k\lambda\ln r+\text{const}$: $V$ is linear in $\ln r$, and $E=-\dfrac{dV}{dr}=-\dfrac{1}{r}\cdot\dfrac{dV}{d(\ln r)}$.

**A(i).** Measure the potential $V$ at several points between the electrodes with the voltmeter (probe on the paper, common lead on the $0$ V electrode), and the perpendicular distance $x$ of each point from the $0$ V electrode with the ruler.

*Example procedure:* draw a pencil line perpendicular to the electrodes, through the middle of the sheet. Mark points every $1.5$ cm along it. At each mark, touch the probe to the paper and record $V$; measure $x$ from the edge of the $0$ V electrode with the ruler.

**A(ii).** Use many points across the whole gap (at least eight) and fit a line rather than using two points. Or: keep the line in the middle of the sheet, away from the ends of the electrodes, where the field is not uniform. Or: take readings along two or three parallel lines and average $V$ at each $x$.

**B(i).** Vertical: $V$. Horizontal: $x$.

**B(ii).** The graph is a straight line with slope $\dfrac{\Delta V}{\Delta x}$, and $E=\left|\text{slope}\right|$ (with $x$ in metres, $E$ in V/m).

**C(i).** Vertical: $V$ (V). Horizontal: $\ln(r/1\ \text{cm})$ (no units) — that is, $\ln r$ with $r$ in cm.

**C(ii)–(iii).** Calculated values:

| $\ln(r/1\ \text{cm})$ | 0 | 0.405 | 0.693 | 1.099 | 1.386 | 1.792 |
|---|---|---|---|---|---|---|
| $V$ (V) | 7.46 | 6.08 | 4.97 | 3.57 | 2.48 | 1.06 |

![V (V) against ln(r / 1 cm): six points close to a straight falling line, intercept about 7.49 V, slope about -3.59 V; two points read off the line are marked at (0.2, 6.77) and (1.7, 1.38)](figures/u09-wp-10_graph_solution.svg)

**D.** Slope from two points on the line (not data points):
$$\text{slope}=\frac{\Delta V}{\Delta(\ln r)}=\frac{1.38\ \text{V}-6.77\ \text{V}}{1.7-0.2}=-3.59\ \text{V}$$
$$E=-\frac{dV}{dr}=-\frac{dV}{d(\ln r)}\cdot\frac{d(\ln r)}{dr}=-\frac{\text{slope}}{r}=\frac{3.59\ \text{V}}{0.030\ \text{m}}\quad\Rightarrow\quad\boxed{E\approx1.2\times10^{2}\ \text{V/m}}$$
directed outward, away from the $+10.0$ V dot. (A least-squares fit gives slope $-3.59$ V and $E=120$ V/m.)

**Units check.** The slope of $V$ against the dimensionless $\ln(r/1\ \text{cm})$ is in V; dividing by $r$ in m gives V/m ✓.
**Sanity / limiting checks.** The theory gives slope $-\dfrac{10.0\ \text{V}}{\ln(b/a)}=-\dfrac{10.0}{\ln16}=-3.61$ V, very close to the fit ✓. The line reaches $V=0$ at $\ln r=7.49/3.59=2.09$, i.e. $r\approx8.0$ cm, the ring ✓. If someone plotted $V$ against $\log_{10}r$ instead, the slope would be $2.303$ times larger, and $E=|\text{slope}|/(2.303\,r)$, the same field ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For indicating that the potential $V$ (measured with the voltmeter/probe) and the distance $x$ from an electrode (measured with the ruler) are measured at several points between the electrodes. *Note: saying the ruler or voltmeter "calculates" a quantity does not earn this point.* |
| | A2 | For indicating a reasonable method of reducing experimental uncertainty, for example: many data points across the gap; points kept away from the ends of the electrodes; repeated readings along parallel lines that are averaged. |
| B | B1 | For indicating quantities that give a linear graph consistent with Part A, e.g. $V$ as a function of $x$. *Note: swapped axes, or $\Delta V$ between neighbouring points against their spacing, are also accepted.* |
| | B2 | For correctly relating $E$ to a feature of the graph, e.g. $E=|\text{slope}|$ of $V$ vs $x$ (or $1/|\text{slope}|$ for reversed axes). |
| C | C1 | For indicating quantities that yield a linear graph that can be used to determine $E$ at $r=3.0$ cm, e.g. $V$ as a function of $\ln r$ (or $\log r$). *Note: the variables may be on swapped axes.* |
| | C2 | For labeling both axes, including units where appropriate, with a linear scale. |
| | C3 | For correctly plotting the data points consistent with C(i). |
| | C4 | For drawing a straight line that approximates the trend of the plotted data. |
| D | D1 | For correctly relating the slope of the best-fit line to $E$, e.g. $E=\dfrac{|\text{slope}|}{r}$ with $r=0.030$ m (or $\dfrac{|\text{slope}|}{2.303\,r}$ for a $\log_{10}$ graph). |
| | D2 | For a value of $E$ within the range $110$ V/m to $130$ V/m (equivalently N/C). |
| | | **Total: 10 points** |

## Typical errors (items tagged CR are from Chief Reader notes in the Chief Reader reports)
- Saying the ruler "calculates" the distance or the voltmeter "calculates" the field; instruments **measure**, students **calculate** (CR 2025 Q3 A).
- Axes with no units or a unit-only label, or a scale built from the data points rather than equal increments (CR 2025 Q3 C).
- Plotting $V$ against $r$ and drawing a straight line through a clearly curved trend, or trying $1/r$, which is the shape of a point charge's potential, not a line charge's.
- Reading $E$ directly as the slope of $V$ vs $\ln r$, forgetting to divide by $r$ (and to convert cm to m).
- Using two data points instead of two points on the best-fit line for the slope.
- In Experiment 1, measuring $x$ along a slanted line rather than perpendicular to the electrodes, or measuring near the ends of the electrodes, where the field is not uniform.
