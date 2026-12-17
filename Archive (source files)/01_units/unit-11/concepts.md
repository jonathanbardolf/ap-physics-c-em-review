# Unit 11: Electric Circuits (concepts)

Quick reference. Full derivations: `derivations.md`. Traps: `common_mistakes.md`. Unless stated, batteries, wires and meters are ideal and current is conventional (direction $+$ charge would move).

## 11.1 Electric Current
**Focus question:** What is current, and what is actually moving?
- $I=dq/dt$ (A = C/s): charge per time through a cross-section. In a wire, carriers drift slowly: $I=nqv_dA$; current density $\vec J=nq\vec v_d$ (A/m², a vector).
- A potential difference makes a field inside the conductor, $\vec E=\rho\vec J$ (resistivity $\rho$); that field drives the drift.
- Non-uniform $J$: $I=\int\vec J\cdot d\vec A$; for a round wire with $J(r)$ use $dA=2\pi r\,dr$.
- Current has a direction but is a **scalar** (no components). In metals electrons move opposite to $I$. $I=0$ means zero *net* drift, not motionless carriers.

**Example A: Copper wire, $A=1.0$ mm², $I=2.0$ A, $n=8.5\times10^{28}$ m⁻³; drift speed.** Why a bulb lights instantly anyway: the field is set up along the whole wire at nearly light speed; every carrier starts drifting at once.
$$v_d=\frac{I}{neA}=\frac{2.0}{(8.5\times10^{28})(1.6\times10^{-19})(1.0\times10^{-6})}\quad\Rightarrow\quad\boxed{v_d\approx1.5\times10^{-4}\ \text{m/s}}$$

## 11.2 Simple Circuits
**Focus question:** When does charge flow, and how do you read a schematic?
- Charge flows only around a **closed** loop. Open switch or gap → no current in that loop. A **short** is a zero-resistance path: no potential difference across it, so anything in parallel with it gets no current.
- One element can belong to several loops. The arrangement (what connects to what), not the drawing's shape, sets the behaviour. A diagonal arrow through a symbol = variable element.

**Example A: Wire connected across bulb B in a series string of bulbs A and B.** The wire and B share the same two nodes, so $\Delta V_B=I_{\text{wire}}\cdot0=0$.
$$\boxed{\text{B goes out; A gets brighter (less total resistance, more current)}}$$

## 11.3 Resistance, Resistivity, and Ohm's Law
**Focus question:** What sets an object's resistance?
- $R=\dfrac{\rho\ell}{A}$: longer → more $R$; thicker → less. $\rho$ (Ω·m) is a material property; it usually rises with temperature in conductors.
- $\rho$ varying along the length (uniform $A$): slices are in series, so $R=\displaystyle\int\frac{\rho(\ell)\,d\ell}{A}$.
- Ohm's law $I=\Delta V/R$. Ohmic = constant $R$, so $I$ vs $\Delta V$ is a straight line through the origin with **slope $1/R$**. Resistors turn electrical energy into thermal energy.

**Example A: Bar, length $L$, area $A$, $\rho(x)=\rho_0(1+x/L)$.** Each slice $dx$ has $dR=\rho\,dx/A$; the slices carry the same current, so add them.
$$R=\int_0^L\frac{\rho_0(1+x/L)}{A}dx\quad\Rightarrow\quad\boxed{R=\dfrac{3\rho_0L}{2A}}\qquad(\text{the average }\rho\text{ is }1.5\rho_0)$$

## 11.4 Electric Power
**Focus question:** How fast does an element transfer energy, and which bulb is brightest?
- $P=I\Delta V$ for any element; for a resistor $P=I^2R=\Delta V^2/R$. Battery supplies $P=\mathcal E I$.
- **Brightness tracks power**, not current alone. Same $I$ (series): bigger $R$ is brighter. Same $\Delta V$ (parallel): smaller $R$ is brighter.

**Example A: Identical bulbs: A in series with the parallel pair B, C.** B and C each carry half of A's current.
$$\frac{P_A}{P_B}=\frac{I^2R}{(I/2)^2R}\quad\Rightarrow\quad\boxed{P_A=4P_B}$$
Unscrew C: $R_{\text{tot}}$ goes $1.5R\to2R$, so A dims ($I_A\times\frac34$) but B brightens ($I_B\times\frac32$).

## 11.5 Compound Direct Current Circuits
**Focus question:** How do you collapse a network, and what do real batteries and meters change?
- Series (same $I$): $R_{\text{eq}}=\sum R_i$. Parallel (same $\Delta V$): $1/R_{\text{eq}}=\sum1/R_i$; adding a parallel path always **lowers** $R_{\text{eq}}$.
- Real battery = ideal emf $\mathcal E$ in series with internal $r$: $\Delta V_{\text{terminal}}=\mathcal E-Ir$. $\mathcal E$ is the terminal voltage only when $I=0$. Wire resistance may be ignored only if other resistors are present.
- Ammeter: **in series**, ideal $R=0$. Voltmeter: **in parallel** (across the element), ideal $R=\infty$. Real meters change the circuit they measure.

![Battery with internal resistance r (dashed box) driving R; ammeter in series, voltmeter in parallel with R](figures/u11-notes_meters.svg)

**Example A: $\mathcal E=9.0$ V, $r=0.50$ Ω, $R=4.0$ Ω.** Same current through $r$ and $R$ (series).
$$I=\frac{\mathcal E}{R+r}=2.0\ \text{A},\quad \Delta V_{\text{term}}=\mathcal E-Ir\quad\Rightarrow\quad\boxed{\Delta V_{\text{term}}=8.0\ \text{V}}$$

## 11.6 Kirchhoff's Loop Rule
**Focus question:** How does energy conservation constrain a loop?
- $\sum\Delta V=0$ around any closed loop (energy conservation: $\Delta U_E=q\Delta V$, a charge returns to its starting potential).
- Signs, walking **with** your chosen current: resistor $-IR$; battery $-\to+$ terminal $+\mathcal E$; capacitor $+$ plate $\to-$ plate $-q/C$. Walking against the current flips the resistor sign.
- A graph of $V$ vs position around a loop: jumps up at the battery, steps down across each resistor, flat along wires.

## 11.7 Kirchhoff's Junction Rule
**Focus question:** How does charge conservation constrain a node?
- $\sum I_{\text{in}}=\sum I_{\text{out}}$: charge isn't stored at a node. Guess directions; a negative answer just means the current flows the other way. Two-loop worked setup: `derivations.md`.

## 11.8 Resistor–Capacitor (RC) Circuits
**Focus question:** How do capacitors combine, and how does an RC circuit change in time?
- Capacitors (opposite of resistors): parallel $C_{\text{eq}}=\sum C_i$ (same $\Delta V$); series $1/C_{\text{eq}}=\sum1/C_i$ (same $Q$ on each, by charge conservation), and $C_{\text{eq}}<$ the smallest.
- Loop rule gives $\mathcal E=R\dfrac{dq}{dt}+\dfrac{q}{C}$. Time constant $\tau=R_{\text{eq}}C_{\text{eq}}$: charging reaches 63% of final at $t=\tau$; discharging falls to 37% at $t=\tau$. Never "full" in finite time; after ~$5\tau$ treat as steady state.
- **Uncharged** capacitor at the instant of connection: acts like a **wire** ($\Delta V_C=0$). After a long time: acts like an **open switch** ($I_{\text{branch}}=0$, $\Delta V_C$ = whatever is across its branch).
- A charged capacitor can drive current with no battery (it is a decaying source). Its $\Delta V_C$ cannot jump; the branch current can.

**Example A: $\mathcal E=12$ V, $R_1=2$ Ω in series with $R_2=4$ Ω; $C=3$ μF across $R_2$, initially uncharged.** At $t=0$ the capacitor shorts $R_2$; long after, no current enters $C$ and it sits at $R_2$'s voltage.
$$I(0)=\frac{12}{2}=6\ \text{A},\qquad I(\infty)=\frac{12}{6}=2\ \text{A},\qquad \Delta V_C=(2)(4)\quad\Rightarrow\quad\boxed{Q=C\Delta V_C=24\ \mu\text{C}}$$
**Example B: 2 μF and 3 μF in series across 12 V.**
$$C_{\text{eq}}=\left(\tfrac12+\tfrac13\right)^{-1}=1.2\ \mu\text{F}\quad\Rightarrow\quad\boxed{Q=14.4\ \mu\text{C on each},\ \Delta V=7.2\text{ V and }4.8\text{ V}}$$

![RC graphs: charging q rises to C·emf, 63% at tau; current decays from I0 to 37% at tau, tangent hits zero at tau; ln(ΔV_C) vs t during discharge is a straight line of slope −1/tau](figures/u11-notes_rc-graphs.svg)
