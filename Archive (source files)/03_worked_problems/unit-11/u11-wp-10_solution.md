# u11-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

## Worked solution

**Physics.** During discharge through $R$, the loop rule gives $\dfrac{q}{C}+R\dfrac{dq}{dt}=0$, so $\Delta V_C=\Delta V_0e^{-t/RC}$. The time for $\Delta V_C$ to fall to half its starting value is
$$t_{1/2}=RC\ln2,$$
which is proportional to $R$. That gives a straight line with the equipment in Experiment 1 (a stopwatch can time tens of seconds well: with $C_1\approx500\ \mu$F and $R=10$–$50$ kΩ, $t_{1/2}\approx3.5$–$17$ s).

**A(i).** Put S in position 1 long enough for the capacitor to charge fully (the voltmeter reading stops changing at the battery's voltage, $\Delta V_0$). Install the 10 kΩ resistor. Switch S to position 2 and start the stopwatch at the same moment; stop it when the voltmeter reads $\Delta V_0/2$. Record $R$ and this half-time $t_{1/2}$. Recharge and repeat with each of the other four resistors, so $R$ is the only thing changed. (Measured: $t_{1/2}$ with the stopwatch, $\Delta V$ with the voltmeter; $R$ values are known.)

*Acceptable alternatives:* time for $\Delta V_C$ to fall to $0.37\Delta V_0$ (one time constant); or, for one resistor, record $\Delta V_C$ at many times and plot $\ln\Delta V_C$ vs $t$.

**A(ii).** Repeat the timing several times for each resistor and average (reaction time is the largest error); or use many resistor values; or let the capacitor charge fully before each trial and start from the same $\Delta V_0$.

**B(i).** Vertical: $t_{1/2}$ (s). Horizontal: $R$ (Ω).

**B(ii).** The line should pass through the origin with slope $C_1\ln2$, so $C_1=\dfrac{\text{slope}}{\ln 2}$. (For the time to reach $0.37\Delta V_0$, slope $=C_1$.)

**C(i).** Vertical: $\ln(\Delta V_C/1\ \text{V})$. Horizontal: $t$ (s). From $\Delta V_C=\Delta V_0e^{-t/RC_2}$:
$$\ln\Delta V_C=\ln\Delta V_0-\frac{1}{RC_2}\,t\quad\Rightarrow\quad\text{slope}=-\frac{1}{RC_2}$$

**C(ii)–(iii).** Calculated values:

| $t$ (s) | 2.0 | 4.0 | 6.0 | 8.0 | 10.0 |
|---|---|---|---|---|---|
| $\ln(\Delta V_C/1\ \text{V})$ | 1.77 | 1.36 | 0.91 | 0.51 | 0.06 |

![Graph of ln(Delta V_C / 1 V) versus t (s): five points lying close to a straight line with negative slope; best-fit line with intercept about 2.20; two points read from the line marked at (1.0 s, 1.99) and (9.0 s, 0.28)](figures/u11-wp-10_graph_solution.svg)

**D.** Slope, read from two well-separated points that lie on the drawn line itself:
$$\text{slope}=\frac{0.28-1.99}{9.0\ \text{s}-1.0\ \text{s}}=-0.214\ \text{s}^{-1}$$
$$\text{slope}=-\frac{1}{RC_2}\ \Rightarrow\ C_2=\frac{-1}{R\,(\text{slope})}=\frac{1}{(47.0\times10^3\ \Omega)(0.214\ \text{s}^{-1})}\ \Rightarrow\ \boxed{C_2\approx1.0\times10^{-4}\ \text{F}=100\ \mu\text{F}}$$
(A least-squares fit gives slope $-0.213\ \text{s}^{-1}$ and $C_2=99.8\ \mu$F; the intercept $2.20$ means $\Delta V_0=e^{2.20}\approx9.0$ V, a 9 V source, as expected.)

**Units check.** $\Omega\cdot\text{s}^{-1}$ in the denominator: $1/(\Omega/\text{s})=\text{s}/\Omega=\text{F}$ ✓.
**Sanity / limiting case.** $\tau=RC_2\approx4.7$ s; the voltage should drop by $e^{-2/4.7}=0.65$ every 2 s: $5.85\to3.88$ is a factor 0.66 ✓. In Experiment 1, $R\to0$ must give $t_{1/2}\to0$, so that line should pass close to the origin ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For a procedure that charges and then discharges the capacitor through resistors of different known resistance, measuring the time for $\Delta V_C$ to reach a chosen fraction of its starting value (or $\Delta V_C$ at measured times), with the instrument named for each measurement. *Scoring note: a response that varies more than one quantity at once, or says that a meter "calculates" a quantity, does not earn this point.* |
| | A2 | For a reasonable way of reducing experimental uncertainty, for example: repeating and averaging the timing for each resistor; using many resistor values; fully recharging to the same starting voltage before each trial. |
| B | B1 | For quantities that give a straight line and are consistent with Part A (e.g. $t_{1/2}$ vs $R$; $\ln\Delta V_C$ vs $t$ for one resistor). *Scoring note: reversed axes or any other equivalent straight-line graph is acceptable. B1 does not depend on A1.* |
| | B2 | For correctly relating $C_1$ to a feature of that graph (e.g. slope $=C_1\ln2$; slope $=-1/(RC_1)$). |
| C | C1 | For quantities that give a linear graph from which $C_2$ can be found, e.g. $\ln\Delta V_C$ vs $t$. *Scoring note: reversed axes, or $\log_{10}\Delta V_C$ vs $t$, also earn this point.* |
| | C2 | For labeling both axes, including units where appropriate, with a linear scale. |
| | C3 | For correctly plotting the data points consistent with C(i). |
| | C4 | For drawing a straight line that follows the trend of the plotted data (not joining the dots, not forced through only the end points). |
| D | D1 | For an equation linking the best-fit slope to $C_2$ (e.g. slope $=-\dfrac{1}{RC_2}$; with $\log_{10}$, slope $=-\dfrac{0.434}{RC_2}$). |
| | D2 | For a value of $C_2$ between $93\ \mu$F and $107\ \mu$F. |
| | | **Total: 10 points** |

## Common mistakes (drawn from Chief Reader commentary)
- Drawing a circuit that charges but cannot discharge (everything in one loop). The 2022 report (Set 1, Q2) found fewer than half drew a circuit that could do both; the 2022 Set 2 report (Q2) found the same.
- Voltmeter in series instead of across the capacitor (2022 Set 1, Q2; 2025 Q3).
- Substituting single data points instead of using the slope of the best-fit line, and not linking the slope to $RC$ (2022 Set 1, Q2). The 2024 Set 1 report (RL lab, Q2) also noted students using "the slope of the exponential" instead of linearizing.
- Saying an instrument "calculates" a quantity, or changing two variables in the same series (2025 Q3).
- Axis labels without units (2025 Q3).

## Typical errors
- Plotting $\Delta V_C$ against $t$ and drawing a straight line through a curve.
- Forgetting to convert kΩ to Ω, or reporting a negative capacitance from the negative slope.
- Taking the logarithm of a quantity with units without dividing by 1 V (accepted, but write the label carefully).
