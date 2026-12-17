# u12-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

## Worked solution

**A(i).** Theory: inside a long solenoid, away from the ends, Ampère's law gives $B=\mu_0nI$. So $B$ is proportional to $I$, and the slope of $B$ versus $I$ is $\mu_0n$.

Procedure:
1. Connect the solenoid, ammeter and power supply in series. With the current off, zero the field sensor.
2. Slide the probe along the axis to the middle of the solenoid (measure the insertion depth with the meterstick) and orient the rod along the axis. Keep the probe at this position for every trial.
3. Set the current to about 0.5 A, read $I$ on the ammeter and $B$ on the sensor.
4. Repeat for at least five different currents, up to about 3 A.

**A(ii).** Any one of:
- Repeat each reading with the current reversed and average the magnitudes. This removes any steady background field (for example, Earth's field along the axis).
- Repeat each current setting several times and average.
- Take readings at several points near the middle to confirm the field is uniform there, then keep the probe in that region.
- Switch the current off between readings so the solenoid does not heat up (its resistance rises, so the current drifts).

**B(i).** Vertical axis: $B$. Horizontal axis: $I$.

**B(ii).** The line's slope equals $\mu_0n$, so $n=\dfrac{\text{slope}}{\mu_0}$. (Use the slope, not one data pair; a nonzero intercept from a residual background field does not change the slope.)

**C(i).** $B=\dfrac{\mu_0I}{2\pi}\cdot\dfrac1r$, so graph **$B$ (vertical) against $1/r$ (horizontal)**. The slope is $\mu_0I/2\pi$.

**C(ii)–(iii).** Calculated values:

| $1/r$ (m$^{-1}$) | 66.7 | 50.0 | 33.3 | 25.0 | 16.7 | 12.5 |
|---|---|---|---|---|---|---|
| $B$ ($\mu$T) | 81.6 | 60.9 | 40.3 | 31.0 | 21.1 | 15.6 |

![Solution graph: B in microtesla against 1/r in inverse meters; six points fall close to a straight line with a small positive intercept of about 0.5 microtesla; two points read from the line are marked at (10, 12.6) and (70, 85.3)](figures/u12-wp-10_graph_solution.svg)

**D.** Slope from two points on the line (not data points), $(10\ \text{m}^{-1},\ 12.6\ \mu\text{T})$ and $(70\ \text{m}^{-1},\ 85.3\ \mu\text{T})$:
$$\text{slope}=\frac{(85.3-12.6)\times10^{-6}\ \text{T}}{(70-10)\ \text{m}^{-1}}=1.21\times10^{-6}\ \text{T}\cdot\text{m}$$
$$\text{slope}=\frac{\mu_0I}{2\pi}\ \Rightarrow\ \mu_0=\frac{2\pi(\text{slope})}{I}=\frac{2\pi(1.21\times10^{-6})}{6.00}\ \Rightarrow\ \boxed{\mu_0\approx1.27\times10^{-6}\ \text{T}\cdot\text{m/A}}$$
This is within about 1% of the accepted $1.26\times10^{-6}$ T·m/A. The small positive intercept (about $0.5\ \mu$T) most likely comes from a small stray or background field (for example Earth's field or nearby equipment) that changed after the sensor was zeroed, or from a small systematic error such as zero drift; it does not affect the slope.

**Units check.** $\dfrac{\text{T}\cdot\text{m}}{\text{A}}$ ✓ (same as $\mu_0$).
**Limiting case.** As $1/r\to0$ (far from the wire) the line should go to $B\approx0$; the fitted intercept is small compared with the data ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For a procedure in which the current in the solenoid is varied (measured with the ammeter) and the field is measured with the sensor at a fixed position inside the solenoid, away from its ends, for several different currents. |
| | A2 | For a reasonable method of reducing uncertainty (e.g., reversing the current and averaging, repeated trials, zeroing the sensor, checking the probe is in the uniform region). |
| B | B1 | For indicating quantities that give a linear graph, consistent with Part A (e.g., $B$ vs. $I$). |
| | B2 | For correctly relating a feature of the graph to $n$, consistent with B1 (e.g., $n=\text{slope}/\mu_0$). |
| C | C1 | For indicating quantities that give a linear graph from which $\mu_0$ can be found (e.g., $B$ vs. $1/r$, or $1/B$ vs. $r$). |
| | C2 | For labeling both axes with quantities and units, with linear scales that use most of the grid. |
| | C3 | For correctly plotting the data points, consistent with C1. |
| | C4 | For a straight best-fit line that follows the trend of the plotted data, with points on both sides. |
| D | D1 | For connecting the line's slope to $\mu_0$ correctly (e.g., $\mu_0=2\pi\cdot\text{slope}/I$). |
| | D2 | For a value of $\mu_0$ between $1.15\times10^{-6}$ and $1.35\times10^{-6}$ T·m/A, with units. |
| | | **Total: 10 points** |

## Common mistakes (from Chief Reader commentary)
- Computing the slope from data points that are not on the best-fit line (CR 2011 Q3, where $\mu_0$ was found from a graph).
- Not connecting the given $B(r)$ relation to the line on the graph (CR 2011 Q3).
- Drawing a best-fit line that does not follow the trend of the data (CR 2019 Set 1 Q3); a nonzero intercept signals an extra field (Earth's) and does not change the slope.
- Units and prefixes: forgetting to convert $\mu$T to T and cm to m (CR 2011 recurring issues; 2011 Q2 "milli" errors).

## Typical errors
- Graphing $B$ against $r$ and drawing a straight line through a curve.
- In Part A, varying the probe position instead of the current, or not keeping the probe at a fixed point.
- Using $B=\mu_0NI$ (total turns) instead of $B=\mu_0nI$.
