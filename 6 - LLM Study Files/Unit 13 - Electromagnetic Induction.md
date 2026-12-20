# AP Physics C: E&M — Unit 13: Electromagnetic Induction (AI tutor file)

Created by **Jonathan Bardolf** ([@jonathanbardolf](https://github.com/jonathanbardolf)) · source: https://github.com/jonathanbardolf/ap-physics-c-em-review · license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free for non-commercial use with credit to Jonathan Bardolf). AP® is a trademark of the College Board, which did not produce or endorse this.

**AI use disclosure.** Built by Jonathan Bardolf with Claude (Anthropic). I steered the project throughout and supplied a corpus of my own class notes and other human-made study materials. Working from that, the official AP Course and Exam Description, and released past AP exams, Claude wrote the notes and original problems, and separate AI checker agents independently re-solved and verified every problem. I reviewed the results; errors are possible, so report any you find.

*Scope: Unit 13 notes, 10 problems, then (TUTOR ONLY) solutions and keys; equation sheet at the end.*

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

## Unit 13 — Electromagnetic Induction

### Unit 13 notes

#### Unit 13: Electromagnetic Induction (concepts)

Quick reference. Full derivations: the derivations section. Traps: the common mistakes section.

##### 13.1 Magnetic Flux
**Focus question:** How much magnetic field "threads" a loop?
- Uniform $\vec B$, flat area: $\Phi_B=\vec B\cdot\vec A=BA\cos\theta$, with $\theta$ measured from the area **normal**. Units: T·m² = Wb.
- Non-uniform $\vec B$: $\Phi_B=\int\vec B\cdot d\vec A$. Pick strips on which $B$ is constant (near a long wire: $dA=a\,dr$).
- Only the part of the loop that is actually **in** the field counts. The sign of $\Phi_B$ comes from the dot product.

**Example A: $B=0.40$ T, square loop of side $0.20$ m, normal at $60^\circ$ to $\vec B$.**
$$\Phi_B=BA\cos\theta=(0.40)(0.040)\cos60^\circ\quad\Rightarrow\quad\boxed{\Phi_B=8.0\times10^{-3}\ \text{Wb}}$$
**Example B: Rectangle (side $a$ parallel to a long wire, from $r=d$ to $r=d+b$).** $B=\mu_0I/2\pi r$ varies across the loop, so integrate strips (see the derivations section):
$$\boxed{\Phi_B=\dfrac{\mu_0Ia}{2\pi}\ln\dfrac{d+b}{d}}\qquad(\text{not }B\times\text{area})$$

##### 13.2 Electromagnetic Induction
**Focus question:** What makes an emf appear in a loop, and which way does the current go?
- Faraday: $\mathcal E=-\dfrac{d\Phi_B}{dt}$; for $N$ turns $|\mathcal E|=N\left|\dfrac{d\Phi_B}{dt}\right|$. Only a **change** in flux matters: change $B$, change the area in the field, or change the angle.
- Fixed area: $|\mathcal E|=A\,|dB_\perp/dt|$. Fixed field: $|\mathcal E|=B\,|dA_\perp/dt|$.
- Lenz (the minus sign): the induced current makes a field that **opposes the change in flux**, not the flux. Recipe: (1) direction of $\vec B$ through the loop, (2) is $\Phi$ growing or shrinking, (3) induced $\vec B$ opposite to the change, (4) right-hand rule → current direction. Write all four on the exam.
- Why: a changing $\vec B$ creates a curly (non-conservative) $\vec E$, $\oint\vec E\cdot d\vec\ell=-d\Phi_B/dt$ (Maxwell's third equation). Charges in the wire are pushed around by it.
- Maxwell's four equations together predict EM waves moving at $c=1/\sqrt{\varepsilon_0\mu_0}$. Know the statement only; deriving it is **not** expected (CED boundary).

**Example A: 200-turn coil, area $0.010$ m², $B_\perp$ (into page) rising at $0.50$ T/s, $R=4.0\ \Omega$.** Flux into the page grows, so the induced field points out of the page inside the loop → counterclockwise current.
$$|\mathcal E|=NA\frac{dB}{dt}=(200)(0.010)(0.50)=1.0\text{ V},\qquad\boxed{I=\dfrac{\mathcal E}{R}=0.25\text{ A, counterclockwise}}$$
**Example B: Coil ($N$, $A$) spinning at $\omega$ in uniform $B$.** $\Phi=NBA\cos\omega t$, so $\boxed{\mathcal E=NBA\omega\sin\omega t}$. The emf is **zero when flux is maximum** and largest when the loop is edge-on, where flux changes fastest.

##### 13.3 Induced Currents and Magnetic Forces
**Focus question:** What force does the field put on the current it induced?
- The induced current $I$ feels $\vec F=\int I\,d\vec\ell\times\vec B$, only on segments **inside** the field.
- Lenz guarantees this force opposes the motion that caused it (magnetic braking). It can also produce a torque on a loop.
- Rod of length $L$ on rails, speed $v$, perpendicular to $B$: $\mathcal E=BLv$, $I=BLv/R$, $F=ILB=B^2L^2v/R$.
- $F\propto v$, so Newton's second law gives an exponential approach: a pushed (or falling) rod reaches a **terminal speed** where the applied force equals $B^2L^2v/R$; a coasting rod slows exponentially.
- Energy: the work done against the magnetic force becomes heat in $R$ ($Fv=I^2R$).

> **[Figure]** Rod of length L slides right at v on rails joined by R, B into page; induced current flows up the rod and the magnetic force on the rod points left ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-13/figures/u13-deriv-rails_setup.png))

**Example A: $B=0.50$ T, $L=0.40$ m, $v=3.0$ m/s, $R=2.0\ \Omega$ (B into page, rod moving right as drawn).** Flux into the page grows, so the current is counterclockwise (up the rod); $\vec F=I\vec L\times\vec B$ points left.
$$\mathcal E=BLv=0.60\text{ V},\quad I=0.30\text{ A},\quad\boxed{F=ILB=0.060\text{ N, opposite }\vec v}$$
Check: power to keep it moving $Fv=0.18$ W $=I^2R$ ✓.

##### 13.4 Inductance
**Focus question:** Why does a coil fight changes in its own current?
- A coil's own current makes flux through its own turns. Change the current and the flux changes, so Faraday gives a self-induced emf $\mathcal E=-L\,dI/dt$ that opposes the change.
- $L=N\Phi_B/I$ depends only on geometry and core. Long solenoid: $L=\dfrac{\mu_{\text{core}}N^2A}{\ell}$. Connecting wires in circuit problems: treat as ideal, $L\approx0$.
- Energy stored in the field: $U_L=\tfrac12LI^2$ (energy density $B^2/2\mu_0$). The inductor's current cannot jump; its voltage can.
- Unit: henry, $1$ H $=1$ V·s/A. (Mutual inductance is **not** in the CED.)

**Example A: Air-core solenoid, $N=500$, $\ell=0.25$ m, $A=4.0\times10^{-4}$ m², $I=2.0$ A.**
$$L=\frac{\mu_0N^2A}{\ell}=5.0\times10^{-4}\text{ H},\qquad\boxed{U_L=\tfrac12LI^2=1.0\times10^{-3}\text{ J}}$$

##### 13.5 Circuits with Resistors and Inductors (LR Circuits)
**Focus question:** How does current build up and die away through an inductor?
- Loop rule: $\mathcal E=IR+L\,dI/dt$. Time constant $\tau=L/R_{\text{eq}}$ ($R_{\text{eq}}$ = resistance the inductor "sees").
- **Just after a switch changes:** inductor current = its value just before (0 if it was off). Unenergized inductor acts as an **open circuit**; $|\Delta V_L|$ equals the applied voltage on its branch.
- **Long after ($t\gg\tau$):** $dI/dt=0$, so the inductor is a **plain wire**.
- Growth: $I=\dfrac{\mathcal E}{R}(1-e^{-t/\tau})$ (63% at $t=\tau$). Decay: $I=I_0e^{-t/\tau}$ (37% at $t=\tau$). $\tau$ = time to finish if the initial rate kept going.
- The resistor turns the inductor's stored $\tfrac12LI^2$ into heat during decay.

> **[Figure]** (a) series LR circuit: battery, switch, R and L; (b) LC circuit: capacitor with charge Q0, switch and L ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-13/figures/u13-notes_LR-LC_circuits.png))

**Example A: Series $\mathcal E=12$ V, $R=4.0\ \Omega$, $L=2.0$ H; close S at $t=0$.** At $t=0$: $I=0$, $\Delta V_L=12$ V. Long after: inductor is a wire.
$$I_{\max}=\frac{\mathcal E}{R}=3.0\text{ A},\quad\tau=\frac LR=0.50\text{ s},\quad\boxed{U_{L,\max}=\tfrac12LI_{\max}^2=9.0\text{ J}}$$

##### 13.6 Circuits with Capacitors and Inductors (LC Circuits)
**Focus question:** What happens when a charged capacitor discharges through an inductor?
- No resistor, so no loss: energy sloshes between $\dfrac{q^2}{2C}$ and $\tfrac12LI^2$; total stays constant.
- Loop rule: $L\dfrac{d^2q}{dt^2}=-\dfrac qC$, simple harmonic, so $q=Q_0\cos\omega t$ with $\omega=\dfrac1{\sqrt{LC}}$, $T=2\pi\sqrt{LC}$.
- $I_{\max}$ (from energy): $\tfrac12LI_{\max}^2=\dfrac{Q_0^2}{2C}\Rightarrow I_{\max}=\dfrac{Q_0}{\sqrt{LC}}=\omega Q_0$. Current is max when $q=0$, and zero when $|q|$ is max.
- Analogy: $q\leftrightarrow x$, $L\leftrightarrow m$, $1/C\leftrightarrow k$ (mass on a spring).

**Example A: $C=10\ \mu$F charged to $20$ V, then connected across $L=40$ mH.**
$$U=\tfrac12CV^2=2.0\times10^{-3}\text{ J}=\tfrac12LI_{\max}^2\ \Rightarrow\ \boxed{I_{\max}=0.32\text{ A}},\ \text{first reached at }t=\tfrac T4=\tfrac\pi2\sqrt{LC}=9.9\times10^{-4}\text{ s}$$

> **[Figure]** LR growth: current rises to 63% at one tau while inductor voltage falls; LR decay: current falls to 37% at one tau; LC: charge and current are sinusoids a quarter period apart, with capacitor and inductor energy trading off ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-13/figures/u13-notes_LR-LC-graphs.png))

#### Unit 13 derivations (exam-expected only)

Scope: CED 13.1–13.6. Self-inductance only (mutual inductance is not in the CED); deriving $c=1/\sqrt{\varepsilon_0\mu_0}$ is not expected. All results checked with SymPy. Signs: Faraday's minus sign gives direction only; magnitudes below are $|\mathcal E|$.

**What a reader rewards:** start from $\Phi_B=\int\vec B\cdot d\vec A$ and $\mathcal E=-d\Phi_B/dt$ (or the loop rule), not from Ohm's law alone. A derivation with no fundamental equation earns nothing (CR 2024 Set 1 & Set 2 Q3).

---
##### u13-deriv-wire-loop-flux: flux near a long wire, and the emf when $I$ changes

> **[Figure]** Long wire carrying I to the right; rectangular loop below it with side a parallel to the wire, from distance d to d+b; a strip of width dr at distance r; B into page ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-13/figures/u13-deriv-wire-loop_setup.png))

1. $B=\dfrac{\mu_0I}{2\pi r}$ (Ampère), into the page below the wire. $B$ varies with $r$ but is constant along a strip parallel to the wire.
2. Strip: $dA=a\,dr$, so $d\Phi=\dfrac{\mu_0I}{2\pi r}\,a\,dr$.
3. $\Phi_B=\dfrac{\mu_0Ia}{2\pi}\displaystyle\int_d^{d+b}\frac{dr}{r}$
$$\boxed{\Phi_B=\frac{\mu_0Ia}{2\pi}\ln\frac{d+b}{d}}$$
4. If $I$ changes (geometry fixed): $\boxed{|\mathcal E|=\dfrac{\mu_0a}{2\pi}\ln\dfrac{d+b}{d}\,\left|\dfrac{dI}{dt}\right|}$, and $I_{\text{loop}}=|\mathcal E|/R$.
5. Lenz, $I$ increasing: flux into page grows → induced $\vec B$ out of page inside → **counterclockwise**. Its near side carries current opposite to the wire's, so the loop is pushed away (opposes the change) ✓.
- Units: $\mu_0Ia$ = (T·m/A)(A)(m) = T·m² = Wb ✓ (ln is dimensionless).
- Limit $b\ll d$: $\ln(1+b/d)\approx b/d$, so $\Phi\to\dfrac{\mu_0I}{2\pi d}\,ab$ = (field at $d$) × area ✓.

##### u13-deriv-rotating-coil: coil spinning in uniform $B$
$N$ turns, area $A$, angle between normal and $\vec B$ is $\theta=\omega t$.
$$\Phi=NBA\cos\omega t\ \Rightarrow\ \mathcal E=-\frac{d\Phi}{dt}=NBA\omega\sin\omega t,\qquad\boxed{I_{\max}=\frac{NBA\omega}{R}}$$
- $\mathcal E=0$ when $\Phi$ is extreme ($t=0,T/2$); $|\mathcal E|$ max when the coil is edge-on ($T/4,3T/4$). Doubling $\omega$ doubles the amplitude **and** the frequency (CR 2021 Q3, 2025 Q2).
- Units: T·m²·s⁻¹ = V ✓. Limit $\omega\to0$: $\mathcal E\to0$ ✓.

##### u13-deriv-energy-dissipated: energy, not power, when the emf changes
Loop of area $A$, resistance $R$, field $\perp$ to it: $B=B_0e^{-t/\tau}$.
1. $\Phi=AB_0e^{-t/\tau}$, $|\mathcal E|=\dfrac{AB_0}{\tau}e^{-t/\tau}$.
2. $P=\mathcal E^2/R$ changes with time, so $E=\int P\,dt$, **not** $Pt$:
$$E=\int_0^\infty\frac{A^2B_0^2}{R\tau^2}e^{-2t/\tau}dt\quad\Rightarrow\quad\boxed{E=\frac{A^2B_0^2}{2R\tau}}$$
- Units: (m⁴T²)/(Ω·s) = V²·s/Ω = J ✓. Limit $\tau\to\infty$ (field barely changes): $E\to0$ ✓.

---
##### u13-deriv-motional-emf: rod on rails, $\mathcal E=BLv$, current, force

> **[Figure]** Rod of length L slides right at v on rails closed by R, uniform B into page; induced current up the rod; magnetic force on the rod to the left ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-13/figures/u13-deriv-rails_setup.png))

1. Area in the field $=Lx$, so $\Phi=BLx$. $\dfrac{d\Phi}{dt}=BL\dfrac{dx}{dt}$ ⇒ $\boxed{\mathcal E=BLv}$.
   (Same result from forces: charges in the rod feel $qvB$; equilibrium $qE=qvB$ ⇒ $\Delta V=EL=BLv$.)
2. $I=\dfrac{BLv}{R}$. Lenz: flux into page grows → counterclockwise → current **up** the rod.
3. $\vec F=I\vec L\times\vec B$: up × into = **left**, opposing $\vec v$. $\boxed{F=ILB=\dfrac{B^2L^2v}{R}}$.
- Units: T·m·(m/s) = V ✓. Energy: $Fv=\dfrac{B^2L^2v^2}{R}=I^2R$ ✓.

##### u13-deriv-rod-terminal: $v(t)$ from Newton's second law
Let $\tau_m=\dfrac{mR}{B^2L^2}$ (units kg·Ω/(T²·m²) = s ✓).
- **Coasting from $v_0$ (no other force):** $m\dfrac{dv}{dt}=-\dfrac{B^2L^2}{R}v$ ⇒ $\displaystyle\int_{v_0}^v\frac{dv'}{v'}=-\int_0^t\frac{dt'}{\tau_m}$ ⇒ $\boxed{v=v_0e^{-t/\tau_m}}$. Total distance $\int_0^\infty v\,dt=v_0\tau_m=\dfrac{mv_0R}{B^2L^2}$; all of $\tfrac12mv_0^2$ ends up as heat ✓.
- **Constant pull $F_0$ from rest** (or a rod falling on vertical rails: $F_0=mg$): $m\dfrac{dv}{dt}=F_0-\dfrac{B^2L^2}{R}v$.
  Terminal ($dv/dt=0$): $\boxed{v_T=\dfrac{F_0R}{B^2L^2}}$ (falling: $\dfrac{mgR}{B^2L^2}$). Separate variables: $\boxed{v=v_T\left(1-e^{-t/\tau_m}\right)}$.
- Limits: $t=0$ gives $a=F_0/m$ (no current yet) ✓; $B\to0$: $v_T\to\infty$ (no braking) ✓. At $v_T$, $F_0v_T=I^2R$ ✓.

---
##### u13-deriv-solenoid-L: inductance and stored energy
Solenoid: $N$ turns, length $\ell$, area $A$, $n=N/\ell$.
1. $B=\mu_0nI$ inside (Ampère), uniform over $A$; flux through one turn $\Phi_1=BA=\dfrac{\mu_0NIA}{\ell}$.
2. $L=\dfrac{N\Phi_1}{I}$ ⇒ $\boxed{L=\dfrac{\mu_0N^2A}{\ell}}$ ($\mu_{\text{core}}$ replaces $\mu_0$ with a core). $L\propto N^2$: more turns → more flux **and** more turns linking it.
3. Energy: power into the inductor $P=I\Delta V_L=LI\dfrac{dI}{dt}$, so $U=\displaystyle\int_0^{I}LI'\,dI'$ ⇒ $\boxed{U_L=\tfrac12LI^2}$.
- Units: H = Wb/A = V·s/A; $\tfrac12LI^2$ → V·s·A = J ✓.
- Check: $\tfrac12LI^2=\dfrac{B^2}{2\mu_0}(A\ell)$, energy density × volume ✓.

##### u13-deriv-lr-growth-decay: LR circuit from the loop rule
**Growth** (series $\mathcal E$, $R$, $L$; $I(0)=0$):
1. Loop rule: $\mathcal E-IR-L\dfrac{dI}{dt}=0$ ⇒ $\dfrac{dI}{\mathcal E/R-I}=\dfrac{R}{L}dt$.
2. $\displaystyle\int_0^I\frac{dI'}{\mathcal E/R-I'}=\int_0^t\frac{dt'}{\tau}$ ⇒ $-\ln\left(1-\frac{IR}{\mathcal E}\right)=\frac t\tau$
$$\boxed{I=\frac{\mathcal E}{R}\left(1-e^{-t/\tau}\right),\quad\tau=\frac LR},\qquad \Delta V_L=L\frac{dI}{dt}=\mathcal Ee^{-t/\tau}$$
**Decay** (battery removed, $I(0)=I_0$): $IR+L\dfrac{dI}{dt}=0$ ⇒ $\boxed{I=I_0e^{-t/\tau}}$.
- Units: H/Ω = (V·s/A)/(V/A) = s ✓.
- Limits: $t=0$: $I=0$, $\Delta V_L=\mathcal E$ (open circuit) ✓; $t\to\infty$: $I=\mathcal E/R$, $\Delta V_L=0$ (wire) ✓. Initial slope $\mathcal E/L$ would reach $\mathcal E/R$ at exactly $t=\tau$ ✓. Decay heat $\int I^2R\,dt=\tfrac12LI_0^2$ ✓.
- Exam form (CR 2024 Set 2 Q2): "derive the differential equation" means write the loop rule and solve for $dI/dt$, e.g. $\dfrac{dI}{dt}=\dfrac{\mathcal E-IR_{\text{eq}}}{L}$, then **stop**.

##### u13-deriv-lc-oscillation: LC circuit
Capacitor charged to $Q_0$, connected to $L$ at $t=0$; $I=dq/dt$.
1. Loop rule: $\dfrac qC+L\dfrac{dI}{dt}=0$ ⇒ $\boxed{\dfrac{d^2q}{dt^2}=-\dfrac{1}{LC}q}$, the SHM equation ($\ddot x=-\omega^2x$).
2. So $\omega=\dfrac1{\sqrt{LC}}$, $q=Q_0\cos\omega t$, $I=-\omega Q_0\sin\omega t$.
3. Energy: $\dfrac{q^2}{2C}+\tfrac12LI^2=\dfrac{Q_0^2}{2C}$ (constant) ⇒ $\boxed{I_{\max}=\dfrac{Q_0}{\sqrt{LC}}}$.
- Units: $\sqrt{\text{H·F}}=\sqrt{(\text{V·s/A})(\text{A·s/V})}$ = s ✓.
- Check: $q=0$ ↔ $|I|$ max and all energy in $L$; $L\to0$ gives $\omega\to\infty$ (instant discharge) ✓.

#### Unit 13 formula sheet

"Sheet?" = printed on the official reference sheet (the equation sheet notes section). Anything marked **no**: memorize or re-derive (see the derivations section).

| Formula | Sheet? | Use when | Don't use when |
|---|---|---|---|
| $\Phi_B=\displaystyle\int\vec B\cdot d\vec A$ | yes | any flux; non-uniform $B$ (e.g. near a wire, $dA=a\,dr$) | — |
| $\Phi_B=BA\cos\theta$ | no (special case) | uniform $B$, flat loop; $\theta$ from the **normal**; $A$ = area actually in the field | $B$ varies over the loop |
| $\mathcal E=\displaystyle\oint\vec E\cdot d\vec\ell=-\dfrac{d\Phi_B}{dt}$ | yes | any induced emf; minus sign = Lenz (direction) | constant flux (emf is 0, however big $\Phi$ is) |
| $\lvert\mathcal E\rvert=N\left\lvert\dfrac{d\Phi_B}{dt}\right\rvert$ | yes | coil of $N$ turns; $\Phi_B$ through **one** turn | — (don't put $N$ in twice) |
| $\mathcal E=B\ell v$ | no | straight rod $\perp\vec B$ and $\perp\vec v$ | rod at an angle (use the perpendicular parts) or non-uniform $B$ |
| $I=\mathcal E/R$, $F=I\ell B=\dfrac{B^2\ell^2v}{R}$ | no | braking force on a rod/loop edge in the field | segments outside the field (no force) |
| $v_T=\dfrac{F_{\text{applied}}R}{B^2\ell^2}$; $v=v_T(1-e^{-t/\tau_m})$, $\tau_m=\dfrac{mR}{B^2\ell^2}$ | no | pushed or falling rod on rails | rod coasting: $v=v_0e^{-t/\tau_m}$ |
| $\mathcal E=NBA\omega\sin\omega t$ | no | coil rotating in uniform $B$ | — ($\mathcal E=0$ where $\Phi$ is max) |
| $\vec F_B=\displaystyle\int I\,(d\vec\ell\times\vec B)$ | yes | force on the induced current | — |
| $L_{\text{sol}}=\dfrac{\mu_{\text{core}}N^2A}{\ell}$ | yes | long solenoid | short coils, toroids (use $L=N\Phi/I$) |
| $L=\dfrac{N\Phi_B}{I}$ | no | inductance of any geometry from its flux | — |
| $\mathcal E=-L\dfrac{dI}{dt}$ | yes | voltage across an inductor | steady current ($\Delta V_L=0$, it is a wire) |
| $U_L=\tfrac12LI^2$ | yes | energy stored; energy delivered to $R$ in decay | — |
| $u_B=\dfrac{B^2}{2\mu_0}$ | no | energy density in a field | — |
| $\mathcal E=IR+L\dfrac{dI}{dt}$ | no (CED derived) | series LR loop rule | — |
| $\tau=\dfrac{L}{R_{\text{eq}}}$ | yes | LR time constant; $R_{\text{eq}}$ = resistance in the inductor's loop | RC ($\tau=RC$) |
| $I=\dfrac{\mathcal E}{R}(1-e^{-t/\tau})$; $I=I_0e^{-t/\tau}$ | no | growth from 0; decay with battery removed | circuits where the inductor sees different $R$ before/after (recompute $\tau$) |
| $\dfrac{d^2q}{dt^2}=-\dfrac{q}{LC}$, $\omega=\dfrac{1}{\sqrt{LC}}$ | $\omega$ yes | ideal LC | any resistance present |
| $T=2\pi\sqrt{LC}$ | no ($T=2\pi/\omega$ is) | LC period | — |
| $\tfrac12LI^2+\dfrac{q^2}{2C}=\dfrac{Q_0^2}{2C}$; $I_{\max}=\dfrac{Q_0}{\sqrt{LC}}$ | no | max current in LC | — |

Constants (on sheet): $\mu_0=4\pi\times10^{-7}$ T·m/A. Units: Wb = T·m²; H = V·s/A; $L/R$ in s; $\sqrt{LC}$ in s.
Time-constant facts: at $t=\tau$, growth is 63% of final, decay is 37% of initial; after $\approx5\tau$, steady state.
Out of scope: mutual inductance; deriving $c=1/\sqrt{\varepsilon_0\mu_0}$ (know the statement only).

#### Unit 13 common mistakes (wrong → right)

##### Flux
1. **Field times area near a wire.** ✗ $\Phi=\dfrac{\mu_0I}{2\pi d}\,ab$ (field at the near side × area) → ✓ $\int_d^{d+b}\dfrac{\mu_0I}{2\pi r}a\,dr=\dfrac{\mu_0Ia}{2\pi}\ln\dfrac{d+b}{d}$ (CR 2004 Q3, 2010 Q3, 2022 Set 1 Q3).
2. **Wrong integral.** ✗ integrate $B$ over $r$ and then also multiply by the area; or integrate over time → ✓ flux is an **area** integral, $d\Phi=B\,(a\,dr)$; emf is a **time derivative** of that (CR 2009 Q3, 2010 Q3, 2013 Q3).
3. **Angle.** ✗ $\Phi=BA\sin\theta$ with $\theta$ from the loop's plane mixed with $\theta$ from the normal → ✓ $BA\cos\theta$, $\theta$ between $\vec B$ and the **normal** (CR 2015 Q3, 2008 Q3).
4. **Area not in the field.** ✗ whole loop area $L^2$ while it is half-way into the field → ✓ only the part inside: $\Phi=BLx$ (CR 2012 Q3, 2014 Q2).

##### Faraday's law
5. **Flux vs change in flux.** ✗ "Big flux, so big emf" → ✓ emf depends on $d\Phi/dt$. A loop sitting still in a strong constant field has $\mathcal E=0$ (CR 2022 Set 2 Q3).
6. **Graphing.** ✗ after the loop is fully inside a uniform field, a steady nonzero current → ✓ $\Phi$ is constant there, so $I=0$. Sketch $\Phi$, then its slope, then $\mathcal E$ (CR 2024 Set 1 & 2 Q3).
7. **Rotating coil.** ✗ emf largest when the coil faces the field (max flux) → ✓ emf is **zero** there and largest edge-on: $\mathcal E=NBA\omega\sin\omega t$ (CR 2025 Q2).
8. **Not a derivative.** ✗ $\mathcal E=\Delta(BA)/\Delta t$ when $B(t)$ is given as a function → ✓ differentiate: $B_0A\cos\omega t\to B_0A\omega\sin\omega t$ (CR 2021 Q3).
9. **$BLv$ is an emf, not a current.** ✗ $I=BLv$ → ✓ $\mathcal E=BLv$, $I=BLv/R$ (CR 2014 Q2).
10. **Ohm's law alone.** ✗ "derive $I$": $I=V/R$ with $V$ pulled from nowhere → ✓ start from $\mathcal E=-d\Phi/dt$, then $I=\mathcal E/R$. Watch the active length: two edges in the field can mean $2L$ (CR 2024 Set 1 Q3).
11. **Ampère instead of Faraday.** ✗ $\oint\vec B\cdot d\vec\ell$ to find an induced current → ✓ Faraday: changing flux → emf → current (CR 2014 Q2, 2023 Set 1 Q2).
12. **Double-counting $N$.** ✗ $\Phi$ already for $N$ turns, then $\mathcal E=N\,d\Phi/dt$ → ✓ use $N$ once.

##### Lenz's law
13. **Opposes the field.** ✗ "induced $\vec B$ is opposite to $\vec B$" → ✓ it opposes the **change**: if flux is shrinking, the induced field points the **same** way as $\vec B$ (CR 2010 Q3, 2022 Set 1 Q3).
14. **Name-dropping.** ✗ "by Lenz's law / RHR, clockwise" → ✓ state: direction of $\vec B$, flux increasing or decreasing, induced field direction, then current direction (CR 2013 Q3, 2015 Q3, 2024 Set 1 Q3).
15. **Force direction on a rod.** ✗ force along $\vec v$, or flips when $\vec B$ flips → ✓ get $I$ by Lenz, then $\vec F=I\vec L\times\vec B$; it always opposes the motion, and flipping $\vec B$ flips $I$ too, so $\vec F$ is unchanged (CR 2023 Set 1 & 2 Q2).
16. **Falling rod.** ✗ only the magnetic force in $\Sigma F$ → ✓ $mg-\dfrac{B^2L^2v}{R}=m\dfrac{dv}{dt}$; terminal when they balance (CR 2012 Q3).
17. **v–t shape.** ✗ straight-line slowing for magnetic braking → ✓ $F\propto v$ gives an exponential curve. Also, velocity does not jump at a field boundary (CR 2023 Set 2 Q2).

##### Inductors and LR circuits
18. **Open/short at the wrong time.** ✗ inductor is a wire just after closing → ✓ just after: carries its previous current (0 if off), acts like an **open** circuit; long after: a **wire**. (Capacitor is the reverse.) (CR 2008 Q2)
19. ✗ "Inductor blocks current, so no current anywhere" at $t=0$ → ✓ only the inductor's branch has $I=0$; parallel branches still carry current (CR 2008 Q2).
20. ✗ Long after, "the inductor takes all the current" as the reason → ✓ it is a zero-resistance path that shorts whatever is in parallel with it (topic of CR 2019 Set 1 Q2).
21. **Inductor voltage tracks $I$.** ✗ $\Delta V_L$ largest when $I$ is largest → ✓ $\Delta V_L=L\,dI/dt$: largest at $t=0$ of growth, zero at steady state.
22. **$\tau$ meaning.** ✗ $\tau$ = time to finish, or $\tau=RL$, or $\tau=RC$ → ✓ $\tau=L/R_{\text{eq}}$: 63% of final (growth) or 37% left (decay); ≈5$\tau$ to finish.
23. **Wrong $R$ in $\tau$.** ✗ use the same $R$ after the switch changes → ✓ $R_{\text{eq}}$ of the loop the inductor discharges through (may differ from charging).
24. **"Derive the DE" ≠ "solve it".** ✗ solve and give $I(t)$, or write it with disallowed variables → ✓ loop rule, rearrange to $dI/dt=\dots$, stop (CR 2024 Set 2 Q2).
25. **Graph shape.** ✗ resistor voltage in LR growth drawn concave up or decreasing → ✓ concave down, rising to an asymptote (label it) (CR 2024 Set 2 Q2).
26. **Voltmeter placement.** ✗ across the inductor to see a *rising* voltage → ✓ across a resistor ($\Delta V_R=IR$ rises) (CR 2024 Set 1 & 2 Q2).

##### Energy and LC
27. **Power vs energy.** ✗ energy dissipated $=Pt$ when $\mathcal E$ changes, or $P=I^2R$ with the wrong current → ✓ $E=\int\dfrac{\mathcal E(t)^2}{R}dt$ (CR 2004 Q3, 2013 Q3, 2021 Q3, 2010 Q3).
28. ✗ $P\propto\mathcal E$ → ✓ $P=\mathcal E^2/R$: doubling the emf quadruples the power (CR 2025 Q2).
29. ✗ Inductor energy $LI$ or $\tfrac12LI$ → ✓ $\tfrac12LI^2$ (J).
30. **LC timing.** ✗ $I$ max when $q$ is max → ✓ $I$ max when $q=0$; quarter period apart. $\omega=1/\sqrt{LC}$ is angular frequency, $T=2\pi\sqrt{LC}$.
31. **Units.** ✗ mH or µF left unconverted; "milli" = $10^6$ → ✓ $10^{-3}$ H, $10^{-6}$ F (CR 2011 Q2).
32. **Out of scope.** ✗ spending time on mutual inductance or deriving $c$ → ✓ neither is assessed (CED 13.2 boundary; 13.4 is self-inductance only).

### Unit 13 problems (in increasing difficulty)

| ID | Tier | Title | CED topics | Skills | Min |
|---|---|---|---|---|---|
| u13-wp-01 | 1 | A loop in a weakening field | 13.1, 13.2 | flux, faraday-lenz, qualitative-justification | 12 |
| u13-wp-02 | 1 | A solenoid as an inductor | 13.4, 13.6 | inductance, lc-circuit | 15 |
| u13-wp-03 | 2 | A loop moving away from a long wire | 13.1, 13.2, 13.3 | flux, faraday-lenz, motional-emf, magnetic-force-current, limiting-case-check | 22 |
| u13-wp-04 | 2 | A rod coasting on rails | 13.3, 13.2 | motional-emf, differential-equation, faraday-lenz | 22 |
| u13-wp-05 | 2 | Closing and opening an RL circuit | 13.5, 13.4 | rl-circuit, kirchhoff, inductance, differential-equation | 25 |
| u13-wp-06 | 3 | A rod sliding down inclined rails in a vertical field | 13.3, 13.2 | motional-emf, faraday-lenz, differential-equation, limiting-case-check | 30 |
| u13-wp-07 | 3 | The electric field induced by a solenoid | 13.2, 12.4 | faraday-lenz, field-by-region-sketch, flux, limiting-case-check | 28 |
| u13-wp-08 | 4 (MR, 10 pts) | An inductor that charges a capacitor | 13.5, 13.6, 13.4 | rl-circuit, lc-circuit, inductance, graph-translation | 22 |
| u13-wp-09 | 4 (TBR, 12 pts) | A loop crossing two field regions | 13.1, 13.2, 13.3 | flux, faraday-lenz, motional-emf, graph-translation, qualitative-justification | 28 |
| u13-wp-10 | 4 (LAB, 10 pts) | Measuring with induced emf | 13.2, 13.3, 12.4 | experimental-design, linearization-graph, faraday-lenz, motional-emf | 25 |

#### u13-wp-01 — A loop in a weakening field

Tier 1 · CED 13.1, 13.2 · flux, faraday-lenz, qualitative-justification · ~12 min

A flat rectangular loop of wire, $0.25$ m by $0.15$ m, lies in the plane of the page. Its total resistance is $R=0.50\ \Omega$. A uniform magnetic field points out of the page. For $0\le t\le4.0$ s its magnitude is $B(t)=0.80-0.20\,t$, with $B$ in teslas and $t$ in seconds.

> **[Figure]** A rectangular loop 0.25 m by 0.15 m with resistance 0.50 ohm in a uniform magnetic field pointing out of the page, B(t) = 0.80 - 0.20 t tesla ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-01_setup.png))

**(a)** Calculate the magnetic flux through the loop at $t=0$.

**(b)** (i) Calculate the magnitude of the induced emf and the induced current during $0<t<4.0$ s.
(ii) Indicate whether the induced current is clockwise or counterclockwise as seen in the figure. Justify your answer by describing what happens to the flux.

**(c)** Calculate the total charge that passes a point in the wire during the 4.0 s.

**(d)** The loop is now tilted so that its normal makes a $60^\circ$ angle with the field, and the field changes in the same way. Calculate the new induced emf.

#### u13-wp-02 — A solenoid as an inductor

Tier 1 · CED 13.4, 13.6 · inductance, lc-circuit · ~15 min

An air-core solenoid has $N=800$ turns wound uniformly over a length $\ell=0.40$ m. Its radius is $r=2.0$ cm. Treat it as a long solenoid and ignore the resistance of its wire.

**(a)** Calculate the inductance $L$ of the solenoid.

**(b)** The solenoid carries a steady current of $3.0$ A.
(i) Calculate the energy stored in the solenoid.
(ii) The current is reduced to zero at a steady rate over $5.0$ ms. Calculate the magnitude of the self-induced emf during this time, and indicate whether this emf is in the same direction as the current or opposite to it. Justify your answer.

**(c)** Instead, while the current is $3.0$ A, the solenoid is suddenly disconnected from its source and connected across an uncharged $50\ \mu$F capacitor, forming a circuit with no resistance.
(i) Calculate the maximum potential difference across the capacitor.
(ii) Calculate how long after the connection the capacitor first reaches this maximum.

**(d)** An iron core with permeability $\mu=400\mu_0$ fills the solenoid. Calculate the new inductance.

#### u13-wp-03 — A loop moving away from a long wire

Tier 2 · CED 13.1, 13.2, 13.3 · flux, faraday-lenz, motional-emf, magnetic-force-current, limiting-case-check · ~22 min

A long straight wire carries a steady current $I=20$ A in the $+y$-direction. A rectangular loop with resistance $R=0.020\ \Omega$ lies in the same plane, to the right of the wire. Its sides parallel to the wire have length $a=0.30$ m, and its other sides have length $b=0.10$ m. The side nearest the wire is a distance $d$ from it. The loop moves directly away from the wire with constant speed $v=2.0$ m/s.

> **[Figure]** A long vertical wire carrying current I upward; a rectangular loop to its right with sides a (parallel to the wire) and b, near side a distance d from the wire, moving to the right with velocity v ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-03_setup.png))

**(a)** Indicate the direction of the magnetic field of the wire at the loop's position.

**(b)** Find, by integration, the flux of the wire's field through the loop when its near side is a distance $d$ from the wire. Express your answer in terms of $I$, $a$, $b$, $d$, and physical constants, as appropriate. Calculate its value when $d=0.050$ m.

**(c)** (i) Differentiate your answer to (b) to obtain the size of the induced emf, in terms of $I$, $a$, $b$, $d$, $v$, and physical constants.
(ii) Show that the same result follows from treating the two sides of length $a$ as rods moving through the field.
(iii) Calculate the induced current when $d=0.050$ m, and indicate its direction (clockwise or counterclockwise). Justify your answer.

**(d)** (i) Indicate the direction of the net magnetic force on the loop, and calculate its magnitude when $d=0.050$ m.
(ii) An external force keeps the speed constant. Show that the rate at which it does work equals the rate of energy dissipation in the loop.

#### u13-wp-04 — A rod coasting on rails

Tier 2 · CED 13.3, 13.2 · motional-emf, differential-equation, faraday-lenz · ~22 min

Two long horizontal conducting rails, $L=0.25$ m apart, are joined at the left end by a resistor $R=0.30\ \Omega$. A uniform $0.60$ T magnetic field points into the page. A metal rod of mass $m=0.050$ kg rests across the rails, perpendicular to them. At $t=0$ the rod is given a speed $v_0=4.0$ m/s to the right and then released. Ignore friction and the resistance of the rails and rod.

> **[Figure]** Two horizontal rails a distance L apart joined on the left by resistor R, in a magnetic field into the page; a rod of mass m across the rails moves right with initial velocity v0 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-04_setup.png))

**(a)** In which direction does current flow in the rod (toward the top rail or toward the bottom rail) just after $t=0$? Justify your answer.

**(b)** Calculate the magnitude of the current and the magnitude of the magnetic force on the rod at $t=0$.

**(c)** (i) Write a differential equation for the rod's speed $v$ while it moves.
(ii) Solve it to find $v(t)$ in terms of $v_0$, $m$, $R$, $B$, $L$, and $t$, and calculate the time constant.

**(d)** Calculate the total distance the rod travels.

**(e)** Calculate the total energy dissipated in the resistor and the total charge that flows through it.

#### u13-wp-05 — Closing and opening an RL circuit

Tier 2 · CED 13.5, 13.4 · rl-circuit, kirchhoff, inductance, differential-equation · ~25 min

In the circuit shown, an ideal $24$ V battery is in series with switch $S$ and resistor $R_1=6.0\ \Omega$. After $R_1$ the circuit splits into two parallel branches: resistor $R_2=12\ \Omega$ and an ideal inductor $L=0.90$ H. Switch $S$ has been open for a long time and is closed at $t=0$.

> **[Figure]** Battery 24 V in series with switch S and R1 = 6.0 ohm; then R2 = 12 ohm in parallel with an inductor L = 0.90 H ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-05_setup.png))

**(a)** Immediately after the switch is closed, calculate:
(i) the current in $R_1$;
(ii) the potential difference across the inductor;
(iii) the rate of change of the inductor current.

**(b)** A long time after the switch is closed, calculate the current in $R_1$, in $R_2$, and in the inductor.

**(c)** (i) Write the loop-rule equations and combine them into one differential equation for the inductor current $I_L$.
(ii) Solve it and calculate the time constant. Calculate the time at which $I_L=2.0$ A.

**(d)** Long after closing, the switch is opened again. Call this instant $t'=0$.
(i) Calculate the potential difference across $R_2$ just after the switch is opened. Compare it with the battery's emf.
(ii) Calculate the time constant of the decay, and the total energy dissipated in $R_2$ after the switch is opened.
(iii) Sketch $I_L$ from $t=0$ until well after the switch is reopened.

#### u13-wp-06 — A rod sliding down inclined rails in a vertical field

Tier 3 · CED 13.3, 13.2 · motional-emf, faraday-lenz, differential-equation, limiting-case-check · ~30 min

Two parallel conducting rails, $L=0.50$ m apart, slope down at $\theta=30^\circ$ to the horizontal. At their upper ends they are joined by a resistor $R=0.40\ \Omega$. A metal rod of mass $m=0.20$ kg lies across the rails, perpendicular to them, and can slide without friction. A uniform $0.80$ T magnetic field ($B=0.80$ T) points **vertically upward** (not perpendicular to the rails). The rod is released from rest at $t=0$. The figure is a side view: the rails run down the slope to the right, and the rod is seen end-on, perpendicular to the page. Ignore the resistance of the rod and rails and the self-inductance of the circuit. Use $g=9.8$ m/s².

> **[Figure]** Side view: an incline at angle theta sloping down to the right; a rod seen end-on sits on the rails and moves down the slope with velocity v; uniform magnetic field vertical and upward; axes +x right, +y up, +z out of the page ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-06_setup.png))

**(a)** When the rod's speed is $v$, show that the induced emf is $\mathcal E=BLv\cos\theta$.

**(b)** Indicate whether the induced current in the rod is into or out of the page. Indicate the direction of the magnetic force on the rod, and explain why the rod does not stay accelerating at $g\sin\theta$.

**(c)** (i) Write Newton's second law along the slope as a differential equation for $v$.
(ii) Derive the terminal speed $v_T$ and calculate it.
(iii) Solve for $v(t)$ and calculate the time constant.

**(d)** (i) Calculate the time at which the rod reaches $0.90\,v_T$, and the distance it has slid by then.
(ii) Calculate the energy dissipated in the resistor during this time.

**(e)** Show that, at terminal speed, the rate at which gravity does work on the rod equals the power dissipated in the resistor.

**(f)** Without calculating, indicate whether the terminal speed would be larger, smaller, or the same if the field were instead perpendicular to the plane of the rails, with the same magnitude. Justify your answer.

#### u13-wp-07 — The electric field induced by a solenoid

Tier 3 · CED 13.2, 12.4 · faraday-lenz, field-by-region-sketch, flux, limiting-case-check · ~28 min

A long solenoid of radius $R=3.0$ cm has $n=2000$ turns per meter. Its current increases at a steady rate $dI/dt=150$ A/s, and the current flows counterclockwise as seen in the figure, so the field inside points out of the page and is increasing. A thin circular ring of radius $2R$ and resistance $0.050\ \Omega$ is centered on the solenoid's axis in a plane perpendicular to it. Point $P$ is inside the solenoid, a distance $R/2$ from the axis.

> **[Figure]** Cross-section of a long solenoid of radius R with magnetic field out of the page and increasing; solenoid current counterclockwise; a coaxial dashed ring of radius 2R; point P inside at distance R/2 from the axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-07_setup.png))

**(a)** Calculate the rate of change of the magnetic field inside the solenoid.

**(b)** The changing field produces an induced electric field whose field lines are circles centered on the axis.
(i) Using Faraday's law in the form $\oint\vec E\cdot d\vec\ell=-d\Phi_B/dt$, derive the magnitude of $\vec E$ at distance $r$ from the axis for $r<R$ and for $r>R$, in terms of $r$, $R$, and $dB/dt$.
(ii) Indicate whether these field lines circulate clockwise or counterclockwise in the figure. Justify your answer.
(iii) Sketch $E$ as a function of $r$ from $0$ to $3R$.

**(c)** Calculate the induced emf and the current in the ring, and indicate the current's direction.

**(d)** An electron is momentarily at rest at $P$. Calculate the magnitude of the force on it, and describe its direction.

**(e)** The ring is replaced by one of radius $3R$ made of the same wire (so its resistance is $1.5$ times as large). Indicate whether the induced current is greater than, less than, or equal to the current in (c). Justify your answer.

#### u13-wp-08 — An inductor that charges a capacitor

Tier 4 · CED 13.5, 13.6, 13.4 · rl-circuit, lc-circuit, inductance, graph-translation · ~22 min · exam-mimic: Mathematical Routines (MR), 10 points

**1.** The circuit in Figure 1 contains a battery of emf $\mathcal E$ and negligible internal resistance, a resistor of resistance $R$, an ideal inductor of inductance $L$, and an uncharged capacitor of capacitance $C$. The upper end of the inductor is attached to switch $S$, which can connect the inductor either to the resistor (position 1) or to the capacitor (position 2). The wires have negligible resistance.

> **[Figure]** Figure 1: battery E and resistor R on the left; switch S at the top of the inductor L can touch contact 1 (leading to R and the battery) or contact 2 (leading to capacitor C); the bottom ends of the battery, inductor, and capacitor share one wire ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-08_setup.png))

There is no current in the inductor when $S$ is moved to position 1.

**Part A**

While $S$ is in position 1, the current in the inductor is $I$. Apply the loop rule to obtain a differential equation for $I$. You do not need to solve it. Express your answer in terms of $\mathcal E$, $R$, $L$, $I$, and $dI/dt$.

**Part B**

$S$ stays in position 1 for a long time. Then, at time $t=0$, $S$ is moved to position 2 without interrupting the current in the inductor. Derive an expression for the greatest potential difference $\Delta V_{\max}$ that the capacitor reaches after $t=0$. Express your answer in terms of $\mathcal E$, $R$, $L$, $C$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

**Part C**

Let $T$ be the period of the oscillations that begin at $t=0$. Take the direction of the current in the inductor just before $t=0$ to be positive. On the axes in Figure 2, sketch the current $I_L$ in the inductor as a function of time from $t=0$ to $t=T$.

> **[Figure]** Figure 2: axes with I_L vertical (tick marks at +E/R and -E/R) and t horizontal (tick marks at T/4, T/2, 3T/4, T) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-08_IL-vs-t_axes.png))

**Part D**

The experiment is repeated with the capacitor replaced by one of capacitance $4C$. Everything else is unchanged.

Indicate whether the new value of $\Delta V_{\max}$ is greater than, less than, or equal to the value found in Part B by writing one of the following.

- New $\Delta V_{\max}$ > original $\Delta V_{\max}$
- New $\Delta V_{\max}$ < original $\Delta V_{\max}$
- New $\Delta V_{\max}$ = original $\Delta V_{\max}$

Justify your answer by referring to the expression you derived in Part B.

#### u13-wp-09 — A loop crossing two field regions

Tier 4 · CED 13.1, 13.2, 13.3 · flux, faraday-lenz, motional-emf, graph-translation, qualitative-justification · ~28 min · exam-mimic: Translation Between Representations (TBR), 12 points

**2.** A flat square loop of wire, with sides of length $s$ and total resistance $R$, lies flat in the plane of the page. An external force moves the loop in the $+x$-direction at a constant speed $v$. The loop passes through two neighboring regions of uniform magnetic field with sharp boundaries. In region 1, between $x=0$ and $x=2s$, the field has magnitude $B$ and points into the page. In region 2, between $x=2s$ and $x=3s$, the field has the same magnitude $B$ and points out of the page. Elsewhere the field is zero. The position of the loop's leading (right) edge is $x_f$, as shown in Figure 1.

> **[Figure]** Figure 1: square loop of side s moving in the +x direction with velocity v toward region 1 (field into the page, 0 < x < 2s), which borders region 2 (field out of the page, 2s < x < 3s); x axis marked 0, s, 2s, 3s; leading edge of the loop at x_f ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-09_setup.png))

**Part A**

Take magnetic flux into the page to be positive. On the axes in Figure 2, sketch the magnetic flux $\Phi_B$ through the loop as a function of $x_f$ for $-0.5s\le x_f\le4.5s$.

> **[Figure]** Figure 2: axes with Phi_B (into page positive) vertical, tick marks at +Bs^2 and -Bs^2, and x_f horizontal from -0.5s to 4.5s with tick marks at 0, s, 2s, 3s, 4s ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-09_Phi-vs-x_axes.png))

**Part B**

For each of the positions $x_f=s/2$, $x_f=3s/2$, and $x_f=5s/2$, state the direction of the induced current: clockwise, counterclockwise, or no current. Justify your answers in terms of magnetic flux.

**Part C**

Derive an expression for the size of the induced current when $x_f=5s/2$. Express your answer in terms of $B$, $s$, $v$, $R$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

**Part D**

On the axes in Figure 3, sketch the magnitude of the external force that keeps the loop's speed constant, as a function of $x_f$, over the same range. Ignore friction.

> **[Figure]** Figure 3: axes with applied force magnitude vertical, tick marks at B^2 s^2 v / R and 4 B^2 s^2 v / R, and x_f horizontal from -0.5s to 4.5s with tick marks at 0, s, 2s, 3s, 4s ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-09_F-vs-x_axes.png))

**Part E**

Indicate whether your sketch in Part D is consistent with your sketch in Part A. Justify your answer by describing how the force at a given position is related to a feature of the flux graph at that position.

#### u13-wp-10 — Measuring with induced emf

Tier 4 · CED 13.2, 13.3, 12.4 · experimental-design, linearization-graph, faraday-lenz, motional-emf · ~25 min · exam-mimic: Experimental Design and Analysis (LAB), 10 points

**3.** Parts A and B concern Experiment 1.

Students want to find the magnitude $B$ of the magnetic field in the gap between the pole faces of a large electromagnet. The field in the gap is uniform, vertical, and confined to the gap. Seen from above, the gap is a rectangle wider than any coil the students have. The students have:
- a rectangular coil of $N$ turns, wound on a thin frame, whose inner width $w$ is known;
- a low-friction cart and track that carry the coil horizontally into the gap, with the coil's leading side perpendicular to the track;
- a voltage sensor that records the emf across the coil's ends as a function of time;
- a motion sensor that records the cart's velocity as a function of time;
- a meterstick.

The students can push the cart by hand so that it enters the gap at different speeds. The arrangement is shown in Figure 1.

> **[Figure]** Figure 1: top view of a cart on a track carrying a rectangular coil of N turns and width w toward the gray rectangular gap of an electromagnet, where the field is into the page; a voltage sensor is connected to the coil, and a motion sensor sits at the end of the track ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-10_exp1.png))

**Part A**

i. Describe a procedure the students could follow to collect data from which $B$ can be found using a linear graph. State which quantities are measured and with which equipment.

ii. Describe one feature of the procedure that would reduce experimental uncertainty.

**Part B**

i. Indicate the quantities the students should plot on the vertical and horizontal axes to obtain a straight line.

ii. Describe how the students can find $B$ from the graph in Part B (i). You may include an equation.

Parts C and D concern Experiment 2.

In Experiment 2, students wind a small search coil of radius $r_2=1.20$ cm with an unknown number of turns $N_2$. They place it at the center of a long solenoid that has $n=1500$ turns per meter, with the coil's axis along the solenoid's axis, as shown in Figure 2. A programmable supply makes the solenoid current increase at a constant rate, which the students set and confirm with a current sensor to within about 2%. While the current is increasing, they read the magnitude of the emf $|\mathcal E|$ across the search coil on a voltmeter that reads to $0.01$ mV. Their results are in Table 1.

> **[Figure]** Figure 2: a long solenoid connected through a current sensor to a ramp supply; a small search coil with N2 turns and radius r2 sits at the middle of the solenoid, coaxial with it, and is connected to a voltmeter ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-10_exp2.png))

**Table 1**

| $dI/dt$ (A/s) | $\lvert\mathcal E\rvert$ (mV) |
|---|---|
| 25 | 2.66 |
| 50 | 5.08 |
| 75 | 7.85 |
| 100 | 10.19 |
| 125 | 13.02 |
| 150 | 15.31 |

**Part C**

i. On the grid in Figure 3, label the axes with quantities that will give a straight line from which $N_2$ can be found. Include units, as appropriate.

ii. On the same grid, plot the data.
  - Mark a linear numerical scale on each axis.
  - Plot every data point.

iii. On the grid, add the line of best fit for your points.

> **[Figure]** Figure 3: blank square grid, 20 by 20 squares ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-10_grid.png))

**Part D**

From the slope of the line you drew in Part C (iii), calculate the number of turns $N_2$ of the search coil.

---

### Unit 13 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

#### u13-wp-01 — Solution

**Setup.** The field is uniform over the loop, so $\Phi_B=\vec B\cdot\vec A=BA\cos\theta$. Take the area vector out of the page (along $\vec B$, so $\theta=0$ in parts (a)–(c)). Area $A=(0.25)(0.15)=0.0375$ m².

##### (a)
$$\Phi_B(0)=B(0)A=(0.80)(0.0375)\ \Rightarrow\ \boxed{\Phi_B=3.0\times10^{-2}\ \text{Wb}}$$

##### (b)
**(i)** Faraday's law with fixed area:
$$\mathcal E=-\frac{d\Phi_B}{dt}=-A\frac{dB}{dt}=-(0.0375)(-0.20)\ \Rightarrow\ \boxed{|\mathcal E|=7.5\times10^{-3}\ \text{V}}$$
$$I=\frac{|\mathcal E|}{R}=\frac{7.5\times10^{-3}}{0.50}\ \Rightarrow\ \boxed{I=1.5\times10^{-2}\ \text{A}=15\ \text{mA}}$$
Both are constant, because $B$ falls at a constant rate.

**(ii)** $\boxed{\text{Counterclockwise}}$. The flux through the loop points out of the page and is **decreasing**. The induced current makes its own field opposing this change, so the induced field inside the loop must point **out of the page** (to make up for the lost flux). By the right-hand rule, a current that makes a field out of the page inside the loop circulates counterclockwise.

##### (c)
$$q=I\,\Delta t=(0.015)(4.0)\ \Rightarrow\ \boxed{q=6.0\times10^{-2}\ \text{C}}$$
Check: $q=\dfrac{|\Delta\Phi_B|}{R}=\dfrac{(0.80-0)(0.0375)}{0.50}=0.060$ C ✓ (the field reaches 0 at $t=4.0$ s).

##### (d)
Only the component of $\vec B$ along the normal contributes: $\Phi_B=BA\cos60^\circ$.
$$|\mathcal E|=A\cos60^\circ\left|\frac{dB}{dt}\right|=(0.0375)(0.50)(0.20)\ \Rightarrow\ \boxed{|\mathcal E|=3.8\times10^{-3}\ \text{V}}$$
(half the value in (b)).

**Units check.** m²·T/s $=$ Wb/s $=$ V ✓; A·s $=$ C ✓.
**Limiting cases.** Normal perpendicular to $\vec B$ ($90^\circ$): no flux, so no emf ✓. Constant $B$: no emf, however large $B$ is ✓.

> **Points a reader would look for**
> - $\Phi_B=BA$ with the area converted correctly, units Wb (T·m²).
> - Faraday's law as a derivative of flux, $|\mathcal E|=A\,|dB/dt|$, then $I=\mathcal E/R$.
> - Lenz: name the flux direction, say it is **decreasing**, and say the induced field opposes the **change** (CR 2010 Q3, 2013 Q3: "opposes the field" is not accepted).
> - Tilted loop: $\cos\theta$ with $\theta$ measured from the normal (CR 2015 Q3).

#### Answer key: u13-wp-01 (A loop in a weakening field)

Area $A=(0.25)(0.15)=0.0375\ \text{m}^2$.

**(a)** $\Phi_B=B(0)A$ gives $\boxed{\mathbf{3.0\times10^{-2}\ Wb}}$ (out of the page).

**(b)(i)** $|\mathcal E|=A\,|dB/dt|=(0.0375)(0.20)$, so $\boxed{\mathbf{|\mathcal E|=7.5\times10^{-3}\ V}}$ and $I=\mathcal E/R$ gives $\boxed{\mathbf{I=15\ mA}}$. Both are constant.

**(b)(ii)** $\boxed{\mathbf{Counterclockwise}}$. Flux out of the page is decreasing, so the induced field must point out of the page inside the loop (it opposes the loss of flux). Right-hand rule: counterclockwise.

**(c)** $q=I\Delta t=(0.015)(4.0)$, so $\boxed{\mathbf{q=6.0\times10^{-2}\ C}}$. Check: $\Delta\Phi/R=0.030/0.50$.

**(d)** $\Phi=BA\cos60^\circ$, so $\mathcal E=(0.0375)(0.5)(0.20)$ and $\boxed{\mathbf{|\mathcal E|=3.8\times10^{-3}\ V}}$ (half of (b)).

#### u13-wp-02 — Solution

**Setup.** For a long solenoid $B=\mu_0nI=\mu_0NI/\ell$ inside, so the flux through all $N$ turns is $N\Phi_B=N(\mu_0NI/\ell)A$ and $L=N\Phi_B/I=\mu_{\text{core}}N^2A/\ell$. Area $A=\pi r^2=\pi(0.020)^2=1.257\times10^{-3}$ m².

##### (a)
$$L=\frac{\mu_0N^2A}{\ell}=\frac{(4\pi\times10^{-7})(800)^2(1.257\times10^{-3})}{0.40}\ \Rightarrow\ \boxed{L=2.5\times10^{-3}\ \text{H}=2.5\ \text{mH}}$$

##### (b)
**(i)** $U_L=\tfrac12LI^2=\tfrac12(2.53\times10^{-3})(3.0)^2\ \Rightarrow\ \boxed{U_L=1.1\times10^{-2}\ \text{J}}$

Check with the field energy: $B=\mu_0NI/\ell=7.54\times10^{-3}$ T, $u=B^2/2\mu_0$, times volume $A\ell$, gives $0.0114$ J ✓.

**(ii)** $$|\mathcal E|=L\left|\frac{dI}{dt}\right|=(2.53\times10^{-3})\frac{3.0}{5.0\times10^{-3}}\ \Rightarrow\ \boxed{|\mathcal E|=1.5\ \text{V}}$$
$\boxed{\text{Same direction as the current.}}$ The current is decreasing, so the flux through the solenoid's own turns is decreasing. The induced emf opposes that change, so it tries to keep the current going: it acts in the direction of the current.

##### (c)
**(i)** No resistance, so energy is conserved. All of the inductor's energy is in the capacitor when the capacitor's charge is largest (and the current is zero):
$$\tfrac12LI_0^2=\tfrac12C\,\Delta V_{\max}^2\ \Rightarrow\ \Delta V_{\max}=I_0\sqrt{\frac LC}=3.0\sqrt{\frac{2.53\times10^{-3}}{50\times10^{-6}}}\ \Rightarrow\ \boxed{\Delta V_{\max}=21\ \text{V}}$$
**(ii)** The circuit oscillates with $\omega=1/\sqrt{LC}=2.81\times10^3$ rad/s. The current starts at its maximum, so the charge is largest a quarter period later:
$$t=\frac T4=\frac{\pi}{2\omega}=\frac{\pi}{2}\sqrt{LC}\ \Rightarrow\ \boxed{t=5.6\times10^{-4}\ \text{s}=0.56\ \text{ms}}$$

##### (d)
$L\propto\mu_{\text{core}}$: $\boxed{L=400(2.53\times10^{-3})=1.0\ \text{H}}$

**Units check.** $\dfrac{\text{T·m/A}\cdot\text{m}^2}{\text{m}}=\dfrac{\text{Wb}}{\text{A}}=\text{H}$ ✓; $\text{A}\sqrt{\text{H/F}}=\text{A}\cdot\Omega=\text{V}$ ✓; $\sqrt{\text{H·F}}=\text{s}$ ✓.
**Limiting cases.** Larger $C$: smaller $\Delta V_{\max}$ and longer time to reach it ✓. $N\to2N$ quadruples $L$, since both $B$ and the number of turns double ✓.

> **Points a reader would look for**
> - $L=\mu_0N^2A/\ell$ with $A=\pi r^2$ (not $2\pi r$) and $N$ squared.
> - $|\mathcal E|=L\,|dI/dt|$ with ms converted to s; direction from "opposes the change in current".
> - Energy conservation $\tfrac12LI^2=\tfrac12C\Delta V^2$, not $Q=C\mathcal E$ from some battery.
> - Quarter period from $\omega=1/\sqrt{LC}$, and $T=2\pi/\omega$ (not $1/\omega$).

#### Answer key: u13-wp-02 (A solenoid as an inductor)

**(a)** $L=\mu_0N^2A/\ell$ with $A=\pi r^2=1.257\times10^{-3}\ \text{m}^2$: $\boxed{\mathbf{L=2.5\times10^{-3}\ H}}$ (2.527 mH).

**(b)(i)** $U=\tfrac12LI^2=\tfrac12(2.527\times10^{-3})(3.0)^2$: $\boxed{\mathbf{U=1.1\times10^{-2}\ J}}$.

**(b)(ii)** $|\mathcal E|=L|\Delta I/\Delta t|=(2.527\times10^{-3})(3.0/5.0\times10^{-3})$: $\boxed{\mathbf{1.5\ V}}$. Direction: $\boxed{\mathbf{same\ as\ the\ current}}$. The current (and flux) is decreasing, and the induced emf opposes the decrease by trying to sustain the current.

**(c)(i)** Energy conservation $\tfrac12LI^2=\tfrac12C\,\Delta V^2$ gives $\Delta V=I\sqrt{L/C}$: $\boxed{\mathbf{\Delta V_{max}=21\ V}}$.

**(c)(ii)** The current is at maximum at $t=0$, so the capacitor is full after a quarter period: $t=\tfrac{\pi}{2}\sqrt{LC}$ gives $\boxed{\mathbf{t=5.6\times10^{-4}\ s}}$.

**(d)** $L\propto\mu$: $\boxed{\mathbf{L=400(2.527\ mH)=1.0\ H}}$.

#### u13-wp-03 — Solution

**Setup.** The wire's field at distance $x$ is $B=\mu_0I/2\pi x$ (Ampère's law). It varies across the loop, so the flux must be found by integration over thin strips parallel to the wire, each of area $dA=a\,dx$, on which $B$ is constant. Axes: $+x$ right, $+y$ up, $+z$ out of the page.

##### (a)
Right-hand rule: thumb along $+y$, fingers curl into the page on the right side. $\boxed{\vec B\ \text{into the page}\ (\otimes)}$ everywhere in the loop.

##### (b)
$$\Phi_B=\int\vec B\cdot d\vec A=\int_d^{d+b}\frac{\mu_0I}{2\pi x}\,a\,dx\ \Rightarrow\ \boxed{\Phi_B=\frac{\mu_0Ia}{2\pi}\ln\frac{d+b}{d}}$$
At $d=0.050$ m: $\Phi_B=(2\times10^{-7})(20)(0.30)\ln3\ \Rightarrow\ \boxed{\Phi_B=1.3\times10^{-6}\ \text{Wb}}$ (into the page).

##### (c)
**(i)** Only $d$ changes, with $dd/dt=v$. Chain rule:
$$|\mathcal E|=\left|\frac{d\Phi_B}{dt}\right|=\frac{\mu_0Ia}{2\pi}\left|\frac{1}{d+b}-\frac1d\right|v\ \Rightarrow\ \boxed{|\mathcal E|=\frac{\mu_0Iabv}{2\pi d(d+b)}}$$
**(ii)** A rod of length $a$ moving at $v$ perpendicular to a field $B$ has emf $Bav$. The near side (field $\mu_0I/2\pi d$) and the far side (field $\mu_0I/2\pi(d+b)$) both push charge toward $+y$ ($\vec v\times\vec B=\hat x\times(-\hat z)=+\hat y$), so around the loop their emfs oppose and the net is the difference:
$$|\mathcal E|=\frac{\mu_0Iav}{2\pi}\left(\frac1d-\frac{1}{d+b}\right)=\frac{\mu_0Iabv}{2\pi d(d+b)}\ \checkmark$$
On the short sides $\vec v\times\vec B$ is along $y$, perpendicular to those sides, so they contribute nothing.

**(iii)** $$|\mathcal E|=\frac{(2\times10^{-7})(20)(0.30)(0.10)(2.0)}{(0.050)(0.150)}=3.2\times10^{-5}\ \text{V},\qquad I_{\text{ind}}=\frac{|\mathcal E|}{R}\ \Rightarrow\ \boxed{I_{\text{ind}}=1.6\times10^{-3}\ \text{A, clockwise}}$$
Justification: the flux is into the page and **decreasing**, because the loop moves to where the field is weaker. The induced field opposes the decrease, so it points into the page inside the loop, which requires a clockwise current. (Consistent with (ii): the near side wins, pushing current up the near side, i.e. up the left side — clockwise.)

##### (d)
**(i)** Clockwise current: up the near (left) side, down the far side. Force on the near side: $I\,a\hat y\times(-B\hat z)=-IaB\,\hat x$, toward the wire. The far side carries the opposite current in a weaker field, so its force is away from the wire but smaller. The forces on the short sides cancel. Net:
$$F=I_{\text{ind}}a\frac{\mu_0I}{2\pi}\left(\frac1d-\frac1{d+b}\right)=(1.6\times10^{-3})(0.30)(2\times10^{-7})(20)(13.3)\ \Rightarrow\ \boxed{F=2.6\times10^{-8}\ \text{N, toward the wire}}$$
This opposes the motion, as Lenz's law requires.

**(ii)** $P_{\text{ext}}=Fv=(2.56\times10^{-8})(2.0)=5.1\times10^{-8}$ W, and $I_{\text{ind}}^2R=(1.6\times10^{-3})^2(0.020)=5.1\times10^{-8}$ W ✓. In symbols, $F=I_{\text{ind}}\mathcal E/v$, so $Fv=I_{\text{ind}}\mathcal E=I_{\text{ind}}^2R$.

**Units check.** $\dfrac{\text{T·m/A}\cdot\text{A}\cdot\text{m}^2\cdot\text{m/s}}{\text{m}^2}=\text{T·m}^2/\text{s}=\text{V}$ ✓.
**Limiting cases.** $b\ll d$: $|\mathcal E|\to\dfrac{\mu_0Iab\,v}{2\pi d^2}=A\,v\left|\dfrac{dB}{dx}\right|$, the result for a small loop ✓. $d\to\infty$: emf $\to0$ because the field becomes uniform across the loop ✓.

> **Points a reader would look for**
> - Flux by integration with $dA=a\,dx$ and $B(x)$ inside the integral, not $B\times$ area (CR 2004 Q3, 2010 Q3, 2022 Set 1 Q3).
> - Emf from the **time** derivative of the flux, using $dd/dt=v$ (CR 2010 Q3: integrating over time instead of area, or the reverse).
> - Lenz justification naming the flux direction and that it **decreases** (CR 2022 Set 1 Q3: field vs flux).
> - Net force as the difference of the two long-side forces, directed toward the wire.

#### Answer key: u13-wp-03 (A loop moving away from a long wire)

**(a)** Right-hand rule, current in $+y$: to the right of the wire $\boxed{\mathbf{\vec B\ into\ the\ page\ (\otimes)}}$.

**(b)** Strip $dA=a\,dx$, $B=\mu_0I/2\pi x$:
$$\boxed{\mathbf{\Phi_B=\frac{\mu_0Ia}{2\pi}\ln\frac{d+b}{d}}}$$
At $d=0.050$ m: $(2\times10^{-7})(20)(0.30)\ln 3=\boxed{\mathbf{1.3\times10^{-6}\ Wb}}$ (into the page).

**(c)(i)** $\dot d=v$, so $\boxed{\mathbf{|\mathcal E|=\frac{\mu_0Iabv}{2\pi d(d+b)}}}$.

**(c)(ii)** Near side $B_1av$, far side $B_2av$, opposing around the loop: $\frac{\mu_0Iav}{2\pi}\left(\frac1d-\frac1{d+b}\right)$, identical to (i). The short sides have $\vec v\times\vec B$ perpendicular to them and contribute zero.

**(c)(iii)** $\mathcal E=3.2\times10^{-5}$ V, so $\boxed{\mathbf{I=1.6\times10^{-3}\ A,\ clockwise}}$. Flux into the page is decreasing, so the induced field is into the page inside the loop, which needs a clockwise current.

**(d)(i)** Net force $F=Ia\frac{\mu_0I_w}{2\pi}\left(\frac1d-\frac1{d+b}\right)$: $\boxed{\mathbf{F=2.6\times10^{-8}\ N,\ toward\ the\ wire}}$ (opposes the motion; the short-side forces cancel).

**(d)(ii)** $P=Fv=5.12\times10^{-8}$ W and $I^2R=(1.6\times10^{-3})^2(0.020)=5.12\times10^{-8}$ W. Symbolically $Fv=I\mathcal E=I^2R$.

#### u13-wp-04 — Solution

**Setup.** The circuit is rod + rails + $R$. As the rod moves right, the enclosed area grows at rate $Lv$, so $|\mathcal E|=BLv$, $I=BLv/R$, and the field pushes on the current in the rod with $F=ILB=B^2L^2v/R$, opposing the motion. Axes: $+x$ right, $+y$ up (toward the top rail), $+z$ out of the page; $\vec B=-B\hat z$.

##### (a)
$\boxed{\text{Toward the top rail (up the rod).}}$ The flux into the page through the circuit grows as the area grows. The induced current makes a field out of the page inside the circuit to oppose this increase, so the current is counterclockwise: up through the rod. (Same answer from the force on charges in the rod: $\vec v\times\vec B=\hat x\times(-\hat z)=+\hat y$.)

##### (b)
$$I_0=\frac{BLv_0}{R}=\frac{(0.60)(0.25)(4.0)}{0.30}\ \Rightarrow\ \boxed{I_0=2.0\ \text{A}},\qquad F_0=I_0LB=(2.0)(0.25)(0.60)\ \Rightarrow\ \boxed{F_0=0.30\ \text{N, to the left}}$$
Direction: $I\,L\hat y\times(-B\hat z)=-ILB\,\hat x$.

##### (c)
**(i)** The magnetic force is the only horizontal force:
$$m\frac{dv}{dt}=-\frac{B^2L^2}{R}v$$
**(ii)** Separate variables: $\displaystyle\int_{v_0}^{v}\frac{dv'}{v'}=-\frac{B^2L^2}{mR}\int_0^t dt'$, so
$$\boxed{v(t)=v_0e^{-t/\tau},\quad \tau=\frac{mR}{B^2L^2}}\qquad \tau=\frac{(0.050)(0.30)}{(0.60)^2(0.25)^2}\ \Rightarrow\ \boxed{\tau=0.67\ \text{s}}$$

##### (d)
$$x=\int_0^\infty v_0e^{-t/\tau}dt=v_0\tau=(4.0)(0.667)\ \Rightarrow\ \boxed{x=2.7\ \text{m}}$$
The rod never quite stops, but it covers a finite distance.

##### (e)
All the kinetic energy goes into the resistor: $Q=\tfrac12mv_0^2=\tfrac12(0.050)(4.0)^2\ \Rightarrow\ \boxed{Q=0.40\ \text{J}}$.
Check by integration: $\int_0^\infty I^2R\,dt=\dfrac{B^2L^2v_0^2}{R}\cdot\dfrac{\tau}{2}=0.40$ J ✓.

Charge: $q=\int I\,dt=\dfrac{BL}{R}\int v\,dt=\dfrac{BLx}{R}=\dfrac{(0.60)(0.25)(2.67)}{0.30}\ \Rightarrow\ \boxed{q=1.3\ \text{C}}$.
Check with impulse: $\int F\,dt=BL\,q=mv_0\Rightarrow q=\dfrac{mv_0}{BL}=1.33$ C ✓.

**Units check.** $B^2L^2v/R$ is a force, so $B^2L^2/R$ is N·s/m $=$ kg/s, and $m/(\text{kg/s})=$ s ✓.
**Limiting cases.** $R\to\infty$ (open circuit): $\tau\to\infty$, the rod coasts forever ✓. Heavier rod: longer $\tau$, farther travel ✓.

> **Points a reader would look for**
> - $\mathcal E=BLv$ from the changing area, $I=\mathcal E/R$, $F=ILB$.
> - Newton's second law with the magnetic force as the only horizontal force; the differential equation shown, not just the answer (CR 2012 Q3).
> - Correct separation and limits giving an exponential with $\tau=mR/B^2L^2$.
> - Energy: dissipated heat equals the initial kinetic energy.

#### Answer key: u13-wp-04 (A rod coasting on rails)

**(a)** $\boxed{\mathbf{Toward\ the\ top\ rail}}$. Flux into the page grows, so the induced field is out of the page, giving a counterclockwise loop current, which is upward in the rod. Check: $\vec v\times\vec B=\hat x\times(-\hat z)=+\hat y$.

**(b)** $I_0=BLv_0/R=(0.60)(0.25)(4.0)/0.30$: $\boxed{\mathbf{2.0\ A}}$. $F_0=I_0LB$: $\boxed{\mathbf{0.30\ N}}$ (to the left).

**(c)(i)** $\boxed{\mathbf{m\,\frac{dv}{dt}=-\frac{B^2L^2}{R}v}}$

**(c)(ii)** $\boxed{\mathbf{v(t)=v_0e^{-t/\tau},\ \ \tau=\frac{mR}{B^2L^2}=0.67\ s}}$

**(d)** $x=\int_0^\infty v\,dt=v_0\tau$: $\boxed{\mathbf{2.7\ m}}$.

**(e)** $Q=\tfrac12mv_0^2=\boxed{\mathbf{0.40\ J}}$. $q=mv_0/(BL)=\boxed{\mathbf{1.3\ C}}$ (equals $BLx/R$).

#### u13-wp-05 — Solution

**Setup.** An inductor's current cannot change instantly (that would need an infinite emf). So just after a switch moves, $I_L$ keeps its old value. A long time later, $dI_L/dt=0$, so the ideal inductor has no potential difference across it and behaves like a wire. Let $I_1$ be the current in $R_1$, $I_2$ in $R_2$, $I_L$ in the inductor: $I_1=I_2+I_L$.

##### (a)
Just after closing, $I_L=0$, so all current goes through $R_1$ and $R_2$ in series.
**(i)** $I_1=\dfrac{\mathcal E}{R_1+R_2}=\dfrac{24}{18}\ \Rightarrow\ \boxed{I_1=1.3\ \text{A}}$
**(ii)** The inductor is in parallel with $R_2$: $\Delta V_L=I_1R_2=(1.33)(12)\ \Rightarrow\ \boxed{\Delta V_L=16\ \text{V}}$
**(iii)** $\dfrac{dI_L}{dt}=\dfrac{\Delta V_L}{L}=\dfrac{16}{0.90}\ \Rightarrow\ \boxed{\dfrac{dI_L}{dt}=18\ \text{A/s}}$

##### (b)
The inductor acts as a wire and short-circuits $R_2$:
$$\boxed{I_2=0},\qquad \boxed{I_1=I_L=\frac{\mathcal E}{R_1}=4.0\ \text{A}}$$

##### (c)
**(i)** Outer loop (battery, $R_1$, inductor): $\ \mathcal E-I_1R_1-L\dfrac{dI_L}{dt}=0$.
Loop through $R_2$ and the inductor: $\ I_2R_2=L\dfrac{dI_L}{dt}$, so $I_1=I_L+\dfrac{L}{R_2}\dfrac{dI_L}{dt}$.
Substitute:
$$\mathcal E-R_1I_L-L\left(1+\frac{R_1}{R_2}\right)\frac{dI_L}{dt}=0\quad\Longleftrightarrow\quad \frac{\mathcal E}{R_1}-I_L=\frac{L}{R_{\text{eq}}}\frac{dI_L}{dt},\qquad R_{\text{eq}}=\frac{R_1R_2}{R_1+R_2}=4.0\ \Omega$$
**(ii)** With $I_L(0)=0$:
$$\boxed{I_L(t)=\frac{\mathcal E}{R_1}\left(1-e^{-t/\tau}\right)=4.0\left(1-e^{-t/\tau}\right)\ \text{A},\qquad \tau=\frac{L}{R_{\text{eq}}}=\frac{0.90}{4.0}=0.225\ \text{s}}$$
(The inductor "sees" $R_1$ and $R_2$ in parallel, as the Thévenin resistance with the battery replaced by a wire.)
Half the final value: $1-e^{-t/\tau}=\tfrac12\Rightarrow t=\tau\ln2\ \Rightarrow\ \boxed{t=0.16\ \text{s}}$
Check against (a)(iii): $dI_L/dt|_0=(4.0)/(0.225)=17.8$ A/s ✓.

##### (d)
**(i)** Opening S removes the battery and $R_1$. The inductor current, $4.0$ A, cannot change instantly, so it now flows around the loop through $R_2$:
$$\Delta V_{R_2}=I_LR_2=(4.0)(12)\ \Rightarrow\ \boxed{\Delta V_{R_2}=48\ \text{V}}$$
This is **twice the battery's 24 V**. The inductor can produce whatever emf is needed to keep its current momentarily unchanged.
**(ii)** The decay loop contains only $L$ and $R_2$: $\boxed{\tau'=L/R_2=0.075\ \text{s}}$. All the stored energy ends up in $R_2$:
$$Q=\tfrac12LI_L^2=\tfrac12(0.90)(4.0)^2\ \Rightarrow\ \boxed{Q=7.2\ \text{J}}$$
**(iii)**

> **[Figure]** Inductor current rises from 0 toward 4.0 A with time constant 0.225 s (2.53 A at t = tau), stays at 4.0 A, then after the switch is opened (switch opened at an arbitrary later time, here 1.5 s) decays to 0 with time constant 0.075 s; no jump in the current at either switching ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-05_IL_solution.png))

Key features: starts at 0 with a finite slope; approaches 4.0 A; **continuous** at the instant of opening (no jump); then a much faster exponential decay to 0.

**Units check.** H/Ω $=$ (V·s/A)/(V/A) $=$ s ✓.
**Limiting cases.** $R_2\to\infty$ (branch removed): $\tau\to L/R_1$, the simple series RL ✓. $R_2\to0$: the inductor is bypassed, $\tau\to0$ ✓.

> **Points a reader would look for**
> - $I_L=0$ just after closing, so $R_1$ and $R_2$ are in series; the inductor's $\Delta V$ equals that of $R_2$ (CR 2008 Q2: confusing inductor and capacitor behavior at $t=0$).
> - Long after: inductor as a zero-resistance wire that shorts $R_2$, not "no current anywhere" (CR 2008 Q2, 2019 Set 1).
> - Time constant uses the resistance seen by the inductor, which changes when the switch opens (CR 2017: $\tau$ depends on $R$).
> - Sketch: correct start, asymptote, continuity at the switching instant.

#### Answer key: u13-wp-05 (Closing and opening an RL circuit)

**(a)** At $t=0^+$, $I_L=0$, so $R_1$ and $R_2$ act in series.
(i) $I_{R_1}=24/18=\boxed{\mathbf{1.3\ A}}$. (ii) $\Delta V_L=\Delta V_{R_2}=(1.333)(12)=\boxed{\mathbf{16\ V}}$. (iii) $dI_L/dt=16/0.90=\boxed{\mathbf{18\ A/s}}$.

**(b)** The inductor is a wire and shorts $R_2$: $\boxed{\mathbf{I_{R_1}=4.0\ A,\ \ I_{R_2}=0,\ \ I_L=4.0\ A}}$.

**(c)(i)** Node voltage $V$ across the parallel pair: $V=L\,dI_L/dt$, $V=24-6(I_L+V/12)$, so $V=16-4I_L$ and
$$\boxed{\mathbf{0.90\,\frac{dI_L}{dt}=16-4I_L}}$$

**(c)(ii)** $\boxed{\mathbf{I_L=4.0\,(1-e^{-t/\tau})\ A,\ \ \tau=L/(R_1\|R_2)=0.225\ s}}$. $I_L=2.0$ A at $t=\tau\ln2=\boxed{\mathbf{0.16\ s}}$.

**(d)(i)** $I_L=4.0$ A is forced through $R_2$: $\Delta V_{R_2}=4.0\times12=\boxed{\mathbf{48\ V}}$, twice the battery emf. Current in $R_2$ reverses relative to before.

**(d)(ii)** $\tau'=L/R_2=\boxed{\mathbf{0.075\ s}}$. $Q=\tfrac12LI^2=\tfrac12(0.90)(4.0)^2=\boxed{\mathbf{7.2\ J}}$.

**(d)(iii)** Rise from 0 with initial slope 17.8 A/s toward 4.0 A, continuous (no jump) at the opening, then a faster decay to 0 with $\tau'=0.075$ s.

> **[Figure]** Inductor current: exponential rise to 4.0 A with tau = 0.225 s, then continuous fast decay with tau = 0.075 s after the switch reopens ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-05_key_diii.png))

#### u13-wp-06 — Solution

**Setup.** Axes: $+x$ right, $+y$ up, $+z$ out of the page; $\vec B=B\hat y$. Down the slope is $\hat s=(\cos\theta,-\sin\theta,0)$. The circuit (rod, rails, $R$) lies in the inclined plane, whose normal makes angle $\theta$ with the vertical. So only $B\cos\theta$, the component of $\vec B$ perpendicular to the rails' plane, threads the circuit.

##### (a)
Let $x$ be the distance the rod has slid. The area of the circuit grows at rate $L\,dx/dt=Lv$, and the flux is $\Phi_B=B\cos\theta\cdot A$. So
$$|\mathcal E|=\frac{d\Phi_B}{dt}=B\cos\theta\,\frac{dA}{dt}=BLv\cos\theta\ \checkmark$$
(Equivalently, only the velocity component perpendicular to $\vec B$, $v\cos\theta$, produces a $\vec v\times\vec B$ force along the rod.)

##### (b)
For positive charges in the rod: $\vec v\times\vec B=v(\cos\theta\hat x-\sin\theta\hat y)\times B\hat y=vB\cos\theta\,\hat z$. $\boxed{\text{Current in the rod flows out of the page.}}$

Force: $\vec F=I\vec L\times\vec B=IL\hat z\times B\hat y=-ILB\,\hat x$. $\boxed{\text{Horizontal, to the left}}$ (toward the uphill side). Its component along the slope is $ILB\cos\theta$ **up** the slope (the other component presses the rod into the rails). This retarding force grows with $v$ (because $I\propto v$), so the net force down the slope shrinks as the rod speeds up, and the acceleration falls from $g\sin\theta$ toward zero.

##### (c)
**(i)** $I=\dfrac{BLv\cos\theta}{R}$, so the up-slope magnetic component is $\dfrac{B^2L^2\cos^2\theta}{R}v$:
$$m\frac{dv}{dt}=mg\sin\theta-\frac{B^2L^2\cos^2\theta}{R}\,v$$
**(ii)** At terminal speed $dv/dt=0$:
$$\boxed{v_T=\frac{mgR\sin\theta}{B^2L^2\cos^2\theta}}=\frac{(0.20)(9.8)(0.40)(0.50)}{(0.80)^2(0.50)^2(0.75)}\ \Rightarrow\ \boxed{v_T=3.3\ \text{m/s}}$$
**(iii)** With $k=B^2L^2\cos^2\theta/R=0.12$ kg/s, the equation is $\dfrac{dv}{dt}=\dfrac{v_T-v}{\tau}$ with $\tau=m/k$. Separate: $\displaystyle\int_0^v\frac{dv'}{v_T-v'}=\int_0^t\frac{dt'}{\tau}$, so
$$\boxed{v(t)=v_T\left(1-e^{-t/\tau}\right)},\qquad \tau=\frac{mR}{B^2L^2\cos^2\theta}=\frac{0.20}{0.12}\ \Rightarrow\ \boxed{\tau=0.67\ \text{s}}$$
Check: initial slope $v_T/\tau=g\sin\theta=4.9$ m/s² ✓.

##### (d)
**(i)** $e^{-t/\tau}=0.10\Rightarrow t=\tau\ln10\ \Rightarrow\ \boxed{t=1.5\ \text{s}}$ (1.54 s).
$$x=\int_0^t v\,dt'=v_T\left[t-\tau\left(1-e^{-t/\tau}\right)\right]=3.267\,[1.535-0.667(0.90)]\ \Rightarrow\ \boxed{x=3.1\ \text{m}}$$
**(ii)** Energy conservation: loss of gravitational energy $=$ kinetic energy gained $+$ heat. At this time $v=0.90v_T=2.94$ m/s.
$$Q=mgx\sin\theta-\tfrac12mv^2=(0.20)(9.8)(3.05)(0.50)-\tfrac12(0.20)(2.94)^2=2.99-0.86\ \Rightarrow\ \boxed{Q=2.1\ \text{J}}$$
(Integrating $I^2R$ over time gives the same 2.13 J.)

##### (e)
At $v_T$: $P_{\text{grav}}=mgv_T\sin\theta=(0.20)(9.8)(3.267)(0.50)=3.20$ W. $P_R=\dfrac{(BLv_T\cos\theta)^2}{R}=\dfrac{(0.80\cdot0.50\cdot3.267\cdot0.866)^2}{0.40}=3.20$ W ✓. In symbols, using $v_T$: $\dfrac{B^2L^2\cos^2\theta\,v_T^2}{R}=\left(\dfrac{B^2L^2\cos^2\theta}{R}v_T\right)v_T=(mg\sin\theta)v_T$. The kinetic energy is constant, so all of gravity's work becomes heat.

##### (f)
$\boxed{\text{Smaller.}}$ With $\vec B$ perpendicular to the rails, the full field threads the circuit and the full force $ILB$ acts up the slope. The emf for a given speed is larger (no $\cos\theta$), so the current is larger and the retarding force is larger, and balance with $mg\sin\theta$ occurs at a lower speed: $v_T=mgR\sin\theta/B^2L^2=2.45$ m/s.

**Units check.** $\dfrac{\text{kg·m/s}^2\cdot\Omega}{\text{T}^2\text{m}^2}$: since $B^2L^2v/R$ is a force (N), $B^2L^2/R$ is N·s/m, and N$/(\text{N·s/m})=$ m/s ✓.
**Limiting cases.** $\theta\to0$: $v_T\to0$ (no driving force) ✓. $\theta\to90^\circ$: rails vertical and parallel to $\vec B$, no flux change, $v_T\to\infty$ (free fall) ✓. $B\to0$: $\tau\to\infty$, $v=gt\sin\theta$ ✓.

> **Points a reader would look for**
> - Flux uses the component of $\vec B$ normal to the rails' plane ($\cos\theta$), in both the emf and the force component (CR 2015 Q3: wrong angle).
> - Both gravity and the magnetic force in Newton's second law (CR 2012 Q3: gravity left out; differential equation not shown).
> - Direction from the right-hand rule, stated with the reasoning, not just "RHR" (CR 2012 Q3, 2013 Q3).
> - Energy bookkeeping: heat $=$ gravitational loss $-$ kinetic gain.

#### Answer key: u13-wp-06 (Rod sliding down inclined rails in a vertical field)

**(a)** Flux through the circuit is $B\times$(horizontal projection of the loop area); sliding a distance $dx$ along the slope changes that projection by $L\cos\theta\,dx$. So $\mathcal E=d\Phi/dt=\boxed{\mathbf{BLv\cos\theta}}$. (Equivalently, only the component of $\vec v$ perpendicular to $\vec B$, $v\cos\theta$, counts.)

**(b)** Velocity is $(\cos\theta,-\sin\theta,0)$, $\vec B=B\hat y$: $\vec v\times\vec B=Bv\cos\theta\,\hat z$. Current in rod: $\boxed{\mathbf{\text{out of the page}}}$ ($+z$). Force $I\vec L\times\vec B\propto\hat z\times\hat y=-\hat x$: $\boxed{\mathbf{\text{horizontal, to the left}}}$ (it has a component up the slope, $F\cos\theta$). The force grows with $v$ and opposes the motion (Lenz), so net acceleration falls below $g\sin\theta$.

**(c)(i)** $I=BLv\cos\theta/R$, force component along slope $=BIL\cos\theta$:
$$\boxed{\mathbf{m\frac{dv}{dt}=mg\sin\theta-\frac{B^2L^2\cos^2\theta}{R}\,v}}$$
**(c)(ii)** $v_T=\dfrac{mgR\sin\theta}{B^2L^2\cos^2\theta}=\boxed{\mathbf{3.3\ m/s}}$ (3.267).
**(c)(iii)** $v=v_T(1-e^{-t/\tau})$, $\tau=\dfrac{mR}{B^2L^2\cos^2\theta}=\boxed{\mathbf{0.67\ s}}$.

**(d)(i)** $0.9=1-e^{-t/\tau}\Rightarrow t=\tau\ln10=\boxed{\mathbf{1.5\ s}}$. Distance $x=v_T[t-\tau(1-e^{-t/\tau})]=v_T\tau(\ln10-0.9)=\boxed{\mathbf{3.1\ m}}$ along the slope (3.05).
**(d)(ii)** Energy: $mg\,x\sin\theta-\tfrac12m(0.9v_T)^2=2.99-0.86=\boxed{\mathbf{2.1\ J}}$ (SymPy integral of $\mathcal E^2/R$ gives 2.129 J).

**(e)** At $v_T$: $P_g=mg\sin\theta\,v_T$. $P_R=\mathcal E^2/R=B^2L^2v_T^2\cos^2\theta/R=v_T\,(mg\sin\theta)$ using $v_T$ from (c)(ii). They are **equal** (both 3.2 W).

**(f)** $\boxed{\mathbf{\text{Smaller}}}$. A perpendicular field gives $\mathcal E=BLv$ and a force $B^2L^2v/R$ fully along the slope, i.e. a larger drag for the same $v$ (no $\cos^2\theta$ factor): $v_T=mgR\sin\theta/(B^2L^2)=2.45$ m/s.

#### u13-wp-07 — Solution

**Setup.** Inside a long solenoid $B=\mu_0nI$ (uniform); outside, $B\approx0$. By symmetry, the induced $\vec E$ has the same magnitude at every point of a circle centered on the axis and is tangent to it. So for a circular path of radius $r$, $\oint\vec E\cdot d\vec\ell=E\,(2\pi r)$.

##### (a)
$$\frac{dB}{dt}=\mu_0n\frac{dI}{dt}=(4\pi\times10^{-7})(2000)(150)\ \Rightarrow\ \boxed{\frac{dB}{dt}=0.38\ \text{T/s}}$$

##### (b)
**(i)** Inside, $r<R$: the circle encloses flux $\pi r^2B$.
$$E(2\pi r)=\pi r^2\frac{dB}{dt}\ \Rightarrow\ \boxed{E=\frac r2\frac{dB}{dt}}$$
Outside, $r>R$: only the area $\pi R^2$ carries field.
$$E(2\pi r)=\pi R^2\frac{dB}{dt}\ \Rightarrow\ \boxed{E=\frac{R^2}{2r}\frac{dB}{dt}}$$
Both give $\tfrac R2\,dB/dt$ at $r=R$, so $E$ is continuous. The outside field is **not** zero even though $B$ is zero there.

**(ii)** $\boxed{\text{Clockwise.}}$ The flux out of the page is increasing. The induced emf drives current (and the induced $\vec E$ points) in the sense that would make a field **into** the page inside the circle, opposing the increase. By the right-hand rule that sense is clockwise.

**(iii)**

> **[Figure]** E rises linearly from 0 at the axis to (R/2)dB/dt at r = R, then falls as 1/r outside; marked values (R/4)dB/dt at R/2 and at 2R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-07_E-vs-r_solution.png))

##### (c)
$$|\mathcal E|=\frac{d\Phi_B}{dt}=\pi R^2\frac{dB}{dt}=\pi(0.030)^2(0.377)\ \Rightarrow\ \boxed{|\mathcal E|=1.1\times10^{-3}\ \text{V}}$$
$$I=\frac{|\mathcal E|}{R_{\text{ring}}}=\frac{1.07\times10^{-3}}{0.050}\ \Rightarrow\ \boxed{I=2.1\times10^{-2}\ \text{A, clockwise}}$$
Check: $E(2R)=\tfrac R4\frac{dB}{dt}=2.83\times10^{-3}$ V/m, and $E\cdot2\pi(2R)=1.07\times10^{-3}$ V ✓.

##### (d)
$E(R/2)=\dfrac{R}{4}\dfrac{dB}{dt}=\dfrac{0.030}{4}(0.377)=2.8\times10^{-3}$ V/m.
$$F=eE=(1.60\times10^{-19})(2.83\times10^{-3})\ \Rightarrow\ \boxed{F=4.5\times10^{-22}\ \text{N}}$$
Direction: tangent to the circle of radius $R/2$ through $P$. The electron is negative, so the force is opposite to $\vec E$: **counterclockwise**. At $P$ as drawn (to the right of the axis) that is **toward the top of the page**. The electron is at rest, so there is no magnetic force on it.

##### (e)
$\boxed{\text{Less than.}}$ The emf is the same, $\pi R^2\,dB/dt$, because the flux through any coaxial ring outside the solenoid is the same: only the solenoid's interior has field. The resistance is 1.5 times larger, so the current is $1/1.5$ of the value in (c), $0.014$ A.

**Units check.** $\text{m}\cdot\text{T/s}=\text{V/m}$, since $\text{T·m}^2/\text{s}=\text{V}$ ✓.
**Limiting cases.** $r\to0$: $E\to0$ on the axis, as symmetry requires ✓. $r\to\infty$: $E\to0$ ✓.

> **Points a reader would look for**
> - $\oint\vec E\cdot d\vec\ell=E(2\pi r)$ with symmetry stated; enclosed flux $\pi r^2B$ inside but only $\pi R^2B$ outside.
> - Faraday's law as a derivative of flux; $dB/dt=\mu_0n\,dI/dt$.
> - Lenz direction argued from the **change** in flux, not the flux itself (CR 2010 Q3, 2013 Q3).
> - Force on a negative charge opposite to $\vec E$.

#### Answer key: u13-wp-07 (Electric field induced by a solenoid)

**(a)** $dB/dt=\mu_0 n\,dI/dt=(4\pi\times10^{-7})(2000)(150)=\boxed{\mathbf{0.38\ T/s}}$ (0.377).

**(b)(i)** Circle of radius $r$: $E(2\pi r)=\pi r_{\rm eff}^2\,dB/dt$.
$$\boxed{\mathbf{E=\tfrac{r}{2}\dfrac{dB}{dt}\ (r<R)},\qquad \mathbf{E=\dfrac{R^2}{2r}\dfrac{dB}{dt}\ (r>R)}}$$
**(b)(ii)** $\boxed{\mathbf{Clockwise}}$: increasing out-of-page flux, so the induced field/current opposes with into-page field, which is clockwise.
**(b)(iii)** Straight line from 0 up to peak $\tfrac R2\,dB/dt$ at $r=R$, then falling as $1/r$ (nonzero outside), continuous at $r=R$.

> **[Figure]** E versus r: linear rise to a peak at r = R, then 1/r decay ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-07_key_b.png))

**(c)** Only the flux inside $R$ counts: $\mathcal E=\pi R^2\,dB/dt=\boxed{\mathbf{1.1\times10^{-3}\ V}}$ (1.066 mV). $I=\mathcal E/R_{\rm ring}=\boxed{\mathbf{0.021\ A}}$, direction $\boxed{\mathbf{clockwise}}$.

**(d)** $E_P=\tfrac{R}{4}\dfrac{dB}{dt}=2.8\times10^{-3}$ V/m. $F=eE=\boxed{\mathbf{4.5\times10^{-22}\ N}}$, tangential and **counterclockwise** (electron is negative, opposite to $\vec E$).

**(e)** $\boxed{\mathbf{\text{Less}}}$. The emf is unchanged (same enclosed flux, since $3R>R$), but resistance is 1.5 times larger: $I=0.021/1.5=0.014$ A.

#### u13-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

##### Worked solution

**A.** With $S$ in position 1, the loop is battery → $R$ → $S$ → $L$ → back to the battery. Going around it in the direction of the current, the battery raises the potential by $\mathcal E$, the resistor drops it by $IR$, and the inductor drops it by $L\,dI/dt$ (the current is growing):
$$\boxed{\mathcal E-IR-L\frac{dI}{dt}=0}$$

**B.** After a long time $dI/dt=0$, so the inductor has no potential difference and $I_0=\mathcal E/R$. Moving $S$ to position 2 leaves a loop with only $L$ and $C$: no resistance, so the total energy stays constant. The capacitor's potential difference is greatest when its charge is greatest, which is when the current is momentarily zero and all the energy is in the capacitor:
$$U_{L,\text{initial}}=U_{C,\max}\ \Rightarrow\ \tfrac12LI_0^2=\tfrac12C\,\Delta V_{\max}^2$$
$$\tfrac12L\left(\frac{\mathcal E}{R}\right)^2=\tfrac12C\,\Delta V_{\max}^2\ \Rightarrow\ \boxed{\Delta V_{\max}=\frac{\mathcal E}{R}\sqrt{\frac LC}}$$
(Alternative: $L\,d^2q/dt^2=-q/C$ gives $q=Q_{\max}\sin\omega t$ with $\omega=1/\sqrt{LC}$; $dq/dt=\mathcal E/R$ at $t=0$ gives $Q_{\max}=(\mathcal E/R)\sqrt{LC}$, and $\Delta V_{\max}=Q_{\max}/C$.)

**C.** The inductor's current cannot jump, so $I_L(0)=\mathcal E/R$. The charge oscillates as $q=Q_{\max}\sin\omega t$, so $I_L=dq/dt=\dfrac{\mathcal E}{R}\cos\left(\dfrac{2\pi t}{T}\right)$: a cosine that starts at $+\mathcal E/R$, is zero at $T/4$ and $3T/4$ (capacitor fully charged, one polarity then the other), reaches $-\mathcal E/R$ at $T/2$, and returns to $+\mathcal E/R$ at $T$.

> **[Figure]** Solution: cosine curve starting at +E/R at t = 0, crossing zero at T/4, minimum -E/R at T/2, zero at 3T/4, back to +E/R at T ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-08_IL-vs-t_solution.png))

**D.** **New $\Delta V_{\max}$ < original $\Delta V_{\max}$.** Part B gives $\Delta V_{\max}\propto1/\sqrt C$, with $\mathcal E$, $R$ and $L$ unchanged. Multiplying $C$ by 4 divides $\Delta V_{\max}$ by $\sqrt4=2$. Physically, the same stored energy $\tfrac12L(\mathcal E/R)^2$ is shared into a larger capacitance, which needs a smaller potential difference to hold it.

**Units check.** $\dfrac{\text{V}}{\Omega}\sqrt{\dfrac{\text{H}}{\text{F}}}=\text{A}\cdot\Omega=\text{V}$, since $\sqrt{\text{H/F}}=\sqrt{(\text{V·s/A})/(\text{A·s/V})}=\text{V/A}$ ✓.
**Limiting cases.** $R\to\infty$: no current builds up, $\Delta V_{\max}\to0$ ✓. $L\to0$: no stored energy, $\Delta V_{\max}\to0$ ✓.

##### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For a loop-rule equation that includes a term $IR$ and a term $L\,dI/dt$, along with $\mathcal E$. |
| | A2 | For correct relative signs, e.g. $\mathcal E-IR-L\,dI/dt=0$ or an equivalent form such as $dI/dt=(\mathcal E-IR)/L$. |
| B | B1 | For identifying the inductor current at $t=0$ as $\mathcal E/R$, with reasoning that the inductor has no potential difference (or $dI/dt=0$) after a long time. |
| | B2 | For a statement of energy conservation in the $LC$ loop, e.g. $\tfrac12LI^2=\tfrac12C\Delta V^2$ or $\tfrac12LI^2=Q^2/2C$, or for the differential equation $L\,d^2q/dt^2=-q/C$ with its solution. |
| | B3 | For substituting $\mathcal E/R$ for the current into the energy (or equivalent) equation. |
| | B4 | For a correct answer, $\Delta V_{\max}=\dfrac{\mathcal E}{R}\sqrt{L/C}$, or an equivalent expression. Scoring note: an answer consistent with an incorrect current from B1 may earn this point only if it has the correct dependence on $L$ and $C$. |
| C | C1 | For a sketch that starts at $+\mathcal E/R$ with zero slope at $t=0$ and is a smooth, sinusoidal-looking curve. |
| | C2 | For a curve that crosses zero at $T/4$ and $3T/4$ and reaches $-\mathcal E/R$ at $T/2$, returning to $+\mathcal E/R$ at $T$. |
| D | D1 | For selecting "New $\Delta V_{\max}$ < original $\Delta V_{\max}$." |
| | D2 | For a justification that refers to the inverse dependence of $\Delta V_{\max}$ on $\sqrt C$ in the Part B expression (e.g., it becomes half as large). Scoring note: the justification point can be earned with an incorrect Part B expression if it is consistent with that expression. |
| | | **Total: 10 points** |

##### Common mistakes (from Chief Reader commentary)
- Confusing inductor and capacitor behavior, for example concluding that no current flows once the inductor "blocks" it (CR 2008 Q2).
- Writing a final expression without the requested derivation (CR 2012 Q3).

##### Typical errors
- Assuming the inductor current jumps when the switch moves, or justifying the long-time behavior with "the inductor takes all the current" instead of stating that its potential difference is zero because the current is no longer changing.
- Using $Q=C\mathcal E$ for the capacitor's charge, as if the battery charged it directly. The battery is not in the $LC$ loop.
- Sketching a decaying exponential in Part C. With no resistance in the loop the oscillation does not decay.
- Starting the Part C curve at zero, which would require the inductor current to jump at $t=0$.
- Saying the period changes and concluding $\Delta V_{\max}$ "increases because it takes longer"; the period does double ($T\propto\sqrt C$), but that is not what the question asks.

#### Answer key: u13-wp-08 (Inductor that charges a capacitor), MR, 10 points

**Part A** Loop rule: $\boxed{\mathbf{\mathcal E-IR-L\,\dfrac{dI}{dt}=0}}$

**Part B** Long time in position 1: $dI/dt=0$, so $I_0=\mathcal E/R$. After the switch moves, the L-C loop conserves energy (no resistance, battery out of the loop). Starting principle: $U=\tfrac12LI^2+\tfrac12C(\Delta V)^2$ = constant. Capacitor uncharged at $t=0$; at maximum $\Delta V$ the current is zero:
$$\tfrac12L\left(\tfrac{\mathcal E}{R}\right)^2=\tfrac12C\,\Delta V_{\max}^2\ \Rightarrow\ \boxed{\mathbf{\Delta V_{\max}=\frac{\mathcal E}{R}\sqrt{\frac LC}}}$$

**Part C** $I_L=\dfrac{\mathcal E}{R}\cos\omega t$, $\omega=2\pi/T$: starts at $+\mathcal E/R$ with zero slope, zero at $T/4$, $-\mathcal E/R$ at $T/2$, zero at $3T/4$, $+\mathcal E/R$ at $T$.

> **[Figure]** Inductor current: cosine from +E/R, through zero at T/4, minimum -E/R at T/2, zero at 3T/4, back to +E/R at T ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-08_key_c.png))

**Part D** $\boxed{\mathbf{\text{New }\Delta V_{\max}<\text{original}}}$. $\Delta V_{\max}\propto1/\sqrt C$, so $C\to4C$ halves it. The same energy $\tfrac12LI_0^2$ is stored on a larger capacitor.

| Part | Points | Scoring |
|---|---|---|
| A | 2 | 1 for a loop-rule equation with $\mathcal E$, $IR$, $L\,dI/dt$ terms; 1 for correct signs |
| B | 4 | 1 starting principle/equation; 1 $I_0=\mathcal E/R$; 1 energy conservation with $\tfrac12LI_0^2$ and $\tfrac12C\Delta V^2$; 1 correct final expression |
| C | 2 | 1 sinusoid starting at $+\mathcal E/R$ with zero slope; 1 correct zeros/minimum at $T/4,T/2,3T/4$ and amplitude $\mathcal E/R$ |
| D | 2 | 1 "less"; 1 justification using $\Delta V_{\max}\propto C^{-1/2}$ |
| Total | 10 | |

#### u13-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

##### Worked solution

**A.** The loop occupies $x_f-s<x<x_f$. Add the area inside region 1 (positive) and subtract the area inside region 2:

| $x_f$ | what is inside the fields | $\Phi_B$ |
|---|---|---|
| $x_f<0$ | nothing | $0$ |
| $0\to s$ | width $x_f$ in region 1 | $Bs\,x_f$, rising to $Bs^2$ |
| $s\to2s$ | whole loop in region 1 | $Bs^2$ (constant) |
| $2s\to3s$ | $3s-x_f$ in region 1, $x_f-2s$ in region 2 | $Bs(5s-2x_f)$: from $+Bs^2$ to $-Bs^2$, zero at $x_f=5s/2$ |
| $3s\to4s$ | $4s-x_f$ in region 2 | $-Bs(4s-x_f)$, rising from $-Bs^2$ to 0 |
| $x_f>4s$ | nothing | $0$ |

> **[Figure]** Solution: flux zero, then rising linearly to +Bs^2 at x_f = s, flat until 2s, falling linearly with twice the slope to -Bs^2 at 3s, then rising linearly to 0 at 4s, then zero ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-09_Phi-vs-x_solution.png))

**B.**
- $x_f=s/2$: **counterclockwise.** Flux into the page is increasing as more of the loop enters region 1. The induced current opposes this increase by producing a field out of the page inside the loop, which requires a counterclockwise current.
- $x_f=3s/2$: **zero.** The loop is entirely in the uniform field of region 1, so the flux is constant and there is no emf.
- $x_f=5s/2$: **clockwise.** The flux (into the page positive) is decreasing: into-page flux is being lost from region 1 and out-of-page flux is being gained from region 2. Opposing this change requires a field into the page inside the loop, so the current is clockwise. (The net flux happens to be zero here, but what matters is that it is changing.)

**C.** Faraday's law:
$$\mathcal E=-\frac{d\Phi_B}{dt}=-\frac{d\Phi_B}{dx_f}\frac{dx_f}{dt}$$
For $2s<x_f<3s$, $\Phi_B=Bs(5s-2x_f)$, so $d\Phi_B/dx_f=-2Bs$, and $dx_f/dt=v$:
$$|\mathcal E|=2Bsv,\qquad I=\frac{|\mathcal E|}{R}\ \Rightarrow\ \boxed{I=\frac{2Bsv}{R}}$$
Check with moving edges: the leading edge (in region 2) and trailing edge (in region 1) each have emf $Bsv$. Their $\vec v\times\vec B$ directions are opposite because the fields are opposite, so both drive current the same way around the loop, and the emfs add.

**D.** The external force must balance the magnetic force on the loop's current. When only one vertical edge is in a field, $F=IsB=\dfrac{B^2s^2v}{R}$. When $2s<x_f<3s$, both vertical edges are in fields, each carries $I=2Bsv/R$, and both forces point in $-x$, so $F=2\cdot\dfrac{2Bsv}{R}\cdot sB=\dfrac{4B^2s^2v}{R}$. Forces on the horizontal edges cancel.

> **[Figure]** Solution: force zero for x_f < 0, B^2 s^2 v / R for 0 to s, zero for s to 2s, 4 B^2 s^2 v / R for 2s to 3s, B^2 s^2 v / R for 3s to 4s, zero beyond 4s ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-09_F-vs-x_solution.png))

**E.** **Consistent.** At constant speed, the external force does work at the rate the loop dissipates energy: $Fv=\mathcal E^2/R$. Since $|\mathcal E|=v\,|d\Phi_B/dx_f|$,
$$F=\frac{v}{R}\left(\frac{d\Phi_B}{dx_f}\right)^2.$$
So the force depends on the **square of the slope** of the flux graph. Where the flux graph is flat ($s<x_f<2s$ and outside the fields), the force is zero. Where the slope has magnitude $Bs$ ($0<x_f<s$ and $3s<x_f<4s$), the force is $B^2s^2v/R$, the same for a positive or negative slope. Where the slope has magnitude $2Bs$ ($2s<x_f<3s$), the force is four times as large. The force does not depend on the value of the flux itself, which is why it is zero at $x_f=3s/2$ (maximum flux) and largest at $x_f=5s/2$ (zero flux).

**Units check.** $\text{T}^2\text{m}^2(\text{m/s})/\Omega$: $Bsv$ is volts, $(Bsv)/R$ amps, times $sB$ gives A·m·T $=$ N ✓.
**Limiting case.** If region 2 had zero field, the middle segment would match the entry segment: slope magnitude $Bs$ and force $B^2s^2v/R$ ✓.

##### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For a sketch that is zero before $x_f=0$, increases linearly from 0 to a positive maximum between $0$ and $s$, and is constant between $s$ and $2s$. |
| | A2 | For a sketch that decreases linearly between $2s$ and $3s$ to a negative value equal in magnitude to the maximum, crossing zero at $5s/2$. |
| | A3 | For a sketch that returns linearly to zero between $3s$ and $4s$, with a slope smaller in magnitude than between $2s$ and $3s$ (half as steep), and stays at zero afterward. |
| B | B1 | For indicating counterclockwise at $s/2$, zero at $3s/2$, and clockwise at $5s/2$. Scoring note: two of the three correct earns this point if the third is consistent with the student's Part A sketch. |
| | B2 | For a justification that connects the direction of the current to opposing the **change** in flux (not the flux itself) for at least one nonzero case, and states that constant flux gives no current. |
| C | C1 | For a multistep derivation starting from Faraday's law, $\mathcal E=-d\Phi_B/dt$, or from $\mathcal E=B\ell v$ applied to the moving edges, together with $I=\mathcal E/R$. |
| | C2 | For accounting for both edges (or the slope $2Bs$ of the flux), so that the emf is $2Bsv$. |
| | C3 | For the correct answer $I=2Bsv/R$. |
| D | D1 | For a sketch with nonzero, equal force for $0<x_f<s$ and $3s<x_f<4s$, and zero force where the loop is fully inside region 1 or outside both regions. |
| | D2 | For a sketch whose value for $2s<x_f<3s$ is four times the value for $0<x_f<s$. Scoring note: a ratio consistent with an incorrect current in Part C earns this point. |
| E | E1 | For indicating that the sketches are consistent (or not, if consistent with the student's own sketches). |
| | E2 | For a justification that relates the force to the slope (rate of change) of the flux graph, e.g. $F\propto(d\Phi_B/dx_f)^2$, including that a flat flux graph means zero force. |
| | | **Total: 12 points** |

##### Common mistakes (from Chief Reader commentary)
- Saying the induced current opposes the field or the flux, instead of the change in flux (CR 2010 Q3, CR 2022 Set 1 Q3).
- Naming "Lenz's law" or "right-hand rule" without showing how it applies (CR 2013 Q3, CR 2015 Q3).
- In the consistency part, treating the dissipated power (and so the drag force) as proportional to the emf rather than to its square (CR 2025 Q2, where few justified $P=\mathcal E^2/R$).
- Thinking that a loop sitting in a strong, constant field must have an induced current; constant flux induces nothing (CR 2022 Set 2).

##### Typical errors
- Counting only one edge at $x_f=5s/2$ and getting $Bsv/R$.
- Concluding that the current is zero at $x_f=5s/2$ because the net flux is zero there.
- Drawing the Part D force as negative or switching sign where the flux slope changes sign; the force needed always points in $+x$, against the magnetic drag.
- Drawing equal slopes on the falling and final rising parts of the flux graph.

#### Answer key: u13-wp-09 (Loop crossing two field regions), TBR, 12 points

**Part A** Flux (into page +), loop spans $x_f-s$ to $x_f$. Piecewise: $0$ for $x_f<0$; $Bs\,x_f$ for $0$ to $s$; $+Bs^2$ for $s$ to $2s$; $Bs(5s-2x_f)$ for $2s$ to $3s$ (crossing zero at $2.5s$); $-Bs(4s-x_f)$ for $3s$ to $4s$; $0$ beyond $4s$.

> **[Figure]** Flux vs x_f: ramps up to +Bs^2 at s, flat to 2s, falls linearly through zero at 2.5s to -Bs^2 at 3s, rises back to 0 at 4s ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-09_key_a.png))

**Part B**
- $x_f=s/2$: into-page flux increasing, so induced field out of page: $\boxed{\mathbf{counterclockwise}}$.
- $x_f=3s/2$: flux constant: $\boxed{\mathbf{no\ current}}$.
- $x_f=5s/2$: into-page flux decreasing (heading negative), so induced field into page: $\boxed{\mathbf{clockwise}}$.

**Part C** $|\mathcal E|=|d\Phi_B/dt|$. Here $\Phi=Bs(5s-2x_f)$, $dx_f/dt=v$, so $|\mathcal E|=2Bsv$ (the two edges' motional emfs add), $I=\mathcal E/R=\boxed{\mathbf{\dfrac{2Bsv}{R}}}$.

**Part D** Magnetic force on each edge in a field: $BIs$, opposing motion. $0<x_f<s$: one edge, $I=Bsv/R$, $F=B^2s^2v/R$. $s$ to $2s$: $0$. $2s$ to $3s$: $I=2Bsv/R$, two edges, $F=4B^2s^2v/R$. $3s$ to $4s$: one edge, $F=B^2s^2v/R$. Zero elsewhere.

> **[Figure]** Force vs x_f: B^2s^2v/R from 0 to s, zero from s to 2s, 4B^2s^2v/R from 2s to 3s, B^2s^2v/R from 3s to 4s, zero elsewhere ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-09_key_d.png))

**Part E** $\boxed{\mathbf{\text{Consistent}}}$. $F=\dfrac{(d\Phi/dx_f)^2\,v}{R}$, so force depends on the slope magnitude of the flux graph: slopes $Bs,\ 0,\ 2Bs,\ Bs$ give force ratios $1:0:4:1$, matching Part D.

| Part | Points | Scoring |
|---|---|---|
| A | 3 | 1 correct linear rise 0 to $+Bs^2$; 1 flat segment $s$ to $2s$ and sign change through zero at $2.5s$ to $-Bs^2$ at $3s$ (steeper slope); 1 return to 0 at $4s$, zero outside, continuous |
| B | 3 | 1 each position (correct direction), with flux-change justification |
| C | 2 | 1 uses $\mathcal E=|d\Phi/dt|$ or $BLv$ for both edges; 1 correct $2Bsv/R$ |
| D | 2 | 1 correct shape/values 1 : 0 : 4 : 1 ordering; 1 correct zero outside and magnitudes labeled |
| E | 2 | 1 "consistent"; 1 force related to slope of the flux graph |
| Total | 12 | |

#### u13-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

##### Worked solution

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

> **[Figure]** Solution graph: emf in millivolts against dI/dt in A/s; six points close to a straight line with a small positive intercept (about 0.08 mV); points read from the line marked at (20, 2.12) and (160, 16.43) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-10_graph_solution.png))

**D.** Slope from two points on the line (not data points), $(20\ \text{A/s},\ 2.12\ \text{mV})$ and $(160\ \text{A/s},\ 16.43\ \text{mV})$:
$$\text{slope}=\frac{(16.43-2.12)\times10^{-3}\ \text{V}}{(160-20)\ \text{A/s}}=1.02\times10^{-4}\ \text{V·s/A}$$
$$N_2=\frac{\text{slope}}{\mu_0n\pi r_2^2}=\frac{1.02\times10^{-4}}{(4\pi\times10^{-7})(1500)\pi(0.0120)^2}\ \Rightarrow\ \boxed{N_2\approx120\ \text{turns}}$$
The small positive intercept is a constant offset in the measurement; it does not affect the slope.

**Units check.** $\mu_0n\pi r_2^2$ has units (T·m/A)(1/m)(m²) $=$ T·m²/A $=$ V·s/A, the same as the slope, so $N_2$ is a pure number ✓.
**Limiting case.** $dI/dt\to0$ (steady current): no emf; the line passes close to the origin ✓.

##### Scoring guideline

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

##### Common mistakes (from Chief Reader commentary)
- Describing a meter as "calculating" a quantity, or using the wrong instrument for a measurement; the meterstick measures $w$, the sensors measure $v$ and $\mathcal E$ (CR 2025 Q3).
- Changing more than one variable at a time in the procedure (CR 2025 Q3).
- Axis labels without units, or scales that are not in equal increments (CR 2025 Q3).
- Reading the slope from data points instead of from the best-fit line (CR 2011 Q3).

##### Typical errors
- Using the emf while the whole coil is inside the gap. The flux is then constant and the emf is zero.
- Using the solenoid's total number of turns instead of $n$ (turns per meter) in $B=\mu_0nI$.
- Using the circumference $2\pi r_2$ instead of the area $\pi r_2^2$, or forgetting to convert cm to m and mV to V.
- Forcing the line through the origin when the data show a small offset.

#### Answer key: u13-wp-10 (Measuring with induced emf), LAB, 10 points

**Part A(i)** While the coil's leading side moves into the gap at constant speed $v$ (only that side cuts field), $\mathcal E=NBwv$. Push the cart at several speeds; for each run read the motion sensor's velocity during entry and the (steady) emf from the voltage sensor; measure $w$ with the meterstick (N from the coil label/count).
**A(ii)** Any one: take several runs per speed and average; use a wide range of speeds; push gently so $v$ is steady while entering; read $v$ and $\mathcal E$ at the same time interval.

**Part B(i)** Vertical axis $\mathcal E$, horizontal axis $v$.
**B(ii)** Slope $=NBw$, so $\boxed{\mathbf{B=\dfrac{\text{slope}}{Nw}}}$.

**Part C** $\mathcal E=N_2\,\pi r_2^2\,\mu_0 n\,\dfrac{dI}{dt}$. Vertical axis $|\mathcal E|$ (mV), horizontal axis $dI/dt$ (A/s). Scale suggestion: horizontal 10 A/s per square (0 to 160 A/s), vertical 1 mV per square (0 to 20 mV). The best-fit line has slope 0.102 mV/(A/s) and a small intercept (0.08 mV).

> **[Figure]** Plot of |emf| in mV against dI/dt in A/s with best-fit line, slope 0.102 mV per A/s ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-10_key_c.png))

**Part D** slope $=N_2\pi r_2^2\mu_0 n$, so
$$N_2=\frac{\text{slope}}{\pi r_2^2\mu_0 n}=\frac{0.102\times10^{-3}\ \text{V/(A/s)}}{(4.52\times10^{-4})(1.88\times10^{-3})}=\boxed{\mathbf{\approx 1.2\times10^{2}\ turns}}$$
(SymPy fit: 119.8; through the origin: 120.7; accept roughly 115 to 125, which covers hand-drawn lines.)

| Part | Point | Scoring |
|---|---|---|
| A(i) | A1 | Speed from the motion sensor and emf from the voltage sensor, varied entry speeds, taken while only the leading side is in the field |
| A(ii) | A2 | Any reasonable uncertainty-reducing method (repeat trials, average, steady speed) |
| B(i) | B1 | $\mathcal E$ vs $v$ (or equivalent) |
| B(ii) | B2 | slope $=NBw$ used to find $B$ |
| C(i) | C1 | Axes labeled $|\mathcal E|$ and $dI/dt$ with units |
| C(ii) | C2 | Linear numerical scales using over half the grid |
| | C3 | All six points plotted correctly |
| C(iii) | C4 | Straight line following the trend |
| D | D1 | Slope (from the line) related to $N_2$ |
| | D2 | $N_2$ in 110 to 130 |
| Total | 10 | |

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
