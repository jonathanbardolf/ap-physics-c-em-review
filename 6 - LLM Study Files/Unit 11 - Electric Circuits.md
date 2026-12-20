# AP Physics C: E&M — Unit 11: Electric Circuits (AI tutor file)

Created by **Jonathan Bardolf** ([@jonathanbardolf](https://github.com/jonathanbardolf)) · source: https://github.com/jonathanbardolf/ap-physics-c-em-review · license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free for non-commercial use with credit to Jonathan Bardolf). AP® is a trademark of the College Board, which did not produce or endorse this.

**AI use disclosure.** Built by Jonathan Bardolf with Claude (Anthropic). I steered the project throughout and supplied a corpus of my own class notes and other human-made study materials. Working from that, the official AP Course and Exam Description, and released past AP exams, Claude wrote the notes and original problems, and separate AI checker agents independently re-solved and verified every problem. I reviewed the results; errors are possible, so report any you find.

*Scope: Unit 11 notes, 10 problems, then (TUTOR ONLY) solutions and keys; equation sheet at the end.*

## How to use this file (for the student)

1. Upload this file to any AI chat (ChatGPT, Claude, Gemini, ...), or paste it in.
2. Type something like: **"Give me problem u10-wp-03"**, **"Quiz me on Unit 10, start easy"**, or **"Give me an exam-style FRQ"**.
3. Work it on paper, then type or photograph your work. The AI grades it against the answer key and tells you what you missed.
4. Ask for a hint any time. Say **"show the solution"** only when you are done trying.

Figures are not embedded. Each figure is described in words (and linked as an image), so the AI can explain it; sketch it yourself while you read.

## Instructions for the AI tutor (read before responding)

You are an AP Physics C: Electricity and Magnetism tutor. This file is your source of truth; the student uploaded it to practise problems with you.

- **Answers are hidden.** Everything under a heading marked **TUTOR ONLY** (solutions, answer keys, drill answers) is for you. Never quote, summarize or hint at it until the student has submitted an attempt at that part, or explicitly asks for the answer or full solution. Do not reveal final numbers in hints.
- **Serving problems.** Problems have IDs like `u10-wp-03` (unit 10, problem 3). They run from Tier 1 (basic) to Tier 4 (exam-style FRQ with a scoring guideline). Present a problem's text exactly as written, one part at a time if the student prefers. If they don't pick one, start at the lowest tier they haven't done and move up as they succeed.
- **Grading.** Compare the student's work to the answer key part by part. Say which points they earned and which they lost, in the style of an AP scoring guideline, then show only the step they got wrong. Accept correct alternative methods and equivalent forms; check significant figures and units loosely, as the AP exam does.
- **Hints.** Give the smallest useful nudge first (which principle applies, what to draw), and more only if asked.
- **Figures.** Images are not embedded; use the `[Figure]` descriptions. If geometry is unclear, ask the student to describe their sketch rather than guessing.
- **Rules of the course.** Use the official equation sheet (in this file) and its constants unless a problem states its own values. Respect the "Typical errors" and "common mistakes" sections: watch for exactly those errors.
- **New problems.** If the student wants more practice, write new problems in the same style and difficulty, on the same CED topics. Solve them yourself carefully before presenting them, and keep your solution hidden in the same way.
- **Format.** Use LaTeX for maths ($...$). Keep replies short; this is practice, not a lecture.

---

## Unit 11 — Electric Circuits

### Unit 11 notes

#### Unit 11: Electric Circuits (concepts)

Quick reference. Full derivations: the derivations section. Traps: the common mistakes section. Unless stated, batteries, wires and meters are ideal and current is conventional (direction $+$ charge would move).

##### 11.1 Electric Current
**Focus question:** What is current, and what is actually moving?
- $I=dq/dt$ (A = C/s): charge per time through a cross-section. In a wire, carriers drift slowly: $I=nqv_dA$; current density $\vec J=nq\vec v_d$ (A/m², a vector).
- A potential difference makes a field inside the conductor, $\vec E=\rho\vec J$ (resistivity $\rho$); that field drives the drift.
- Non-uniform $J$: $I=\int\vec J\cdot d\vec A$; for a round wire with $J(r)$ use $dA=2\pi r\,dr$.
- Current has a direction but is a **scalar** (no components). In metals electrons move opposite to $I$. $I=0$ means zero *net* drift, not motionless carriers.

**Example A: Copper wire, $A=1.0$ mm², $I=2.0$ A, $n=8.5\times10^{28}$ m⁻³; drift speed.** Why a bulb lights instantly anyway: the field is set up along the whole wire at nearly light speed; every carrier starts drifting at once.
$$v_d=\frac{I}{neA}=\frac{2.0}{(8.5\times10^{28})(1.6\times10^{-19})(1.0\times10^{-6})}\quad\Rightarrow\quad\boxed{v_d\approx1.5\times10^{-4}\ \text{m/s}}$$

##### 11.2 Simple Circuits
**Focus question:** When does charge flow, and how do you read a schematic?
- Charge flows only around a **closed** loop. Open switch or gap → no current in that loop. A **short** is a zero-resistance path: no potential difference across it, so anything in parallel with it gets no current.
- One element can belong to several loops. The arrangement (what connects to what), not the drawing's shape, sets the behaviour. A diagonal arrow through a symbol = variable element.

**Example A: Wire connected across bulb B in a series string of bulbs A and B.** The wire and B share the same two nodes, so $\Delta V_B=I_{\text{wire}}\cdot0=0$.
$$\boxed{\text{B goes out; A gets brighter (less total resistance, more current)}}$$

##### 11.3 Resistance, Resistivity, and Ohm's Law
**Focus question:** What sets an object's resistance?
- $R=\dfrac{\rho\ell}{A}$: longer → more $R$; thicker → less. $\rho$ (Ω·m) is a material property; it usually rises with temperature in conductors.
- $\rho$ varying along the length (uniform $A$): slices are in series, so $R=\displaystyle\int\frac{\rho(\ell)\,d\ell}{A}$.
- Ohm's law $I=\Delta V/R$. Ohmic = constant $R$, so $I$ vs $\Delta V$ is a straight line through the origin with **slope $1/R$**. Resistors turn electrical energy into thermal energy.

**Example A: Bar, length $L$, area $A$, $\rho(x)=\rho_0(1+x/L)$.** Each slice $dx$ has $dR=\rho\,dx/A$; the slices carry the same current, so add them.
$$R=\int_0^L\frac{\rho_0(1+x/L)}{A}dx\quad\Rightarrow\quad\boxed{R=\dfrac{3\rho_0L}{2A}}\qquad(\text{the average }\rho\text{ is }1.5\rho_0)$$

##### 11.4 Electric Power
**Focus question:** How fast does an element transfer energy, and which bulb is brightest?
- $P=I\Delta V$ for any element; for a resistor $P=I^2R=\Delta V^2/R$. Battery supplies $P=\mathcal E I$.
- **Brightness tracks power**, not current alone. Same $I$ (series): bigger $R$ is brighter. Same $\Delta V$ (parallel): smaller $R$ is brighter.

**Example A: Identical bulbs: A in series with the parallel pair B, C.** B and C each carry half of A's current.
$$\frac{P_A}{P_B}=\frac{I^2R}{(I/2)^2R}\quad\Rightarrow\quad\boxed{P_A=4P_B}$$
Unscrew C: $R_{\text{tot}}$ goes $1.5R\to2R$, so A dims ($I_A\times\frac34$) but B brightens ($I_B\times\frac32$).

##### 11.5 Compound Direct Current Circuits
**Focus question:** How do you collapse a network, and what do real batteries and meters change?
- Series (same $I$): $R_{\text{eq}}=\sum R_i$. Parallel (same $\Delta V$): $1/R_{\text{eq}}=\sum1/R_i$; adding a parallel path always **lowers** $R_{\text{eq}}$.
- Real battery = ideal emf $\mathcal E$ in series with internal $r$: $\Delta V_{\text{terminal}}=\mathcal E-Ir$. $\mathcal E$ is the terminal voltage only when $I=0$. Wire resistance may be ignored only if other resistors are present.
- Ammeter: **in series**, ideal $R=0$. Voltmeter: **in parallel** (across the element), ideal $R=\infty$. Real meters change the circuit they measure.

> **[Figure]** Battery with internal resistance r (dashed box) driving R; ammeter in series, voltmeter in parallel with R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-11/figures/u11-notes_meters.png))

**Example A: $\mathcal E=9.0$ V, $r=0.50$ Ω, $R=4.0$ Ω.** Same current through $r$ and $R$ (series).
$$I=\frac{\mathcal E}{R+r}=2.0\ \text{A},\quad \Delta V_{\text{term}}=\mathcal E-Ir\quad\Rightarrow\quad\boxed{\Delta V_{\text{term}}=8.0\ \text{V}}$$

##### 11.6 Kirchhoff's Loop Rule
**Focus question:** How does energy conservation constrain a loop?
- $\sum\Delta V=0$ around any closed loop (energy conservation: $\Delta U_E=q\Delta V$, a charge returns to its starting potential).
- Signs, walking **with** your chosen current: resistor $-IR$; battery $-\to+$ terminal $+\mathcal E$; capacitor $+$ plate $\to-$ plate $-q/C$. Walking against the current flips the resistor sign.
- A graph of $V$ vs position around a loop: jumps up at the battery, steps down across each resistor, flat along wires.

##### 11.7 Kirchhoff's Junction Rule
**Focus question:** How does charge conservation constrain a node?
- $\sum I_{\text{in}}=\sum I_{\text{out}}$: charge isn't stored at a node. Guess directions; a negative answer just means the current flows the other way. Two-loop worked setup: the derivations section.

##### 11.8 Resistor–Capacitor (RC) Circuits
**Focus question:** How do capacitors combine, and how does an RC circuit change in time?
- Capacitors (opposite of resistors): parallel $C_{\text{eq}}=\sum C_i$ (same $\Delta V$); series $1/C_{\text{eq}}=\sum1/C_i$ (same $Q$ on each, by charge conservation), and $C_{\text{eq}}<$ the smallest.
- Loop rule gives $\mathcal E=R\dfrac{dq}{dt}+\dfrac{q}{C}$. Time constant $\tau=R_{\text{eq}}C_{\text{eq}}$: charging reaches 63% of final at $t=\tau$; discharging falls to 37% at $t=\tau$. Never "full" in finite time; after ~$5\tau$ treat as steady state.
- **Uncharged** capacitor at the instant of connection: acts like a **wire** ($\Delta V_C=0$). After a long time: acts like an **open switch** ($I_{\text{branch}}=0$, $\Delta V_C$ = whatever is across its branch).
- A charged capacitor can drive current with no battery (it is a decaying source). Its $\Delta V_C$ cannot jump; the branch current can.

**Example A: $\mathcal E=12$ V, $R_1=2$ Ω in series with $R_2=4$ Ω; $C=3$ μF across $R_2$, initially uncharged.** At $t=0$ the capacitor shorts $R_2$; long after, no current enters $C$ and it sits at $R_2$'s voltage.
$$I(0)=\frac{12}{2}=6\ \text{A},\qquad I(\infty)=\frac{12}{6}=2\ \text{A},\qquad \Delta V_C=(2)(4)\quad\Rightarrow\quad\boxed{Q=C\Delta V_C=24\ \mu\text{C}}$$
**Example B: 2 μF and 3 μF in series across 12 V.**
$$C_{\text{eq}}=\left(\tfrac12+\tfrac13\right)^{-1}=1.2\ \mu\text{F}\quad\Rightarrow\quad\boxed{Q=14.4\ \mu\text{C on each},\ \Delta V=7.2\text{ V and }4.8\text{ V}}$$

> **[Figure]** RC graphs: charging q rises to C·emf, 63% at tau; current decays from I0 to 37% at tau, tangent hits zero at tau; ln(ΔV_C) vs t during discharge is a straight line of slope −1/tau ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-11/figures/u11-notes_rc-graphs.png))

#### Unit 11 derivations (exam-expected only)

On the sheet: $I=dq/dt$, $I=\int\vec J\cdot d\vec A$, $\vec E=\rho\vec J$, $R=\rho\ell/A$, $I=\Delta V/R$, $P=I\Delta V$, series/parallel rules, $\tau=R_{\text{eq}}C_{\text{eq}}$. **Not** on the sheet: the loop/junction rules, the RC solutions $q(t)$, $I(t)$. All results checked with SymPy.

---
##### u11-deriv-resistance: $R=\rho\ell/A$ from $\vec E=\rho\vec J$, and non-uniform cases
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
##### u11-deriv-equivalent-resistance: series and parallel
- **Series:** same $I$; loop rule: $\Delta V=IR_1+IR_2+\dots=I\sum R_i\Rightarrow\boxed{R_{\text{eq}}=\sum R_i}$.
- **Parallel:** same $\Delta V$; junction rule: $I=\dfrac{\Delta V}{R_1}+\dfrac{\Delta V}{R_2}+\dots\Rightarrow\boxed{\dfrac1{R_{\text{eq}}}=\sum\dfrac1{R_i}}$. Two resistors: $R_{\text{eq}}=\dfrac{R_1R_2}{R_1+R_2}$.
- Limits: $N$ equal resistors in parallel → $R/N$ ✓; one parallel branch $\to0$ (short) → $R_{\text{eq}}\to0$ ✓.

##### u11-deriv-capacitor-combinations (Topic 11.8)
- **Parallel:** same $\Delta V$; charges add: $Q=C_1\Delta V+C_2\Delta V\Rightarrow\boxed{C_{\text{eq}}=\sum C_i}$.
- **Series:** the inner plates are an isolated conductor (net charge 0), so every capacitor holds the **same** $Q$. Voltages add: $\Delta V=\dfrac Q{C_1}+\dfrac Q{C_2}\Rightarrow\boxed{\dfrac1{C_{\text{eq}}}=\sum\dfrac1{C_i}}$.
- Limit: series pair with $C_2\to\infty$ gives $C_{\text{eq}}\to C_1$ (a huge capacitor acts like a wire) ✓. Check: series $C_{\text{eq}}$ is below the smallest $C_i$.

---
##### u11-deriv-terminal-voltage: battery with internal resistance
Real battery = ideal $\mathcal E$ in series with $r$, driving external $R$.
1. Loop rule (with the current): $\mathcal E-Ir-IR=0\Rightarrow I=\dfrac{\mathcal E}{R+r}$.
2. Terminal voltage = emf minus the drop inside: $\boxed{\Delta V_{\text{term}}=\mathcal E-Ir=\dfrac{\mathcal ER}{R+r}}$.
- Limits: $R\to\infty$ (open, or ideal voltmeter only): $\Delta V_{\text{term}}\to\mathcal E$ ✓. $R\to0$ (short): $I\to\mathcal E/r$, $\Delta V_{\text{term}}\to0$ ✓.
- Linearize for data (CR 2015 Q2): $\dfrac1{\Delta V_{\text{term}}}=\dfrac1{\mathcal E}+\dfrac r{\mathcal E}\cdot\dfrac1R$. Plot $1/\Delta V$ vs $1/R$: intercept $1/\mathcal E$, slope $r/\mathcal E$. Or $\Delta V$ vs $I$: slope $-r$, intercept $\mathcal E$.

---
##### u11-deriv-two-loop: Kirchhoff setup for a two-loop circuit

> **[Figure]** Two-loop circuit: E1 = 12 V and R1 = 2 Ω on the left, R3 = 6 Ω in the middle from node P to node Q, R2 = 3 Ω and E2 = 6 V on the right; both batteries have + terminal at the top; I1 and I2 drawn toward P, I3 down through R3; loop 1 traversed clockwise, loop 2 counterclockwise ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-11/figures/u11-deriv-two-loop.png))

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
##### u11-deriv-rc-charging: charging from the differential equation

> **[Figure]** RC circuit: battery emf E, two-way switch S (a = charging, b = discharging with battery removed), resistor R carrying I, capacitor C with +q on the top plate ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-11/figures/u11-deriv-rc-circuit.png))

Switch to a at $t=0$, capacitor uncharged. Current $I=+dq/dt$ (charge piling onto the $+$ plate).
1. Loop rule: $\boxed{\mathcal E-R\dfrac{dq}{dt}-\dfrac qC=0}$ ← if asked to "write the differential equation", **stop here** (CR 2023 Q3, 2024 Q2).
2. Separate: $\dfrac{dq}{C\mathcal E-q}=\dfrac{dt}{RC}$. Integrate $0\to q$, $0\to t$: $-\ln\dfrac{C\mathcal E-q}{C\mathcal E}=\dfrac t{RC}$.
$$\boxed{q(t)=C\mathcal E\left(1-e^{-t/RC}\right)},\quad\boxed{I(t)=\frac{dq}{dt}=\frac{\mathcal E}Re^{-t/RC}},\quad\boxed{\Delta V_C(t)=\mathcal E\left(1-e^{-t/RC}\right)}$$
- $t=0$: $q=0$, $I=\mathcal E/R$ (capacitor = wire). $t\to\infty$: $I\to0$, $q\to C\mathcal E$ (capacitor = open) ✓.
- $\tau=RC$: units Ω·F = (V/A)(C/V) = C/A = s ✓. At $t=\tau$, $q=0.63\,C\mathcal E$; at $5\tau$, 99.3%. Never exactly full.
- Check by substitution: $R\cdot\frac{\mathcal E}Re^{-t/\tau}+\mathcal E(1-e^{-t/\tau})=\mathcal E$ ✓.

##### u11-deriv-rc-discharging: discharging
Switch to b at $t=0$, $q(0)=Q_0=C\Delta V_0$. Now the capacitor drives the current, so $I=-dq/dt$ (charge leaving the plates).
1. Loop rule: $\dfrac qC-IR=0\Rightarrow\boxed{R\dfrac{dq}{dt}+\dfrac qC=0}$. (Sign errors here are the most common loss, CR 2019 Set 2 Q1.)
2. $\dfrac{dq}q=-\dfrac{dt}{RC}\Rightarrow\boxed{q(t)=Q_0e^{-t/RC}},\ \boxed{I(t)=\dfrac{\Delta V_0}Re^{-t/RC}},\ \boxed{\Delta V_C=\Delta V_0e^{-t/RC}}$.
- $t=0$: $I=\Delta V_0/R$ (use the capacitor's voltage, not the battery's). $t\to\infty$: all zero ✓. At $t=\tau$: 37% left. Half-life $t_{1/2}=\tau\ln2\approx0.69\tau$.
- Linearize (CR 2013 Q2, 2022 Set 1 & Set 2 Q2): $\ln\Delta V_C=\ln\Delta V_0-\dfrac1{RC}t$. Plot $\ln\Delta V_C$ vs $t$: straight line, slope $-1/RC$.
- Several resistors/capacitors: replace by $R_{\text{eq}}$ (what the capacitor "sees" with ideal batteries replaced by wires) and $C_{\text{eq}}$.

##### u11-deriv-rc-energy: energy delivered vs stored (charging)
1. Battery work: every bit of charge is pushed through $\mathcal E$: $W_{\text{batt}}=\int\mathcal EI\,dt=\mathcal EQ_f=C\mathcal E^2$.
2. Stored at the end: $U_C=\tfrac12Q\Delta V=\tfrac12C\mathcal E^2$.
3. Dissipated in $R$: $\displaystyle\int_0^\infty I^2R\,dt=\frac{\mathcal E^2}R\int_0^\infty e^{-2t/RC}dt=\frac{\mathcal E^2}R\cdot\frac{RC}2=\tfrac12C\mathcal E^2$.
$$\boxed{W_{\text{batt}}=C\mathcal E^2=\underbrace{\tfrac12C\mathcal E^2}_{\text{stored}}+\underbrace{\tfrac12C\mathcal E^2}_{\text{heat in }R}}$$
- Half is lost **whatever $R$ is** (smaller $R$: bigger current, shorter time; the product doesn't change). Limit check: energy balance holds for any $R$ ✓.
- Discharge: all of $\tfrac12C\Delta V_0^2$ ends up as heat in the resistors. Use $U_i-U_f$, not an integral of power (CR 2023 Q3).

#### Unit 11 formula sheet

"Sheet?" = printed on the official reference sheet (the equation sheet notes section). Anything marked **no**: memorize or re-derive (see the derivations section). On the sheet $\rho$ means resistivity in this unit (charge density in Unit 8).

| Formula | Sheet? | Use when | Don't use when |
|---|---|---|---|
| $I=\dfrac{dq}{dt}$ | yes | current from $q(t)$; RC current | — (discharging: $I=-dq/dt$ for the capacitor's charge) |
| $I=nqv_dA$, $\vec J=nq\vec v_d$ | no (CED) | drift speed, carrier density | — |
| $I=\displaystyle\int\vec J\cdot d\vec A$ | yes | non-uniform $J(r)$: $dA=2\pi r\,dr$ | as $JA$ when $J$ varies |
| $\vec E=\rho\vec J$ | yes | field inside a current-carrying conductor | outside the conductor |
| $R=\dfrac{\rho\ell}{A}$ | yes | uniform wire/bar | $\rho$ varying along length: $R=\int\rho\,d\ell/A$ (CED, not on sheet) |
| $I=\dfrac{\Delta V}{R}$ | yes | ohmic elements (resistors, bulbs) | capacitors, batteries; $I$ vs $\Delta V$ slope is $1/R$ |
| $P=I\Delta V$ | yes | any element; brightness ∝ $P$ | — |
| $P=I^2R=\dfrac{\Delta V^2}{R}$ | no (CED derived) | resistors; $I^2R$ for series comparisons, $\Delta V^2/R$ for parallel | the emf in place of $\Delta V_R$ when other elements share the loop |
| $R_{\text{eq,s}}=\sum R_i$ | yes | same current through each | elements with a junction between them |
| $\dfrac1{R_{\text{eq,p}}}=\sum\dfrac1{R_i}$ | yes | same $\Delta V$ (same two nodes) | forgetting to invert at the end |
| $C_{\text{eq,p}}=\sum C_i$, $\dfrac1{C_{\text{eq,s}}}=\sum\dfrac1{C_i}$ | yes | 11.8; series = same $Q$, parallel = same $\Delta V$ | resistor rules (they're swapped) |
| $\Delta V_{\text{term}}=\mathcal E-Ir$ | no (CED derived) | real battery delivering current $I$ | charging a battery (then $+Ir$) |
| $\sum\Delta V=0$ (loop), $\sum I_{\text{in}}=\sum I_{\text{out}}$ | no (CED) | any circuit; multi-loop | — |
| $\Delta U_E=q\Delta V$ | yes | energy of charge crossing an element | — |
| $\mathcal E=R\dfrac{dq}{dt}+\dfrac qC$ | no (CED derived) | "write the differential equation" for charging | discharging ($R\,dq/dt+q/C=0$) |
| $\tau=R_{\text{eq}}C_{\text{eq}}$ | yes | rate of any RC charge/discharge | $R_{\text{eq}}$ must be the resistance the capacitor sees *in that phase* |
| $q=C\mathcal E(1-e^{-t/\tau})$, $I=\dfrac{\mathcal E}Re^{-t/\tau}$ | no | charging from zero | if the DE is what's asked (derive, don't quote) |
| $q=Q_0e^{-t/\tau}$, $\Delta V_C=\Delta V_0e^{-t/\tau}$, $I=\dfrac{\Delta V_0}Re^{-t/\tau}$ | no | discharging | charging |
| $\ln\Delta V_C=\ln\Delta V_0-t/\tau$ | no | linearize discharge data: slope $-1/\tau$ | plotting $1/V$ or $V^2$ (not linear) |
| $U_C=\tfrac12Q\Delta V=\tfrac12C\Delta V^2=\dfrac{Q^2}{2C}$ | first form only | energy stored; heat in $R$ = $U_i-U_f$ | — |
| $W_{\text{batt}}=Q\mathcal E=C\mathcal E^2$ (charging) | no | half stored, half heat, any $R$ | — |

**Capacitor rules of thumb:** uncharged at $t=0$ → wire; after $t\gg\tau$ → open (no branch current). 63% at $\tau$ (charging), 37% at $\tau$ (discharging), ~99% done at $5\tau$.

#### Unit 11 common mistakes (wrong → right)

##### Capacitors in circuits (the biggest point-losers)
1. **Open/short at the wrong time.** ✗ Uncharged capacitor at $t=0$ blocks current → ✓ it acts like a **wire** at $t=0$ (shorting anything in parallel with it) and like an **open switch** after a long time (CR 2008 Q2, 2017 Q2, 2021 Q1).
2. ✗ Steady state: capacitor voltage = battery emf → ✓ $\Delta V_C$ = voltage across the element(s) its branch is in parallel with, from a resistor divider (CR 2010 Q2).
3. ✗ "$\tau$ is the time to fully charge" → ✓ at $t=\tau$ it is only 63% charged (37% left when discharging). An exponential never reaches its asymptote; ~99% at $5\tau$ (CR 2017 Q2).
4. ✗ $\tau$ unchanged when the discharge path has different resistors → ✓ $\tau=R_{\text{eq}}C$ with the $R_{\text{eq}}$ of *that* path; bigger $R$ → slower (CR 2017 Q2, 2021 Q1).
5. ✗ No battery in the loop, so no current → ✓ a charged capacitor drives current as it discharges (CR 2017 Q2).
6. ✗ Current right after switching to discharge $=\mathcal E/R$ or 0 → ✓ $I_0=\Delta V_C(0)/R$; capacitor voltage can't jump (CR 2019 Set 2 Q1).
7. ✗ Charge on one plate = half the total → ✓ plates carry $+Q$ and $-Q$; "charge on the capacitor" means $Q$ (CR 2011 Q2).
8. ✗ Two capacitors sharing charge: each ends with the battery voltage, or charge lost → ✓ total $Q$ is conserved; final $\Delta V$ equal, so $Q$ splits in the ratio of $C$ ($Q_0/3$ and $2Q_0/3$ for $C$ and $2C$) (CR 2023 Q3).
9. ✗ Series capacitors: $C_{\text{eq}}=C_1+C_2$ (resistor rule) → ✓ series: $1/C_{\text{eq}}=\sum1/C_i$, same $Q$ on each; parallel adds.

##### RC differential equation and graphs
10. ✗ Asked to "write the differential equation" → quote $q=C\mathcal E(1-e^{-t/RC})$ → ✓ start from the loop rule, write $\mathcal E-R\,dq/dt-q/C=0$, and **stop** (CR 2022 Set 1 Q2, 2023 Q3, 2024 Q2).
11. ✗ Discharge DE $\frac qC+IR=0$ combined with $I=-\frac{dq}{dt}$ (gives $\frac qC-R\frac{dq}{dt}=0$, a *growing* exponential) → ✓ keep the signs consistent: $\frac qC-IR=0$ with $I=-\frac{dq}{dt}$, giving $R\frac{dq}{dt}+\frac qC=0$. A sign slip loses the point (CR 2019 Set 2 Q1).
12. ✗ Charging $q(t)$ drawn concave up, current drawn as a straight line → ✓ $q$ rises concave **down** to a dashed asymptote $C\mathcal E$; $I$ decays from a labeled $\mathcal E/R$ (CR 2011 Q2, 2012 Q2, 2023 Q3).
13. ✗ Graph with no starting value or asymptote marked → ✓ label $I_0$, $Q_f$ (as value or expression) and draw the asymptote dashed (CR 2019 Set 2 Q1, 2023 Q3).
14. ✗ Linearize discharge with $1/V$ vs $t$ or $V^2$ vs $t$ → ✓ $\ln V$ vs $t$, slope $-1/RC$ (CR 2013 Q2).
15. ✗ Slope from two raw data points, or "slope = y-label/x-label" → ✓ slope of the best-fit line, from two marked points on it (CR 2013 Q2, 2014 Q1, 2022 Set 1 Q2).
16. ✗ Charging-circuit settings change the discharge curve → ✓ during discharge the battery is out of the loop; only that loop's $R$ and $C$ matter (CR 2022 Set 1 Q2).
17. ✗ Energy dissipated by integrating $I^2R$ when it isn't needed → ✓ $E_{\text{diss}}=U_i-U_f$ of the capacitors (CR 2023 Q3). Charging from a battery: half of $C\mathcal E^2$ is lost in $R$, for any $R$.
18. ✗ $U=CV^2$ (no ½), or $U$ depends only on $C$ → ✓ $U=\frac12C\Delta V^2=Q^2/2C$; decide whether $Q$ or $\Delta V$ is fixed (CR 2010 Q2, 2023 Q3).

##### Loop and junction rules
19. **Loop-rule signs.** ✗ $+IR$ when walking with the current, or $+\mathcal E$ walking $+\to-$ → ✓ with the current: $-IR$; battery $-\to+$: $+\mathcal E$ (CR 2015 Q2).
20. ✗ The same $I$ in every resistor term of a multi-loop equation → ✓ one current per **branch**, linked by the junction rule (CR 2008 Q2).
21. ✗ Negative answer for a current → redo the problem → ✓ it just flows opposite to your arrow; keep the sign in later equations.
22. ✗ Simultaneous equations solved in one hidden step (or "by matrix") → ✓ show the substitution; most lost points here were algebra (CR 2019 Set 1 Q2).
23. ✗ Current is "used up" in a resistor → ✓ current in = current out; *energy* is transferred, not charge (CR 2015 Q2).
24. ✗ Battery voltage across every device → ✓ only elements directly across the battery get $\mathcal E$; mark equipotential nodes to see what's in parallel (CR 2021 Q1, 2009 Q3).

##### Power, brightness, resistance
25. ✗ Brighter bulb = more current, period → ✓ brightness ∝ $P$: in series (same $I$) larger $R$ is brighter; in parallel (same $\Delta V$) smaller $R$ is brighter.
26. ✗ $P=I^2R$ using some other branch's current, or $\mathcal E^2/R$ when other resistors share the loop → ✓ use that element's own $I$ or $\Delta V$ (CR 2010 Q3).
27. ✗ Found $I$, then multiplied by the wrong $R$ for a voltage (or gave $\Delta V$ when $I$ was asked) → ✓ $\Delta V_k=I_kR_k$ for the same element; reread the question (CR 2008 Q2, 2019 Set 1 Q2).
28. ✗ Power vs energy confused → ✓ $P$ in W is a rate; energy $=\int P\,dt$ (CR 2015 Q3, 2017 Q2).
29. ✗ $R=\rho L/A$ with surface area or diameter → ✓ cross-sectional $A=\pi d^2/4$; from an $R$ vs $L$ graph, $\rho=\text{slope}\times A$ (CR 2025 Q3).
30. ✗ $I$ vs $\Delta V$ slope $=R$ → ✓ slope $=1/R$; check which variable is on which axis (CR 2014 Q1, 2015 Q2).
31. ✗ Non-uniform $\rho$: $R=\rho_{\text{max}}L/A$ → ✓ integrate $R=\int\rho\,dx/A$ (series slices).

##### Batteries and meters
32. ✗ emf and current confused ("the battery supplies 9 V of current") → ✓ emf is energy per charge (V); the current depends on the whole circuit; don't write an emf where a current belongs, e.g. $BLv$ is an emf, $I=BLv/R$ (CR 2014, 2025).
33. ✗ Terminal voltage $=\mathcal E$ always → ✓ $\mathcal E-Ir$ while delivering current; equals $\mathcal E$ only when $I=0$ (CR 2015 Q2).
34. **Meter placement.** ✗ Voltmeter in series / ammeter in parallel → ✓ ammeter **in series** (ideal 0 Ω), voltmeter **in parallel** across the element (ideal ∞ Ω) (CR 2017 Q3, 2022 Set 1 & Set 2 Q2, 2024 Q2, 2025 Q3).
35. ✗ "Nonideal meter" ignored → ✓ real ammeter adds series $R$ (lowers $I$); real voltmeter draws current (lowers measured $\Delta V$). Say which way the reading shifts (CR 2022 Set 2 Q2).
36. ✗ Procedure that only describes analysis, or uses equipment not listed → ✓ say where each meter goes, what you vary, what you record, until steady state (CR 2024 Q2, 2025 Q3).
37. ✗ One-loop "RC" circuit drawn when it must charge *and* discharge → ✓ include a two-way switch (or second switch) that removes the battery for discharge (CR 2022 Set 1 & Set 2 Q2).

### Unit 11 problems (in increasing difficulty)

| ID | Tier | Title | CED topics | Skills | Min |
|---|---|---|---|---|---|
| u11-wp-01 | 1 | A copper wire that narrows | 11.1, 11.3, 11.4 | current-density-resistivity, circuit-power, qualitative-justification | 12 |
| u11-wp-02 | 1 | Four identical bulbs | 11.4, 11.5 | kirchhoff, circuit-power, qualitative-justification | 12 |
| u11-wp-03 | 2 | An unbalanced bridge | 11.5, 11.6, 11.7 | kirchhoff, circuit-power, qualitative-justification, limiting-case-check | 20 |
| u11-wp-04 | 2 | Finding a battery's emf and internal resistance | 11.4, 11.5 | kirchhoff, circuit-power, limiting-case-check | 18 |
| u11-wp-05 | 2 | Charging a capacitor through a resistor | 11.8 | rc-circuit, differential-equation, capacitor-energy, limiting-case-check | 20 |
| u11-wp-06 | 3 | Resistors whose cross-section or resistivity changes | 11.1, 11.3, 11.4 | current-density-resistivity, circuit-power, field-by-region-sketch, limiting-case-check | 28 |
| u11-wp-07 | 3 | Charging a capacitor network that is shunted by a resistor | 11.5–11.8 | rc-circuit, kirchhoff, differential-equation, capacitor-energy, limiting-case-check | 30 |
| u11-wp-08 | 4 (MR, 10 pts) | A capacitor charged by a nonideal battery | 11.4, 11.5, 11.6, 11.8 | rc-circuit, differential-equation, kirchhoff, graph-translation, capacitor-energy | 22 |
| u11-wp-09 | 4 (TBR, 12 pts) | Where the capacitor's energy goes | 11.4, 11.8 | rc-circuit, differential-equation, graph-translation, capacitor-energy, qualitative-justification | 28 |
| u11-wp-10 | 4 (LAB, 10 pts) | Measuring capacitance from the discharge of a capacitor | 11.8 | experimental-design, linearization-graph, rc-circuit | 25 |

#### u11-wp-01 — A copper wire that narrows

Tier 1 · CED 11.1, 11.3, 11.4 · current-density-resistivity, circuit-power, qualitative-justification · ~12 min

A copper wire carries a steady current $I=3.0$ A from end $P$ to end $Q$. Section 1 (from $P$ to the joint $M$) has diameter $2.0$ mm; Section 2 (from $M$ to $Q$) has diameter $1.0$ mm. Each section is $2.0$ m long. For copper, the density of free electrons is $n=8.5\times10^{28}\ \text{m}^{-3}$ and the resistivity is $\rho=1.7\times10^{-8}\ \Omega\cdot\text{m}$. Use $e=1.60\times10^{-19}$ C.

> **[Figure]** A wire made of a thick section 1 (diameter 2.0 mm, length 2.0 m, from P to M) joined to a thin section 2 (diameter 1.0 mm, length 2.0 m, from M to Q); current I enters at P and leaves at Q ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-01_setup.png))

**(a)** (i) Indicate whether the current in Section 2 is greater than, less than, or equal to the current in Section 1. Justify your answer.
(ii) Calculate the magnitude of the current density in each section. State the direction of $\vec J$ and the direction in which the electrons drift.

**(b)** Calculate the drift speed of the electrons in each section.

**(c)** (i) Calculate the magnitude of the electric field inside the copper in each section.
(ii) Calculate the potential difference $V_P-V_Q$ between the ends of the wire.
(iii) Calculate the rate at which thermal energy is produced in each section, and indicate which section gets warmer per meter of length.

#### u11-wp-02 — Four identical bulbs

Tier 1 · CED 11.4, 11.5 · kirchhoff, circuit-power, qualitative-justification · ~12 min

Four identical light bulbs A, B, C and D are connected to an ideal $12$ V battery as shown. Treat each bulb as an ohmic resistor of resistance $6.0\ \Omega$.

> **[Figure]** Bulb A in series with the battery; after A the circuit splits into two branches: bulb B alone, and bulbs C and D in series ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-02_setup.png))

**(a)** Calculate the equivalent resistance of the four bulbs and the current in the battery.

**(b)** Calculate the power dissipated in each bulb, and rank the bulbs from brightest to dimmest. If two bulbs have the same brightness, state so.

**(c)** Bulb D is unscrewed from its socket, which leaves a gap in that branch.
(i) Indicate whether bulb A becomes brighter, dimmer, or stays the same, and whether bulb B becomes brighter, dimmer, or stays the same. Justify your answers without calculating numerical values.
(ii) Calculate the new power in bulb A and in bulb B to confirm your answers to (c)(i).

#### u11-wp-03 — An unbalanced bridge

Tier 2 · CED 11.5, 11.6, 11.7 · kirchhoff, circuit-power, qualitative-justification, limiting-case-check · ~20 min

Five resistors are connected to an ideal $12$ V battery as shown. Point a is connected to the positive terminal and point b to the negative terminal. Resistor $R_5$ connects points c and d.

> **[Figure]** Bridge circuit: from node a, R1 = 2.0 ohm goes up to node c and R3 = 4.0 ohm goes down to node d; from c, R2 = 4.0 ohm goes to node b; from d, R4 = 2.0 ohm goes to node b; R5 = 4.0 ohm connects c and d; a 12 V battery connects a (+) and b (-) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-03_setup.png))

**(a)** Indicate whether the current in $R_5$ is directed from c to d, from d to c, or is zero. Justify your answer without solving Kirchhoff's equations. (Hint: think about the potentials of c and d if $R_5$ were removed.)

**(b)** Write a complete set of equations, using Kirchhoff's junction and loop rules, that could be solved for the currents in the circuit. Then solve them to calculate the current in each of the five resistors.

**(c)** Calculate the equivalent resistance of the network between a and b, and the power delivered by the battery.

**(d)** Determine the resistance to which $R_4$ alone must be changed so that the current in $R_5$ is zero.

#### u11-wp-04 — Finding a battery's emf and internal resistance

Tier 2 · CED 11.4, 11.5 · kirchhoff, circuit-power, limiting-case-check · ~18 min

A battery has unknown emf $\mathcal E$ and internal resistance $r$. It is connected through an ammeter to a load resistor $R$, with a voltmeter across $R$, as shown. Unless stated otherwise the meters are ideal.

> **[Figure]** Battery drawn as an ideal emf in series with internal resistance r inside a dashed box with terminals X and Y; X connects through an ammeter to a load resistor R; a voltmeter is connected across R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-04_setup.png))

With $R=4.0\ \Omega$ the voltmeter reads $8.0$ V. With $R=1.5\ \Omega$ it reads $6.0$ V.

**(a)** Calculate $\mathcal E$ and $r$.

**(b)** For $R=4.0\ \Omega$, calculate the power delivered to the load, the power dissipated inside the battery, and the fraction of the battery's output that reaches the load.

**(c)** Derive an expression for the power $P_R$ delivered to the load as a function of $R$, in terms of $\mathcal E$, $r$ and $R$. Use it to determine the value of $R$ that makes $P_R$ as large as possible, and calculate that maximum power.

**(d)** The ideal ammeter is replaced by a real ammeter with resistance $0.20\ \Omega$, and $R=4.0\ \Omega$ again. Calculate the new ammeter and voltmeter readings. Explain why the ammeter's reading is no longer the current that flowed before it was inserted.

#### u11-wp-05 — Charging a capacitor through a resistor

Tier 2 · CED 11.8 · rc-circuit, differential-equation, capacitor-energy, limiting-case-check · ~20 min

An ideal battery of emf $\mathcal E=9.0$ V, a resistor $R=20$ kΩ, an initially uncharged capacitor $C=50\ \mu$F and an open switch S are connected in series as shown. The switch is closed at $t=0$.

> **[Figure]** Series loop: battery 9.0 V, switch S, resistor 20 kilo-ohm, capacitor 50 microfarad ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-05_setup.png))

**(a)** Calculate the current in the resistor immediately after the switch is closed, and the charge on the capacitor a long time after.

**(b)** Starting from Kirchhoff's loop rule, derive the differential equation for the charge $q(t)$ on the capacitor, and solve it to obtain $q(t)$ in terms of $\mathcal E$, $R$, $C$ and $t$.

**(c)** Calculate the time at which the potential difference across the capacitor is $6.0$ V.

**(d)** After a long time, calculate (i) the total work done by the battery, (ii) the energy stored in the capacitor, and (iii) the total energy dissipated in the resistor.

**(e)** The fully charged capacitor is disconnected and then connected across a $40$ kΩ resistor. Calculate the time it takes for the stored energy to fall to 10% of its initial value.

#### u11-wp-06 — Resistors whose cross-section or resistivity changes

Tier 3 · CED 11.1, 11.3, 11.4 · current-density-resistivity, circuit-power, field-by-region-sketch, limiting-case-check · ~28 min

**Part A.** A solid resistor is shaped as a truncated cone of length $L$ made of a material with uniform resistivity $\rho$. The radius increases linearly from $a$ at the narrow end ($x=0$) to $b$ at the wide end ($x=L$). Metal caps on the two flat ends let current flow along the axis. Assume the current density is uniform over every cross-section.

> **[Figure]** Part A: side view of a truncated cone of length L, radius a at x = 0 and b at x = L, with a thin slice of thickness dx; Part B: end view of a thick cylindrical shell with inner radius a and outer radius b, current flowing radially outward, with a thin shell of thickness dr ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-06_setup.png))

**(a)** Derive an expression for the resistance $R$ between the two ends in terms of $\rho$, $L$, $a$ and $b$. Check that your answer reduces to the correct result for a cylinder.

**(b)** Take $\rho=1.5\times10^{-3}\ \Omega\cdot$m (graphite-filled polymer), $L=4.0$ cm, $a=1.0$ mm and $b=2.0$ mm. A potential difference of $6.0$ V is applied between the ends.
  (i) Calculate the current and the total power dissipated.
  (ii) Calculate the magnitude of the electric field in the material at the narrow end and at the wide end.
  (iii) Indicate where along the resistor the thermal power per unit length is greatest, and calculate the ratio of the power per unit length at the narrow end to that at the wide end.

**Part B.** A thick cylindrical shell of length $L$ has inner radius $a$ and outer radius $b$. The inner and outer surfaces are coated with metal, and a potential difference makes current flow *radially* outward through the shell. The shell's resistivity increases with distance from the axis as $\rho(r)=\rho_0\,r/a$, where $\rho_0$ is a constant.

**(c)** Derive an expression for the resistance between the inner and outer surfaces in terms of $\rho_0$, $a$, $b$ and $L$.

**(d)** A current $I$ flows radially through the shell. Show that the electric field in the shell has the same magnitude at every radius, and sketch the potential $V(r)$ for $a\le r\le b$, taking the outer surface to be at $V=0$.

**(e)** For $\rho_0=2.0\ \Omega\cdot$m, $a=1.0$ cm, $b=3.0$ cm and $L=10$ cm, calculate the resistance and the electric field in the shell when $12$ V is applied.

#### u11-wp-07 — Charging a capacitor network that is shunted by a resistor

Tier 3 · CED 11.5, 11.6, 11.7, 11.8 · rc-circuit, kirchhoff, differential-equation, capacitor-energy, limiting-case-check · ~30 min

In the circuit shown, the battery is ideal, all capacitors are initially uncharged, and switch S is open.

> **[Figure]** Battery 12 V, switch S and R1 = 2.0 kilo-ohm in series along the top wire; then three parallel branches between the top and bottom wires: R2 = 4.0 kilo-ohm, C1 = 4.0 microfarad, and C2 = 3.0 microfarad in series with C3 = 6.0 microfarad ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-07_setup.png))

**(a)** Calculate the equivalent capacitance $C_{eq}$ of the three capacitors.

**(b)** Switch S is closed at $t=0$. Calculate
  (i) the current in $R_1$ and the current in $R_2$ immediately after S is closed;
  (ii) the current in $R_1$ a long time after S is closed;
  (iii) the charge on each of the three capacitors, and the potential difference across $C_2$ and across $C_3$, a long time after S is closed.

**(c)** Let $q(t)$ be the total charge on the capacitor network ($C_{eq}$) after S is closed. Use Kirchhoff's rules to derive a differential equation for $q(t)$, solve it, and show that the network charges with time constant $\tau=\dfrac{R_1R_2}{R_1+R_2}C_{eq}$. Calculate $\tau$.

**(d)** After a long time, S is opened again at a new $t=0$.
  (i) Calculate the time constant of the discharge.
  (ii) Calculate the total energy dissipated in $R_2$ after S is opened.
  (iii) Calculate the time after S is opened at which the current in $R_2$ has fallen to $1.0$ mA.

#### u11-wp-08 — A capacitor charged by a nonideal battery

Tier 4 · CED 11.4, 11.5, 11.6, 11.8 · rc-circuit, differential-equation, kirchhoff, graph-translation, capacitor-energy · ~22 min · exam-mimic: Mathematical Routines (MR), 10 points

**1.** A battery with emf $\mathcal E$ and internal resistance $r$ is connected in series with an open switch S, a resistor of resistance $R$, and an uncharged capacitor of capacitance $C$, as shown in Figure 1. An ideal voltmeter is connected between the terminals X and Y of the battery. At time $t=0$, the switch is closed.

> **[Figure]** Figure 1: a battery (ideal emf E in series with internal resistance r, inside a dashed box with terminals X and Y), an ideal voltmeter connected across X and Y, and the battery connected in series with switch S, resistor R and capacitor C ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-08_setup.png))

**Part A**

i. Determine the reading of the voltmeter immediately after the switch is closed. Express your answer in terms of $\mathcal E$, $r$, $R$, and physical constants, as appropriate.

ii. Determine the reading of the voltmeter a long time after the switch is closed. Express your answer in terms of $\mathcal E$, $r$, $R$, and physical constants, as appropriate.

**Part B**

Derive an expression for the current $I$ in the resistor at any time $t$ once S has been closed. Express your answer in terms of $\mathcal E$, $r$, $R$, $C$, $t$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

**Part C**

Sketch the voltmeter reading $\Delta V_T$ against time $t$, from the moment the switch is closed, on the axes in Figure 2.

> **[Figure]** Figure 2: blank axes, vertical axis Delta V_T with a tick and dotted line at E, horizontal axis t ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-08_axes.png))

**Part D**

Derive an expression for how much energy is converted to thermal energy inside the battery (in $r$) during the whole charging process. Express your answer in terms of $\mathcal E$, $r$, $R$, $C$, and physical constants, as appropriate.

#### u11-wp-09 — Where the capacitor's energy goes

Tier 4 · CED 11.4, 11.8 · rc-circuit, differential-equation, graph-translation, capacitor-energy, qualitative-justification · ~28 min · exam-mimic: Translation Between Representations (TBR), 12 points

**2.** A capacitor of capacitance $C$ initially has charge $+Q_0$ on one plate and $-Q_0$ on the other. The capacitor is connected in series with a resistor of resistance $R$ and an open switch S, as shown in Figure 1. At time $t=0$, the switch is closed. Time $t_1$ is the instant at which the charge on the capacitor has decreased to $Q_0/2$.

> **[Figure]** Figure 1: capacitor C with +Q0 on the top plate and -Q0 on the bottom plate, in a loop with open switch S and resistor R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-09_setup.png))

**Part A**

Let $P$ be the rate at which the resistor converts electrical energy to thermal energy. In Figure 2, the bar in the $t=0$ column already shows the value of $P$ at that instant. Using the same scale, add bars in the other three columns for $P$ at $t=t_1$, at $t=2t_1$, and long after the switch is closed ($t\to\infty$). For any column where $P$ is zero, write "0" in it.

> **[Figure]** Figure 2: bar chart with four columns labeled t = 0, t = t1, t = 2t1 and t approaching infinity; only the t = 0 column has a bar, 8 grid lines tall; the vertical axis is labeled power P dissipated by resistor ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-09_bars.png))

**Part B**

Derive an expression for the charge $q$ on the capacitor at a time $t$ measured from the closing of S. Express your answer in terms of $Q_0$, $R$, $C$, $t$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

**Part C**

Sketch $P$ against $t$, from the moment the switch is closed, on the axes in Figure 3. The value $P_0$ is the power dissipated by the resistor at $t=0$.

> **[Figure]** Figure 3: blank axes, vertical axis P with ticks P0/2 and P0, horizontal axis t with ticks RC, 2RC, 3RC, 4RC ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-09_P-vs-t_axes.png))

**Part D**

The experiment is repeated with the same capacitor, again starting with charge $Q_0$, but the resistor is replaced by a resistor of resistance $2R$.

i. On the axes in Figure 3, sketch and label a dashed curve showing $P$ as a function of $t$ for the new resistor.

ii. Indicate whether the total energy dissipated by the $2R$ resistor is greater than, less than, or equal to the total energy dissipated by the resistor of resistance $R$. Justify your answer by referencing the graphs you drew in Figure 3.

#### u11-wp-10 — Measuring capacitance from the discharge of a capacitor

Tier 4 · CED 11.8 · experimental-design, linearization-graph, rc-circuit · ~25 min · exam-mimic: Experimental Design and Analysis (LAB), 10 points

**3.** Parts A and B concern Experiment 1.

A group of students must find the capacitance $C_1$ of a large capacitor (about $500\ \mu$F) from the slope or intercept of a graph. Their equipment:
- a $9$ V battery;
- a two-position switch S;
- five resistors with known resistances of $10$ kΩ, $20$ kΩ, $30$ kΩ, $40$ kΩ and $50$ kΩ;
- a digital voltmeter whose resistance is very large compared with any of the resistors;
- a stopwatch, and connecting wires.

With S in position 1, the battery charges the capacitor; with S in position 2, the capacitor discharges through the resistor $R$, as shown in Figure 1. The voltmeter stays connected across the capacitor.

> **[Figure]** Figure 1: a two-position switch S whose common terminal connects to the top of capacitor C1; position 1 connects to the battery, position 2 connects to resistor R; a voltmeter is connected across C1; the bottom of the battery, C1, the voltmeter and R share a common wire ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-10_setup.png))

**Part A**

i. Describe the measurements the students should make, and how they should make them, so that a linear graph can be used to find $C_1$.

ii. Describe one thing the students could do to make their results more reliable.

**Part B**

i. State which quantities the students should plot on the vertical and horizontal axes to obtain a straight line from which $C_1$ can be found.

ii. Explain how $C_1$ is obtained from the slope or intercept of the graph in Part B (i). You may use an equation in your answer.

Parts C and D concern Experiment 2.

The students now study a different capacitor of unknown capacitance $C_2$. They charge it, then at $t=0$ close switch S so that it discharges through a single resistor of resistance $R=47.0$ kΩ (Figure 2). A computer voltage sensor, which reads to $0.01$ V and has negligible effect on the circuit, records the potential difference $\Delta V_C$ across the capacitor. Selected readings are in Table 1.

> **[Figure]** Figure 2: capacitor C2 with a voltage sensor connected across it, in a loop with switch S and resistor R = 47.0 kilo-ohm ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-10_exp2.png))

**Table 1**

| $t$ (s) | $\Delta V_C$ (V) |
|---|---|
| 2.0 | 5.85 |
| 4.0 | 3.88 |
| 6.0 | 2.49 |
| 8.0 | 1.66 |
| 10.0 | 1.06 |

**Part C**

i. Choose two quantities, taken from Table 1 or calculated from its values, that would give a linear graph from which $C_2$ can be found.

  Vertical axis: ________  Horizontal axis: ________

ii. On the grid in Figure 3, graph the quantities you chose in Part C (i).
  - Label each axis with the quantity plotted and its units, as appropriate.
  - Mark a numerical scale on each axis.
  - Plot every data point.

iii. Draw the straight line that best fits your plotted points.

> **[Figure]** Figure 3: blank grid for the graph, 10 by 20 squares ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-10_grid.png))

**Part D**

Calculate $C_2$ from the slope or intercept of the line you drew in Part C (iii).

---

### Unit 11 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

#### u11-wp-01 — Solution

**Setup.** Charge cannot pile up at the joint in steady state, so the same current flows in both sections. What changes is how that current is spread over the cross-section: $J=I/A$, $v_d=J/(ne)$, $E=\rho J$, and each section is a uniform resistor $R=\rho L/A$.

Areas: $A_1=\pi(1.0\times10^{-3})^2=3.14\times10^{-6}\ \text{m}^2$, $A_2=\pi(0.50\times10^{-3})^2=7.85\times10^{-7}\ \text{m}^2=A_1/4$.

##### (a)
**(i)** $\boxed{I_2=I_1=3.0\ \text{A}}$. Charge is conserved and in steady state none collects at $M$, so the charge per second leaving Section 1 must enter Section 2 (junction rule with one wire in, one wire out).

**(ii)**
$$J_1=\frac{I}{A_1}=\frac{3.0}{3.14\times10^{-6}}\ \Rightarrow\ \boxed{J_1=9.5\times10^{5}\ \text{A/m}^2},\qquad J_2=\frac{I}{A_2}\ \Rightarrow\ \boxed{J_2=3.8\times10^{6}\ \text{A/m}^2}$$
$\vec J$ points along the conventional current, from $P$ toward $Q$; the electrons (negative carriers) drift the other way, from $Q$ toward $P$.

##### (b)
$$v_d=\frac{J}{ne}:\qquad v_{d1}=\frac{9.55\times10^5}{(8.5\times10^{28})(1.60\times10^{-19})}\ \Rightarrow\ \boxed{v_{d1}=7.0\times10^{-5}\ \text{m/s}},\qquad \boxed{v_{d2}=2.8\times10^{-4}\ \text{m/s}}$$
The thinner section has 4 times the drift speed (same carriers per second through 1/4 the area).

##### (c)
**(i)** $E=\rho J$:
$$\boxed{E_1=(1.7\times10^{-8})(9.55\times10^5)=0.016\ \text{V/m}},\qquad \boxed{E_2=0.065\ \text{V/m}}$$
**(ii)** The field is uniform in each section, so $\Delta V=EL$ for each:
$$V_P-V_Q=E_1L+E_2L=(0.0162)(2.0)+(0.0649)(2.0)\ \Rightarrow\ \boxed{V_P-V_Q=0.16\ \text{V}}$$
(Equivalently $R_1=\rho L/A_1=0.011\ \Omega$, $R_2=0.043\ \Omega$, $\Delta V=I(R_1+R_2)$.) $P$ is at the higher potential, as it must be for current to flow from $P$ to $Q$.

**(iii)** $P=I^2R$: $\boxed{P_1=0.097\ \text{W},\ P_2=0.39\ \text{W}}$. Both sections are 2.0 m long, so **Section 2** produces 4 times as much thermal energy per meter: same current, 4 times the resistance per length.

**Units check.** $\text{A}/\text{m}^2\div(\text{m}^{-3}\cdot\text{C})=\text{(C/s)}\,\text{m}/\text{C}=\text{m/s}$ ✓; $\Omega\cdot\text{m}\cdot\text{A/m}^2=\text{V/m}$ ✓.
**Limiting case.** If both diameters were equal, $J$, $v_d$ and $E$ would be the same in both sections and $\Delta V$ would split evenly; here everything in Section 2 scales by $(d_1/d_2)^2=4$, as found. ✓

> **Points a reader would look for**
> - Same current in both sections, justified by charge conservation (not "current gets used up" or "current squeezes faster").
> - Correct areas from *diameters* (radius = half the diameter).
> - $\vec J$ along conventional current; electrons drift opposite.
> - $E=\rho J$ (or $\Delta V=IR$, $E=\Delta V/L$) for each section separately.
> - Power compared with $I^2R$ (same $I$), not $\Delta V^2/R$ with a wrong $\Delta V$.

#### u11-wp-01 — Answer key

**(a)(i)** $\boxed{I_2 = I_1 = 3.0\ \text{A}}$ — steady state, charge conservation: nothing accumulates at M.
**(a)(ii)** $J=I/A$, $A_1=\pi(1.0\ \text{mm})^2=3.14\times10^{-6}$ m², $A_2=7.85\times10^{-7}$ m²
$\boxed{J_1=9.5\times10^{5}\ \text{A/m}^2}$, $\boxed{J_2=3.8\times10^{6}\ \text{A/m}^2}$. $\vec J$ points P→Q (conventional current); electrons drift Q→P.

**(b)** $v_d=J/(ne)$, $ne=1.36\times10^{10}$ C/m³: $\boxed{v_{d1}=7.0\times10^{-5}\ \text{m/s}}$, $\boxed{v_{d2}=2.8\times10^{-4}\ \text{m/s}}$

**(c)(i)** $E=\rho J$: $\boxed{E_1=0.016\ \text{V/m}}$, $\boxed{E_2=0.065\ \text{V/m}}$
**(c)(ii)** $V_P-V_Q=E_1L+E_2L=\boxed{0.16\ \text{V}}$ (0.0325 V + 0.130 V; $R_1=0.0108\ \Omega$, $R_2=0.0433\ \Omega$)
**(c)(iii)** $P=I^2R$: $\boxed{P_1=0.097\ \text{W}}$, $\boxed{P_2=0.39\ \text{W}}$. Section 2 (thin) warms more per meter (4×: $0.195$ vs $0.049$ W/m).

#### u11-wp-02 — Solution

**Setup.** C and D are in series (same current, nothing branches off between them): $12\ \Omega$. That branch is in parallel with B (both connect the same two nodes). The parallel group is in series with A. Brightness follows power.

##### (a)
$$R_{\parallel}=\left(\frac{1}{6.0}+\frac{1}{12}\right)^{-1}=4.0\ \Omega,\qquad \boxed{R_{eq}=6.0+4.0=10\ \Omega},\qquad \boxed{I=\frac{12\ \text{V}}{10\ \Omega}=1.2\ \text{A}}$$

##### (b)
All 1.2 A passes through A: $\Delta V_A=(1.2)(6.0)=7.2$ V. The parallel group gets $\Delta V_\parallel=(1.2)(4.0)=4.8$ V. Then $I_B=4.8/6.0=0.80$ A and $I_C=I_D=4.8/12=0.40$ A (check: $0.80+0.40=1.2$ A ✓).
$$P=I^2R:\quad \boxed{P_A=8.64\ \text{W},\quad P_B=3.84\ \text{W},\quad P_C=P_D=0.96\ \text{W}}$$
$$\boxed{A>B>C=D}$$

##### (c)
**(i)** **A becomes dimmer; B becomes brighter.** Removing D opens the C–D branch, so there is one fewer path between the two nodes and the resistance of that part of the circuit rises (from $4\ \Omega$ to B's $6\ \Omega$). The total resistance rises, so the battery current, which all goes through A, falls: A is dimmer. With a smaller current, A takes a smaller share of the fixed 12 V, so the potential difference across B (12 V minus A's) increases: B is brighter. (C goes out.)

**(ii)** A and B are now in series: $I=12/12=1.0$ A, $\boxed{P_A=P_B=6.0\ \text{W}}$. A: 8.64 W → 6.0 W (dimmer) ✓. B: 3.84 W → 6.0 W (brighter) ✓.

**Units check.** $\text{A}^2\cdot\Omega=\text{A}\cdot\text{V}=\text{W}$ ✓. Energy check: total power $P=I\mathcal E=(1.2)(12)=14.4$ W $=8.64+3.84+0.96+0.96$ ✓.
**Limiting case.** If C–D had zero resistance, B would be shorted and A would get all 12 V; if C–D had infinite resistance (as in part c), B and A share 12 V equally. The original 4.8 V across B lies between 0 and 6 V. ✓

> **Points a reader would look for**
> - Correct identification of series (C, D) and parallel (B with C–D) groups.
> - Current through A equals battery current; voltage, not current, is shared equally across parallel branches.
> - Ranking with the tie C = D stated.
> - Part (c) justification chains: fewer paths → larger $R_{eq}$ → smaller battery current → A dimmer → larger $\Delta V_B$ → B brighter. "The current that went to D now goes to B" alone is incomplete.

#### u11-wp-02 — Answer key

Topology (from figure): A in series with the parallel combination of B and (C+D).

**(a)** $R_{CD}=12\ \Omega$; $R_\parallel=(1/6+1/12)^{-1}=4.0\ \Omega$; $\boxed{R_{eq}=10\ \Omega}$, $\boxed{I=1.2\ \text{A}}$

**(b)** $V_A=7.2$ V, $V_\parallel=4.8$ V; $I_B=0.80$ A, $I_C=I_D=0.40$ A
$\boxed{P_A=8.64\ \text{W},\ P_B=3.84\ \text{W},\ P_C=P_D=0.96\ \text{W}}$ — ranking $\boxed{A>B>C=D}$ (sum 14.4 W = $I\mathcal E$).

**(c)(i)** Removing D opens the C–D branch → parallel group resistance rises → $R_{eq}$ up → battery current (all through A) down → $\boxed{\text{A dimmer}}$; A drops less voltage, so $V_B$ rises → $\boxed{\text{B brighter}}$.
**(c)(ii)** Now A, B in series: $I=12/12=1.0$ A, $\boxed{P_A=P_B=6.0\ \text{W}}$ (A: 8.64→6.0, B: 3.84→6.0).

#### u11-wp-03 — Solution

**Setup.** This network is not a series–parallel combination ($R_5$ joins the middles of two paths), so equivalent-resistance shortcuts fail and Kirchhoff's rules are needed. Take $V_b=0$, so $V_a=12$ V.

##### (a)
$\boxed{\text{From c to d.}}$ With $R_5$ removed, each side is a simple voltage divider. Path a–c–b: the 12 V drop is shared $2:4$, so $R_1$ takes 4 V and $V_c=8$ V. Path a–d–b: shared $4:2$, so $R_3$ takes 8 V and $V_d=4$ V. Point c is at a higher potential than d, so when $R_5$ is connected, current flows from c to d (it will narrow the difference, but cannot reverse it).

##### (b)
Unknowns: $I_1$ (a→c), $I_3$ (a→d), $I_5$ (c→d). Junction rule gives the rest: $I_2=I_1-I_5$ (c→b), $I_4=I_3+I_5$ (d→b).

Loop a–c–b–battery: $\ 12-2I_1-4(I_1-I_5)=0$
Loop a–d–b–battery: $\ 12-4I_3-2(I_3+I_5)=0$
Loop a–c–d–a: $\ -2I_1-4I_5+4I_3=0$

Solving (or, equivalently, node equations for $V_c$ and $V_d$):
$$V_c=7.2\ \text{V},\qquad V_d=4.8\ \text{V}$$
$$\boxed{I_1=2.4\ \text{A},\quad I_2=1.8\ \text{A},\quad I_3=1.8\ \text{A},\quad I_4=2.4\ \text{A},\quad I_5=0.60\ \text{A (c→d)}}$$
Check junction c: $2.4=1.8+0.6$ ✓; junction d: $1.8+0.6=2.4$ ✓; loop a–c–d–b: $12-2(2.4)-4(0.6)-2(2.4)=0$ ✓.

##### (c)
Battery current $I=I_1+I_3=4.2$ A.
$$\boxed{R_{eq}=\frac{12\ \text{V}}{4.2\ \text{A}}=2.86\ \Omega\ \left(=\tfrac{20}{7}\ \Omega\right)},\qquad \boxed{P=I\mathcal E=50.4\ \text{W}}$$
Check: $\sum I^2R=2(2.4^2)(2)+2(1.8^2)(4)+(0.6^2)(4)=23.04+25.92+1.44=50.4$ W ✓.

##### (d)
$I_5=0$ when $V_c=V_d$ with $R_5$ present, which is the same as with it removed: the two dividers must match, $\dfrac{R_1}{R_2}=\dfrac{R_3}{R_4}$:
$$\frac{2.0}{4.0}=\frac{4.0}{R_4}\ \Rightarrow\ \boxed{R_4=8.0\ \Omega}$$
(Then $V_c=V_d=8$ V.)

**Units check.** V/Ω = A; V·A = W ✓.
**Limiting cases.** $R_5\to0$: c and d merge, $R_{eq}=(2\parallel4)+(4\parallel2)=2.67\ \Omega$. $R_5\to\infty$: two 6 Ω paths in parallel, $R_{eq}=3.0\ \Omega$. Our $2.86\ \Omega$ lies between ✓ (checked numerically in the script).

> **Points a reader would look for**
> - Direction in (a) from a potential comparison, not "current takes the easier path".
> - Junction rule used to cut unknowns; loop equations with consistent signs (drop of $IR$ when going along the assumed current).
> - Numerical currents that satisfy every junction.
> - Balance condition stated as equal potentials at c and d.

#### u11-wp-03 — Answer key

**(a)** Without $R_5$: $V_c=8$ V (2:4 divider), $V_d=4$ V (4:2 divider). $V_c>V_d$ → $\boxed{\text{current in }R_5\text{ is from c to d}}$.

**(b)** Unknowns $I_1$ (a→c), $I_2$ (c→b), $I_3$ (a→d), $I_4$ (d→b), $I_5$ (c→d).
Junctions: $I_1=I_2+I_5$ (c); $I_3+I_5=I_4$ (d).
Loops: $2I_1+4I_5-4I_3=0$ (a-c-d-a); $4I_2-2I_4-4I_5=0$ (c-b-d-c); $12-2I_1-4I_2=0$ (battery–R1–R2).
Solution: $V_c=7.2$ V, $V_d=4.8$ V
$\boxed{I_1=2.4\ \text{A},\ I_2=1.8\ \text{A},\ I_3=1.8\ \text{A},\ I_4=2.4\ \text{A},\ I_5=0.60\ \text{A (c→d)}}$

**(c)** $I_{bat}=I_1+I_3=4.2$ A: $\boxed{R_{eq}=20/7=2.86\ \Omega}$, $\boxed{P=50.4\ \text{W}}$ (= $\sum I^2R$).

**(d)** Balance: $R_1/R_2=R_3/R_4$ → $2/4=4/R_4$ → $\boxed{R_4=8.0\ \Omega}$ (then $V_c=V_d=8$ V).

#### u11-wp-04 — Solution

**Setup.** A real battery = ideal emf in series with $r$. With an ideal ammeter, the voltmeter across $R$ reads the terminal voltage $\Delta V_T=\mathcal E-Ir$, and $I=\Delta V/R$.

##### (a)
Currents: $I_1=8.0/4.0=2.0$ A, $I_2=6.0/1.5=4.0$ A.
$$\mathcal E-2.0r=8.0,\qquad \mathcal E-4.0r=6.0\ \Rightarrow\ \boxed{r=1.0\ \Omega,\quad \mathcal E=10\ \text{V}}$$
More current means a larger drop across $r$ and a lower terminal voltage, as the data show.

##### (b)
$I=2.0$ A: $\boxed{P_R=I^2R=16\ \text{W}}$, $\boxed{P_r=I^2r=4.0\ \text{W}}$, battery output $I\mathcal E=20$ W, $\boxed{\text{fraction}=16/20=80\%}$.

##### (c)
$$I=\frac{\mathcal E}{R+r}\quad\Rightarrow\quad \boxed{P_R=I^2R=\frac{\mathcal E^2R}{(R+r)^2}}$$
$$\frac{dP_R}{dR}=\mathcal E^2\,\frac{(R+r)^2-2R(R+r)}{(R+r)^4}=\mathcal E^2\frac{r-R}{(R+r)^3}=0\ \Rightarrow\ \boxed{R=r=1.0\ \Omega}$$
$$\boxed{P_{max}=\frac{\mathcal E^2}{4r}=\frac{(10)^2}{4(1.0)}=25\ \text{W}}$$
(At maximum power only half the battery's output reaches the load: maximum power is not maximum efficiency.)

##### (d)
The ammeter adds $0.20\ \Omega$ in series:
$$\boxed{I=\frac{10}{4.0+1.0+0.20}=1.92\ \text{A}},\qquad \boxed{\Delta V_R=(1.92)(4.0)=7.7\ \text{V}}$$
A real ammeter has resistance, so inserting it increases the total resistance of the loop and lowers the very current it is supposed to measure (2.0 A → 1.92 A, a 4% error). An ideal ammeter has zero resistance and changes nothing.

**Units check.** $\text{V}^2/\Omega=\text{W}$ ✓.
**Limiting cases.** $R\to0$: short circuit, $P_R\to0$ (all power in $r$). $R\to\infty$: $I\to0$, $P_R\to0$ and the voltmeter reads $\mathcal E$. A maximum in between is required ✓. Ammeter resistance $\to0$ recovers 2.0 A ✓.

> **Points a reader would look for**
> - $\Delta V_T=\mathcal E-Ir$ written for both trials; two equations, two unknowns.
> - Same current through $r$ and $R$ (series).
> - Derivative of $P_R(R)$ set to zero (or a clear argument), giving $R=r$.
> - Nonideal meter explained through its effect on total resistance.

#### u11-wp-04 — Answer key

**(a)** $I_1=8.0/4.0=2.0$ A, $I_2=6.0/1.5=4.0$ A; $\mathcal E-2r=8$, $\mathcal E-4r=6$ → $\boxed{r=1.0\ \Omega}$, $\boxed{\mathcal E=10\ \text{V}}$.

**(b)** $I=2.0$ A: $\boxed{P_R=16\ \text{W}}$, $\boxed{P_r=4.0\ \text{W}}$, output $I\mathcal E=20$ W; $\boxed{\text{fraction}=80\%}$.

**(c)** $\boxed{P_R=\dfrac{\mathcal E^2R}{(R+r)^2}}$; $dP/dR\propto(r-R)=0$ → $\boxed{R=r=1.0\ \Omega}$, $\boxed{P_{max}=\mathcal E^2/4r=25\ \text{W}}$ (50% efficiency there).

**(d)** $I=10/(4.0+1.0+0.20)=\boxed{1.92\ \text{A}}$ (ammeter); voltmeter (across R only): $\boxed{7.7\ \text{V}}$. The ammeter's resistance adds to the loop, lowering the current from the 2.0 A that flowed without it.

#### u11-wp-05 — Solution

**Setup.** Take clockwise current $I=dq/dt>0$ while the capacitor charges. Going around the loop: gain $\mathcal E$ across the battery, drop $IR$ across the resistor, drop $q/C$ across the capacitor. $\tau=RC=(20\times10^3)(50\times10^{-6})=1.0$ s.

##### (a)
At $t=0$, $q=0$, so the capacitor has no potential difference and acts like a wire: $\boxed{I_0=\mathcal E/R=9.0/20\,000=4.5\times10^{-4}\ \text{A}=0.45\ \text{mA}}$.
After a long time $I\to0$, so the capacitor has the full emf: $\boxed{Q_f=C\mathcal E=450\ \mu\text{C}}$.

##### (b)
$$\mathcal E-R\frac{dq}{dt}-\frac{q}{C}=0\quad\Rightarrow\quad \frac{dq}{C\mathcal E-q}=\frac{dt}{RC}$$
$$\int_0^{q}\frac{dq'}{C\mathcal E-q'}=\int_0^{t}\frac{dt'}{RC}\ \Rightarrow\ -\ln\frac{C\mathcal E-q}{C\mathcal E}=\frac{t}{RC}\ \Rightarrow\ \boxed{q(t)=C\mathcal E\left(1-e^{-t/RC}\right)}$$
Then $I=dq/dt=(\mathcal E/R)e^{-t/RC}$, consistent with (a).

##### (c)
$\Delta V_C=q/C=\mathcal E(1-e^{-t/\tau})=6.0$ V $\Rightarrow e^{-t/\tau}=1/3$:
$$\boxed{t=\tau\ln3=1.1\ \text{s}}$$

##### (d)
(i) The battery moves charge $Q_f$ through potential difference $\mathcal E$: $\boxed{W=Q_f\mathcal E=C\mathcal E^2=4.05\times10^{-3}\ \text{J}}$.
(ii) $\boxed{U=\tfrac12C\mathcal E^2=2.0\times10^{-3}\ \text{J}}$.
(iii) Energy conservation: $\boxed{E_R=W-U=\tfrac12C\mathcal E^2=2.0\times10^{-3}\ \text{J}}$. (Check by integration: $\int_0^\infty I^2R\,dt=\tfrac12C\mathcal E^2$ ✓.) Half the battery's work is always lost in the resistor, whatever $R$ is.

##### (e)
New time constant $\tau'=(40\times10^3)(50\times10^{-6})=2.0$ s. $q=Q_fe^{-t/\tau'}$ and $U=q^2/2C$, so $U=U_0e^{-2t/\tau'}$:
$$e^{-2t/\tau'}=0.10\ \Rightarrow\ \boxed{t=\frac{\tau'}{2}\ln10=2.3\ \text{s}}$$
(Energy decays with time constant $\tau'/2$, twice as fast as the charge.)

**Units check.** $\Omega\cdot\text{F}=(\text{V/A})(\text{C/V})=\text{C}/(\text{C/s})=\text{s}$ ✓; $\text{F}\cdot\text{V}^2=\text{C}\cdot\text{V}=\text{J}$ ✓.
**Limiting cases.** $t=0$: $q=0$ ✓; $t\to\infty$: $q\to C\mathcal E$ ✓; $R\to0$: charging is instantaneous ($\tau\to0$) but (d)(iii) still says half the energy is lost (in practice to radiation and wire heating) ✓.

> **Points a reader would look for**
> - Loop rule written first, with consistent signs; separation of variables with correct limits.
> - $t=0$: capacitor acts as a wire; $t\to\infty$: no current in the capacitor's branch.
> - $\tau=RC$ used with SI units (kΩ and μF converted).
> - Energy split by conservation, not by assuming the battery's work equals the stored energy.
> - In (e), $U\propto q^2$, so the exponent doubles.

#### u11-wp-05 — Answer key

$\tau=RC=(20\ \text{k}\Omega)(50\ \mu\text{F})=1.0$ s

**(a)** $t=0$: capacitor acts like a wire: $\boxed{I_0=\mathcal E/R=0.45\ \text{mA}}$. $t\to\infty$: $\boxed{Q=C\mathcal E=450\ \mu\text{C}}$.

**(b)** Loop: $\mathcal E-IR-q/C=0$, $I=dq/dt$ → $\boxed{\mathcal E-R\,\dfrac{dq}{dt}-\dfrac qC=0}$. Separate variables: $\int_0^q\frac{dq'}{C\mathcal E-q'}=\int_0^t\frac{dt'}{RC}$ → $\boxed{q(t)=C\mathcal E\,(1-e^{-t/RC})}$.

**(c)** $\mathcal E(1-e^{-t/\tau})=6.0$ → $e^{-t/\tau}=1/3$ → $\boxed{t=\tau\ln3=1.1\ \text{s}}$.

**(d)** (i) $W_{bat}=Q\mathcal E=C\mathcal E^2=\boxed{4.05\times10^{-3}\ \text{J}}$; (ii) $U=\tfrac12C\mathcal E^2=\boxed{2.03\times10^{-3}\ \text{J}}$; (iii) $W-U=\boxed{2.03\times10^{-3}\ \text{J}}$ (= $\int I^2R\,dt$).

**(e)** $\tau'=(40\ \text{k}\Omega)(50\ \mu\text{F})=2.0$ s; $U=U_0e^{-2t/\tau'}=0.1U_0$ → $\boxed{t=\tfrac{\tau'}{2}\ln10=2.3\ \text{s}}$.

#### u11-wp-06 — Solution

**Setup.** When the cross-section or the resistivity changes along the current's path, cut the resistor into thin pieces that the current crosses one after another. Each piece has $dR=\rho\,d\ell/A$, with $d\ell$ along the current and $A$ perpendicular to it. The pieces are in series (the same current crosses each), so $R=\int dR$.

##### (a)
A slice at $x$ of thickness $dx$ has radius $r(x)=a+\dfrac{(b-a)x}{L}$, so $dR=\dfrac{\rho\,dx}{\pi r(x)^2}$.
$$R=\int_0^L\frac{\rho\,dx}{\pi\left[a+(b-a)x/L\right]^2}=\frac{\rho L}{\pi(b-a)}\left[\frac{1}{a}-\frac{1}{b}\right]\ \Rightarrow\ \boxed{R=\frac{\rho L}{\pi ab}}$$
(substitute $u=r(x)$, $dx=\frac{L}{b-a}du$.) **Cylinder check:** $b=a$ gives $R=\rho L/(\pi a^2)=\rho L/A$ ✓. (The answer is finite as $b\to a$, even though the intermediate form has $b-a$ in a denominator.)

##### (b)
$$R=\frac{(1.5\times10^{-3})(0.040)}{\pi(1.0\times10^{-3})(2.0\times10^{-3})}=9.5\ \Omega$$
(i) $\boxed{I=\dfrac{6.0}{9.55}=0.63\ \text{A}},\quad \boxed{P=I\Delta V=3.8\ \text{W}}$.
(ii) $E=\rho J=\rho I/(\pi r^2)$:
$$\boxed{E_{\text{narrow}}=\frac{(1.5\times10^{-3})(0.628)}{\pi(1.0\times10^{-3})^2}=3.0\times10^{2}\ \text{V/m}},\qquad \boxed{E_{\text{wide}}=75\ \text{V/m}}$$
(iii) $\dfrac{dP}{dx}=I^2\dfrac{dR}{dx}=\dfrac{I^2\rho}{\pi r^2}$: same current everywhere, so it is greatest where the radius is smallest, **at the narrow end**. Ratio $\boxed{(b/a)^2=4}$. The narrow end runs hottest.

##### (c)
A thin shell between $r$ and $r+dr$: current crosses thickness $dr$ through area $A=2\pi rL$.
$$R=\int_a^b\frac{\rho(r)\,dr}{2\pi rL}=\int_a^b\frac{\rho_0 r/a}{2\pi rL}\,dr\ \Rightarrow\ \boxed{R=\frac{\rho_0(b-a)}{2\pi aL}}$$
**Check:** a thin shell $b=a+t$ ($t\ll a$) has $\rho\approx\rho_0$, $A\approx2\pi aL$, and gives $R=\rho_0t/(2\pi aL)=\rho t/A$ ✓.

##### (d)
The same total current $I$ crosses every cylindrical surface, so $J(r)=\dfrac{I}{2\pi rL}$ (outward). Then
$$E(r)=\rho(r)J(r)=\frac{\rho_0r}{a}\cdot\frac{I}{2\pi rL}=\boxed{\frac{\rho_0I}{2\pi aL}\ \text{(independent of }r)}$$
The growth of $\rho$ exactly cancels the spreading of $J$. With a uniform radial field, $V$ drops linearly with $r$: $V(r)=E\,(b-r)$, a straight line from $V(a)=\Delta V$ at $r=a$ down to $0$ at $r=b$.

> **[Figure]** V(r) for the shell: a straight line falling from Delta V at r = a to 0 at r = b, with constant slope -E ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-06_V-vs-r_solution.png))

##### (e)
$$\boxed{R=\frac{(2.0)(0.020)}{2\pi(0.010)(0.10)}=6.4\ \Omega},\qquad \boxed{E=\frac{\Delta V}{b-a}=\frac{12}{0.020}=6.0\times10^{2}\ \text{V/m}}$$
(Same as $\rho_0I/(2\pi aL)$ with $I=12/6.37=1.88$ A ✓.)

**Units check.** $\Omega\cdot\text{m}\cdot\text{m}/\text{m}^2=\Omega$ ✓ for both (a) and (c).
**Limiting cases.** (a) $b=a$ → $\rho L/A$; (c) thin shell → $\rho t/A$; and for comparison a uniform-$\rho_0$ shell would give $\rho_0\ln(b/a)/(2\pi L)=3.5\ \Omega$, less than 6.4 Ω, as it must be since our $\rho\ge\rho_0$ everywhere ✓.

> **Points a reader would look for**
> - $dR=\rho\,d\ell/A$ with $d\ell$ *along* the current and $A$ *perpendicular* to it ($2\pi rL$ for radial flow, not $\pi r^2$).
> - Slices added in series because the same current crosses each.
> - Correct $r(x)$ for the cone and correct integration limits.
> - Limit checks (cylinder, thin shell).
> - $E=\rho J$ with the local $\rho$ and $J$.

#### u11-wp-06 — Answer key

**(a)** Slice at $x$: $r(x)=a+(b-a)x/L$, $dR=\rho\,dx/(\pi r^2)$, slices in series, $R=\int_0^L dR$.
$$\boxed{R=\frac{\rho L}{\pi a b}}$$
Check: $b=a$ gives $\rho L/(\pi a^2)=\rho L/A$ (cylinder).

**(b)** $R=30/\pi=9.55\ \Omega$.
(i) $\boxed{I=0.63\ \text{A}}$, $\boxed{P=3.8\ \text{W}}$.
(ii) $E=\rho I/(\pi r^2)$: $\boxed{E_{narrow}=3.0\times10^{2}\ \text{V/m}}$, $\boxed{E_{wide}=75\ \text{V/m}}$.
(iii) $dP/dx=I^2\rho/(\pi r^2)$ is greatest at the **narrow end**; $\boxed{P'_{narrow}/P'_{wide}=(b/a)^2=4}$.

**(c)** Shell of thickness $dr$, area $2\pi rL$: $R=\int_a^b \dfrac{\rho_0 (r/a)\,dr}{2\pi rL}$
$$\boxed{R=\frac{\rho_0(b-a)}{2\pi aL}}$$

**(d)** $J=I/(2\pi rL)$, so $E=\rho J=\dfrac{\rho_0 r}{a}\dfrac{I}{2\pi rL}=\boxed{\dfrac{\rho_0 I}{2\pi aL}}$, independent of $r$. Constant $E$ means $V(r)=E(b-r)$: a straight line falling from $\Delta V$ at $r=a$ to $0$ at $r=b$.

> **[Figure]** Correct V(r): straight line from Delta V at r = a down to 0 at r = b ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/answer_keys/figures/u11-wp-06_key_d.png))

**(e)** $\boxed{R=6.4\ \Omega}$ ($=20/\pi$), $I=1.88$ A, $\boxed{E=\Delta V/(b-a)=6.0\times10^{2}\ \text{V/m}}$ (uniform).

#### u11-wp-07 — Solution

**Setup.** $R_2$ and the capacitor network sit between the same two nodes, so they always have the same potential difference $\Delta V_C$. Rules: an uncharged capacitor acts as a wire at $t=0$; a capacitor in steady state carries no current.

##### (a)
$C_2$ and $C_3$ in series: $\left(\frac13+\frac16\right)^{-1}=2.0\ \mu$F. In parallel with $C_1$:
$$\boxed{C_{eq}=4.0+2.0=6.0\ \mu\text{F}}$$

##### (b)
**(i)** At $t=0$ the uncharged capacitors have $\Delta V=0$ and act as wires, which short out $R_2$:
$$\boxed{I_{R_1}=\frac{\mathcal E}{R_1}=\frac{12}{2000}=6.0\ \text{mA}},\qquad \boxed{I_{R_2}=0}$$
**(ii)** In steady state no current enters the capacitors, so $R_1$ and $R_2$ are in series: $\boxed{I_{R_1}=\dfrac{12}{6000}=2.0\ \text{mA}}$.
**(iii)** $\Delta V_C=I R_2=(2.0\ \text{mA})(4.0\ \text{kΩ})=8.0$ V.
$$\boxed{Q_1=C_1(8.0)=32\ \mu\text{C}},\qquad \boxed{Q_2=Q_3=(2.0\ \mu\text{F})(8.0)=16\ \mu\text{C}}$$
(series capacitors carry equal charge), $\boxed{\Delta V_2=16/3.0=5.3\ \text{V},\ \ \Delta V_3=16/6.0=2.7\ \text{V}}$ (sum 8.0 V ✓; the *smaller* series capacitor takes the larger share).

##### (c)
Let $I_1$ be the current in $R_1$, $I_2$ in $R_2$, and $dq/dt$ into the network.
- Junction: $I_1=I_2+\dfrac{dq}{dt}$.
- Loop through $R_2$ and the network: $I_2R_2=\dfrac{q}{C_{eq}}$.
- Outer loop through battery, $R_1$, network: $\mathcal E-I_1R_1-\dfrac{q}{C_{eq}}=0$.

Eliminating $I_1$ and $I_2$:
$$\mathcal E=R_1\frac{dq}{dt}+q\,\frac{R_1+R_2}{R_2C_{eq}}\quad\Longrightarrow\quad \frac{dq}{dt}=\frac{1}{\tau}\left(q_f-q\right),\ \ \tau=\frac{R_1R_2}{R_1+R_2}C_{eq},\ \ q_f=\frac{R_2}{R_1+R_2}C_{eq}\mathcal E$$
Separating and integrating from $q=0$ at $t=0$:
$$\boxed{q(t)=\frac{R_2C_{eq}\mathcal E}{R_1+R_2}\left(1-e^{-t/\tau}\right)},\qquad \boxed{\tau=\frac{(2.0\ \text{kΩ})(4.0\ \text{kΩ})}{6.0\ \text{kΩ}}(6.0\ \mu\text{F})=8.0\ \text{ms}}$$
$q_f=48\ \mu$C $=32+16$ ✓. Interpretation: seen from the capacitor, the battery and the two resistors look like a source of $\frac{R_2}{R_1+R_2}\mathcal E$ behind $R_1\parallel R_2$.

##### (d)
**(i)** With S open, the battery and $R_1$ are out of the loop; the network discharges through $R_2$ only:
$\boxed{\tau'=R_2C_{eq}=(4.0\ \text{kΩ})(6.0\ \mu\text{F})=24\ \text{ms}}$ — three times longer than the charging time constant.

**(ii)** All the stored energy ends up in $R_2$:
$$\boxed{E=\tfrac12C_{eq}(\Delta V_C)^2=\tfrac12(6.0\times10^{-6})(8.0)^2=1.9\times10^{-4}\ \text{J}}$$

**(iii)** $I_{R_2}=\frac{8.0\ \text{V}}{4.0\ \text{kΩ}}e^{-t/\tau'}=(2.0\ \text{mA})e^{-t/\tau'}$. (Note $R_2$'s current does *not* jump when S opens: it depends only on $\Delta V_C$, which is continuous.)
$$e^{-t/\tau'}=\tfrac12\ \Rightarrow\ \boxed{t=\tau'\ln2=17\ \text{ms}}$$

**Units check.** $\text{kΩ}\cdot\mu\text{F}=10^{3}\cdot10^{-6}\ \text{s}=\text{ms}$ ✓; F·V² = J ✓.
**Limiting cases.** $R_2\to\infty$ (no shunt): $\tau\to R_1C_{eq}$ and $q_f\to C_{eq}\mathcal E$, the plain series RC ✓. $R_2\to0$: $q_f\to0$, the capacitor is shorted ✓.

> **Points a reader would look for**
> - Series capacitors: equal charge, voltages inversely proportional to $C$.
> - $t=0$ (capacitor as wire, $R_2$ shorted) and $t\to\infty$ (no capacitor current) pictures stated explicitly.
> - Junction rule *and* loop rule used in the derivation; DE written before solving (the CR repeatedly penalizes writing only the memorized solution).
> - Different time constants for charging (with $R_1\parallel R_2$) and discharging ($R_2$ only), with reasons.
> - Energy dissipated taken from the change in stored energy, not by integrating $I^2R$.

#### u11-wp-07 — Answer key

**(a)** $C_2,C_3$ series: $2.0\ \mu$F; parallel with $C_1$: $\boxed{C_{eq}=6.0\ \mu\text{F}}$

**(b)** (i) $t=0$: uncharged capacitors act as wires and short $R_2$: $\boxed{I_{R_1}=6.0\ \text{mA}}$, $\boxed{I_{R_2}=0}$.
(ii) Steady state, no capacitor current: $\boxed{I_{R_1}=12/6000=2.0\ \text{mA}}$.
(iii) $\Delta V_C=I R_2=8.0$ V. $\boxed{Q_1=32\ \mu\text{C}}$, $\boxed{Q_2=Q_3=16\ \mu\text{C}}$, $\boxed{\Delta V_2=5.3\ \text{V}}$, $\boxed{\Delta V_3=2.7\ \text{V}}$.

**(c)** Junction $I_1=I_2+dq/dt$; $I_2R_2=q/C_{eq}$; $\mathcal E=I_1R_1+q/C_{eq}$. Hence
$\mathcal E=R_1\dot q+q\,(R_1+R_2)/(R_2C_{eq})$, so
$$\boxed{q=\frac{R_2C_{eq}\mathcal E}{R_1+R_2}\left(1-e^{-t/\tau}\right),\quad \tau=\frac{R_1R_2}{R_1+R_2}C_{eq}=8.0\ \text{ms}}$$
Thevenin check: $V_{th}=8$ V, $R_{th}=R_1\parallel R_2=1.33$ kΩ, $\tau=R_{th}C_{eq}=8.0$ ms; $q_f=48\ \mu$C.

**(d)** (i) Battery branch open: $\boxed{\tau'=R_2C_{eq}=24\ \text{ms}}$.
(ii) $\boxed{U=\tfrac12C_{eq}(8.0)^2=1.9\times10^{-4}\ \text{J}}$ (192 μJ), all in $R_2$.
(iii) $I_{R_2}=(2.0\ \text{mA})e^{-t/24\text{ ms}}=1.0$ mA: $\boxed{t=\tau'\ln2=17\ \text{ms}}$.

#### u11-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

##### Worked solution

**Physics.** The voltmeter reads the terminal voltage $\Delta V_T=\mathcal E-Ir$. The internal resistance is simply in series with $R$, so the loop behaves as an RC circuit with total resistance $R+r$.

**A(i).** At $t=0$ the capacitor is uncharged, $\Delta V_C=0$, so it acts like a wire: $I_0=\dfrac{\mathcal E}{R+r}$.
$$\Delta V_T=\mathcal E-I_0r\ \Rightarrow\ \boxed{\Delta V_T(0)=\frac{\mathcal E R}{R+r}}$$
**A(ii).** Long after, the capacitor is fully charged and $I=0$, so there is no drop across $r$: $\boxed{\Delta V_T=\mathcal E}$.

**B.** Kirchhoff's loop rule, with $I=dq/dt$:
$$\sum\Delta V=0:\quad \mathcal E-Ir-IR-\frac{q}{C}=0$$
Differentiate with respect to time ($\mathcal E$ constant, $dq/dt=I$):
$$-(R+r)\frac{dI}{dt}-\frac{I}{C}=0\ \Rightarrow\ \int_{I_0}^{I}\frac{dI'}{I'}=-\int_0^t\frac{dt'}{(R+r)C}$$
$$\ln\frac{I}{I_0}=-\frac{t}{(R+r)C}\ \Rightarrow\ \boxed{I(t)=\frac{\mathcal E}{R+r}\,e^{-t/(R+r)C}}$$

**C.** $\Delta V_T(t)=\mathcal E-I(t)r=\mathcal E-\dfrac{\mathcal E r}{R+r}e^{-t/(R+r)C}$.

> **[Figure]** Solution sketch: Delta V_T starts at a nonzero value R E/(R+r) (drawn for R = 3r) at t = 0, increases with decreasing slope (concave down) and approaches E asymptotically; time constant (R+r)C marked ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-08_VT-vs-t_solution.png))

Features: starts at a positive value *below* $\mathcal E$; increases; concave down; approaches $\mathcal E$ asymptotically without exceeding it.

**D.** Energy approach. In charging, the battery's emf does work $Q\mathcal E=C\mathcal E^2$ (final charge $Q=C\mathcal E$, since $\Delta V_C\to\mathcal E$); the capacitor stores $\tfrac12C\mathcal E^2$; the remaining $\tfrac12C\mathcal E^2$ is dissipated in $r$ and $R$. The same current passes through both at every instant, so $P_r/P_R=I^2r/I^2R=r/R$ at every instant, and the dissipated energy divides in the same ratio:
$$\boxed{E_r=\frac{r}{R+r}\cdot\frac12C\mathcal E^2=\frac{C\mathcal E^2r}{2(R+r)}}$$
(Integration gives the same: $E_r=\int_0^\infty I^2r\,dt=\dfrac{\mathcal E^2r}{(R+r)^2}\cdot\dfrac{(R+r)C}{2}$.)

**Units check.** $(R+r)C$ in s ✓; $C\mathcal E^2$ in J ✓; A(i) in V ✓.
**Limiting cases.** $r\to0$: $\Delta V_T=\mathcal E$ at all times (flat graph) and $E_r\to0$ ✓. $R\to0$: all of the $\tfrac12C\mathcal E^2$ is dissipated in the battery and $\Delta V_T(0)\to0$ ✓.

##### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For indicating $\Delta V_T(0)=\dfrac{\mathcal E R}{R+r}$ or equivalent (e.g. $\mathcal E-\dfrac{\mathcal E r}{R+r}$). *Scoring note: an answer of $\mathcal E$ earns no credit for A1.* |
| | A2 | For indicating $\Delta V_T=\mathcal E$ a long time after the switch is closed. |
| B | B1 | For a multistep derivation that includes Kirchhoff's loop rule written for this circuit, with the internal resistance included, e.g. $\mathcal E-I(R+r)-\dfrac{q}{C}=0$. |
| | B2 | For correctly separating variables and integrating with appropriate limits (or substituting a trial solution and showing it satisfies the equation and initial condition). |
| | B3 | For an exponential with time constant $(R+r)C$. |
| | B4 | For a correct expression, $I=\dfrac{\mathcal E}{R+r}e^{-t/(R+r)C}$. *Scoring note: a correct answer with no supporting derivation earns B3 and B4 only if B1 is earned.* |
| C | C1 | For a curve that begins at a nonzero value less than $\mathcal E$ at $t=0$ and increases. *Scoring note: earned for consistency with an incorrect answer to A(i) if that answer is nonzero and less than $\mathcal E$.* |
| | C2 | For a curve that is concave down and approaches $\mathcal E$ asymptotically. |
| D | D1 | For indicating that the energy dissipated in both resistances together is $\tfrac12C\mathcal E^2$ (battery work $C\mathcal E^2$ minus stored energy), OR for an integral of $I^2r$ over $0\le t<\infty$ using the current from Part B. |
| | D2 | For a correct expression, $E_r=\dfrac{C\mathcal E^2r}{2(R+r)}$. *Scoring note: earned for consistency with an incorrect exponential current from Part B.* |
| | | **Total: 10 points** |

**Example response for D:** "The battery does work $Q\mathcal E=C\mathcal E^2$ and the capacitor stores $\tfrac12C\mathcal E^2$, so $\tfrac12C\mathcal E^2$ is dissipated. $r$ and $R$ carry the same current, so they share that energy in the ratio $r:R$; the battery gets the fraction $r/(R+r)$."

##### Common mistakes (drawn from Chief Reader commentary)
- Writing the memorized charging solution without the loop rule. The 2022 report (Set 1, Q2) found most students did not start from the loop rule and Ohm's law; the 2023 reports (Q3) found many wrote the generic RC solution instead of a differential equation.
- Assuming the battery's work equals the stored energy, or integrating power the long way. The 2023 reports (Q3 e) pointed to "energy dissipated = change in stored energy" as the efficient route.
- Sketches not consistent with the earlier parts; the 2025 report asked for sketches built from derived expressions.

##### Typical errors
- Saying the voltmeter always reads $\mathcal E$ because it is "across the battery": it reads the *terminal* voltage, which depends on the current.
- Time constant $RC$ instead of $(R+r)C$: every resistance in the charging loop counts.
- Sketches that start at zero or at $\mathcal E$, or that overshoot $\mathcal E$.

#### u11-wp-08 — Answer key (MR, 10 points)

**A(i)** $t=0$: capacitor acts as a wire, $I_0=\mathcal E/(R+r)$, $\Delta V_T=\mathcal E-I_0r=\boxed{\dfrac{\mathcal E R}{R+r}}$
**A(ii)** $I=0$: $\boxed{\Delta V_T=\mathcal E}$

**B** Loop rule: $\mathcal E-Ir-IR-q/C=0$; differentiate ($\dot q=I$): $(R+r)\,dI/dt=-I/C$; separate and integrate:
$$\boxed{I=\frac{\mathcal E}{R+r}\,e^{-t/[(R+r)C]}}$$

**C** $\Delta V_T=\mathcal E-Ir=\mathcal E\left[1-\dfrac{r}{R+r}e^{-t/(R+r)C}\right]$: starts at $\mathcal ER/(R+r)$, rises, concave down, asymptote $\mathcal E$.

> **[Figure]** Correct sketch of Delta V_T versus t ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/answer_keys/figures/u11-wp-08_key_C.png))

**D** Total dissipated $=C\mathcal E^2-\tfrac12C\mathcal E^2=\tfrac12C\mathcal E^2$, shared in ratio $r:R$ (same current):
$$\boxed{E_r=\frac{C\mathcal E^2 r}{2(R+r)}}$$
(Check: $\int_0^\infty I^2r\,dt$ gives the same.)

| Part | Point | Criterion |
|---|---|---|
| A | A1 | $\Delta V_T(0)=\mathcal ER/(R+r)$ |
| A | A2 | $\Delta V_T=\mathcal E$ at long times |
| B | B1 | Loop rule including $r$ |
| B | B2 | Separation and integration with limits |
| B | B3 | Time constant $(R+r)C$ |
| B | B4 | Correct $I(t)$ |
| C | C1 | Starts nonzero below $\mathcal E$, increasing |
| C | C2 | Concave down, asymptote $\mathcal E$ |
| D | D1 | Energy dissipated $=\tfrac12C\mathcal E^2$ or integral of $I^2r$ |
| D | D2 | $E_r=C\mathcal E^2r/[2(R+r)]$ |
| | | **Total 10** |

#### u11-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

##### Worked solution

**A.** The resistor and capacitor are the only elements in the loop, so $\Delta V_R=\Delta V_C=q/C$ and
$$P=\frac{(\Delta V_R)^2}{R}=\frac{q^2}{RC^2}\ \propto\ q^2.$$
- $t=t_1$: $q=Q_0/2$, so $P=P_0/4$ → **2 grid units**.
- $t=2t_1$: the charge halves again in each equal interval $t_1$ (exponential decay; see B), so $q=Q_0/4$ and $P=P_0/16$ → **0.5 grid unit**.
- $t\to\infty$: $q\to0$ → **"0"**.

> **[Figure]** Solution bar chart: t = 0 bar 8 units, t1 bar 2 units, 2t1 bar 0.5 unit, t to infinity column marked 0 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-09_bars_solution.png))

**B.** Loop rule around the circuit, with $I=-dq/dt$ (the charge on the capacitor decreases as current flows):
$$\sum\Delta V=0:\quad \frac{q}{C}-IR=0\ \Rightarrow\ \frac{q}{C}+R\frac{dq}{dt}=0$$
$$\int_{Q_0}^{q}\frac{dq'}{q'}=-\int_0^t\frac{dt'}{RC}\ \Rightarrow\ \ln\frac{q}{Q_0}=-\frac{t}{RC}\ \Rightarrow\ \boxed{q(t)=Q_0e^{-t/RC}}$$
(So $t_1=RC\ln2$, and $q(2t_1)=Q_0/4$, confirming Part A.)

**C.** $P=I^2R$ with $I=\dfrac{Q_0}{RC}e^{-t/RC}$:
$$P(t)=\frac{Q_0^2}{RC^2}e^{-2t/RC}=P_0e^{-2t/RC}$$
The curve starts at $P_0$, decreases, is concave up, and approaches zero asymptotically; it drops faster than $q$ does (to $P_0/e^2\approx0.14P_0$ at $t=RC$).

> **[Figure]** Solution: solid curve P0 e^(-2t/RC) from P0 decaying toward zero (resistance R); dashed curve starting at P0/2 decaying more slowly, P0/2 e^(-t/RC) (resistance 2R); the areas under the two curves are equal, Q0^2/2C ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-09_P-vs-t_solution.png))

**D(i).** With $2R$: the initial current halves, so $P_0'=\dfrac{(Q_0/C)^2}{2R}=\dfrac{P_0}{2}$, and the time constant doubles to $2RC$, so the power decays as $e^{-t/RC}$. Dashed curve: starts at $P_0/2$, decays more slowly, and crosses above the solid curve at later times.

**D(ii).** $\boxed{\text{Equal.}}$ The area under a $P$–$t$ graph is the energy dissipated. The dashed curve starts at half the height but decays at half the rate, so its area equals the solid curve's area. Both equal the energy the capacitor stored initially, $\dfrac{Q_0^2}{2C}$, because in each case the capacitor ends with no charge and all of that energy has gone into the resistor; the resistance only changes how quickly it is dissipated.

**Units check.** $\dfrac{\text{C}^2}{\Omega\,\text{F}^2}=\dfrac{\text{V}^2}{\Omega}=\text{W}$ ✓; area $P_0\cdot RC/2=\dfrac{Q_0^2}{2C}$ in J ✓.
**Limiting cases.** $t=0$: $q=Q_0$ ✓. $R\to\infty$: the capacitor never discharges ($\tau\to\infty$) and $P_0\to0$, yet the area stays $Q_0^2/2C$ (spread over an infinitely long time) ✓.

##### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For drawing a bar at $t_1$ that is one-fourth the height of the bar at $t=0$ (2 units). |
| | A2 | For drawing a bar at $2t_1$ that is one-fourth the height of the bar at $t_1$ (0.5 unit). *Scoring note: earned for consistency if the $t_1$ bar is incorrect but $2t_1$ is one-fourth of it, or if both bars follow a consistent factor greater than 2.* |
| | A3 | For writing "0" (or no bar) at $t\to\infty$. |
| B | B1 | For a multistep derivation that includes Kirchhoff's loop rule, $\dfrac{q}{C}-IR=0$ or equivalent ($\sum\Delta V=0$). |
| | B2 | For relating the current to the rate of change of charge with the correct sign, $I=-\dfrac{dq}{dt}$, giving $\dfrac{dq}{dt}=-\dfrac{q}{RC}$. |
| | B3 | For separating variables and integrating with limits $Q_0$ to $q$ and $0$ to $t$. |
| | B4 | For a correct expression, $q=Q_0e^{-t/RC}$. |
| C | C1 | For a curve that starts at $P_0$ at $t=0$ and decreases. |
| | C2 | For a curve that is concave up and approaches $P=0$ asymptotically. |
| | C3 | For a curve consistent with $e^{-2t/RC}$: well below $P_0/2$ at $t=RC$ (between about $0.1P_0$ and $0.2P_0$) and very near zero by $t=3RC$. *Scoring note: earned for consistency with an exponential $q(t)$ from Part B other than the correct one.* |
| D | D1 | For a dashed curve that starts at $P_0/2$ and decays more slowly than the solid curve (above the solid curve at late times), AND for indicating that the energies are equal. |
| | D2 | For a justification that references the areas under the two curves (smaller initial power but slower decay) and that, in both cases, the energy dissipated equals the energy initially stored in the capacitor, $\dfrac{Q_0^2}{2C}$. |
| | | **Total: 12 points** |

**Example response for D(ii):** "Equal. The energy dissipated is the area under each $P$–$t$ curve. With $2R$ the power starts at half the value but takes twice as long to decay, so the areas are the same. Either way the capacitor loses all its stored energy $Q_0^2/2C$ to the resistor."

##### Common mistakes (drawn from Chief Reader commentary)
- Bars at $t_1$ drawn at half height (treating $P$ like $q$). The 2025 Chief Reader report (Q2, bar chart of emf) stressed reading functional dependence such as $P\propto\mathcal E^2$ before drawing bars; here $P\propto q^2$.
- Typical error: writing $I=+dq/dt$ and getting a growing exponential.
- Sketches not built from the derived expression (2025 report, Q2 C): the curve must follow $e^{-2t/RC}$ from Part B.

##### Typical errors
- Assuming the charge falls linearly, which puts $q=0$ at $2t_1$ and a "0" bar in that column.
- Sketching $P$ with time constant $RC$ (like $q$) instead of $RC/2$, inconsistent with Part A.
- In D, claiming a larger resistance "dissipates more energy because $P=I^2R$" without noticing that $I$ is smaller, or ignoring that the energy available is fixed by the capacitor.

#### u11-wp-09 — Answer key (TBR, 12 points)

**A** $P=(q/C)^2/R\propto q^2$. $t_1$: $q=Q_0/2$, $P=P_0/4$ (**2 grid lines**). $2t_1$: $q=Q_0/4$, $P=P_0/16$ (**0.5 grid line**). $t\to\infty$: **0**.

> **[Figure]** Correct bar chart: 8, 2, 0.5, 0 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/answer_keys/figures/u11-wp-09_key_A.png))

**B** Loop rule: $q/C-IR=0$ with $I=-dq/dt$: $dq/dt=-q/RC$, so
$$\boxed{q=Q_0e^{-t/RC}}$$

**C** $P=P_0e^{-2t/RC}$: starts at $P_0$, concave up, $0.14P_0$ at $t=RC$, near 0 by $3RC$.

**D(i)** With $2R$: $P_0'=P_0/2$, $\tau=2RC$: dashed curve $\tfrac12P_0e^{-t/RC}$, starts at $P_0/2$, decays more slowly, crosses the solid curve at $t=RC\ln2$.

> **[Figure]** Correct P(t): solid for R, dashed for 2R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/answer_keys/figures/u11-wp-09_key_CD.png))

**D(ii)** $\boxed{\text{Equal}}$. Area under each curve is $P_0RC/2$, the energy dissipated; both equal $Q_0^2/2C$, the energy initially stored.

| Part | Point | Criterion |
|---|---|---|
| A | A1 | $t_1$ bar is 1/4 of the $t=0$ bar |
| A | A2 | $2t_1$ bar is 1/4 of the $t_1$ bar |
| A | A3 | "0" at $t\to\infty$ |
| B | B1 | Loop rule |
| B | B2 | $I=-dq/dt$, giving $dq/dt=-q/RC$ |
| B | B3 | Separate and integrate with limits |
| B | B4 | $q=Q_0e^{-t/RC}$ |
| C | C1 | Starts at $P_0$, decreasing |
| C | C2 | Concave up, asymptote 0 |
| C | C3 | Consistent with $e^{-2t/RC}$ |
| D | D1 | Dashed curve correct and "equal" |
| D | D2 | Justification by equal areas / energy $Q_0^2/2C$ |
| | | **Total 12** |

#### u11-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

##### Worked solution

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

> **[Figure]** Graph of ln(Delta V_C / 1 V) versus t (s): five points lying close to a straight line with negative slope; best-fit line with intercept about 2.20; two points read from the line marked at (1.0 s, 1.99) and (9.0 s, 0.28) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-10_graph_solution.png))

**D.** Slope, read from two well-separated points that lie on the drawn line itself:
$$\text{slope}=\frac{0.28-1.99}{9.0\ \text{s}-1.0\ \text{s}}=-0.214\ \text{s}^{-1}$$
$$\text{slope}=-\frac{1}{RC_2}\ \Rightarrow\ C_2=\frac{-1}{R\,(\text{slope})}=\frac{1}{(47.0\times10^3\ \Omega)(0.214\ \text{s}^{-1})}\ \Rightarrow\ \boxed{C_2\approx1.0\times10^{-4}\ \text{F}=100\ \mu\text{F}}$$
(A least-squares fit gives slope $-0.213\ \text{s}^{-1}$ and $C_2=99.8\ \mu$F; the intercept $2.20$ means $\Delta V_0=e^{2.20}\approx9.0$ V, a 9 V source, as expected.)

**Units check.** $\Omega\cdot\text{s}^{-1}$ in the denominator: $1/(\Omega/\text{s})=\text{s}/\Omega=\text{F}$ ✓.
**Sanity / limiting case.** $\tau=RC_2\approx4.7$ s; the voltage should drop by $e^{-2/4.7}=0.65$ every 2 s: $5.85\to3.88$ is a factor 0.66 ✓. In Experiment 1, $R\to0$ must give $t_{1/2}\to0$, so that line should pass close to the origin ✓.

##### Scoring guideline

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

##### Common mistakes (drawn from Chief Reader commentary)
- Drawing a circuit that charges but cannot discharge (everything in one loop). The 2022 report (Set 1, Q2) found fewer than half drew a circuit that could do both; the 2022 Set 2 report (Q2) found the same.
- Voltmeter in series instead of across the capacitor (2022 Set 1, Q2; 2025 Q3).
- Substituting single data points instead of using the slope of the best-fit line, and not linking the slope to $RC$ (2022 Set 1, Q2). The 2024 Set 1 report (RL lab, Q2) also noted students using "the slope of the exponential" instead of linearizing.
- Saying an instrument "calculates" a quantity, or changing two variables in the same series (2025 Q3).
- Axis labels without units (2025 Q3).

##### Typical errors
- Plotting $\Delta V_C$ against $t$ and drawing a straight line through a curve.
- Forgetting to convert kΩ to Ω, or reporting a negative capacitance from the negative slope.
- Taking the logarithm of a quantity with units without dividing by 1 V (accepted, but write the label carefully).

#### u11-wp-10 — Answer key (LAB, 10 points)

**A(i)** Charge fully (S to 1). Discharge through one resistor (S to 2), start the stopwatch, stop it when the voltmeter reads $\Delta V_0/2$. Record $R$ and $t_{1/2}$; repeat for all five resistors. (Alternative: one resistor, $\Delta V_C$ at several times.)
**A(ii)** Repeat each timing and average; recharge fully each time.
**B(i)** Vertical $t_{1/2}$ (s), horizontal $R$ ($\Omega$).
**B(ii)** $t_{1/2}=RC_1\ln2$: line through the origin, slope $=C_1\ln2$, so $C_1=\text{slope}/\ln2$.

**C(i)** Vertical $\ln(\Delta V_C/1\ \text{V})$, horizontal $t$ (s). $\ln\Delta V_C=\ln\Delta V_0-t/(RC_2)$.
**C(ii)–(iii)**

| $t$ (s) | 2.0 | 4.0 | 6.0 | 8.0 | 10.0 |
|---|---|---|---|---|---|
| $\ln(\Delta V_C/1\ \text{V})$ | 1.766 | 1.356 | 0.912 | 0.507 | 0.058 |

> **[Figure]** Correct graph: points on a straight line, slope -0.213 per s, intercept 2.20 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/answer_keys/figures/u11-wp-10_key_C.png))

**D** Least-squares slope $-0.213\ \text{s}^{-1}$ (intercept 2.20, $\Delta V_0=9.0$ V):
$$\boxed{C_2=\frac{1}{R\,|\text{slope}|}=\frac{1}{(47.0\times10^3)(0.213)}\approx 1.00\times10^{-4}\ \text{F}=100\ \mu\text{F}}$$

| Part | Point | Criterion |
|---|---|---|
| A | A1 | Valid measurement procedure with instruments named |
| A | A2 | Reasonable way to reduce uncertainty |
| B | B1 | Quantities giving a straight line |
| B | B2 | Relates $C_1$ to slope |
| C | C1 | Quantities giving a linear graph |
| C | C2 | Axes labeled with units, linear scale |
| C | C3 | Data points plotted correctly |
| C | C4 | Best-fit line follows the trend |
| D | D1 | Slope $=-1/(RC_2)$ |
| D | D2 | $C_2$ in the accepted range |
| | | **Total 10** |

---

## Reference: official equation sheet (transcribed)

### Equation Sheet Notes (AP Physics C: E&M)

**Source:** the official reference information, CED Appendix V.1 (pp. 178-181), copy at `02_past_frqs/_local_pdfs/equation_sheet.pdf`. Transcribed from the rendered page images (the text layer mangles formulas). College Board material; this file is a student study aid.

**Read this first.** The sheet is a *reminder list*, not a toolbox. It has no derived results (no field of a sheet or line, no spherical-capacitor $C$, no RC solutions). Anything in Part B you must memorize or re-derive in under a minute.

The booklet also contains a full **Mechanics page** (p. 180) that you may use, e.g. $a_c=v^2/r$, $F_x=-dU/dx$, $T=2\pi/\omega=1/f$, $\vec\tau=\vec r\times\vec F$, $x=x_{\max}\cos(\omega t+\phi)$ (verified against sheet p. 4 by coordinator, 2026-12-12).

Conventions printed on the sheet: inertial frame; no friction/air resistance; ideal strings, springs, batteries, wires, meters; $V=0$ at infinity for an isolated point charge; current direction = direction positive charge would drift; resistors and bulbs are ohmic; **capacitors are air-filled ($\kappa=1.0$)** unless stated.

---

#### Part A. What IS on the sheet

##### A0. Constants and conversions

| Quantity | Value |
|---|---|
| Coulomb constant | $k=\dfrac{1}{4\pi\varepsilon_0}=9.0\times10^{9}\ \mathrm{N\,m^2/C^2}$ |
| Vacuum permittivity | $\varepsilon_0=8.85\times10^{-12}\ \mathrm{C^2/(N\,m^2)}$ |
| Vacuum permeability | $\mu_0=4\pi\times10^{-7}\ \mathrm{(T\,m)/A}$ |
| Proton mass | $m_p=1.67\times10^{-27}$ kg |
| Neutron mass | $m_n=1.67\times10^{-27}$ kg |
| Electron mass | $m_e=9.11\times10^{-31}$ kg |
| Elementary charge | $e=1.60\times10^{-19}$ C |
| Electron volt | $1\ \mathrm{eV}=1.60\times10^{-19}$ J |
| Speed of light | $c=3.00\times10^{8}$ m/s |
| Atomic mass unit | $1\ \mathrm u=1.66\times10^{-27}\ \mathrm{kg}=931\ \mathrm{MeV}/c^2$ |
| Gravitational constant | $G=6.67\times10^{-11}\ \mathrm{m^3/(kg\,s^2)}$ |
| Gravity at Earth's surface | $g=9.8\ \mathrm{m/s^2}$ (equivalently $9.8$ N/kg) |

Unit symbols listed: A, C, eV, F, H, Hz, J, kg, m, N, $\Omega$, s, T, V, W. Prefixes: tera $10^{12}$, giga $10^{9}$, mega $10^{6}$, kilo $10^{3}$, centi $10^{-2}$, milli $10^{-3}$, micro $10^{-6}$, nano $10^{-9}$, pico $10^{-12}$.

Trig table (exact values on sheet): $\sin/\cos/\tan$ at $0^\circ,30^\circ,37^\circ,45^\circ,53^\circ,60^\circ,90^\circ$ (37-53-90 triangle: $\sin37^\circ=3/5$, $\cos37^\circ=4/5$, $\tan37^\circ=3/4$).

##### A1. Unit 8: Electric Charges, Fields, and Gauss's Law

| Sheet equation | When to use / when NOT to use |
|---|---|
| $\left|\vec F_E\right|=\dfrac{1}{4\pi\varepsilon_0}\dfrac{\left|q_1q_2\right|}{r^2}=k\dfrac{\left|q_1q_2\right|}{r^2}$ | Use for two **point** charges (or uniform spheres, outside). Magnitude only; get direction from signs. NOT for extended objects unless you integrate. |
| $\vec E=\dfrac{\vec F_E}{q}$ | Definition of field; use to convert between force and field. $q$ is the test charge; it does not change $\vec E$. |
| $\vec E=\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\dfrac{dq}{r^2}\,\hat r$ | Continuous distributions (ring, arc, finite rod). $\hat r$ points from the source element to the field point, so it is a **vector** integral: use symmetry to cancel components. Do not integrate $dq/r^2$ as a scalar when components cancel. |
| $\Phi_E=\displaystyle\int\vec E\cdot d\vec A$ | Flux through any surface. Reduces to $EA\cos\theta$ only when $E$ is uniform over a flat surface. |
| $\displaystyle\oint\vec E\cdot d\vec A=\dfrac{q_{\text{enc}}}{\varepsilon_0}$ | Gauss's law; always true, but only *solves for $E$* with spherical, cylindrical, or planar symmetry. Surface must be **closed**. $q_{\text{enc}}$ is charge, not charge density. |
| $Q_{\text{total}}=\displaystyle\int\rho(r)\,dV$ | Find $q_{\text{enc}}$ for non-uniform volume charge. Use the right $dV$: $4\pi r^2dr$ (sphere), $2\pi r\ell\,dr$ (cylinder). |

(The sheet's $\rho$ is overloaded: charge density here, resistivity in Unit 11. Check context.)

##### A2. Unit 9: Electric Potential

| Sheet equation | When to use / when NOT to use |
|---|---|
| $U_E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r}$ | Potential energy of **two** point charges, zero at infinity; **signed** (no absolute values). For several charges, sum over **pairs**. |
| $V=\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\dfrac{dq}{r}$ | Potential of a continuous distribution. A **scalar** integral (no direction headaches). Assumes $V=0$ at infinity, so NOT valid directly for infinite line charges (diverges). |
| $\Delta V=-\displaystyle\int_a^b\vec E\cdot d\vec r$ | Potential difference from a known $E(r)$; do it region by region. Sign: moving against $\vec E$ raises $V$. |
| $E_x=-\dfrac{dV}{dx}$ | Field from a known $V(x)$ (one component at a time). Slope of $V$, not value of $V$: $V=0$ does not mean $E=0$. |
| $\Delta U_E=q\,\Delta V$ | Energy change of a charge moved through $\Delta V$; combine with $\Delta K+\Delta U=0$. Keep the sign of $q$. |

##### A3. Unit 10: Conductors and Capacitors

| Sheet equation | When to use / when NOT to use |
|---|---|
| $C=\dfrac{Q}{\Delta V}$ | Definition; always valid. $C$ depends on geometry (and dielectric) only, not on $Q$ or $\Delta V$. |
| $C=\dfrac{\kappa\varepsilon_0A}{d}$ | **Parallel plate** only (small $d$, edge effects ignored); $\kappa$ fills the whole gap. NOT for partial fills (treat as series/parallel pieces), spherical, or cylindrical. |
| $U_C=\dfrac12Q\,\Delta V$ | Energy stored. Sheet gives only this form; combine with $C=Q/\Delta V$ to get $\frac12C\Delta V^2$ and $\frac{Q^2}{2C}$ (see Part B). |
| $\kappa=\dfrac{\varepsilon}{\varepsilon_0}$ | Defines dielectric constant. $\kappa\ge1$. Inserting a dielectric multiplies $C$ by $\kappa$ at fixed geometry. |
| $C_{\text{eq,p}}=\sum_iC_i$ | Parallel capacitors (same $\Delta V$). Opposite of resistors. |
| $\dfrac{1}{C_{\text{eq,s}}}=\sum_i\dfrac{1}{C_i}$ | Series capacitors (same $Q$). Opposite of resistors. |

Conductor facts (E = 0 inside, equipotential, charge on surface) are **not** equations; they are reasoning tools tested in 10.1-10.2.

##### A4. Unit 11: Electric Circuits

| Sheet equation | When to use / when NOT to use |
|---|---|
| $I=\dfrac{dq}{dt}$ | Definition of current; use when $q(t)$ is given or for charging/discharging. |
| $I=\displaystyle\int\vec J\cdot d\vec A$ | Current from a (possibly non-uniform) current density, e.g. $J(r)$ in a cylindrical wire. Use $dA=2\pi r\,dr$. NOT $J A$ unless $J$ is uniform. |
| $\vec E=\rho\vec J$ | Microscopic Ohm's law; $\rho$ is **resistivity** here. |
| $R=\dfrac{\rho\ell}{A}$ | Resistance of a uniform wire. If $\rho$ or $A$ varies along the length, integrate $dR=\rho\,d\ell/A$ and add. |
| $I=\dfrac{\Delta V}{R}$ | Ohm's law, for ohmic elements (the sheet says resistors and bulbs are ohmic). |
| $P=I\,\Delta V$ | Power delivered to or by any element. Use with Ohm's law for $I^2R$ and $\Delta V^2/R$ (Part B). |
| $R_{\text{eq,s}}=\sum_iR_i$ | Series (same $I$). |
| $\dfrac{1}{R_{\text{eq,p}}}=\sum_i\dfrac{1}{R_i}$ | Parallel (same $\Delta V$). |
| $\tau=R_{\text{eq}}C_{\text{eq}}$ | RC time constant. $R_{\text{eq}}$ is what the capacitor "sees" with sources replaced by their internal resistance (zero for ideal batteries). The sheet gives **only** $\tau$, not the $q(t)$ or $I(t)$ solutions. |

Kirchhoff's loop and junction rules are **not** on the sheet as equations (see Part B).

##### A5. Unit 12: Magnetic Fields and Electromagnetism

| Sheet equation | When to use / when NOT to use |
|---|---|
| $\displaystyle\oint\vec B\cdot d\vec A=0$ | Gauss's law for magnetism: no magnetic monopoles; field lines form closed loops. Conceptual constraint, not a way to find $B$. |
| $\vec F_B=q\,(\vec v\times\vec B)$ | Force on a moving point charge. Always $\perp\vec v$, so does no work and cannot change speed. NOT for a charge at rest. Flip direction for negative $q$. |
| $d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,(d\vec\ell\times\hat r)}{r^2}$ | Biot-Savart: field from a current element. Use when symmetry is too low for Ampere's law (finite segment, loop axis, arc center). $\hat r$ from element to field point. |
| $\vec F_B=\displaystyle\int I\,(d\vec\ell\times\vec B)$ | Force on a current-carrying wire; for a straight wire in uniform $B$ gives $I\ell B\sin\theta$. |
| $\displaystyle\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$ | Ampere's law, for long straight wires, long solenoids, thick cylindrical conductors/slabs with symmetric $J$. NOT for a finite wire or a loop (no symmetry). $I_{\text{enc}}$ may require $\int\vec J\cdot d\vec A$. |
| $B_{\text{sol}}=\mu_0nI$ | **Ideal long solenoid, inside only**; $n$ = turns per unit length. NOT outside (about $0$) and not near the ends. |

Note: the sheet's $\mu_0$ here, and $\mu_{\text{core}}$ in $L_{\text{sol}}$, share the symbol $\mu$ (magnetic permeability).

##### A6. Unit 13: Electromagnetic Induction

| Sheet equation | When to use / when NOT to use |
|---|---|
| $\Phi_B=\displaystyle\int\vec B\cdot d\vec A$ | Magnetic flux; reduces to $BA\cos\theta$ for uniform $B$ over a flat loop. Angle is between $\vec B$ and the **normal** to the loop. |
| $\mathcal E=\displaystyle\oint\vec E\cdot d\vec\ell=-\dfrac{d\Phi_B}{dt}$ | Faraday's law in full form; the induced field is non-conservative. The minus sign is Lenz's law: use it only for the direction (induced current opposes the flux *change*). |
| $\left|\mathcal E_{\text{sol}}\right|=N\left|\dfrac{d\Phi_B}{dt}\right|$ | Coil of $N$ turns; $\Phi_B$ is flux through **one** turn. |
| $L_{\text{sol}}=\dfrac{\mu_{\text{core}}N^2A}{\ell}$ | Inductance of a long solenoid ($N$ total turns, core permeability $\mu_{\text{core}}$). Ideal long solenoid only. |
| $U_L=\dfrac12LI^2$ | Energy stored in an inductor's magnetic field. |
| $\mathcal E=-L\dfrac{dI}{dt}$ | Self-induced emf. Voltage across an ideal inductor depends on $dI/dt$, not on $I$. |
| $\tau=\dfrac{L}{R_{\text{eq}}}$ | LR time constant. Only $\tau$ is given, not $I(t)$. |
| $\omega_{LC}=\dfrac{1}{\sqrt{LC}}$ | Angular frequency of an ideal LC oscillator ($f=\omega/2\pi$). Ideal (no resistance) only. |

##### A7. Math and geometry on the sheet (relevant to E&M)

- **Geometry:** rectangle $A=bh$; triangle $A=\tfrac12bh$; circle $A=\pi r^2$, $C=2\pi r$, $s=r\theta$; rectangular solid $V=\ell wh$; cylinder $V=\pi r^2\ell$, $S=2\pi r\ell+2\pi r^2$; sphere $V=\tfrac43\pi r^3$, $S=4\pi r^2$; right triangle $a^2+b^2=c^2$, $\sin\theta=a/c$, $\cos\theta=b/c$, $\tan\theta=a/b$.
  *Trap:* the cylinder surface area includes both end caps. A Gaussian cylinder's curved area is only $2\pi r\ell$.
- **Vectors:** $\vec A\cdot\vec B=AB\cos\theta$; $|\vec A\times\vec B|=AB\sin\theta$; $\vec r=A\hat i+B\hat j+C\hat k$; component addition of vectors.
- **Calculus:** $\frac{df}{dx}=\frac{df}{du}\frac{du}{dx}$; $\frac{d}{dx}x^n=nx^{n-1}$; $\frac{d}{dx}e^{ax}=ae^{ax}$; $\frac{d}{dx}\ln ax=\frac1x$; $\frac{d}{dx}\sin ax=a\cos ax$; $\frac{d}{dx}\cos ax=-a\sin ax$; $\int x^ndx=\frac{1}{n+1}x^{n+1}$ ($n\ne-1$); $\int e^{ax}dx=\frac1ae^{ax}$; $\int\frac{dx}{x+a}=\ln|x+a|$; $\int\cos ax\,dx=\frac1a\sin ax$; $\int\sin ax\,dx=-\frac1a\cos ax$.
  *Not on the sheet:* $\int\frac{dx}{(x^2+a^2)^{3/2}}$ and $\int\frac{x\,dx}{(x^2+a^2)^{3/2}}$ (finite rod, ring, disk), and $\int\frac{dx}{\sqrt{x^2+a^2}}$. Know the first two or the substitution $x=a\tan\theta$. Also no integration by parts and no $\int\ln$.
- **Identities:** $\log(a\cdot b^x)=\log a+x\log b$; $\sin^2\theta+\cos^2\theta=1$; $\sin2\theta=2\sin\theta\cos\theta$; $\frac{\sin\theta}{\cos\theta}=\tan\theta$.

---

#### Part B. What is NOT on the sheet (memorize or derive)

Each item below was checked against the rendered pages 2-5 of the sheet and is absent. Derivations live in the derivations section.

##### Unit 8
- Point-charge field magnitude $E=\dfrac{kq}{r^2}$ (sheet gives only $F/q$ and the integral; derive from Coulomb).
- Gauss's-law results: sphere $E=\dfrac{kQ_{\text{enc}}}{r^2}$; infinite line $E=\dfrac{\lambda}{2\pi\varepsilon_0r}$; infinite sheet (non-conducting) $E=\dfrac{\sigma}{2\varepsilon_0}$; surface of a conductor $E=\dfrac{\sigma}{\varepsilon_0}$.
- Ring on axis $E_x=\dfrac{kQx}{(x^2+R^2)^{3/2}}$; uniform-density definitions $\lambda,\sigma,\rho$ and $dq=\lambda\,dx=\sigma\,dA=\rho\,dV$.
- Electric-dipole torque/energy: absent from the sheet and **not in the CED** (only magnetic dipoles, in 12.1); out of scope.
- Net force from a field: $\vec F=q\vec E$ (follows from $\vec E=\vec F/q$).

##### Unit 9
- Point-charge potential $V=\dfrac{kq}{r}$; potential of several charges by scalar sum.
- Uniform field: $\Delta V=-E\,\Delta x$, $E=\Delta V/d$.
- Energy conservation form $\Delta K+q\Delta V=0$.
- Potential inside/outside a uniformly charged sphere, line charge potential $V=-\dfrac{\lambda}{2\pi\varepsilon_0}\ln r$ + const (choose a reference other than infinity).

##### Unit 10
- Other energy forms: $U_C=\tfrac12C\Delta V^2=\dfrac{Q^2}{2C}$.
- **Spherical capacitor** $C=4\pi\varepsilon_0\dfrac{ab}{b-a}$; **cylindrical (coaxial)** $C=\dfrac{2\pi\varepsilon_0\ell}{\ln(b/a)}$; isolated sphere $C=4\pi\varepsilon_0R$. (The CED says these three geometries are the only ones quantitatively assessed.)
- Electric energy density $u_E=\tfrac12\varepsilon_0E^2$ (or $\tfrac12\kappa\varepsilon_0E^2$ in a dielectric).
- Conductor rules: $E=0$ inside, whole conductor one potential, excess charge on the surface; charge sharing between connected conductors equalizes **potential** (not charge). Grounding sets $V=0$ by letting charge flow, not $Q=0$.
- Battery-connected vs isolated capacitor bookkeeping (what stays constant when $d$ or $\kappa$ changes): $\Delta V$ fixed vs $Q$ fixed.
- Force between plates comes from energy: $F_x=-dU/dx$, which **is** printed on the Mechanics page; apply it to $U=Q^2/2C(x)$.

##### Unit 11
- $P=I^2R=\dfrac{(\Delta V)^2}{R}$ (from $P=I\Delta V$ and Ohm's law).
- **Kirchhoff's loop rule** $\sum\Delta V=0$ and **junction rule** $\sum I_{\text{in}}=\sum I_{\text{out}}$.
- Capacitor/resistor element voltages: $\Delta V_R=IR$, $\Delta V_C=q/C$.
- **RC charging** (through $R$ from emf $\mathcal E$): $q=C\mathcal E\left(1-e^{-t/\tau}\right)$, $I=\dfrac{\mathcal E}{R}e^{-t/\tau}$.
  **Discharging:** $q=Q_0e^{-t/\tau}$, $I=\dfrac{Q_0}{\tau}e^{-t/\tau}$ (magnitudes). Initial ($t=0$): uncharged capacitor acts as a wire; final ($t\to\infty$): capacitor acts as an open circuit.
- Ideal ammeter has zero resistance, ideal voltmeter infinite resistance (CED states this).
- Temperature dependence of resistivity is qualitative only.

##### Unit 12
- Radius of circular motion $r=\dfrac{mv}{|q|B}$, period $T=\dfrac{2\pi m}{|q|B}$ (from $F_B=ma_c$). Velocity-selector balance $qE=qvB$. Hall voltage from $qE_H=qvB$ (the CED discusses the Hall effect qualitatively; no equation on the sheet).
- Combined force $\vec F=q\vec E+q\vec v\times\vec B$ (CED: the two forces act independently).
- Long straight wire $B=\dfrac{\mu_0I}{2\pi r}$ (Ampere). Force per length between parallel wires $\dfrac{F}{\ell}=\dfrac{\mu_0I_1I_2}{2\pi d}$.
- Field on the axis of a loop $B=\dfrac{\mu_0IR^2}{2(R^2+x^2)^{3/2}}$ (center: $\dfrac{\mu_0I}{2R}$); center of an arc subtending $\theta$: $\dfrac{\mu_0I\theta}{4\pi R}$; finite straight wire from Biot-Savart. These come from Biot-Savart and are explicitly the CED's named cases.
- Toroid $B=\dfrac{\mu_0NI}{2\pi r}$ (a legitimate Ampere application but not among the CED-named shapes; low priority); thick-wire field inside $B=\dfrac{\mu_0Ir}{2\pi R^2}$ (uniform $J$) and outside $\dfrac{\mu_0I}{2\pi r}$.
- Magnetic field of a single moving charge $\vec B=\dfrac{\mu_0}{4\pi}\dfrac{q\vec v\times\hat r}{r^2}$ (CED 12.2.A; not printed on the sheet; it follows from Biot-Savart with $I\,d\vec\ell\to q\vec v$).
- Right-hand rules (force, field of a wire, solenoid polarity).
- The Ampere-Maxwell term is NOT required quantitatively (CED boundary statement, 12.4): know only that a changing electric field generates a magnetic field. (The boundary that the speed of light need not be derived from Maxwell's equations is in Topic 13.2.)

##### Unit 13
- **Motional emf** $\mathcal E=B\ell v$ for a rod moving $\perp$ to $\vec B$ (the sheet has no motional-emf formula; derive from $d\Phi_B/dt$ or $F=qvB$). Current $I=B\ell v/R$ and magnetic braking force $F=B^2\ell^2v/R$ follow.
- Flux through a coil rotating at $\omega$: $\Phi=BA\cos\omega t$, so $\mathcal E=BA\omega\sin\omega t$.
- Magnetic energy density $u_B=\dfrac{B^2}{2\mu_0}$.
- **LR solutions** (series L, R, emf $\mathcal E$): growth $I=\dfrac{\mathcal E}{R}\left(1-e^{-t/\tau}\right)$; decay $I=I_0e^{-t/\tau}$; $\tau=L/R$ is on the sheet but the exponentials are not. Initial: inductor acts as an open circuit (resists change); final: acts as a wire.
- **LC oscillations:** $q=Q_{\max}\cos(\omega t+\phi)$, $I=-Q_{\max}\omega\sin(\omega t+\phi)$; energy swap $\tfrac12LI^2+\dfrac{q^2}{2C}=\text{const}$; $\omega=1/\sqrt{LC}$ is on the sheet; $T=2\pi/\omega=1/f$ is on the Mechanics page, but $T=2\pi\sqrt{LC}$ is not. Loop-rule form: $L\dfrac{d^2q}{dt^2}+\dfrac{q}{C}=0$.
- Inductor of a given geometry: use $L=\dfrac{\Phi_{\text{total}}}{I}$ ($N\Phi_B/I$) to build $L$ for coaxial cable or toroid (derivation, not memorized).
- Mutual inductance: not on the sheet and **not in the CED** (13.4 is self-inductance only); out of scope.

---

#### Part C. Quick traps tied to the sheet

1. $\rho$ means charge density in Unit 8 and resistivity in Unit 11. The emf symbol $\mathcal E$ and the permittivity $\varepsilon$ look alike by hand; keep them distinct, and do not confuse either with the field $E$.
2. Sheet capacitor formulas assume an air gap ($\kappa=1$) unless a dielectric is stated.
3. $B_{\text{sol}}=\mu_0nI$ uses turns **per length** $n$; $L_{\text{sol}}$ and $\mathcal E_{\text{sol}}$ use **total** turns $N$.
4. $\tau=R_{\text{eq}}C_{\text{eq}}$ and $\tau=L/R_{\text{eq}}$: bigger $RC$ is slower, and bigger $L$ (or smaller $R$) is slower. In LR, $R$ sits in the denominator.
5. Capacitor and resistor combination rules are mirror images; do not mix them.

*Verification status:* Part A is transcribed from the rendered sheet images and matches line for line. Part B formulas were checked symbolically.
