# u13-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

## Worked solution

**A(i).** Theory: while the coil's leading side is inside the gap and the trailing side is still outside, the area of the coil inside the field grows at rate $wv$. Each turn has emf $Bwv$, so $|\mathcal E|=NBwv$. The emf is proportional to the speed, with slope $NBw$.

Procedure:
1. Measure the coil's inner width $w$ with the meterstick (or use the given value) and note $N$.
2. Push the cart so that it rolls freely into the gap. Using the motion sensor, record the cart's speed $v$ during the short interval in which the leading side has entered the gap but the trailing side has not.
3. In the same interval, read the emf from the voltage sensor's graph. (It is a nearly flat plateau while the leading side is in the field and the trailing side is outside.)
4. Repeat for at least five different entry speeds.

**A(ii).** Any one of:
- Use the average emf and average speed over the plateau interval, rather than single readings.
- Repeat each speed several times and average.
- Push the cart, then let it coast before it reaches the gap, so the speed is nearly constant while the emf is recorded.
- Check that the emf is zero with the cart at rest in the gap (no offset), or zero the voltage sensor first.

**B(i).** Vertical axis: $|\mathcal E|$. Horizontal axis: $v$.

**B(ii).** The slope of the line is $NBw$, so $B=\dfrac{\text{slope}}{Nw}$.

**C(i).** The flux through each turn of the search coil is $\Phi=\mu_0nI\,\pi r_2^2$, so
$$|\mathcal E|=N_2\left|\frac{d\Phi}{dt}\right|=\mu_0nN_2\pi r_2^2\frac{dI}{dt}.$$
Graph **$|\mathcal E|$ (mV) on the vertical axis against $dI/dt$ (A/s) on the horizontal axis**. The slope is $\mu_0nN_2\pi r_2^2$.

**C(ii)–(iii).**

![Solution graph: emf in millivolts against dI/dt in A/s; six points close to a straight line with a small positive intercept (about 0.08 mV); points read from the line marked at (20, 2.12) and (160, 16.43)](figures/u13-wp-10_graph_solution.svg)

**D.** Slope from two points on the line (not data points), $(20\ \text{A/s},\ 2.12\ \text{mV})$ and $(160\ \text{A/s},\ 16.43\ \text{mV})$:
$$\text{slope}=\frac{(16.43-2.12)\times10^{-3}\ \text{V}}{(160-20)\ \text{A/s}}=1.02\times10^{-4}\ \text{V·s/A}$$
$$N_2=\frac{\text{slope}}{\mu_0n\pi r_2^2}=\frac{1.02\times10^{-4}}{(4\pi\times10^{-7})(1500)\pi(0.0120)^2}\ \Rightarrow\ \boxed{N_2\approx120\ \text{turns}}$$
The small positive intercept is a constant offset in the measurement; it does not affect the slope.

**Units check.** $\mu_0n\pi r_2^2$ has units (T·m/A)(1/m)(m²) $=$ T·m²/A $=$ V·s/A, the same as the slope, so $N_2$ is a pure number ✓.
**Limiting case.** $dI/dt\to0$ (steady current): no emf; the line passes close to the origin ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For a procedure in which the entry speed is varied and, for each trial, the speed (from the motion sensor) and the emf (from the voltage sensor) are recorded during the interval when only the leading side is in the field. |
| | A2 | For a reasonable way to reduce uncertainty (e.g., averaging over the plateau, repeated trials, coasting at constant speed through the edge, zeroing the sensor). |
| B | B1 | For indicating quantities that give a linear graph, consistent with Part A (e.g., $|\mathcal E|$ vs. $v$). |
| | B2 | For correctly relating a feature of the graph to $B$, consistent with B1 (e.g., $B=\text{slope}/Nw$). |
| C | C1 | For axes labeled with quantities that give a linear graph from which $N_2$ can be found (e.g., $|\mathcal E|$ vs. $dI/dt$), with units. |
| | C2 | For linear numerical scales that use at least half of the grid in each direction. |
| | C3 | For correctly plotting all six data points, consistent with the scales. |
| | C4 | For a single straight line that follows the trend of the data, with points on both sides of it. |
| D | D1 | For relating the slope of the line to $N_2$, e.g. $N_2=\text{slope}/(\mu_0n\pi r_2^2)$, using points on the line. |
| | D2 | For a value of $N_2$ between 110 and 130. |
| | | **Total: 10 points** |

## Common mistakes (from Chief Reader commentary)
- Describing a meter as "calculating" a quantity, or using the wrong instrument for a measurement; the meterstick measures $w$, the sensors measure $v$ and $\mathcal E$ (CR 2025 Q3).
- Changing more than one variable at a time in the procedure (CR 2025 Q3).
- Axis labels without units, or scales that are not in equal increments (CR 2025 Q3).
- Reading the slope from data points instead of from the best-fit line (CR 2011 Q3).

## Typical errors
- Using the emf while the whole coil is inside the gap. The flux is then constant and the emf is zero.
- Using the solenoid's total number of turns instead of $n$ (turns per meter) in $B=\mu_0nI$.
- Using the circumference $2\pi r_2$ instead of the area $\pi r_2^2$, or forgetting to convert cm to m and mV to V.
- Forcing the line through the origin when the data show a small offset.
