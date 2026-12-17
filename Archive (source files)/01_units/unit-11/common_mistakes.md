# Unit 11 common mistakes (wrong → right)

## Capacitors in circuits (the biggest point-losers)
1. **Open/short at the wrong time.** ✗ Uncharged capacitor at $t=0$ blocks current → ✓ it acts like a **wire** at $t=0$ (shorting anything in parallel with it) and like an **open switch** after a long time (CR 2008 Q2, 2017 Q2, 2021 Q1).
2. ✗ Steady state: capacitor voltage = battery emf → ✓ $\Delta V_C$ = voltage across the element(s) its branch is in parallel with, from a resistor divider (CR 2010 Q2).
3. ✗ "$\tau$ is the time to fully charge" → ✓ at $t=\tau$ it is only 63% charged (37% left when discharging). An exponential never reaches its asymptote; ~99% at $5\tau$ (CR 2017 Q2).
4. ✗ $\tau$ unchanged when the discharge path has different resistors → ✓ $\tau=R_{\text{eq}}C$ with the $R_{\text{eq}}$ of *that* path; bigger $R$ → slower (CR 2017 Q2, 2021 Q1).
5. ✗ No battery in the loop, so no current → ✓ a charged capacitor drives current as it discharges (CR 2017 Q2).
6. ✗ Current right after switching to discharge $=\mathcal E/R$ or 0 → ✓ $I_0=\Delta V_C(0)/R$; capacitor voltage can't jump (CR 2019 Set 2 Q1).
7. ✗ Charge on one plate = half the total → ✓ plates carry $+Q$ and $-Q$; "charge on the capacitor" means $Q$ (CR 2011 Q2).
8. ✗ Two capacitors sharing charge: each ends with the battery voltage, or charge lost → ✓ total $Q$ is conserved; final $\Delta V$ equal, so $Q$ splits in the ratio of $C$ ($Q_0/3$ and $2Q_0/3$ for $C$ and $2C$) (CR 2023 Q3).
9. ✗ Series capacitors: $C_{\text{eq}}=C_1+C_2$ (resistor rule) → ✓ series: $1/C_{\text{eq}}=\sum1/C_i$, same $Q$ on each; parallel adds.

## RC differential equation and graphs
10. ✗ Asked to "write the differential equation" → quote $q=C\mathcal E(1-e^{-t/RC})$ → ✓ start from the loop rule, write $\mathcal E-R\,dq/dt-q/C=0$, and **stop** (CR 2022 Set 1 Q2, 2023 Q3, 2024 Q2).
11. ✗ Discharge DE $\frac qC+IR=0$ combined with $I=-\frac{dq}{dt}$ (gives $\frac qC-R\frac{dq}{dt}=0$, a *growing* exponential) → ✓ keep the signs consistent: $\frac qC-IR=0$ with $I=-\frac{dq}{dt}$, giving $R\frac{dq}{dt}+\frac qC=0$. A sign slip loses the point (CR 2019 Set 2 Q1).
12. ✗ Charging $q(t)$ drawn concave up, current drawn as a straight line → ✓ $q$ rises concave **down** to a dashed asymptote $C\mathcal E$; $I$ decays from a labeled $\mathcal E/R$ (CR 2011 Q2, 2012 Q2, 2023 Q3).
13. ✗ Graph with no starting value or asymptote marked → ✓ label $I_0$, $Q_f$ (as value or expression) and draw the asymptote dashed (CR 2019 Set 2 Q1, 2023 Q3).
14. ✗ Linearize discharge with $1/V$ vs $t$ or $V^2$ vs $t$ → ✓ $\ln V$ vs $t$, slope $-1/RC$ (CR 2013 Q2).
15. ✗ Slope from two raw data points, or "slope = y-label/x-label" → ✓ slope of the best-fit line, from two marked points on it (CR 2013 Q2, 2014 Q1, 2022 Set 1 Q2).
16. ✗ Charging-circuit settings change the discharge curve → ✓ during discharge the battery is out of the loop; only that loop's $R$ and $C$ matter (CR 2022 Set 1 Q2).
17. ✗ Energy dissipated by integrating $I^2R$ when it isn't needed → ✓ $E_{\text{diss}}=U_i-U_f$ of the capacitors (CR 2023 Q3). Charging from a battery: half of $C\mathcal E^2$ is lost in $R$, for any $R$.
18. ✗ $U=CV^2$ (no ½), or $U$ depends only on $C$ → ✓ $U=\frac12C\Delta V^2=Q^2/2C$; decide whether $Q$ or $\Delta V$ is fixed (CR 2010 Q2, 2023 Q3).

## Loop and junction rules
19. **Loop-rule signs.** ✗ $+IR$ when walking with the current, or $+\mathcal E$ walking $+\to-$ → ✓ with the current: $-IR$; battery $-\to+$: $+\mathcal E$ (CR 2015 Q2).
20. ✗ The same $I$ in every resistor term of a multi-loop equation → ✓ one current per **branch**, linked by the junction rule (CR 2008 Q2).
21. ✗ Negative answer for a current → redo the problem → ✓ it just flows opposite to your arrow; keep the sign in later equations.
22. ✗ Simultaneous equations solved in one hidden step (or "by matrix") → ✓ show the substitution; most lost points here were algebra (CR 2019 Set 1 Q2).
23. ✗ Current is "used up" in a resistor → ✓ current in = current out; *energy* is transferred, not charge (CR 2015 Q2).
24. ✗ Battery voltage across every device → ✓ only elements directly across the battery get $\mathcal E$; mark equipotential nodes to see what's in parallel (CR 2021 Q1, 2009 Q3).

## Power, brightness, resistance
25. ✗ Brighter bulb = more current, period → ✓ brightness ∝ $P$: in series (same $I$) larger $R$ is brighter; in parallel (same $\Delta V$) smaller $R$ is brighter.
26. ✗ $P=I^2R$ using some other branch's current, or $\mathcal E^2/R$ when other resistors share the loop → ✓ use that element's own $I$ or $\Delta V$ (CR 2010 Q3).
27. ✗ Found $I$, then multiplied by the wrong $R$ for a voltage (or gave $\Delta V$ when $I$ was asked) → ✓ $\Delta V_k=I_kR_k$ for the same element; reread the question (CR 2008 Q2, 2019 Set 1 Q2).
28. ✗ Power vs energy confused → ✓ $P$ in W is a rate; energy $=\int P\,dt$ (CR 2015 Q3, 2017 Q2).
29. ✗ $R=\rho L/A$ with surface area or diameter → ✓ cross-sectional $A=\pi d^2/4$; from an $R$ vs $L$ graph, $\rho=\text{slope}\times A$ (CR 2025 Q3).
30. ✗ $I$ vs $\Delta V$ slope $=R$ → ✓ slope $=1/R$; check which variable is on which axis (CR 2014 Q1, 2015 Q2).
31. ✗ Non-uniform $\rho$: $R=\rho_{\text{max}}L/A$ → ✓ integrate $R=\int\rho\,dx/A$ (series slices).

## Batteries and meters
32. ✗ emf and current confused ("the battery supplies 9 V of current") → ✓ emf is energy per charge (V); the current depends on the whole circuit; don't write an emf where a current belongs, e.g. $BLv$ is an emf, $I=BLv/R$ (CR 2014, 2025).
33. ✗ Terminal voltage $=\mathcal E$ always → ✓ $\mathcal E-Ir$ while delivering current; equals $\mathcal E$ only when $I=0$ (CR 2015 Q2).
34. **Meter placement.** ✗ Voltmeter in series / ammeter in parallel → ✓ ammeter **in series** (ideal 0 Ω), voltmeter **in parallel** across the element (ideal ∞ Ω) (CR 2017 Q3, 2022 Set 1 & Set 2 Q2, 2024 Q2, 2025 Q3).
35. ✗ "Nonideal meter" ignored → ✓ real ammeter adds series $R$ (lowers $I$); real voltmeter draws current (lowers measured $\Delta V$). Say which way the reading shifts (CR 2022 Set 2 Q2).
36. ✗ Procedure that only describes analysis, or uses equipment not listed → ✓ say where each meter goes, what you vary, what you record, until steady state (CR 2024 Q2, 2025 Q3).
37. ✗ One-loop "RC" circuit drawn when it must charge *and* discharge → ✓ include a two-way switch (or second switch) that removes the battery for discharge (CR 2022 Set 1 & Set 2 Q2).
