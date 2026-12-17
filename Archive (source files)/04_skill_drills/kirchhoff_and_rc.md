# Drill: Kirchhoff's rules and RC circuits

**Skill tags:** **kirchhoff**, rc-circuit, differential-equation · **CED:** 11.5, 11.6, 11.7, 11.8 · **Time:** ~25 min · Answers: [answer_keys/kirchhoff_and_rc_answers.md](answer_keys/kirchhoff_and_rc_answers.md)

**What this drill trains:** writing loop and junction equations with a fixed direction of travel, then using them for RC circuits.
An uncharged capacitor acts as a wire at $t=0$; after a long time it acts as an open circuit. $\tau = R_{eq}C$, where $R_{eq}$ is the resistance the *capacitor* sees with the battery replaced by a wire.

Batteries, wires and meters are ideal unless stated.

![Figure A: 12 V battery, R1 = 2.0 ohm in series, then R2 = 6.0 ohm and R3 = 3.0 ohm in parallel, with currents I1, I2, I3 marked. Figure B: 12 V battery, open switch S, R1 = 4.0 ohm to node a; between a and b, R2 = 8.0 ohm in one branch and R3 = 4.0 ohm in series with C = 50 uF in the other](figures/kirchhoff_and_rc_circuits.svg)

---

**1.** A battery of emf $9.0$ V and internal resistance $0.50\ \Omega$ is connected to a $4.0\ \Omega$ resistor. Go once around the loop in the direction of the current. List each potential change with its sign and show that they add to zero. Find the current and the potential difference across the battery's terminals.

**2.** (Figure A) Write one junction equation and two loop equations in terms of $I_1$, $I_2$ and $I_3$, using the directions shown. Solve them for all three currents.

**3.** An uncharged $20\ \mu$F capacitor, a $50\ \text{k}\Omega$ resistor, a $12$ V battery and a switch are in series. The switch is closed at $t=0$.
(a) Use the loop rule to write the differential equation for the charge $q(t)$. Do not solve it.
(b) Find $\tau$, the current at $t=0$, and the final charge.
(c) Find the charge at $t=\tau$ and the time at which the charge reaches half its final value.

**4.** The capacitor in Problem 3 is fully charged. It is then disconnected from the battery and the $50\ \text{k}\Omega$ resistor, and connected across a $20\ \text{k}\Omega$ resistor alone.
(a) Find the time constant of the discharge and the current at the start of the discharge.
(b) How long does it take for the capacitor voltage to fall to $3.0$ V?
(c) How much energy is dissipated in the $20\ \text{k}\Omega$ resistor during the whole discharge?

**5.** A $40\ \mu$F capacitor discharges through an unknown resistor $R$. A student plots $\ln(V_C/1\ \text{V})$ against $t$ and gets a straight line with slope $-2.5\ \text{s}^{-1}$ and vertical intercept $2.20$.
(a) Find $R$ and the initial capacitor voltage.
(b) The resistor is replaced by one of resistance $2R$. What are the new slope and intercept?

**6.** (Figure B) The capacitor is uncharged and $S$ is closed at $t=0$.
(a) Find the current in each resistor immediately after $S$ is closed.
(b) Find the current in each resistor, the voltage across $C$ and the charge on $C$ a long time later.

**7.** (Figure B, continued)
(a) Find the time constant for the charging in Problem 6. (Hint: remove the battery, replace it with a wire, and find the resistance seen from the capacitor's terminals.)
(b) After $S$ has stayed closed long enough for the currents to settle, it is opened. Find the new time constant and the current in $R_2$ just after $S$ is opened.
(c) In which resistor does the current reverse direction when $S$ is opened? Explain.

**8.** (Figure B, harder) Let $q$ be the charge on $C$ and let $I_1$, $I_2$, $I_3$ be the currents in $R_1$, $R_2$ and $R_3$ during charging.
(a) Write the junction equation and two loop equations. Eliminate $I_1$ and $I_2$ to get a differential equation for $q$ alone.
(b) Show that it has the form $R_{eq}\,\dfrac{dq}{dt} + \dfrac{q}{C} = V_0$, and find $R_{eq}$ and $V_0$. Compare them with Problems 6(b) and 7(a).
(c) Find $I_1(t)$ and check it at $t=0$ and $t\to\infty$.
