# Unit 11 derivations (exam-expected only)

On the sheet: $I=dq/dt$, $I=\int\vec J\cdot d\vec A$, $\vec E=\rho\vec J$, $R=\rho\ell/A$, $I=\Delta V/R$, $P=I\Delta V$, series/parallel rules, $\tau=R_{\text{eq}}C_{\text{eq}}$. **Not** on the sheet: the loop/junction rules, the RC solutions $q(t)$, $I(t)$. All results checked with SymPy.

---
## u11-deriv-resistance: $R=\rho\ell/A$ from $\vec E=\rho\vec J$, and non-uniform cases
**Uniform wire** (length $\ell$, area $A$, $\Delta V$ across it):
1. Uniform field along the wire: $E=\Delta V/\ell$. Uniform current density: $J=I/A$.
2. $E=\rho J\Rightarrow\dfrac{\Delta V}{\ell}=\rho\dfrac{I}{A}\Rightarrow\Delta V=I\dfrac{\rho\ell}{A}$. Compare with $\Delta V=IR$: $\boxed{R=\dfrac{\rho\ell}{A}}$.
- Units: (Ω·m)(m)/m² = Ω ✓. Limit: $\ell\to0$ gives $R\to0$ (a wire) ✓.

**Resistivity varying along the length**, $\rho(x)$, uniform $A$ (the case CED 11.3 names):
1. Slice of thickness $dx$: $dR=\rho(x)\,dx/A$. Slices are in **series** (same $I$ through each), so resistances add.
2. $R=\dfrac1A\displaystyle\int_0^L\rho(x)\,dx$. For $\rho=\rho_0(1+x/L)$: $\boxed{R=\dfrac{3\rho_0L}{2A}}$.
- Limit: constant $\rho$ recovers $\rho L/A$ ✓. Graph tip: $R$ vs $L$ for a uniform wire is a line of slope $\rho/A$, so $\rho=\text{slope}\times A$ (CR 2025 Q3).

**Current density varying over the cross-section**, round wire radius $R$, $J(r)=J_0r/R$ along the axis:
1. Ring of radius $r$, width $dr$: $dA=2\pi r\,dr$, and $\vec J\parallel d\vec A$.
2. $I=\displaystyle\int_0^RJ_0\frac rR\,2\pi r\,dr\Rightarrow\boxed{I=\dfrac{2\pi J_0R^2}{3}}$.
- Units: (A/m²)(m²) = A ✓. Check: less than $J_0\pi R^2$ (the max density everywhere) ✓. The field at radius $r$ is $E=\rho J(r)$.

---
## u11-deriv-equivalent-resistance: series and parallel
- **Series:** same $I$; loop rule: $\Delta V=IR_1+IR_2+\dots=I\sum R_i\Rightarrow\boxed{R_{\text{eq}}=\sum R_i}$.
- **Parallel:** same $\Delta V$; junction rule: $I=\dfrac{\Delta V}{R_1}+\dfrac{\Delta V}{R_2}+\dots\Rightarrow\boxed{\dfrac1{R_{\text{eq}}}=\sum\dfrac1{R_i}}$. Two resistors: $R_{\text{eq}}=\dfrac{R_1R_2}{R_1+R_2}$.
- Limits: $N$ equal resistors in parallel → $R/N$ ✓; one parallel branch $\to0$ (short) → $R_{\text{eq}}\to0$ ✓.

## u11-deriv-capacitor-combinations (Topic 11.8)
- **Parallel:** same $\Delta V$; charges add: $Q=C_1\Delta V+C_2\Delta V\Rightarrow\boxed{C_{\text{eq}}=\sum C_i}$.
- **Series:** the inner plates are an isolated conductor (net charge 0), so every capacitor holds the **same** $Q$. Voltages add: $\Delta V=\dfrac Q{C_1}+\dfrac Q{C_2}\Rightarrow\boxed{\dfrac1{C_{\text{eq}}}=\sum\dfrac1{C_i}}$.
- Limit: series pair with $C_2\to\infty$ gives $C_{\text{eq}}\to C_1$ (a huge capacitor acts like a wire) ✓. Check: series $C_{\text{eq}}$ is below the smallest $C_i$.

---
## u11-deriv-terminal-voltage: battery with internal resistance
Real battery = ideal $\mathcal E$ in series with $r$, driving external $R$.
1. Loop rule (with the current): $\mathcal E-Ir-IR=0\Rightarrow I=\dfrac{\mathcal E}{R+r}$.
2. Terminal voltage = emf minus the drop inside: $\boxed{\Delta V_{\text{term}}=\mathcal E-Ir=\dfrac{\mathcal ER}{R+r}}$.
- Limits: $R\to\infty$ (open, or ideal voltmeter only): $\Delta V_{\text{term}}\to\mathcal E$ ✓. $R\to0$ (short): $I\to\mathcal E/r$, $\Delta V_{\text{term}}\to0$ ✓.
- Linearize for data (CR 2015 Q2): $\dfrac1{\Delta V_{\text{term}}}=\dfrac1{\mathcal E}+\dfrac r{\mathcal E}\cdot\dfrac1R$. Plot $1/\Delta V$ vs $1/R$: intercept $1/\mathcal E$, slope $r/\mathcal E$. Or $\Delta V$ vs $I$: slope $-r$, intercept $\mathcal E$.

---
## u11-deriv-two-loop: Kirchhoff setup for a two-loop circuit
![Two-loop circuit: E1 = 12 V and R1 = 2 Ω on the left, R3 = 6 Ω in the middle from node P to node Q, R2 = 3 Ω and E2 = 6 V on the right; both batteries have + terminal at the top; I1 and I2 drawn toward P, I3 down through R3; loop 1 traversed clockwise, loop 2 counterclockwise](figures/u11-deriv-two-loop.svg)

Recipe a reader rewards: (1) label a current in every branch with an arrow; (2) junction rule at one node; (3) one loop equation per independent loop, with signs stated; (4) solve; (5) interpret signs.
1. **Junction P:** $I_1+I_2=I_3$.
2. **Loop 1** (clockwise from Q, up through $\mathcal E_1$, across $R_1$, down $R_3$): $+\mathcal E_1-I_1R_1-I_3R_3=0\Rightarrow12-2I_1-6I_3=0$.
3. **Loop 2** (counterclockwise from Q, up through $\mathcal E_2$, across $R_2$ toward P, down $R_3$): $+\mathcal E_2-I_2R_2-I_3R_3=0\Rightarrow6-3I_2-6I_3=0$.
4. Substitute $I_3=I_1+I_2$ and solve the pair (or use node potential $V_P$: $\frac{12-V_P}2+\frac{6-V_P}3=\frac{V_P}6\Rightarrow V_P=8$ V):
$$\boxed{I_1=2\text{ A},\quad I_2=-\tfrac23\text{ A},\quad I_3=\tfrac43\text{ A}}$$
5. $I_2<0$: current actually flows **into** the $+$ terminal of $\mathcal E_2$ (that battery is being charged). Keep the sign; don't redo the algebra.
- Checks: junction $2-\tfrac23=\tfrac43$ ✓; outer loop $12-2(2)+3(-\tfrac23)-6=0$ ✓. Limit $\mathcal E_2\to0$: $V_P=6$ V, $I_1=3$ A $=12/(2+3\parallel6)$, the series-parallel answer ✓.
- Scope: the CED 11.5 boundary says "Circuits with batteries of different potential differences connected in parallel will not be assessed." This circuit (each battery with its own series resistor) arguably falls under that, so treat it as Kirchhoff practice that may not appear on the current exam. (2019 Set 1 Q2 was this type; CR: most wrote correct equations but lost points on the algebra, so show the substitution step.)

---
## u11-deriv-rc-charging: charging from the differential equation
![RC circuit: battery emf E, two-way switch S (a = charging, b = discharging with battery removed), resistor R carrying I, capacitor C with +q on the top plate](figures/u11-deriv-rc-circuit.svg)

Switch to a at $t=0$, capacitor uncharged. Current $I=+dq/dt$ (charge piling onto the $+$ plate).
1. Loop rule: $\boxed{\mathcal E-R\dfrac{dq}{dt}-\dfrac qC=0}$ ← if asked to "write the differential equation", **stop here** (CR 2023 Q3, 2024 Q2).
2. Separate: $\dfrac{dq}{C\mathcal E-q}=\dfrac{dt}{RC}$. Integrate $0\to q$, $0\to t$: $-\ln\dfrac{C\mathcal E-q}{C\mathcal E}=\dfrac t{RC}$.
$$\boxed{q(t)=C\mathcal E\left(1-e^{-t/RC}\right)},\quad\boxed{I(t)=\frac{dq}{dt}=\frac{\mathcal E}Re^{-t/RC}},\quad\boxed{\Delta V_C(t)=\mathcal E\left(1-e^{-t/RC}\right)}$$
- $t=0$: $q=0$, $I=\mathcal E/R$ (capacitor = wire). $t\to\infty$: $I\to0$, $q\to C\mathcal E$ (capacitor = open) ✓.
- $\tau=RC$: units Ω·F = (V/A)(C/V) = C/A = s ✓. At $t=\tau$, $q=0.63\,C\mathcal E$; at $5\tau$, 99.3%. Never exactly full.
- Check by substitution: $R\cdot\frac{\mathcal E}Re^{-t/\tau}+\mathcal E(1-e^{-t/\tau})=\mathcal E$ ✓.

## u11-deriv-rc-discharging: discharging
Switch to b at $t=0$, $q(0)=Q_0=C\Delta V_0$. Now the capacitor drives the current, so $I=-dq/dt$ (charge leaving the plates).
1. Loop rule: $\dfrac qC-IR=0\Rightarrow\boxed{R\dfrac{dq}{dt}+\dfrac qC=0}$. (Sign errors here are the most common loss, CR 2019 Set 2 Q1.)
2. $\dfrac{dq}q=-\dfrac{dt}{RC}\Rightarrow\boxed{q(t)=Q_0e^{-t/RC}},\ \boxed{I(t)=\dfrac{\Delta V_0}Re^{-t/RC}},\ \boxed{\Delta V_C=\Delta V_0e^{-t/RC}}$.
- $t=0$: $I=\Delta V_0/R$ (use the capacitor's voltage, not the battery's). $t\to\infty$: all zero ✓. At $t=\tau$: 37% left. Half-life $t_{1/2}=\tau\ln2\approx0.69\tau$.
- Linearize (CR 2013 Q2, 2022 Set 1 & Set 2 Q2): $\ln\Delta V_C=\ln\Delta V_0-\dfrac1{RC}t$. Plot $\ln\Delta V_C$ vs $t$: straight line, slope $-1/RC$.
- Several resistors/capacitors: replace by $R_{\text{eq}}$ (what the capacitor "sees" with ideal batteries replaced by wires) and $C_{\text{eq}}$.

## u11-deriv-rc-energy: energy delivered vs stored (charging)
1. Battery work: every bit of charge is pushed through $\mathcal E$: $W_{\text{batt}}=\int\mathcal EI\,dt=\mathcal EQ_f=C\mathcal E^2$.
2. Stored at the end: $U_C=\tfrac12Q\Delta V=\tfrac12C\mathcal E^2$.
3. Dissipated in $R$: $\displaystyle\int_0^\infty I^2R\,dt=\frac{\mathcal E^2}R\int_0^\infty e^{-2t/RC}dt=\frac{\mathcal E^2}R\cdot\frac{RC}2=\tfrac12C\mathcal E^2$.
$$\boxed{W_{\text{batt}}=C\mathcal E^2=\underbrace{\tfrac12C\mathcal E^2}_{\text{stored}}+\underbrace{\tfrac12C\mathcal E^2}_{\text{heat in }R}}$$
- Half is lost **whatever $R$ is** (smaller $R$: bigger current, shorter time; the product doesn't change). Limit check: energy balance holds for any $R$ ✓.
- Discharge: all of $\tfrac12C\Delta V_0^2$ ends up as heat in the resistors. Use $U_i-U_f$, not an integral of power (CR 2023 Q3).
