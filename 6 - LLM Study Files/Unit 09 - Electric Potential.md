# AP Physics C: E&M — Unit 9: Electric Potential (AI tutor file)

Created by **Jonathan Bardolf** ([@jonathanbardolf](https://github.com/jonathanbardolf)) · source: https://github.com/jonathanbardolf/ap-physics-c-em-review · license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free for non-commercial use with credit to Jonathan Bardolf). AP® is a trademark of the College Board, which did not produce or endorse this.

**AI use disclosure.** Built by Jonathan Bardolf with Claude (Anthropic). I steered the project throughout and supplied a corpus of my own class notes and other human-made study materials. Working from that, the official AP Course and Exam Description, and released past AP exams, Claude wrote the notes and original problems, and separate AI checker agents independently re-solved and verified every problem. I reviewed the results; errors are possible, so report any you find.

*Scope: Unit 9 notes, 10 problems, then (TUTOR ONLY) solutions and keys; equation sheet at the end.*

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

## Unit 9 — Electric Potential

### Unit 9 notes

#### Unit 9: Electric Potential — concepts

CED 9.1–9.3 · MCQ 10–20% · Full steps: the derivations section · Traps: the common mistakes section

##### 9.1 Electric Potential Energy
**Focus question:** How much energy is stored in an arrangement of charges?
- $U_E$ belongs to the **system**, not to one charge: it is the external work needed to bring the charges in from infinity ($U=0$ there).
- Two charges: $U_E=k\dfrac{q_1q_2}{r}$. **Keep the signs**: like charges $U>0$, opposite charges $U<0$ (bound).
- Many charges: add $kq_iq_j/r_{ij}$ over every **pair**, each pair once ($N$ charges → $N(N-1)/2$ terms).
- Why $1/r$ and not $1/r^2$: $U$ is the work integral of a $1/r^2$ force.

**Example A: three equal charges $q$ at the corners of an equilateral triangle of side $s$.** Three pairs, all the same distance apart, all positive products.
$$U=3\cdot\frac{kq^2}{s}\quad\Rightarrow\quad\boxed{\mathbf{U=\dfrac{3kq^2}{s}}}$$

**Example B: square of side $s$, charges alternating $+q,-q$ around it.** Four sides are unlike pairs at $s$; two diagonals are like pairs at $\sqrt2\,s$.
$$U=4\left(-\frac{kq^2}{s}\right)+2\left(\frac{kq^2}{\sqrt2\,s}\right)\quad\Rightarrow\quad\boxed{\mathbf{U=\dfrac{kq^2}{s}\left(\sqrt2-4\right)}}$$
Negative: you would have to do positive work to pull this arrangement apart.

##### 9.2 Electric Potential
**Focus question:** What is the "energy per charge" at a point, and how is it tied to $\vec E$?
- $V=U_E/q_{\text{test}}$, a property of the **location** (V = J/C). Reference $V(\infty)=0$ unless the charge extends to infinity.
- From charges (a **scalar** sum, no components): $V=\dfrac{kq}{r}$, $V=k\sum\dfrac{q_i}{r_i}$, $V=k\displaystyle\int\dfrac{dq}{r}$.
- From the field: $\Delta V=V_b-V_a=-\displaystyle\int_a^b\vec E\cdot d\vec r$. Integrate in from $\infty$ **region by region**; where $E=0$, $V$ is constant (not zero).
- From $V$ back to the field: $E_x=-\dfrac{dV}{dx}$. $E$ = negative **slope** of $V(x)$; it points downhill in $V$.
- Equipotentials are $\perp\vec E$; no field component along one, so moving a charge along it costs zero work. Close spacing = strong field: $|E|\approx|\Delta V|/\Delta s$.
- Calculus scope (CED p. 44): infinite wire/cylinder, ring on axis, arc at center, finite rod (collinear or perpendicular bisector), plus $-\int\vec E\cdot d\vec r$ with Gauss fields. Disk on axis is **not** listed; electric dipoles ($\vec p$, torque) are not in the CED. Batteries make $\Delta V$ by chemistry.

**Example A: thin ring (radius $R$, charge $Q$), point on its axis at distance $x$.** Every $dq$ is the same distance $\sqrt{x^2+R^2}$ from the point, and $V$ is a scalar, so nothing cancels and nothing needs components.
$$V=k\int\frac{dq}{\sqrt{x^2+R^2}}=\frac{k}{\sqrt{x^2+R^2}}\int dq\quad\Rightarrow\quad\boxed{\mathbf{V=\dfrac{kQ}{\sqrt{x^2+R^2}}}}$$
Then $E_x=-dV/dx=kQx/(x^2+R^2)^{3/2}$, the Unit 8 result with far less work. Check: $x\gg R$ gives $kQ/x$ (point charge).

**Example B: uniformly charged solid sphere ($Q$, $R$), potential at the center.** Start at $\infty$; outside, $E=kQ/r^2$ gives $V(R)=kQ/R$. Inside, Gauss gives $E=kQr/R^3$; keep integrating inward from $R$ to $0$.
$$V(0)=\frac{kQ}{R}-\int_R^0\frac{kQr}{R^3}\,dr=\frac{kQ}{R}+\frac{kQ}{2R}\quad\Rightarrow\quad\boxed{\mathbf{V(0)=\dfrac{3kQ}{2R}}}$$
$V$ keeps rising inward because $E$ still points outward inside.

> **[Figure]** E(r) and V(r) for a uniform insulating sphere (E rises linearly then falls as 1/r squared; V is a smooth hill peaking at 3kQ/2R) and for a conducting sphere or thin shell (E is zero inside then jumps; V is flat at kQ/R inside); V never jumps ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-09/figures/u09-notes_V-and-E-vs-r.png))

##### 9.3 Conservation of Electric Energy
**Focus question:** How fast is a charge going after it moves through a potential difference?
- $\Delta U_E=q\,\Delta V$. With only electric forces: $\Delta K+q\,\Delta V=0$.
- Positive charges speed up toward **lower** $V$; negative charges toward **higher** $V$. Both lose $U$.
- Slow move by an agent ($\Delta K=0$): $W_{\text{ext}}=q\,\Delta V$; work by the field $W_{\text{field}}=-q\,\Delta V$.
- Why energy, not kinematics: $E$ varies with position, so $a$ is not constant. Energy needs only the endpoints.
- Two free charges released together: use energy **and** momentum conservation. $1\ \text{eV}=1.60\times10^{-19}$ J.

**Example A: electron from rest through a 100 V potential difference (toward higher $V$).** $q=-e$, $\Delta V=+100$ V, so $\Delta U=-e(100\ \text{V})<0$ and $K$ rises by the same amount.
$$\tfrac12m_ev^2=e\,\Delta V\ \Rightarrow\ v=\sqrt{\frac{2(1.60\times10^{-19})(100)}{9.11\times10^{-31}}}\quad\Rightarrow\quad\boxed{\mathbf{v\approx5.9\times10^{6}\ m/s}}$$
Check: $v\ll c$, so the classical $K$ is fine.

**Skill tags:** `potential-by-integration`, `field-by-integration`, `field-by-region-sketch`, `equipotentials`, `potential-energy-conservation`, `graph-translation`, `limiting-case-check`.

#### Unit 9: Electric Potential — derivations

Only what the exam asks. Each: setup → steps → units → limit check. $k=1/4\pi\varepsilon_0$. All results checked with SymPy (SymPy).

**Two routes to $V$.** (1) $V=k\int dq/r$ when you know the charges (rods, rings, arcs). (2) $\Delta V=-\int\vec E\cdot d\vec r$ when Gauss's law already gave $E$ (spheres, cylinders). CR reports: on rod problems, route 1 earns the points; route 2 with a "constant" point-charge field does not (CR 2024 Set 1 Q1, Set 2 Q1).

---

###### u09-deriv-point-charge — $V$ of a point charge from $-\int\vec E\cdot d\vec r$
1. Reference $V(\infty)=0$. Path: radially in from $\infty$ to $r$; $\vec E=\dfrac{kq}{s^2}\hat r$, $d\vec r=\hat r\,ds$, so $\vec E\cdot d\vec r=\dfrac{kq}{s^2}ds$.
2. $V(r)-0=-\displaystyle\int_\infty^r\frac{kq}{s^2}\,ds=-\Big[-\frac{kq}{s}\Big]_\infty^r=\boxed{\mathbf{\dfrac{kq}{r}}}$
3. Sign sense: walking in against the field of a $+q$ raises $V$. ✓ (The minus sign and the reversed limits both matter: do not drop either.)
- Units: (N·m²/C²)(C)/m = N·m/C = J/C = V ✓. Limit: $r\to\infty$ gives $V\to0$ ✓.

###### u09-deriv-system-energy — potential energy of a system of point charges
1. Assemble slowly from infinity ($\Delta K=0$, so $W_{\text{ext}}=\Delta U$). Bring $q_1$: no other charges, $W_1=0$.
2. Bring $q_2$ to $r_{12}$: $W_2=q_2V_1=kq_1q_2/r_{12}$.
3. Bring $q_3$: $W_3=q_3(V_1+V_2)=kq_1q_3/r_{13}+kq_2q_3/r_{23}$.
4. Total: $\boxed{\mathbf{U=\sum_{i<j}\dfrac{kq_iq_j}{r_{ij}}}}$ — one term per pair; order of assembly does not matter.
- Units: $kq^2/r$ → N·m = J ✓. Limit: move one charge to $\infty$ and every term containing it vanishes ✓.

###### u09-deriv-solid-sphere — $V(r)$ for a uniformly charged insulating sphere ($Q$, $R$)
Fields (Gauss, unit 8): $E=kQ/r^2$ for $r\ge R$; $E=kQr/R^3$ for $r<R$.
1. Outside ($r\ge R$): same integral as a point charge, $V=\boxed{\mathbf{kQ/r}}$.
2. Inside: start from $\infty$, cross region 1 to $R$, then region 2 to $r$:
$$V(r)=-\int_\infty^R\frac{kQ}{s^2}ds-\int_R^r\frac{kQs}{R^3}ds=\frac{kQ}{R}+\frac{kQ}{2R^3}(R^2-r^2)=\boxed{\mathbf{\dfrac{kQ}{2R^3}\left(3R^2-r^2\right)}}$$
- Units: $kQ/R$ → V ✓. Checks: at $r=R$ both pieces give $kQ/R$ (continuous) ✓; $V(0)=\tfrac32kQ/R$ (maximum, since $E$ points outward) ✓; $-dV/dr=kQr/R^3$ recovers the inside field ✓.

###### u09-deriv-nested-shells — two concentric thin shells, $q_1$ at $a$, $q_2$ at $b$ ($a<b$)
Fields: $r>b$: $E=k(q_1+q_2)/r^2$; $a<r<b$: $E=kq_1/r^2$; $r<a$: $E=0$.
1. $r>b$: $V=\boxed{\mathbf{k(q_1+q_2)/r}}$.
2. $a<r<b$: $V(r)=V(b)-\displaystyle\int_b^r\frac{kq_1}{s^2}ds=\frac{k(q_1+q_2)}{b}+kq_1\Big(\frac1r-\frac1b\Big)=\boxed{\mathbf{\dfrac{kq_1}{r}+\dfrac{kq_2}{b}}}$
3. $r<a$ (**zero-field region**): $\Delta V=-\int0\,dr=0$, so $V$ stays at its value at $a$: $V=\boxed{\mathbf{\dfrac{kq_1}{a}+\dfrac{kq_2}{b}}}$ — constant, **not zero**.
- Shortcut check: each shell contributes $kq/r$ outside itself and $kq/(\text{its radius})$ inside itself; superpose ✓. Limit: $q_2=-q_1$ gives $V(a)-V(b)=kq_1\left(\frac1a-\frac1b\right)$, the spherical-capacitor $\Delta V$ (unit 10) ✓. Units ✓.
- Same pattern for conductors: inside the metal $E=0$, so $V$ is flat across the metal. Sketch check: $V(r)$ pieces must join (continuous); vertical dashed lines mark region boundaries, not asymptotes (CR 2022 Set 1 & Set 2 Q1).

###### u09-deriv-line-charge — $\Delta V$ near an infinite line/cylinder ($\lambda$)
1. Gauss: $E=\dfrac{\lambda}{2\pi\varepsilon_0 r}$ outside. $V(\infty)=0$ fails (the integral diverges), so use a difference.
2. $V(b)-V(a)=-\displaystyle\int_a^b\frac{\lambda}{2\pi\varepsilon_0s}ds=\boxed{\mathbf{-\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{b}{a}}}$
- Sign: $b>a$, $\lambda>0$ → $V(b)<V(a)$ (farther is lower) ✓. Limit: $b=a$ gives 0 ✓. Units: C/m ÷ C²/(N·m²) = N·m/C = V ✓. Write the integral first and keep $r$ as the variable; substitute limits at the end (CR 2025 Q1).

###### u09-deriv-ring-axis — ring ($Q$, $R$) on its axis, plus semicircular arc at center
1. Every $dq$ is at distance $\sqrt{x^2+R^2}$ from the point. $V$ is a scalar: no components.
2. $V=k\displaystyle\int\frac{dq}{\sqrt{x^2+R^2}}=\boxed{\mathbf{\dfrac{kQ}{\sqrt{x^2+R^2}}}}$
3. $E_x=-\dfrac{dV}{dx}=\dfrac{kQx}{(x^2+R^2)^{3/2}}$.
- Limits: $x\gg R$ → $kQ/x$ ✓; $x=0$ → $V=kQ/R$ but $E=0$ (V nonzero where E is zero) ✓.
- **Arc at its center** (any fraction of a circle, total charge $Q$, radius $R$): every $dq$ is at distance $R$, so $V=\boxed{\mathbf{kQ/R}}$ (same as a full ring).
- Disk on axis is **outside** the CED calculus list; skip unless a problem walks you through it.

###### u09-deriv-rod — finite rod (length $L$, uniform $\lambda=Q/L$)

> **[Figure]** Rod setups: (a) P on the rod's line a distance d before the near end, element dq at u, distance d+u; (b) P at height y on the perpendicular bisector, element dq at u, distance square root of u squared plus y squared ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-09/figures/u09-deriv-rod_setup.png))

**(a) Collinear point**, distance $d$ beyond one end. Put the near end at the origin, rod along $+u$, point at $u=-d$. Element $dq=\lambda\,du$ at distance $d+u$.
$$V=k\lambda\int_0^L\frac{du}{d+u}=k\lambda\big[\ln(d+u)\big]_0^L=\boxed{\mathbf{k\lambda\ln\dfrac{d+L}{d}}}$$
- Limit: $d\gg L$: $\ln(1+L/d)\approx L/d$ → $kQ/d$ (point charge) ✓. Units: $k\lambda$ → V; log is dimensionless ✓.

**(b) Perpendicular bisector**, distance $y$ from the center. Rod on $-L/2\le u\le L/2$; distance $\sqrt{u^2+y^2}$.
$$V=k\lambda\int_{-L/2}^{L/2}\frac{du}{\sqrt{u^2+y^2}}=\boxed{\mathbf{2k\lambda\ln\!\left(\dfrac{L/2+\sqrt{L^2/4+y^2}}{y}\right)}}$$
(uses $\int du/\sqrt{u^2+y^2}=\ln(u+\sqrt{u^2+y^2})$, not on the sheet.)
- Limit: $y\gg L$ → $kQ/y$ ✓. Then $E_y=-dV/dy=\dfrac{k\lambda L}{y\sqrt{y^2+L^2/4}}$, matching the unit 8 result ✓.

###### u09-deriv-E-from-V — field from $V(x)$, including graphs
1. Along $x$: $dV=-E_x\,dx$ ⇒ $E_x=-dV/dx$. On a graph: $E_x=-(\text{slope})$.
2. Example graph: $V$ rises linearly 0 → 40 V over $0\le x\le2.0$ cm, is flat at 40 V for $2\le x\le4$ cm, falls linearly to 0 by $x=5$ cm, then stays at 0.
   - $0$–$2$ cm: slope $=40/0.020=2000$ V/m ⇒ $\boxed{\mathbf{E_x=-2.0\times10^3\ V/m}}$ (points $-x$).
   - $2$–$4$ cm: slope 0 ⇒ $E_x=0$ (even though $V=40$ V).
   - $4$–$5$ cm: slope $=-40/0.010$ ⇒ $\boxed{\mathbf{E_x=+4.0\times10^3\ V/m}}$.

> **[Figure]** Top: V(x) rises from 0 to 40 V over 0 to 2 cm, is flat to 4 cm, falls to 0 at 5 cm, then flat. Bottom: E_x is -2000 V/m, then 0, then +4000 V/m, then 0 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-09/figures/u09-deriv-E-from-V_graph.png))

- Units: V/m = N/C ✓. Check: $\vec E$ points from high to low $V$ in every region ✓. Convert cm → m before dividing.
- Equipotential map: pick the two isolines bracketing the point, $|E|\approx|\Delta V|/\Delta s$ (use the grid scale), direction $\perp$ isolines toward lower $V$.

###### u09-deriv-energy-conservation — charge moving through a potential difference
1. Only electric forces: $K_i+qV_i=K_f+qV_f$ ⇒ $\Delta K=-q\,\Delta V$.
2. From rest: $\tfrac12mv^2=-q\,\Delta V$ ⇒ $\boxed{\mathbf{v=\sqrt{2|q\,\Delta V|/m}}}$ (needs $q\,\Delta V<0$).
3. Example: charge $q$ (mass $m$) released from rest at $r_0$ from a fixed like charge $Q$:
$$\tfrac12mv^2=kqQ\Big(\frac1{r_0}-\frac1r\Big)\ \Rightarrow\ \boxed{\mathbf{v(r)=\sqrt{\dfrac{2kqQ}{m}\Big(\dfrac1{r_0}-\dfrac1r\Big)}}}$$
- Units: $\sqrt{\text{J/kg}}$ = m/s ✓. Limits: $r=r_0$ → $v=0$ ✓; $r\to\infty$ → $v=\sqrt{2kqQ/(mr_0)}$, finite ✓.
- If both charges are free, add momentum conservation: $m_1v_1=m_2v_2$.

#### Unit 9: Electric Potential — formula sheet

"Sheet?" = printed on the official AP reference sheet (checked against the rendered 2026 sheet, CED p. 179). $k=\dfrac{1}{4\pi\varepsilon_0}=9.0\times10^9$ N·m²/C².

| Formula | Sheet? | Use when | Do NOT use when |
|---|---|---|---|
| $U_E=k\dfrac{q_1q_2}{r}$ | yes | energy of a pair; sum over pairs for a system | dropping signs; for one charge alone (U belongs to a pair) |
| $V=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q}{r}$ | no (do $\int dq/r$ with all $dq$ at $r$) | point charge, or outside any spherical charge | inside a charged sphere/shell (use region-by-region) |
| $V=\dfrac{1}{4\pi\varepsilon_0}\sum_i\dfrac{q_i}{r_i}$ | no | several point charges: signed scalar sum | adding as vectors or splitting into components |
| $V=\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\dfrac{dq}{r}$ | yes | rod, ring, arc ($V(\infty)=0$) | infinite line/plane (diverges) |
| $\Delta V=\dfrac{\Delta U_E}{q}$ | no (same as $\Delta U_E=q\Delta V$) | link energy and potential | — |
| $\Delta V=V_b-V_a=-\displaystyle\int_a^b\vec E\cdot d\vec r$ | yes | $E(r)$ known from Gauss; integrate each region separately | with one $E$ formula across several regions |
| $E_x=-\dfrac{dV}{dx}$ | yes | $V(x)$ given as function, graph, or isoline map | reading $E$ from the *value* of $V$ |
| $\Delta U_E=q\,\Delta V$ | yes | energy change of a moving charge | — keep the sign of $q$ |
| $\Delta V=-E\,\Delta x$, $E=\lvert\Delta V\rvert/d$ | no | uniform field (parallel plates) | non-uniform fields |
| $\Delta K+q\,\Delta V=0$ | no | only electric forces do work | other forces do work (add their work) |
| $W_{\text{ext}}=q\,\Delta V$ (slow move) | no | agent moves charge, $\Delta K=0$ | the field's work: that is $-q\,\Delta V$ |
| $V(r)$ solid sphere: $kQ/r$ out; $\dfrac{kQ}{2R^3}(3R^2-r^2)$ in | no | uniform insulating sphere | conducting sphere (inside is flat at $kQ/R$) |
| Shell (radius $R$): $kQ/r$ out; $kQ/R$ in | no | thin shell or conductor | — |
| Line: $V_b-V_a=-\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{b}{a}$ | no | infinite wire/cylinder, outside | setting $V(\infty)=0$ |
| Ring axis: $V=\dfrac{kQ}{\sqrt{x^2+R^2}}$; arc center: $kQ/R$ | no | thin ring on axis; any arc at its center | off-axis points |
| Rod collinear: $k\lambda\ln\dfrac{d+L}{d}$ | no | point on the rod's line, $d$ past an end | point off the line |
| Rod bisector: $2k\lambda\ln\dfrac{L/2+\sqrt{L^2/4+y^2}}{y}$ | no | perpendicular bisector at $y$ | other off-axis points |
| $1\ \text{eV}=1.60\times10^{-19}$ J | yes (constants) | energies of single electrons/protons | — |

Integral not on the sheet that you need here: $\displaystyle\int\frac{du}{\sqrt{u^2+a^2}}=\ln\!\left(u+\sqrt{u^2+a^2}\right)$.

#### Unit 9: Electric Potential — common mistakes

Format: ✗ wrong → ✓ right. "CR" = Chief Reader / student-performance report.

##### Integrating $E$ to get $V$
1. **Skipping the zero-field region.** ✗ Inside a shell of radius $R$, "$E=0$ so $V=0$." → ✓ $E=0$ means $V$ is *constant*: $V=kQ/R$ everywhere inside. Same across conducting metal: $V$ does not change through a conducting shell (CR 2018 Q1).
2. **Integrating from infinity with one formula.** ✗ $V(r)=-\int_\infty^r kQs/R^3\,ds$ for a point inside a solid sphere (diverges). → ✓ Split at $R$: $-\int_\infty^R kQ/s^2\,ds-\int_R^r kQs/R^3\,ds$.
3. **Sign error in $-\int\vec E\cdot d\vec r$.** ✗ $V(r)=+\int_\infty^r kq/s^2\,ds=-kq/r$ for a positive charge. → ✓ Keep the minus: $V=-\int_\infty^r kq/s^2\,ds=+kq/r$. Sanity test: moving against $\vec E$ must raise $V$.
4. **Flipping limits and the sign twice/zero times.** ✗ Writing $\int_r^\infty$ *and* keeping the minus. → ✓ $-\int_\infty^r=+\int_r^\infty$; pick one form.
5. **Field substituted as a constant.** ✗ $V=-E\,\Delta r$ with $E=kQ/r^2$ "evaluated at the rod." → ✓ $E$ varies with position; integrate, or use $V=k\int dq/r$ (CR 2024 Set 2 Q1). If you only know $V$ at points, use those values directly (CR 2010 Q1).
6. **Limits or variable wrong.** ✗ Replacing the variable $r$ with $R_1$ inside the integrand, or leaving limits as $a,b$. → ✓ Write the integral, substitute $E(r)$ (with the variable $r$, not an earlier $E(2R)$ value) **before** integrating, then plug the actual limits (CR 2025 Q1; CR 2022 Set 1 Q1; CR 2013 Q1).
7. **$V(\infty)=0$ for an infinite line.** ✗ $V=k\lambda\ln r$ "with zero at infinity." → ✓ Only differences: $V_b-V_a=-\frac{\lambda}{2\pi\varepsilon_0}\ln\frac ba$.
8. **Wrong start point for a finite $\Delta V$.** ✗ Asked for $V(R)-V(4R)$, integrating from $\infty$ or through the conductor's $E$. → ✓ Integrate only from $R$ to $4R$ with the field in *that* region (CR 2022 Set 1 Q1).
9. **Stopping at the formula.** ✗ Writing "$\Delta V=-\int\vec E\cdot d\vec r$" and nothing else, or numbers without evaluated limits. → ✓ Substitute, integrate, evaluate (CR 2019 Set 2 Q2; CR 2022 Set 2 Q1).
10. **Broken $V(r)$ sketch.** ✗ Separate pieces that don't meet; dashed region lines drawn as asymptotes. → ✓ $V$ is continuous; only its slope can jump (CR 2022 Set 1 & Set 2 Q1). See figure.

##### Scalar $V$ vs vector $\vec E$
11. **Superposing $V$ as a vector.** ✗ Splitting $kq/r$ from each charge into $x$ and $y$ parts. → ✓ $V$ is a scalar: $V=k\sum q_i/r_i$ with signs, no components.
12. **Superposing $E$ as a scalar.** ✗ $E$ at the midpoint of $+q,+q$ is $2kq/d^2$. → ✓ Vectors cancel: $E=0$ there, while $V=2kq/d\ne0$.
13. **"$V=0$ so $E=0$" (or reverse).** ✗ Midpoint of $+q$ and $-q$ ($d$ apart) has $V=0$, so no field. → ✓ $E=-dV/dx$ depends on the slope; that midpoint has $V=0$ but $E=2\cdot kq/(d/2)^2=8kq/d^2$, toward $-q$.
14. **Dropping signs in $V$ or $U$.** ✗ $V=k|q|/r$ for a negative charge. → ✓ $V=kq/r$ with $q<0$ gives $V<0$.
15. **Ring/rod by components when you wanted $V$.** ✗ Projecting $dV$ onto the axis ($\cos\theta$ factor). → ✓ No projection for $V$; that is only for $\vec E$.

##### Reading $E$ from $V$
16. **Slope sign.** ✗ $V$ increases with $x$, so $E$ points $+x$. → ✓ $E_x=-dV/dx$: $E$ points toward *lower* $V$ ($-x$). Given $V(r)$ piecewise, differentiate each region separately (CR 2009 Q1).
17. **Units on a graph.** ✗ $40\ \text{V}/2\ \text{cm}=20$ V/m. → ✓ $40/0.020=2.0\times10^3$ V/m. Read the grid scale (CR 2024 Set 1 & Set 2 Q1).
18. **Far-away isolines.** ✗ Using $\Delta V/\Delta s$ between isolines far from the point. → ✓ Use the two isolines bracketing the point (CR 2024 Set 2 Q1).
19. **Equipotentials parallel to $\vec E$.** ✗ Charge released on an isoline moves along it. → ✓ Force is $\perp$ isolines, toward lower $V$ for $+q$ (CR 2024 Set 1 & Set 2 Q1).

##### Energy
20. **Missing pairs or double-counting.** ✗ Four charges: four terms, or all 12 ordered $(i,j)$ terms (double-counts). → ✓ Six pairs, each once.
21. **Sign of $q$ in $\Delta U=q\,\Delta V$.** ✗ Electron moving to higher $V$ gains $U$. → ✓ $q=-e$, $\Delta V>0$ ⇒ $\Delta U<0$, so it speeds up.
22. **Work by field vs by agent.** ✗ $W_{\text{field}}=q\,\Delta V$. → ✓ $W_{\text{field}}=-q\,\Delta V$; $W_{\text{ext}}=+q\,\Delta V$ for a slow move.
23. **Not using proportionality.** ✗ Recomputing from scratch. → ✓ Half the $\Delta V$ means half the work; along an isoline, zero work (CR 2024 Set 1 & Set 2 Q1).
24. **Kinematics in a non-uniform field.** ✗ $v^2=2ad$ with $a=qE/m$ near a point charge. → ✓ Energy conservation; $a$ is not constant (CR 2008 Q1; CR 2010 Q1).
25. **Both charges free.** ✗ All of $\Delta U$ goes to one particle. → ✓ Split $K$ using momentum conservation.
26. **Units.** ✗ Answering $V$ in J, or nC left unconverted. → ✓ V = J/C; $1\ \text{nC}=10^{-9}$ C (nC→C slip: CR 2024 Set 1 & Set 2 Q1).
27. **Reverse-engineering a "show that".** ✗ Choosing an integrand that yields the given $\ln$. → ✓ Start from $V=k\int dq/r$, state $dq=\lambda\,dx$ and $r$, then integrate (CR 2024 Set 1 Q1).

### Unit 9 problems (in increasing difficulty)

| ID | Tier | Title | CED topics | Skills | Min |
|---|---|---|---|---|---|
| u09-wp-01 | 1 | Potential of two point charges, and where it is zero | 9.1, 9.2, 9.3 | coulomb-superposition, potential-energy-conservation, qualitative-justification | 12 |
| u09-wp-02 | 1 | Field and motion from a potential function | 9.2, 9.3 | equipotentials, potential-energy-conservation | 12 |
| u09-wp-03 | 2 | A rod whose charge grows along its length | 9.2, 9.3 | potential-by-integration, field-by-integration, qualitative-justification, limiting-case-check | 20 |
| u09-wp-04 | 2 | Three concentric shells with zero net charge | 9.2, 9.3 | gauss-law-setup, potential-by-integration, field-by-region-sketch, potential-energy-conservation | 22 |
| u09-wp-05 | 2 | Reading an equipotential map | 9.2, 9.3 | equipotentials, potential-energy-conservation, qualitative-justification | 18 |
| u09-wp-06 | 3 | A sphere with $\rho\propto r$ inside a neutralizing shell | 9.2, 9.3 | q-enclosed-nonuniform, gauss-law-setup, potential-by-integration, field-by-region-sketch, potential-energy-conservation, qualitative-justification | 28 |
| u09-wp-07 | 3 | Three charged spheres: assembling and releasing | 9.1, 9.3 | potential-energy-conservation, coulomb-superposition, qualitative-justification | 25 |
| u09-wp-08 | 4 (QQT, 8 pts) | Launching a charge from the center of an arc | 9.2, 9.3 | potential-by-integration, field-by-integration, potential-energy-conservation, qualitative-justification | 20 |
| u09-wp-09 | 4 (TBR, 12 pts) | From a potential graph to a field graph | 9.2, 9.3 | equipotentials, graph-translation, field-by-region-sketch, potential-energy-conservation, qualitative-justification | 28 |
| u09-wp-10 | 4 (LAB, 10 pts) | Mapping potential on conductive paper | 9.2 | experimental-design, linearization-graph, equipotentials, potential-by-integration | 25 |

#### u09-wp-01 — Potential of two point charges, and where it is zero

Tier 1 · CED 9.1, 9.2, 9.3 · coulomb-superposition, potential-energy-conservation, qualitative-justification · ~12 min

A point charge $q_1=+3.0$ nC is fixed at the origin and a point charge $q_2=-2.0$ nC is fixed on the $x$-axis at $x=0.40$ m. Point $A$ is at $(0,\ 0.30\ \text{m})$ and Point $B$ is at $(0.40\ \text{m},\ 0.30\ \text{m})$. Take $V=0$ infinitely far away and $k=8.99\times10^{9}\ \text{N·m}^2/\text{C}^2$.

> **[Figure]** Charge q1 = +3.0 nC at the origin and q2 = -2.0 nC at x = 0.40 m; point A at (0, 0.30) above q1 and point B at (0.40, 0.30) above q2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-01_setup.png))

**(a)** Calculate the electric potential at Point $A$ and at Point $B$.

**(b)** A small object with charge $q_3=+5.0$ nC is moved slowly from $A$ to $B$.
  - (i) Calculate the work done by the external agent that moves it.
  - (ii) Calculate the work done on $q_3$ by the electric field of $q_1$ and $q_2$.

**(c)** On the $x$-axis (away from the charges themselves) there are exactly two points where $V=0$.
  - (i) Calculate the positions of both points.
  - (ii) Indicate whether the electric field is zero at the point that lies between the charges. Justify your answer without calculating the field.

#### u09-wp-02 — Field and motion from a potential function

Tier 1 · CED 9.2, 9.3 · equipotentials, potential-energy-conservation · ~12 min

In a region of space the electric potential depends only on $x$:
$$V(x)=bx^2-cx,\qquad 0\le x\le0.80\ \text{m},$$
with $b=400\ \text{V/m}^2$ and $c=240\ \text{V/m}$. Use $e=1.60\times10^{-19}$ C and $m_p=1.67\times10^{-27}$ kg for the proton.

**(a)** Derive an expression for the $x$-component of the electric field, $E_x(x)$, in terms of $b$, $c$ and $x$.

**(b)**
  - (i) Determine the position $x$ where the electric field is zero.
  - (ii) Indicate the direction ($+x$ or $-x$) of the electric force on a proton at $x=0.10$ m and on a proton at $x=0.50$ m.

**(c)** A proton is released from rest at $x=0$. Only the electric force acts on it.
  - (i) Calculate the proton's maximum speed, and indicate where it occurs.
  - (ii) Determine the position where the proton next comes momentarily to rest, and describe its motion after that.

#### u09-wp-03 — A rod whose charge grows along its length

Tier 2 · CED 9.2, 9.3 · potential-by-integration, field-by-integration, qualitative-justification, limiting-case-check · ~20 min

A thin nonconducting rod lies on the $x$-axis from $x=0$ to $x=L$. Its linear charge density increases along the rod as
$$\lambda(x)=\alpha x,$$
where $\alpha$ is a positive constant. Point $P$ is on the $x$-axis at $x=-d$, a distance $d$ to the left of the rod's left end. Take $V=0$ infinitely far away.

> **[Figure]** Rod from x = 0 to x = L, shaded darker toward x = L to show the density lambda = alpha x increasing; point P on the axis a distance d to the left of the rod ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-03_setup.png))

**(a)** Derive an expression for the total charge $Q$ of the rod in terms of $\alpha$ and $L$.

**(b)** A second rod has the same length $L$, the same position and the same total charge $Q$, but its charge is spread uniformly. Indicate whether the potential at $P$ due to the rod in this problem is greater than, less than, or equal to the potential at $P$ due to the uniform rod. Justify your answer without calculating either potential.

**(c)** Derive an expression for the potential $V_P$ at $P$ in terms of $\alpha$, $L$, $d$ and physical constants, as appropriate. Show that your result behaves as expected when $d\gg L$.

**(d)** Using your result from (c), derive an expression for the $x$-component of the electric field at $P$. Indicate its direction.

**(e)** Take $L=0.20$ m, $\alpha=5.0\times10^{-7}\ \text{C/m}^2$ and $d=0.10$ m.
  - (i) Calculate $V_P$, and the potential at $P$ due to the uniform rod of part (b). Check that the comparison agrees with your answer to (b).
  - (ii) A small bead of mass $0.10$ g and charge $+2.0$ nC can slide without friction along a nonconducting track on the $x$-axis. The bead is released from rest at $P$. Calculate its speed when it is very far from the rod.

#### u09-wp-04 — Three concentric shells with zero net charge

Tier 2 · CED 9.2, 9.3 · gauss-law-setup, potential-by-integration, field-by-region-sketch, potential-energy-conservation · ~22 min

Three thin, nonconducting spherical shells share the center $O$. Each has charge spread uniformly over its surface:
- inner shell, radius $R$: charge $+Q$;
- middle shell, radius $2R$: charge $-2Q$;
- outer shell, radius $3R$: charge $+Q$.

Each shell has two tiny holes on the same diameter so that a small particle can pass through. Take $V=0$ infinitely far away. Express answers in terms of $Q$, $R$, $r$ and physical constants (you may write $k=\dfrac1{4\pi\varepsilon_0}$).

> **[Figure]** Three concentric circles of radius R, 2R and 3R about O, labelled +Q, -2Q and +Q ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-04_setup.png))

**(a)** Use Gauss's law to determine the radial component $E_r$ of the electric field in each of the four regions $r<R$, $R<r<2R$, $2R<r<3R$ and $r>3R$.

**(b)** Derive $V(r)$ in each of the four regions by integrating the field inward from infinity.

**(c)** Sketch $V(r)$ and $E_r(r)$ on separate sets of axes for $0\le r\le4R$. Label values at $r=R$, $2R$ and $3R$.

**(d)** Indicate every location (other than infinitely far away) where $V=0$. At each, indicate whether $E=0$ as well.

**(e)** A proton (charge $e$, mass $m_p$) is released from rest just outside the inner shell.
  - (i) Derive an expression for its speed as it passes through the middle shell.
  - (ii) Derive an expression for its speed when it is very far away.

#### u09-wp-05 — Reading an equipotential map

Tier 2 · CED 9.2, 9.3 · equipotentials, potential-energy-conservation, qualitative-justification · ~18 min

The figure shows equipotential lines, every $300$ V, in a plane containing two small charged objects (marked $+$ and $-$; their charges are not given). The grid lines are $1$ cm apart. Points $A$ and $S$ lie on the $600$ V and $1200$ V lines, Point $B$ (at the origin) lies on the $900$ V line, Point $D$ lies on the $0$ V line, and Point $C$ is on the $x$-axis between the $900$ V and $1200$ V lines. Use $e=1.60\times10^{-19}$ C and $m_p=1.67\times10^{-27}$ kg.

> **[Figure]** Equipotential map on a 1 cm grid, x from -10 to 10 cm and y from -5 to 9 cm. A positive object at (-4, 0) is surrounded by closed equipotentials of 1500, 1200 and 900 V; the 600 V line loops round it and passes close to the origin; the 300 V line runs roughly vertically near x = 2 cm; a negative object at (4, 0) is surrounded by 0, -300, -600 and -900 V lines. Labelled points: A (-4, 7) on 600 V, S (-4, 3.85) on 1200 V, B (0, 0) on 900 V, C (-8.6, 0) on the x-axis, D (5, 3) on 0 V ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-05_map.png))

**(a)** At Points $A$, $B$ and $D$, draw an arrow, beginning on the point, showing the direction of the electric field.

**(b)** Rank the magnitudes of the electric field at Points $A$, $B$ and $C$, from greatest to least. Justify your ranking using the map.

**(c)** Estimate the magnitude of the electric field at Point $C$, and state its direction.

**(d)** An electron is moved from Point $B$ to Point $D$.
  - (i) Calculate the work done on the electron by the electric field.
  - (ii) Indicate whether your answer to (i) would be different if the electron were moved along a different path from $B$ to $D$. Justify your answer.

**(e)** A proton is released from rest at Point $S$. Calculate its speed when it crosses the $600$ V equipotential.

#### u09-wp-06 — A sphere with $\rho\propto r$ inside a neutralizing shell

Tier 3 · CED 9.2, 9.3 · q-enclosed-nonuniform, gauss-law-setup, potential-by-integration, field-by-region-sketch, potential-energy-conservation, qualitative-justification · ~28 min

A solid insulating sphere of radius $R$ has volume charge density
$$\rho(r)=\rho_0\,\frac{r}{R},\qquad 0\le r\le R,$$
where $\rho_0$ is a positive constant. It is surrounded by a concentric thin nonconducting shell of radius $2R$ that carries charge $-Q$ spread uniformly, where $Q$ is the total charge of the sphere. A narrow tunnel is drilled through the sphere along a diameter, and the shell has a tiny hole at each end of the tunnel; neither changes the charge distribution noticeably. Take $V=0$ infinitely far away.

> **[Figure]** Solid sphere of radius R, shaded darker toward its surface to show rho = rho0 r / R, inside a concentric thin shell of radius 2R carrying charge -Q ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-06_setup.png))

**(a)** Derive an expression for $Q$ in terms of $\rho_0$ and $R$.

**(b)** Use Gauss's law to derive the magnitude of the electric field $E(r)$ in the regions $r<R$, $R<r<2R$ and $r>2R$, in terms of $\rho_0$, $R$, $r$ and physical constants.

**(c)** Derive $V(r)$ in each region. Show that the potential at the center is $V(0)=\dfrac{5\rho_0R^2}{24\varepsilon_0}$.

**(d)** Sketch $V(r)$ for $0\le r\le3R$, labelling the values at $r=0$, $R$ and $2R$.

**(e)** A small particle of mass $m$ and charge $-q$ (with $q>0$) is released from rest at the inner edge of the shell, at the mouth of the tunnel. Derive an expression for its speed when it reaches the center. Gravity is negligible.

**(f)** A different sphere has the same radius $R$ and the same total charge $Q$, but its charge is spread **uniformly**; the same $-Q$ shell surrounds it.
  - (i) Without calculating, indicate whether the potential at its center is greater than, less than, or equal to $\dfrac{5\rho_0R^2}{24\varepsilon_0}$. Justify your answer.
  - (ii) Calculate the potential at its center in terms of $\rho_0$ and $R$, and check your answer to (i).

#### u09-wp-07 — Three charged spheres: assembling and releasing

Tier 3 · CED 9.1, 9.3 · potential-energy-conservation, coulomb-superposition, qualitative-justification · ~25 min

Three identical small spheres, each of mass $m$ and charge $+q$, are held at rest on the $x$-axis at $x=-d$ (Sphere 1), $x=0$ (Sphere 2) and $x=+d$ (Sphere 3). The spheres can move only along the $x$-axis (for example, they slide without friction on a nonconducting rod). Gravity is negligible, and the spheres can be treated as point charges. Express answers in terms of $q$, $d$, $m$ and physical constants (you may write $k=\dfrac1{4\pi\varepsilon_0}$).

> **[Figure]** Three spheres, each +q and mass m, on the x-axis at x = -d, 0 and +d, labelled Sphere 1, 2 and 3 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-07_setup.png))

**(a)** Derive an expression for the work an external agent must do to assemble this arrangement, bringing the spheres in one at a time from very far apart.

**(b)** Sphere 2 is held fixed and Spheres 1 and 3 are released at the same time. Derive an expression for the speed of Sphere 3 when it is very far away.

**(c)** Instead, all three spheres are released at the same time.
  - (i) Indicate whether Sphere 2 moves. Justify your answer.
  - (ii) Indicate whether the final speed of Sphere 3 is greater than, less than, or equal to your answer to (b). Justify your answer.

**(d)** Instead, Spheres 1 and 2 are held fixed and only Sphere 3 is released.
  - (i) Derive an expression for the speed of Sphere 3 when it reaches $x=3d$.
  - (ii) Derive an expression for its speed when it is very far away.

**(e)** Sphere 2 is replaced by a sphere of the same mass with charge $-q$. All three spheres are again held at rest at $x=-d$, $0$, $+d$, and then all three are released at the same time. A student claims that Spheres 1 and 3 will end up very far from Sphere 2. Use energy to show that this claim cannot be correct.

#### u09-wp-08 — Launching a charge from the center of an arc

Tier 4 · CED 9.2, 9.3 · potential-by-integration, field-by-integration, potential-energy-conservation, qualitative-justification · ~20 min · exam-mimic: Qualitative/Quantitative Translation (QQT), 8 points

**4.** Scenario 1: an insulating rod is bent into a semicircle of radius $R$ whose center is Point $O$ (Figure 1). Charge $+Q$ is spread evenly along the rod, which is clamped in place. A tiny sphere with mass $m$ and charge $+q$ starts from rest at $O$ and is pushed away by the arc, striking nothing on the way. Ignore gravity, and take $V=0$ infinitely far from the charges.

> **[Figure]** Figure 1: semicircular arc of radius R in the upper half of the xy-plane, centred on the origin O, with charge +Q ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-08_fig1.png))

**Part A**

In Scenario 2 the semicircle is swapped for a quarter-circle of the same radius $R$ about $O$ (Figure 2), carrying the same total charge $+Q$ spread evenly. The sphere again starts from rest at $O$.

> **[Figure]** Figure 2: quarter-circle arc of radius R in the first quadrant, centred on O, with charge +Q ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-08_fig2.png))

Let $v_1$ and $v_2$ be the sphere's final speeds, far from the arc, in Scenarios 1 and 2. Indicate whether $v_2$ is greater than, less than, or equal to $v_1$ by writing one of the following.

- $v_2>v_1$
- $v_2<v_1$
- $v_2=v_1$

Justify your answer.

**Part B**

Scenario 3 keeps the semicircle of Scenario 1 and adds a straight insulating rod of length $L$ lying on the $x$-axis from $x=R$ to $x=R+L$ (Figure 3). The added rod holds charge $+Q$, spread evenly. Both objects are fixed, and the sphere is released from rest at $O$.

> **[Figure]** Figure 3: the semicircular arc of Figure 1 plus a straight rod of length L and charge +Q on the x-axis from x = R to x = R + L ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-08_fig3.png))

Derive an expression for the sphere's final speed $v_3$ far from both objects, in terms of $q$, $Q$, $m$, $R$, $L$, and physical constants as needed. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

**Part C**

Now the Scenario 3 rod is exchanged for one of length $2L$, still carrying $+Q$ evenly, that runs from $x=R$ to $x=R+2L$. The sphere is released from rest at $O$ once more and ends with speed $v_4$ far away. Indicate whether $v_4$ is greater than, less than, or equal to $v_3$ by writing one of the following.

- $v_4>v_3$
- $v_4<v_3$
- $v_4=v_3$

Use your result from Part B to explain your choice.

#### u09-wp-09 — From a potential graph to a field graph

Tier 4 · CED 9.2, 9.3 · equipotentials, graph-translation, field-by-region-sketch, potential-energy-conservation, qualitative-justification · ~28 min · exam-mimic: Translation Between Representations (TBR), 12 points

**2.** Large, flat charged objects are held fixed parallel to the $yz$-plane, so in the region between $x=0$ and $x=8.0$ cm the electric potential $V$ depends only on the position $x$. The graph of $V$ as a function of $x$ is shown in Figure 1. For $4.0\ \text{cm}\le x\le8.0\ \text{cm}$, the potential is given by
$$V(x)=V_1-\beta\,(x-x_1)^2,$$
where $V_1=60$ V, $\beta=7.5\times10^{4}\ \text{V/m}^2$, and $x_1=4.0$ cm. Points $P$, $Q$, and $S$ are at $x=1.0$ cm, $3.0$ cm, and $6.0$ cm, respectively.

> **[Figure]** Figure 1: V in volts against x in cm. V rises in a straight line from 0 V at x = 0 to 60 V at x = 2 cm, stays at 60 V from 2 to 4 cm, then curves downward (a parabola with zero slope at 4 cm) through 30 V at 6 cm to -60 V at 8 cm ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-09_V-vs-x.png))

**Part A**

Figure 2 shows Points $P$, $Q$, and $S$ on the $x$-axis.

> **[Figure]** Figure 2: the x-axis from 0 to 8 cm with dots P at 1 cm, Q at 3 cm and S at 6 cm ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-09_points.png))

On Figure 2, at each of Points $P$, $Q$, and $S$, draw an arrow, beginning on the dot, showing the direction of the electric field at that point. If the electric field is zero at a point, write "$E=0$" next to that dot instead.

**Part B**

Derive an expression for the $x$-component $E_x$ of the electric field as a function of $x$ for the region $4.0\ \text{cm}\le x\le8.0\ \text{cm}$, in terms of $\beta$, $x_1$, $x$, and physical constants, as appropriate. Then calculate the value of $E_x$ at Point $S$.

**Part C**

On the axes shown in Figure 3, sketch a graph of $E_x$ as a function of $x$ for $0\le x\le8.0$ cm.

> **[Figure]** Figure 3: blank grid, E_x in units of 10^3 V/m from -4 to 7 on the vertical axis, x in cm from 0 to 8 on the horizontal axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-09_E-axes.png))

**Part D**

An electron is released from rest at Point $S$. The only force on it is the electric force.

i. Indicate the position $x$ at which the electron first comes momentarily to rest.

ii. Justify your answer to part D (i) by referencing both the graph in Figure 1 and the graph you sketched in Part C.

#### u09-wp-10 — Mapping potential on conductive paper

Tier 4 · CED 9.2 · experimental-design, linearization-graph, equipotentials, potential-by-integration · ~25 min · exam-mimic: Experimental Design and Analysis (LAB), 10 points

**3.** Parts A and B refer to Experiment 1.

A lab group wants to find, from a graph, the field strength $E$ between two parallel bar electrodes. The bars are lines of silver paint $15$ cm apart on carbon-coated conductive paper, joined to a DC supply set near $10$ V; the negative bar defines $0$ V. The group has a digital voltmeter (common lead clipped to the negative bar, other lead a metal probe they can press anywhere on the paper), a ruler, and a pencil. Well away from the bar ends, the field between the bars can be treated as uniform.

> **[Figure]** Figure 1, left panel (Experiment 1): conductive paper with two parallel bar electrodes connected to a power supply; the negative electrode is at 0 V; a voltmeter probe touches the paper a distance x from the negative electrode. Right panel (Experiment 2): a small circular dot electrode of radius a at the centre of a ring electrode of radius b; the ring is at 0 V; r is measured from the centre of the dot ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-10_setup.png))

**Part A**

i. Which quantities should the group measure, and with which instrument each, so that $E$ can be found from a straight-line graph?

ii. Describe one way the group could make their result less uncertain.

**Part B**

i. State what to plot on the vertical and horizontal axes to get a straight line that yields $E$.

ii. Explain how $E$ follows from the line in B (i); an equation may be part of your explanation.

Parts C and D refer to Experiment 2.

On a new sheet the group paints a solid dot of radius $a=0.50$ cm and, around it, a concentric ring electrode of radius $b=8.0$ cm (Figure 1, right). The ring is at $0$ V and the dot at $+10.0$ V. They are told that between dot and ring, $V$ varies with the distance $r$ from the dot's center just as the potential varies with distance from a long, uniformly charged straight wire. Along one radius they record $V$ at several values of $r$ (Table 1).

**Table 1**

| $r$ (cm) | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 | 6.0 |
|---|---|---|---|---|---|---|
| $V$ (V) | 7.46 | 6.08 | 4.97 | 3.57 | 2.48 | 1.06 |

**Part C**

i. Choose two quantities, from Table 1 or computed from it, whose graph is a straight line that can give the field strength at $r=3.0$ cm.

  Vertical axis: ________  Horizontal axis: ________

ii. Plot the quantities from C (i) on the grid in Figure 2.
  - Label both axes with quantity and units where appropriate, and give each a numerical scale.
  - Mark each data point.

iii. Draw the straight line that best fits your points.

> **[Figure]** Figure 2: blank grid, 20 by 16 squares, no labels ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-10_grid.png))

**Part D**

Use the slope of your line from C (iii) to calculate the field strength in the paper at $r=3.0$ cm.

---

### Unit 9 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

#### u09-wp-01 — Solution

**Setup.** Potential is a **scalar**: add $kq_i/r_i$ for each charge, keeping the sign of each charge. No components, no directions. Distances: $A$ is $0.30$ m from $q_1$ and $\sqrt{0.40^2+0.30^2}=0.50$ m from $q_2$; $B$ is $0.50$ m from $q_1$ and $0.30$ m from $q_2$.

##### (a)
$$V_A=k\left(\frac{q_1}{r_{1A}}+\frac{q_2}{r_{2A}}\right)=(8.99\times10^9)\left(\frac{3.0\times10^{-9}}{0.30}+\frac{-2.0\times10^{-9}}{0.50}\right)=(8.99\times10^9)(6.0\times10^{-9})$$
$$\boxed{V_A=53.9\ \text{V}}$$
$$V_B=(8.99\times10^9)\left(\frac{3.0\times10^{-9}}{0.50}+\frac{-2.0\times10^{-9}}{0.30}\right)=(8.99\times10^9)(-6.67\times10^{-10})\quad\Rightarrow\quad\boxed{V_B=-5.99\ \text{V}}$$

##### (b)
"Slowly" means $\Delta K=0$, so all the work done by the agent goes into the system's potential energy: $W_{\text{ext}}=\Delta U=q_3(V_B-V_A)$.

**(i)**
$$W_{\text{ext}}=(5.0\times10^{-9})(-5.99-53.9)\quad\Rightarrow\quad\boxed{W_{\text{ext}}=-3.0\times10^{-7}\ \text{J}}$$
Negative: the positive charge "wants" to go toward lower potential, so the agent has to hold it back.

**(ii)** $W_{\text{field}}=-\Delta U=-q_3\,\Delta V$, so $\boxed{W_{\text{field}}=+3.0\times10^{-7}\ \text{J}}$. (The two works add to $\Delta K=0$.)

##### (c)
**(i)** $V=0$ where $\dfrac{3.0}{|x|}=\dfrac{2.0}{|x-0.40|}$ (nC and m; $k$ cancels).
- Between the charges ($0<x<0.40$): $3(0.40-x)=2x\Rightarrow\boxed{x=0.24\ \text{m}}$.
- To the right ($x>0.40$): $3(x-0.40)=2x\Rightarrow\boxed{x=1.20\ \text{m}}$.
- To the left ($x<0$) the point is always closer to the larger charge $q_1$, so $V>0$ everywhere there: no solution (algebra gives $3(0.40+|x|)=2|x|$, i.e. $|x|<0$).

**(ii)** $\boxed{\text{No, }\vec E\neq0\text{ at }x=0.24\ \text{m}.}$ Between the charges, $q_1$'s field points away from it ($+x$) and $q_2$'s field points toward it (also $+x$). Two fields in the same direction cannot cancel. $V=0$ only says the *sum of the potentials* is zero; the field depends on how $V$ *changes* with position, and here $V$ is falling steeply from $+$ (near $q_1$) to $-$ (near $q_2$).

**Units check.** $(\text{N·m}^2/\text{C}^2)(\text{C}/\text{m})=\text{N·m/C}=\text{J/C}=\text{V}$; $\text{C}\cdot\text{V}=\text{J}$. ✓
**Limiting case.** If $q_2\to0$, $V_A\to kq_1/0.30=89.9$ V and the zero points move off to infinity (no negative charge to cancel). If $|q_2|=|q_1|$, the right-hand zero point goes to infinity ($3(x-0.4)=3x$ has no solution) and the middle one moves to the midpoint $x=0.20$ m. ✓

> **Points a reader would look for**
> - Scalar sum with signs kept; correct distance $0.50$ m for the "far" charge.
> - $W_{\text{ext}}=q\,\Delta V$ with $\Delta V=V_{\text{final}}-V_{\text{initial}}$ (order matters), and $W_{\text{field}}=-q\,\Delta V$.
> - Both $V=0$ positions; the region $x<0$ ruled out with a reason.
> - $V=0$ does **not** imply $E=0$, argued from field directions.

#### Answer key — u09-wp-01 (potential of two point charges)

##### (a) Potentials
$V=k\sum q_i/r_i$ (scalar sum).

- $V_A=k\!\left(\dfrac{3.0\text{ nC}}{0.30}+\dfrac{-2.0\text{ nC}}{0.50}\right)$, using $r_{2A}=\sqrt{0.30^2+0.40^2}=0.50$ m
- $V_B=k\!\left(\dfrac{3.0\text{ nC}}{0.50}+\dfrac{-2.0\text{ nC}}{0.30}\right)$

$$\boxed{\mathbf{V_A=+54\ V}}\qquad\boxed{\mathbf{V_B=-6.0\ V}}$$

##### (b) Moving $q_3=+5.0$ nC from $A$ to $B$
$\Delta V=V_B-V_A=-59.9$ V.

(i) Slowly (no change in KE): $W_{ext}=q_3\Delta V$ $\Rightarrow$ $\boxed{\mathbf{W_{ext}=-3.0\times10^{-7}\ J}}$

(ii) $W_{field}=-q_3\Delta V$ $\Rightarrow$ $\boxed{\mathbf{W_{field}=+3.0\times10^{-7}\ J}}$

##### (c) Zeros of $V$ on the $x$-axis
$V=0\Rightarrow 3/|x|=2/|x-0.40|$.

- Between the charges ($0<x<0.40$): $3(0.40-x)=2x$
- Beyond $q_2$ ($x>0.40$): $3(x-0.40)=2x$
- No solution for $x<0$ (the nearer charge there is the larger one, so $|V_1|>|V_2|$ always)

(i) $$\boxed{\mathbf{x=0.24\ m\ \text{and}\ x=1.2\ m}}$$

(ii) **Not zero.** Between the charges, the field of $+q_1$ points away from $q_1$ ($+x$) and the field of $-q_2$ points toward $q_2$ ($+x$). Both contributions point the same way, so they add and cannot cancel. ($V=0$ does not imply $E=0$; for reference $E\approx1.2\times10^3$ V/m in $+x$.)

#### u09-wp-02 — Solution

**Setup.** When $V$ depends only on $x$, the field has only an $x$-component, $E_x=-\dfrac{dV}{dx}$: the field points "downhill" in $V$. For the motion, energy conservation $\Delta K=-q\,\Delta V$ gives speeds without needing the (non-constant) acceleration.

##### (a)
$$E_x=-\frac{dV}{dx}=-\frac{d}{dx}\left(bx^2-cx\right)\quad\Rightarrow\quad\boxed{E_x(x)=c-2bx}$$
Numerically, $E_x=240-800x$ (V/m, with $x$ in m).

##### (b)
**(i)** $c-2bx=0\Rightarrow x=\dfrac{c}{2b}=\dfrac{240}{800}\quad\Rightarrow\quad\boxed{x=0.30\ \text{m}}$ (the minimum of $V$, where $V=-36$ V).

**(ii)** $\vec F=e\vec E$ for a proton, same direction as $\vec E$.
- $x=0.10$ m: $E_x=240-80=+160$ V/m $\Rightarrow\ \boxed{\text{force toward }+x}$.
- $x=0.50$ m: $E_x=240-400=-160$ V/m $\Rightarrow\ \boxed{\text{force toward }-x}$.

Both forces point toward $x=0.30$ m, the bottom of the potential "valley" for a positive charge.

##### (c)
**(i)** The proton speeds up while it moves to lower $V$ and slows down after it passes the minimum, so its maximum speed is at $\boxed{x=0.30\ \text{m}}$. With $V(0)=0$ and $V(0.30)=400(0.09)-240(0.30)=-36$ V:
$$\tfrac12m_pv^2=-e\,\Delta V=-(1.60\times10^{-19})(-36-0)=5.76\times10^{-18}\ \text{J}$$
$$v=\sqrt{\frac{2(5.76\times10^{-18})}{1.67\times10^{-27}}}\quad\Rightarrow\quad\boxed{v_{\max}=8.3\times10^{4}\ \text{m/s}}$$

**(ii)** $K=0$ again where $V$ returns to its starting value $0$: $bx^2-cx=0\Rightarrow x=c/b=\boxed{0.60\ \text{m}}$. There the force points $-x$ (part b), so the proton turns around and moves back to $x=0$, stops, and repeats: it **oscillates between $x=0$ and $x=0.60$ m** (the force is linear in $x-0.30$ m, so the motion is simple harmonic about $x=0.30$ m). Note that $V(x)$ is given only for $x\ge0$: $x=0$ is the edge of the region, and the turn-around there assumes the same $V(x)$ also holds just past it.

**Units check.** $\dfrac{d}{dx}(\text{V/m}^2\cdot\text{m}^2)=\text{V/m}$ ✓; $\sqrt{\text{J/kg}}=\text{m/s}$ ✓.
**Limiting case.** If $b\to0$, $V=-cx$ is a uniform field $E_x=c$ with no turning point (the proton keeps accelerating): our turning point $c/b\to\infty$. ✓ An electron released at $x=0$ would instead be pushed toward $-x$, out of the region: the valley for a proton is a hill for an electron.

> **Points a reader would look for**
> - The negative sign in $E_x=-dV/dx$ and a correct derivative.
> - Force on a positive charge along $\vec E$; directions argued from the sign of $E_x$.
> - Energy conservation with $\Delta V$ read from $V(x)$, not $F=ma$ with constant $a$.
> - Turning point where $V$ equals the starting value.

#### Answer key — u09-wp-02 (field and motion from $V(x)$)

##### (a)
$E_x=-\dfrac{dV}{dx}$ $\Rightarrow$ $$\boxed{\mathbf{E_x=c-2bx}}\quad(=240-800x\ \text{V/m})$$

##### (b)
(i) $E_x=0$: $x=\dfrac{c}{2b}$ $\Rightarrow$ $\boxed{\mathbf{x=0.30\ m}}$

(ii) At $0.10$ m, $E_x=+160$ V/m $\Rightarrow$ $\boxed{\mathbf{+x}}$. At $0.50$ m, $E_x=-160$ V/m $\Rightarrow$ $\boxed{\mathbf{-x}}$ (proton force is along $E$). Both push toward $x=0.30$ m.

##### (c) Proton released from rest at $x=0$ ($V=0$)
(i) Speed is greatest where $V$ is least, i.e. where $E=0$, $x=0.30$ m: $V=-36$ V.
$\tfrac12 m_pv^2=e\,(V_0-V_{0.30})=e(36\text{ V})=5.76\times10^{-18}$ J

$$\boxed{\mathbf{v_{max}=8.3\times10^{4}\ m/s\ \text{at}\ x=0.30\ m}}$$

(ii) Rest again where $V=0$ again: $bx^2-cx=0\Rightarrow x=c/b$ $\Rightarrow$ $\boxed{\mathbf{x=0.60\ m}}$.
Motion afterward: $E_x(0.60)=-240$ V/m, so the force is in $-x$; the proton returns toward $x=0.30$, passes it at $v_{max}$, stops at $x=0$ and repeats: **it oscillates back and forth between $x=0$ and $x=0.60$ m** about $x=0.30$ m (here $V$ is quadratic, so the motion is simple harmonic, $\omega=\sqrt{2be/m_p}\approx2.8\times10^5$ s$^{-1}$, $T\approx2.3\times10^{-5}$ s).
(The $0\le x\le0.80$ domain is never left, provided one takes the turning point $x=0$ as inside the region.)

#### u09-wp-03 — Solution

**Setup.** A small piece of rod at position $x$, length $dx$, carries $dq=\lambda\,dx=\alpha x\,dx$ and is a distance $x+d$ from $P$. Potential is a scalar, so $V_P=k\displaystyle\int\frac{dq}{r}$ with no components. Reference: $V=0$ at infinity.

##### (a)
$$Q=\int_0^L\lambda\,dx=\int_0^L\alpha x\,dx\quad\Rightarrow\quad\boxed{Q=\frac{\alpha L^2}{2}}$$

##### (b)
$\boxed{V_P\ \text{(this rod)}<V_P\ \text{(uniform rod)}}$. Each bit of charge contributes $k\,dq/r$, so charge farther from $P$ contributes less. Both rods have the same total charge, but this rod puts more of it near the far end ($x\to L$) and less near $P$. Its charge is, on average, farther from $P$, so the sum $\sum k\,dq/r$ is smaller.

##### (c)
$$V_P=k\int\frac{dq}{r}=k\int_0^L\frac{\alpha x\,dx}{x+d}=k\alpha\int_0^L\left(1-\frac{d}{x+d}\right)dx$$
$$\boxed{V_P=k\alpha\left[L-d\ln\!\left(1+\frac{L}{d}\right)\right]=\frac{\alpha}{4\pi\varepsilon_0}\left[L-d\ln\!\left(1+\frac{L}{d}\right)\right]}$$

**$d\gg L$:** with $u=L/d\ll1$, $\ln(1+u)\approx u-\tfrac12u^2$, so
$$V_P\approx k\alpha\left[L-d\left(\frac{L}{d}-\frac{L^2}{2d^2}\right)\right]=\frac{k\alpha L^2}{2d}=\frac{kQ}{d},$$
the potential of a point charge $Q$. ✓

##### (d)
$V_P$ is the potential at the field point $x_P=-d$. As $d$ grows, $x_P$ decreases: $dx_P=-dd$. So
$$E_x=-\frac{dV}{dx_P}=+\frac{dV_P}{dd}=k\alpha\left[-\ln\!\left(1+\frac{L}{d}\right)+d\cdot\frac{L/d^2}{1+L/d}\right]$$
$$\boxed{E_x=-k\alpha\left[\ln\!\left(1+\frac{L}{d}\right)-\frac{L}{L+d}\right]}$$
The bracket is positive for every $L>0$ (since $\ln(1+u)>\dfrac{u}{1+u}$), so $E_x<0$: $\boxed{\vec E\text{ points in the }-x\text{ direction, away from the rod}}$, as it must for a positively charged rod.

*Check by direct integration:* $E_x=-\displaystyle\int_0^L\frac{k\alpha x\,dx}{(x+d)^2}=-k\alpha\left[\ln\frac{L+d}{d}+\frac{d}{L+d}-1\right]$, which is the same. ✓

##### (e)
$k\alpha=(8.99\times10^9)(5.0\times10^{-7})=4.50\times10^{3}$ V/m, $Q=\alpha L^2/2=1.0\times10^{-8}$ C.

**(i)**
$$V_P=(4.50\times10^3)\left[0.20-0.10\ln3\right]=(4.50\times10^3)(0.0901)\quad\Rightarrow\quad\boxed{V_P=405\ \text{V}}$$
Uniform rod ($\lambda=Q/L$): $V=\dfrac{kQ}{L}\ln\!\left(1+\dfrac Ld\right)=\dfrac{(8.99\times10^9)(1.0\times10^{-8})}{0.20}\ln3\Rightarrow\boxed{V_{\text{uniform}}=494\ \text{V}}$.
$405\ \text{V}<494\ \text{V}$, as predicted in (b). ✓

**(ii)** The force on the bead points $-x$, away from the rod, so it moves off toward $V=0$. Energy conservation:
$$\tfrac12mv^2=q\,(V_P-0)\quad\Rightarrow\quad v=\sqrt{\frac{2(2.0\times10^{-9})(405)}{1.0\times10^{-4}}}\quad\Rightarrow\quad\boxed{v\approx0.13\ \text{m/s}}$$

**Units check.** $\alpha$ in C/m², so $k\alpha L$ is $(\text{N·m}^2/\text{C}^2)(\text{C/m}^2)(\text{m})=\text{N·m/C}=\text{V}$ ✓; $k\alpha$ alone is V/m, a field ✓.
**Limiting cases.** $d\gg L$ gives $kQ/d$ (part c) and $|E_x|\to kQ/d^2$ (expand the bracket: $\tfrac12u^2$ with $u=L/d$, times $k\alpha$, gives $k\alpha L^2/(2d^2)$) ✓. As $d\to0$, $V_P\to k\alpha L$ stays finite, because the charge density vanishes at the near end. ✓

> **Points a reader would look for**
> - $dq=\alpha x\,dx$ (not $\lambda L$ or $Q\,dx/L$) and distance $x+d$; limits $0$ to $L$.
> - Correct integration, including the $\ln$ term.
> - Point-charge limit shown, not just asserted.
> - $E_x=-dV/dx$ taken with respect to the **field-point** coordinate (sign handled), direction away from the rod.
> - Energy conservation with $V(\infty)=0$.

#### Answer key — u09-wp-03 (rod with $\lambda=\alpha x$)

##### (a)
$Q=\int_0^L\alpha x\,dx$ $\Rightarrow$ $$\boxed{\mathbf{Q=\tfrac12\alpha L^2}}$$

##### (b)
$V=k\int dq/r$: every bit of charge contributes positively and the same total $Q$ is used, so $V$ is larger the closer the charge sits to $P$. The $\lambda=\alpha x$ rod puts more of its charge at large $x$ (farther from $P$) than the uniform rod.
$$\boxed{\mathbf{V_P\ (\text{this rod})<V_P\ (\text{uniform rod})}}$$

##### (c)
$dq=\alpha x\,dx$, distance from $dq$ to $P$ is $x+d$:
$$V_P=k\alpha\int_0^L\frac{x\,dx}{x+d}=k\alpha\int_0^L\Big(1-\frac{d}{x+d}\Big)dx$$
$$\boxed{\mathbf{V_P=\frac{\alpha}{4\pi\varepsilon_0}\left[L-d\ln\!\frac{L+d}{d}\right]}}$$
Limit $d\gg L$: $\ln(1+L/d)=\frac Ld-\frac{L^2}{2d^2}+\frac{L^3}{3d^3}-\dots$, so
$V_P\to k\alpha\big[\frac{L^2}{2d}-\frac{L^3}{3d^2}\big]\to \dfrac{k\alpha L^2}{2d}=\dfrac{kQ}{d}$ (point charge), as expected.

##### (d)
$V_P$ depends on the position $x_P=-d$ of $P$; $E_x=-\partial V/\partial x_P=+\partial V/\partial d$:
$$\boxed{\mathbf{E_x=\frac{\alpha}{4\pi\varepsilon_0}\left[\frac{L}{L+d}-\ln\!\frac{L+d}{d}\right]}}$$
This is negative (since $\ln(1+u)>u/(1+u)$ for $u>0$), so the field points in $\boxed{\mathbf{-x}}$, away from the positively charged rod. (Check $d\gg L$: $E_x\to-kQ/d^2$.)

##### (e) $L=0.20$ m, $\alpha=5.0\times10^{-7}$ C/m$^2$, $d=0.10$ m
(i) $k\alpha=4.495\times10^{3}$ V/m. $V_P=4495\,[0.20-0.10\ln3]$ $\Rightarrow$ $\boxed{\mathbf{V_P=4.05\times10^{2}\ V}}$

Uniform rod: $Q=\tfrac12\alpha L^2=1.0\times10^{-8}$ C, $V_{uni}=\dfrac{kQ}{L}\ln\dfrac{L+d}{d}$ $\Rightarrow$ $\boxed{\mathbf{V_{uni}=4.94\times10^{2}\ V}}$

$405<494$ V, in agreement with (b).

(ii) $qV_P=\tfrac12mv^2$ with $m=1.0\times10^{-4}$ kg, $q=2.0\times10^{-9}$ C: $v=\sqrt{2(2.0\times10^{-9})(405.2)/10^{-4}}$
$$\boxed{\mathbf{v=0.127\ m/s}}$$

#### u09-wp-04 — Solution

**Setup.** Spherical symmetry, so use a concentric Gaussian sphere of radius $r$: $\vec E$ is radial and has the same magnitude everywhere on it, giving $E_r\,4\pi r^2=Q_{\text{enc}}/\varepsilon_0$, i.e. $E_r=kQ_{\text{enc}}/r^2$. Then integrate $V(r)=V(r_0)-\int_{r_0}^{r}E_r\,dr$ inward from infinity, one region at a time. At each boundary, carry the potential across: $V$ is continuous.

##### (a)
| Region | $Q_{\text{enc}}$ | $E_r$ |
|---|---|---|
| $r<R$ | $0$ | $0$ |
| $R<r<2R$ | $+Q$ | $+\dfrac{kQ}{r^2}$ (outward) |
| $2R<r<3R$ | $Q-2Q=-Q$ | $-\dfrac{kQ}{r^2}$ (inward) |
| $r>3R$ | $0$ | $0$ |

##### (b)
**$r\ge3R$:** $E=0$ out to infinity, so $\boxed{V=0}$.

**$2R\le r\le3R$:**
$$V(r)=0-\int_{3R}^{r}\left(-\frac{kQ}{r'^2}\right)dr'=kQ\left[-\frac1{r'}\right]_{3R}^{r}\quad\Rightarrow\quad\boxed{V=kQ\left(\frac1{3R}-\frac1r\right)},\qquad V(2R)=-\frac{kQ}{6R}$$

**$R\le r\le2R$:**
$$V(r)=-\frac{kQ}{6R}-\int_{2R}^{r}\frac{kQ}{r'^2}dr'=-\frac{kQ}{6R}+kQ\left(\frac1r-\frac1{2R}\right)\quad\Rightarrow\quad\boxed{V=\frac{kQ}{r}-\frac{2kQ}{3R}},\qquad V(R)=\frac{kQ}{3R}$$

**$r\le R$:** $E=0$, so $V$ is constant: $\boxed{V=\dfrac{kQ}{3R}}$.

*Superposition check at the center:* $V(0)=\dfrac{kQ}{R}+\dfrac{k(-2Q)}{2R}+\dfrac{kQ}{3R}=\dfrac{kQ}{3R}$. ✓ (Inside a thin shell, each shell contributes $kq/(\text{its radius})$.)

##### (c)

> **[Figure]** V(r): flat at kQ/3R for r<R, decreasing through zero at 3R/2 to -kQ/6R at 2R, rising back to zero at 3R, zero beyond. E_r(r): zero for r<R, jumps to kQ/R^2 and falls as 1/r^2 to kQ/4R^2 at 2R, jumps to -kQ/4R^2 and rises toward -kQ/9R^2 at 3R, then zero ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-04_V-and-E-vs-r.png))

Key features: $V$ is **continuous** everywhere (it has corners, not jumps, at the shells); $E_r$ **jumps** at each charged shell; $E_r=0$ in both regions where $V$ is flat; $V$ falls where $E_r>0$ and rises where $E_r<0$.

##### (d)
- $r=\dfrac{3R}{2}$: from $\dfrac{kQ}{r}-\dfrac{2kQ}{3R}=0$. Here $\boxed{E_r=+\dfrac{4kQ}{9R^2}\neq0}$.
- Every $r>3R$: $V=0$ **and** $E=0$ (the shells' total charge is zero). At $r=3R$ itself $V=0$ but $E$ is discontinuous (the outer shell is there): the field jumps from $-\dfrac{kQ}{9R^2}$ just inside to $0$ just outside, so $E$ has no single value at $r=3R$.

##### (e)
Just outside $R$ the field is outward, so the proton moves outward through the holes. Energy: $\tfrac12m_pv^2=-e\,\Delta V=e\,(V_{\text{start}}-V)$.

**(i)** $V_{\text{start}}-V(2R)=\dfrac{kQ}{3R}+\dfrac{kQ}{6R}=\dfrac{kQ}{2R}$:
$$\boxed{v_{2R}=\sqrt{\frac{ekQ}{m_pR}}=\sqrt{\frac{eQ}{4\pi\varepsilon_0m_pR}}}$$

**(ii)** Between $2R$ and $3R$ the field is inward, so the proton slows down; it still escapes because $V(3R)=0<V_{\text{start}}$. Beyond $3R$ there is no field.
$$\tfrac12m_pv^2=e\,\frac{kQ}{3R}\quad\Rightarrow\quad\boxed{v_\infty=\sqrt{\frac{2ekQ}{3m_pR}}}$$

**Units check.** $kQ/R$ is in V; $eV/m_p$ in J/kg = m²/s² ✓.
**Limiting cases.** If the outer shell had no charge, the net charge would be $-Q$ and $V(r>2R)=-kQ/r$, a point-charge result; our formula for $2R<r<3R$ minus the outer shell's constant $kQ/3R$ gives exactly $-kQ/r$ ✓. As $r\to3R^-$, $V\to0$, matching the outside ✓.

> **Points a reader would look for**
> - Gaussian sphere justified by symmetry; correct $Q_{\text{enc}}$ in each region (signs!).
> - Integration limits from a known reference ($3R$ with $V=0$), carrying $V$ across each boundary instead of restarting at zero.
> - $V$ constant (not zero) where $E=0$ inside $r<R$.
> - Graph: $V$ continuous; $E$ discontinuous at the shells.
> - Energy conservation with the correct sign for a positive charge; the speed far away does not depend on what happens in between.

#### Answer key — u09-wp-04 (three concentric shells, net charge zero)

Enclosed charge: $0$ for $r<R$; $+Q$ for $R<r<2R$; $+Q-2Q=-Q$ for $2R<r<3R$; $0$ for $r>3R$.

##### (a) Gauss's law, $E_r=Q_{enc}/(4\pi\varepsilon_0r^2)$
| Region | $E_r$ |
|---|---|
| $r<R$ | $\boxed{0}$ |
| $R<r<2R$ | $\boxed{+kQ/r^2}$ |
| $2R<r<3R$ | $\boxed{-kQ/r^2}$ |
| $r>3R$ | $\boxed{0}$ |

##### (b) $V(r)=-\int_\infty^rE_r\,dr'$ (continuous at each shell)
| Region | $V(r)$ |
|---|---|
| $r>3R$ | $\boxed{0}$ |
| $2R<r<3R$ | $\boxed{kQ\left(\dfrac1{3R}-\dfrac1r\right)}$ |
| $R<r<2R$ | $\boxed{kQ\left(\dfrac1r-\dfrac2{3R}\right)}$ |
| $r<R$ | $\boxed{\dfrac{kQ}{3R}}$ (constant) |

Check values: $V(3R)=0$, $V(2R)=-kQ/6R$, $V(R)=kQ/3R$ from both sides.

##### (c) Graphs

> **[Figure]** V(r) and E_r(r) for the three shells, 0 to 4R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-04_key_c.png))

Key features: $V$ is continuous, flat at $kQ/3R$ inside, falls to a minimum $-kQ/6R$ at $2R$, rises to $0$ at $3R$, then stays $0$. $E_r$ is $0$ inside $R$, jumps to $+kQ/R^2$ just outside $R$ (falls to $+kQ/4R^2$), jumps to $-kQ/4R^2$ just outside $2R$ (to $-kQ/9R^2$ at $3R$), then $0$ for $r>3R$. Each jump has magnitude $\sigma/\varepsilon_0$.

##### (d) Where $V=0$
- $\boxed{\mathbf{r=1.5R}}$: $V=0$ but $E_r=kQ/(2.25R^2)=\tfrac49kQ/R^2\neq0$.
- $\boxed{\mathbf{\text{all }r\ge3R}}$ (the outer shell and everywhere outside it): $V=0$ and $E=0$ outside the outer shell (on the shell itself $E$ is discontinuous: $0$ outside, $-kQ/9R^2$ inside).
- No other zeros: $V$ is a nonzero constant for $r<R$ and $V<0$ for $1.5R<r<3R$.

##### (e) Proton, released at $r=R^+$
(i) $\tfrac12m_pv^2=e(V_R-V_{2R})=e\,\dfrac{kQ}{2R}$ $\Rightarrow$ $$\boxed{\mathbf{v_{2R}=\sqrt{\frac{kQe}{m_pR}}}}$$
(ii) It reaches $3R$ since $\tfrac12m_pv^2$ at $2R$ ($=ekQ/2R$) exceeds the barrier $e\,kQ/6R$ between $2R$ and $3R$. Energy conservation to infinity: $\tfrac12m_pv^2=e(V_R-0)=\dfrac{ekQ}{3R}$ $\Rightarrow$ $$\boxed{\mathbf{v_\infty=\sqrt{\frac{2kQe}{3m_pR}}}}$$

#### u09-wp-05 — Solution

**Setup.** Three map-reading rules: (1) $\vec E$ is perpendicular to the equipotentials; (2) it points toward **lower** potential; (3) its magnitude is about $|\Delta V|/\Delta s$, where $\Delta s$ is the perpendicular distance between neighbouring lines, so crowded lines mean a strong field.

##### (a)

> **[Figure]** The same map with red arrows: at A pointing almost straight up (away from the positive object), at B pointing in +x toward the negative object, at D pointing straight down toward the negative object; a green double arrow marks the 1.2 cm gap between the 1200 V and 900 V lines at C ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-05_map_solution.png))

- $A$: perpendicular to the $600$ V line, pointing **outward, away from the $+$ object** (nearly $+y$), toward the $300$ V region.
- $B$: perpendicular to the $900$ V line, pointing in the **$+x$ direction** (from the $1200$ V side toward the $600$ V side).
- $D$: perpendicular to the $0$ V circle, pointing **inward toward the $-$ object** (here straight down, $-y$), toward the $-300$ V line.

##### (b)
$\boxed{E_B>E_C>E_A}$. Measure the spacing of the lines on either side of each point:
- at $B$, the $1200$ V and $600$ V lines cross the $x$-axis at about $-0.6$ cm and $+0.7$ cm: $600$ V in about $1.3$ cm;
- at $C$, the $1200$ V and $900$ V lines are about $1.2$ cm apart: $300$ V in $1.2$ cm;
- at $A$ (on the $600$ V line), the $900$ V line is about $2$ cm below, so the $900$ to $600$ V step spans about $2$ cm, and the lines only spread farther apart beyond $A$: the lines are far apart.

Volts per centimetre: $B\approx460$, $C\approx250$, $A\approx150$ or less (the $300$ V step takes about $2$ cm, and the spacing keeps growing outward).

##### (c)
Along the $x$-axis near $C$, the $1200$ V line is at $x\approx-8.0$ cm and the $900$ V line at $x\approx-9.2$ cm:
$$|E_C|\approx\frac{|\Delta V|}{\Delta s}=\frac{300\ \text{V}}{0.012\ \text{m}}\quad\Rightarrow\quad\boxed{|E_C|\approx2.5\times10^{4}\ \text{V/m},\ \text{directed in }-x}$$
(away from the $+$ object, toward lower $V$). Any value from about $2.0\times10^4$ to $3.0\times10^4$ V/m is a reasonable reading. (The charges behind this map give $2.4\times10^4$ V/m exactly.)

##### (d)
**(i)** $W_{\text{field}}=-\Delta U=-q\,(V_D-V_B)=-(-e)(0-900\ \text{V})$
$$\boxed{W_{\text{field}}=-900\ \text{eV}=-1.44\times10^{-16}\ \text{J}}$$
Negative: an electron "wants" to go to **higher** potential, and $D$ is lower than $B$, so the field opposes this move.

**(ii)** $\boxed{\text{No.}}$ The electric force is conservative: the work it does depends only on the potentials at the start and end points, $W=-q\,(V_D-V_B)$, not on the path between them.

##### (e)
The proton moves toward lower $V$ (away from the $+$ object). Energy conservation, from $1200$ V to $600$ V:
$$\tfrac12m_pv^2=-e\,\Delta V=e(1200-600)\ \text{V}=9.6\times10^{-17}\ \text{J}$$
$$v=\sqrt{\frac{2(9.6\times10^{-17})}{1.67\times10^{-27}}}\quad\Rightarrow\quad\boxed{v\approx3.4\times10^{5}\ \text{m/s}}$$
The path it follows does not matter, only the potential difference.

**Units check.** V/m = N/C ✓; $\text{C}\cdot\text{V}=\text{J}$ ✓; $\sqrt{\text{J/kg}}=\text{m/s}$ ✓.
**Limiting case.** Moving along a single equipotential ($\Delta V=0$) would give zero work and no change in speed, which is why there is no field component along an equipotential. ✓

> **Points a reader would look for**
> - Arrows perpendicular to the lines **and** toward lower $V$.
> - Ranking justified by the spacing of the lines, not by distance from a charge.
> - $|E|\approx\Delta V/\Delta s$ with $\Delta s$ in metres and measured perpendicular to the lines.
> - Signs: $q=-e$ for the electron, $\Delta V=V_{\text{final}}-V_{\text{initial}}$.
> - Path independence stated as a property of a conservative field.

#### Answer key — u09-wp-05 (equipotential map)

Reading the map: potential decreases from the $+$ object (inside the 1500 V loop) to the $-$ object. $E$ is perpendicular to the equipotentials, points toward lower $V$, and $|E|\approx\Delta V/\Delta s$ (spacing measured along the normal).

##### (a) Directions

> **[Figure]** Field-direction arrows at A, B and D on the map ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-05_key_a.png))

- $\boxed{A:\ \text{up (}+y\text{), outward from the }+\text{ object}}$ (tilted a few degrees toward $+x$ is fine)
- $\boxed{B:\ +x}$ (toward the 600 V line, away from the $+$ object)
- $\boxed{D:\ -y\ \text{(down), into the 0 V loop toward the } - \text{ object}}$

##### (b) Ranking
Closer equipotentials mean a larger field ($|E|\approx\Delta V/\Delta s$). Spacing of the 300 V steps: B about $0.7$ cm (900 to 600 V on the right), C about $1.2$ cm (900 to 1200 V on the left), A about $2$ cm (900 to 600 V above).
$$\boxed{\mathbf{E_B>E_C>E_A}}$$

##### (c) Field at C
Between the 900 V and 1200 V lines on the $x$-axis, separation $\approx1.2$ cm:
$E\approx\dfrac{300\text{ V}}{0.012\text{ m}}$
$$\boxed{\mathbf{E_C\approx2.5\times10^{4}\ V/m,\ \text{in the }-x\text{ direction}}}$$
(acceptable range about $2\text{–}3\times10^4$ V/m; direction $-x$: toward lower $V$, away from the $+$ object). For reference $E_B\approx4.5\times10^4$, $E_A\approx1.0\times10^4$ V/m.

##### (d) Electron from B (900 V) to D (0 V)
(i) $W_{field}=q(V_i-V_f)=(-e)(900\text{ V}-0)$:
$$\boxed{\mathbf{W_{field}=-1.44\times10^{-16}\ J}}\ \ (=-900\text{ eV})$$
(ii) **No.** The electric force is conservative, so the work depends only on the endpoints ($V_B$, $V_D$), not on the path.

##### (e) Proton from S (1200 V) to the 600 V line
$\tfrac12m_pv^2=e(1200-600)\text{ V}=9.6\times10^{-17}$ J
$$\boxed{\mathbf{v=3.4\times10^{5}\ m/s}}$$

#### u09-wp-06 — Solution

**Setup.** Spherical symmetry, so use a concentric Gaussian sphere of radius $r$, on which $\vec E$ is radial and has constant magnitude: $E\,4\pi r^2=Q_{\text{enc}}/\varepsilon_0$. Because $\rho$ varies, $Q_{\text{enc}}=\int_0^r\rho\,4\pi r'^2\,dr'$ (thin shells of volume $4\pi r'^2dr'$). Then find $V$ by integrating $-\int E\,dr$ inward from infinity, region by region.

##### (a)
$$Q=\int_0^R\rho_0\frac{r}{R}\,4\pi r^2\,dr=\frac{4\pi\rho_0}{R}\cdot\frac{R^4}{4}\quad\Rightarrow\quad\boxed{Q=\pi\rho_0R^3}$$
The shell carries $-Q$, so the net charge of the whole system is zero.

##### (b)
**$r<R$:** $Q_{\text{enc}}=\dfrac{\pi\rho_0r^4}{R}$, so $E\cdot4\pi r^2=\dfrac{\pi\rho_0r^4}{\varepsilon_0R}\Rightarrow\boxed{E=\dfrac{\rho_0r^2}{4\varepsilon_0R}}$ (outward).
**$R<r<2R$:** $Q_{\text{enc}}=Q$: $\boxed{E=\dfrac{Q}{4\pi\varepsilon_0r^2}=\dfrac{\rho_0R^3}{4\varepsilon_0r^2}}$ (outward). At $r=R$ both give $\rho_0R/(4\varepsilon_0)$ ✓.
**$r>2R$:** $Q_{\text{enc}}=0$: $\boxed{E=0}$.

##### (c)
**$r\ge2R$:** $E=0$ all the way from infinity, so $\boxed{V=0}$.

**$R\le r\le2R$:**
$$V(r)=0-\int_{2R}^{r}\frac{\rho_0R^3}{4\varepsilon_0r'^2}\,dr'\quad\Rightarrow\quad\boxed{V=\frac{\rho_0R^3}{4\varepsilon_0}\left(\frac1r-\frac1{2R}\right)},\qquad V(R)=\frac{\rho_0R^2}{8\varepsilon_0}$$

**$r\le R$:**
$$V(r)=\frac{\rho_0R^2}{8\varepsilon_0}-\int_R^{r}\frac{\rho_0r'^2}{4\varepsilon_0R}\,dr'\quad\Rightarrow\quad\boxed{V=\frac{\rho_0R^2}{8\varepsilon_0}+\frac{\rho_0\left(R^3-r^3\right)}{12\varepsilon_0R}}$$
At $r=0$: $V(0)=\dfrac{\rho_0R^2}{\varepsilon_0}\left(\dfrac18+\dfrac1{12}\right)=\boxed{\dfrac{5\rho_0R^2}{24\varepsilon_0}}$ ✓.

##### (d)

> **[Figure]** V(r): decreasing from 5 rho0 R^2/24 eps0 at r = 0 (flat top), through rho0 R^2/8 eps0 at R, to zero at 2R, zero beyond. A dashed curve for a uniform sphere of the same charge starts higher, at rho0 R^2/4 eps0, and joins the solid curve at r = R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-06_V-vs-r.png))

Features: zero slope at $r=0$ ($E(0)=0$); $V$ continuous and smooth at $R$ (no surface charge there); a corner at $2R$, where $E$ drops to zero; $V=0$ for $r\ge2R$.

##### (e)
For $r<2R$, $\vec E$ points outward, so the force on the negative particle points **inward**: it speeds up all the way to the center, moving from $V=0$ to $V(0)$:
$$\tfrac12mv^2=-(-q)\,[V(0)-0]=\frac{5q\rho_0R^2}{24\varepsilon_0}\quad\Rightarrow\quad\boxed{v=\sqrt{\frac{5q\rho_0R^2}{12\varepsilon_0m}}}$$

##### (f)
**(i)** $\boxed{\text{Greater.}}$ Outside $r=R$ the two spheres (with the same shell) produce the same field, so $V(R)$ is the same. Inside, the uniform sphere has more of its charge near the center, so a Gaussian sphere of radius $r<R$ encloses **more** charge ($Qr^3/R^3$ versus $Qr^4/R^4$) and the outward field is stronger. Since $V(0)=V(R)+\int_0^RE\,dr$, a stronger interior field gives a larger rise to the center.

**(ii)** Uniform: $E=\dfrac{Qr}{4\pi\varepsilon_0R^3}$ inside, $\int_0^RE\,dr=\dfrac{Q}{8\pi\varepsilon_0R}=\dfrac{\rho_0R^2}{8\varepsilon_0}$.
$$\boxed{V_{\text{uniform}}(0)=\frac{\rho_0R^2}{8\varepsilon_0}+\frac{\rho_0R^2}{8\varepsilon_0}=\frac{\rho_0R^2}{4\varepsilon_0}=\frac{6\rho_0R^2}{24\varepsilon_0}}>\frac{5\rho_0R^2}{24\varepsilon_0}\ ✓$$

**Units check.** $\rho_0R^2/\varepsilon_0$: $(\text{C/m}^3)(\text{m}^2)(\text{N·m}^2/\text{C}^2)=\text{N·m/C}=\text{V}$ ✓.
**Limiting case / superposition check.** At the center, $V(0)=k\displaystyle\int\frac{dq}{r}-\frac{kQ}{2R}=k\int_0^R\frac{\rho_0(r/R)4\pi r^2dr}{r}-\frac{\rho_0R^2}{8\varepsilon_0}=\frac{\rho_0R^2}{3\varepsilon_0}-\frac{\rho_0R^2}{8\varepsilon_0}=\frac{5\rho_0R^2}{24\varepsilon_0}$ ✓. Removing the shell would raise $V$ by the constant $\rho_0R^2/(8\varepsilon_0)$ everywhere inside $2R$ and leave $E$ unchanged there ✓.

> **Points a reader would look for**
> - $Q_{\text{enc}}=\int\rho\,4\pi r^2dr$, with the upper limit $r$ inside and $R$ outside.
> - Gaussian surface named and justified by symmetry.
> - $V$ integrated inward from the reference, using the right $E(r)$ in each region and carrying $V(2R)$, $V(R)$ across.
> - Sketch: continuous $V$, zero slope at the center, zero outside $2R$.
> - Sign logic for a negative charge (it gains $K$ moving to higher $V$).
> - Comparison argued from enclosed charge and the stronger interior field.

#### Answer key — u09-wp-06 (rho ∝ r sphere inside a neutralizing shell)

##### (a)
$Q=\int_0^R\rho_0\frac rR\,4\pi r^2dr$ $\Rightarrow$ $$\boxed{\mathbf{Q=\pi\rho_0R^3}}$$

##### (b) Gauss, spherical symmetry
- $r<R$: $q_{enc}=\frac{4\pi\rho_0}{R}\frac{r^4}{4}=\frac{\pi\rho_0r^4}{R}$ $\Rightarrow$ $\boxed{\mathbf{E=\dfrac{\rho_0r^2}{4\varepsilon_0R}}}$
- $R<r<2R$: $q_{enc}=Q$ $\Rightarrow$ $\boxed{\mathbf{E=\dfrac{\rho_0R^3}{4\varepsilon_0r^2}}}$
- $r>2R$: $q_{enc}=Q-Q=0$ $\Rightarrow$ $\boxed{\mathbf{E=0}}$

##### (c) $V(r)=-\int_\infty^r E\,dr$
- $r\ge 2R$: $V=0$
- $R\le r\le2R$: $V=\dfrac{\rho_0R^3}{4\varepsilon_0}\left(\dfrac1r-\dfrac1{2R}\right)=\dfrac{\rho_0R^2(2R-r)}{8\varepsilon_0 r}$; $V(R)=\dfrac{\rho_0R^2}{8\varepsilon_0}$
- $r\le R$: $V=\dfrac{\rho_0R^2}{8\varepsilon_0}+\dfrac{\rho_0(R^3-r^3)}{12\varepsilon_0R}=\dfrac{\rho_0(5R^3-2r^3)}{24\varepsilon_0R}$

$$\boxed{\mathbf{V(0)=\dfrac{5\rho_0R^2}{24\varepsilon_0}}}$$

##### (d) Graph

> **[Figure]** V(r) and E(r) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-06_key_d.png))

Values: $V(0)=5/24$, $V(R)=1/8$, $V(2R)=0$ (units $\rho_0R^2/\varepsilon_0$); flat at $r=0$, steepest at $r=R$ (kink in slope), then zero for $r>2R$.

##### (e)
Inner edge of shell is at $V=0$. $\Delta U=(-q)(V(0)-0)$, so $K=qV(0)$:
$$\boxed{\mathbf{v=\sqrt{\dfrac{5q\rho_0R^2}{12\varepsilon_0m}}}}$$
(The field between $R$ and $2R$ points outward, so the force on $-q$ is inward: it speeds up. $E=0$ beyond $2R$.)

##### (f)
(i) **Greater than.** Same $Q$, but the uniform sphere has more charge near the center; positive charge closer to the center point contributes more potential there (shell contributions are identical).

(ii) Uniform sphere: $V(0)=\frac{3kQ}{2R}-\frac{kQ}{2R}=\frac{kQ}{R}$, $Q=\pi\rho_0R^3$:
$$\boxed{\mathbf{V_{unif}(0)=\dfrac{\rho_0R^2}{4\varepsilon_0}=\dfrac{6}{24}\dfrac{\rho_0R^2}{\varepsilon_0}}}$$
which is $6/5$ of the nonuniform value: greater, consistent with (i).

#### u09-wp-07 — Solution

**Setup.** The potential energy belongs to the **system**: $U=\sum_{\text{pairs}}kq_iq_j/r_{ij}$, each pair counted once. Here there are three pairs: 1–2 and 2–3 at distance $d$, 1–3 at distance $2d$. With only electric forces acting and the spheres starting from rest, $K_f=U_i-U_f$ (energy conservation). Momentum is conserved only when nothing external holds any sphere.

##### (a)
Work to assemble = final $U$ (starting from $U=0$ when all are far apart; brought in slowly, $\Delta K=0$):
$$W=k\frac{q^2}{d}+k\frac{q^2}{d}+k\frac{q^2}{2d}\quad\Rightarrow\quad\boxed{W=U_0=\frac{5kq^2}{2d}=\frac{5q^2}{8\pi\varepsilon_0d}}$$
(One at a time: bring Sphere 2: $0$. Bring Sphere 3: $kq^2/d$. Bring Sphere 1: $kq^2/d+kq^2/2d$. Same total.)

##### (b)
By symmetry Spheres 1 and 3 move outward with equal speeds. Far away, every pair is far apart, so $U_f=0$. The fixed Sphere 2 does no work (it does not move):
$$2\cdot\tfrac12mv^2=\frac{5kq^2}{2d}\quad\Rightarrow\quad\boxed{v=\sqrt{\frac{5kq^2}{2md}}}$$

##### (c)
**(i)** $\boxed{\text{No.}}$ At the start the forces on Sphere 2 from Spheres 1 and 3 are equal and opposite. Spheres 1 and 3 then move outward symmetrically (mirror images), so they stay equal distances from Sphere 2 and the net force on it stays zero. It starts at rest, so it stays at rest. (Consistent with momentum conservation: total momentum stays zero with $p_1=-p_3$.)

**(ii)** $\boxed{\text{Equal.}}$ Sphere 2 never moves, so the situation is exactly the same as in (b): the same $U_i$ turns into the kinetic energy of Spheres 1 and 3 only, shared equally.

##### (d)
Only the pairs involving Sphere 3 change. Initially those pairs have $kq^2/d+kq^2/(2d)=\dfrac{3kq^2}{2d}$.

**(i)** At $x=3d$ Sphere 3 is $3d$ from Sphere 2 and $4d$ from Sphere 1: $\dfrac{kq^2}{3d}+\dfrac{kq^2}{4d}=\dfrac{7kq^2}{12d}$.
$$\tfrac12mv^2=\frac{3kq^2}{2d}-\frac{7kq^2}{12d}=\frac{11kq^2}{12d}\quad\Rightarrow\quad\boxed{v_{3d}=\sqrt{\frac{11kq^2}{6md}}}$$

**(ii)** Far away those pair energies are zero:
$$\tfrac12mv^2=\frac{3kq^2}{2d}\quad\Rightarrow\quad\boxed{v_\infty=\sqrt{\frac{3kq^2}{md}}}$$

##### (e)
New initial energy: pairs 1–2 and 2–3 are now unlike charges.
$$U_i=-\frac{kq^2}{d}-\frac{kq^2}{d}+\frac{kq^2}{2d}=-\frac{3kq^2}{2d}<0,\qquad K_i=0$$
So the total energy is $E=-\dfrac{3kq^2}{2d}<0$. If Spheres 1 and 3 ended very far from Sphere 2 every pair energy would be $\approx0$, so $E=K_f\ge0$. Energy is conserved, so $E$ cannot go from negative to zero or positive: **the claim is impossible**. The system is bound. (In fact each outer sphere feels a net pull toward the center, $kq^2/d^2-kq^2/4d^2>0$, so they stay bound to Sphere 2.)

**Units check.** $kq^2/d$: $(\text{N·m}^2/\text{C}^2)(\text{C}^2)/\text{m}=\text{N·m}=\text{J}$ ✓; $\sqrt{\text{J/kg}}=\text{m/s}$ ✓.
**Limiting cases.** As $x\to\infty$ in (d)(i)-type reasoning, $\tfrac12mv^2=\dfrac{3kq^2}{2d}-kq^2\left(\dfrac1{x}+\dfrac1{x+d}\right)\to\dfrac{3kq^2}{2d}$, matching (d)(ii) ✓. If Sphere 1 were removed, (d)(ii) would become $\tfrac12mv^2=kq^2/d$, the two-charge result ✓.

> **Points a reader would look for**
> - All three pairs counted once each, with the $2d$ pair included.
> - Work to assemble equated to the final system potential energy.
> - Correct "who moves" accounting: kinetic energy shared by the released spheres only; fixed spheres do no work.
> - Symmetry (and momentum) argument for Sphere 2 staying at rest.
> - Only the pairs that change are used in (d).
> - Bound-system argument: negative total energy cannot reach a state with all $U=0$ and $K\ge0$.

#### Answer key — u09-wp-07 (three charged spheres)

##### (a)
Pairs: (1,2) $d$, (2,3) $d$, (1,3) $2d$.
$$\boxed{\mathbf{W=\dfrac{5kq^2}{2d}}}$$

##### (b) Sphere 2 fixed, 1 and 3 released
Total energy $5kq^2/2d$ converts to KE of two equal masses (symmetry), so $\tfrac12mv^2=\dfrac{5kq^2}{4d}$:
$$\boxed{\mathbf{v=\sqrt{\dfrac{5kq^2}{2md}}}}$$

##### (c)
(i) **No.** Equal and opposite forces from Spheres 1 and 3 cancel at Sphere 2 by symmetry, at every instant (motion stays symmetric).
(ii) **Equal.** Sphere 2 stays at rest, so the situation is identical to (b).

##### (d) Only Sphere 3 released from $x=d$
$U_3(d)=kq^2\left(\tfrac1d+\tfrac1{2d}\right)=\tfrac{3kq^2}{2d}$; at $x=3d$: $kq^2\left(\tfrac1{3d}+\tfrac1{4d}\right)=\tfrac{7kq^2}{12d}$.

(i) $$\boxed{\mathbf{v=\sqrt{\dfrac{11kq^2}{6md}}}}$$
(ii) $\tfrac12mv^2=\tfrac{3kq^2}{2d}$ $\Rightarrow$ $$\boxed{\mathbf{v=\sqrt{\dfrac{3kq^2}{md}}}}$$

##### (e) Sphere 2 is $-q$
Initial $U=kq^2\left(-\tfrac1d-\tfrac1d+\tfrac1{2d}\right)=-\tfrac{3kq^2}{2d}$, released from rest so $E=-\tfrac{3kq^2}{2d}<0$.
If 1 and 3 were very far from 2, every pair energy would be $\ge0$ (the 1-3 pair is repulsive, $\to0$ or positive) and $K\ge0$, so $E\ge0$, contradicting conservation of the negative $E$. $\boxed{\text{Claim is impossible.}}$ (Bound system: all three stay within a finite region.)

#### u09-wp-08 — Solution and scoring guideline

**Question 4: Qualitative/Quantitative Translation (QQT) — 8 points**

##### Worked solution

**A.** $\boxed{v_2=v_1}$. Every element $dq$ of either arc is the same distance $R$ from $O$, so $V_O=k\displaystyle\int\frac{dq}{R}=\frac{kQ}{R}$ in both scenarios. Potential is a scalar: how the charge is arranged around $O$ does not matter, only its amount and distance. The field at $O$ does differ between the two scenarios (direction and size), but the speed far away depends only on the potential difference between $O$ and infinity: $\tfrac12mv^2=q\,(V_O-0)$. Same $V_O$, same final speed.

**B.** Energy conservation from $O$ (rest) to infinity ($V=0$):
$$K_i+U_i=K_f+U_f\quad\Rightarrow\quad0+qV_O=\tfrac12mv_3^2+0$$
Potential at $O$, using $V=k\displaystyle\int\frac{dq}{r}$:
- Arc: every $dq$ at distance $R$: $V_{\text{arc}}=\dfrac{kQ}{R}$.
- Rod: $dq=\dfrac{Q}{L}dx$ at distance $x$ from $O$, for $R\le x\le R+L$:
$$V_{\text{rod}}=k\int_R^{R+L}\frac{(Q/L)\,dx}{x}=\frac{kQ}{L}\ln\!\left(\frac{R+L}{R}\right)$$
$$\boxed{v_3=\sqrt{\frac{2kqQ}{m}\left[\frac1R+\frac1L\ln\!\left(1+\frac LR\right)\right]}=\sqrt{\frac{qQ}{2\pi\varepsilon_0m}\left[\frac1R+\frac1L\ln\!\left(1+\frac LR\right)\right]}}$$

**C.** $\boxed{v_4<v_3}$. In the expression from Part B the rod contributes $\dfrac1L\ln\!\left(1+\dfrac LR\right)$. Replacing $L$ by $2L$ gives $\dfrac1{2L}\ln\!\left(1+\dfrac{2L}{R}\right)$, which is smaller: the logarithm less than doubles while the prefactor halves (since $(1+L/R)^2>1+2L/R$). So $V_O$ is smaller and the sphere gains less kinetic energy. Physically, the same charge $Q$ is spread over positions farther from $O$, so $\sum k\,dq/r$ is smaller.

**Units check.** $\ln(\cdot)$ is dimensionless; the bracket has units 1/m; $kqQ/(m\cdot\text{m})$ is $\text{J/kg}=\text{m}^2/\text{s}^2$ ✓.
**Limiting cases.** $L\to0$: $\dfrac1L\ln(1+L/R)\to\dfrac1R$, so the rod acts as a point charge $Q$ at distance $R$ and $V_O\to2kQ/R$ ✓. $L\to\infty$: the rod's contribution $\to0$ (its charge is spread out to infinity), leaving the arc alone ✓.

##### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For indicating $v_2=v_1$. |
| | A2 | For indicating that every element of charge on either arc is the same distance $R$ from Point $O$ and potential is a scalar, so the potential at $O$ is the same (e.g. $V=kQ/R$ in both). |
| | A3 | For indicating that the final speed depends only on the potential (or potential energy) at the starting point relative to infinity, e.g. by using energy conservation. *Note: reasoning from the field or force at $O$ alone does not earn this point.* |
| B | B1 | For a multistep derivation that includes conservation of energy, e.g. $q\,\Delta V=-\Delta K$ or $U_i=K_f$, **or** $V=\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\frac{dq}{r}$. |
| | B2 | For an integral for the rod's potential with $dq=\dfrac QL\,dx$ (or $\lambda\,dx$ with $\lambda=Q/L$), distance $x$, and limits $R$ to $R+L$. |
| | B3 | For a correct expression for $v_3$, e.g. $v_3=\sqrt{\dfrac{2kqQ}{m}\left[\dfrac1R+\dfrac1L\ln\dfrac{R+L}{R}\right]}$. *Note: equivalent forms, e.g. $\ln(R+L)-\ln R$, are accepted.* |
| C | C1 | For indicating $v_4<v_3$. |
| | C2 | For a justification that correctly references the functional dependence of the rod's term on $L$ in the expression from Part B (the term decreases when $L$ doubles with $Q$ fixed), **or** that the same charge is, on average, farther from $O$, so the potential at $O$ is smaller. |
| | | **Total: 8 points** |

**Example response for A:** "$v_2=v_1$. All of the charge on both arcs is a distance $R$ from $O$, and potential is a scalar, so $V_O=kQ/R$ either way. The sphere's kinetic energy far away equals $q(V_O-0)$, so the speeds are the same even though the fields at $O$ point in different directions."

##### Typical errors (items tagged CR are from Chief Reader notes in the Chief Reader reports)
- Arguing Part A from the field: "the quarter arc's field is stronger at $O$, so the sphere goes faster." The field at the start does not set the final speed; the potential difference does.
- Using constant-acceleration kinematics, or equating force, field or potential directly to kinetic energy. The field changes along the path, so only energy conservation works (CR 2008 Q1 (d), released-charge part).
- Writing $V_{\text{rod}}=kQ/R$ or $kQ/(R+L/2)$, as if the rod were a point charge. Set up $\int dq/r$ with the right distance and limits.
- Adding the arc and rod contributions as vectors or with components. Potential is a scalar: just add.
- In C, answering from "the rod is longer, so there is more charge." The total charge is fixed; the justification must refer to the derived expression.

#### Answer key — u09-wp-08 (QQT, 8 points)

##### Part A
$\boxed{\mathbf{v_2=v_1}}$. Energy conservation: $\tfrac12mv^2=q\,V(O)$. Every bit of arc charge is a distance $R$ from $O$, so $V(O)=kQ/R$ for the semicircle and the quarter circle alike. Same $V(O)$, same speed.

##### Part B
$K_f=q(V_O-V_\infty)$, $V_O=V_{arc}+V_{rod}$.
- $V_{arc}=kQ/R$
- $V_{rod}=\int_R^{R+L}\frac{k(Q/L)\,dx}{x}=\dfrac{kQ}{L}\ln\dfrac{R+L}{R}$

$$\boxed{\mathbf{v_3=\sqrt{\dfrac{qQ}{2\pi\varepsilon_0m}\left[\dfrac1R+\dfrac1L\ln\!\left(1+\dfrac LR\right)\right]}}}$$

##### Part C
$\boxed{\mathbf{v_4<v_3}}$. The rod term is $f(L)=\frac{1}{L}\ln(1+L/R)$, which decreases as $L$ increases ($\ln(1+2x)<2\ln(1+x)$ since $(1+x)^2>1+2x$). Same charge spread farther out gives smaller $V(O)$; the arc term is unchanged.

##### Points table (8)
| Part | Point | Criterion |
|---|---|---|
| A | A1 | $v_2=v_1$ |
| A | A2 | relates speed (KE) to potential at $O$ (energy conservation) |
| A | A3 | all charge at distance $R$ in both, so $V(O)$ equal |
| B | B1 | starts from energy conservation / $\Delta K=-q\Delta V$ |
| B | B2 | correct integral for the rod ($\int dx/x$ with $\lambda=Q/L$), plus arc $kQ/R$, summed as scalars |
| B | B3 | correct final expression for $v_3$ |
| C | C1 | $v_4<v_3$ |
| C | C2 | justification via the $L$-dependence of the log term in B (rod potential at $O$ decreases) |

#### u09-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

##### Worked solution

**A.** $E_x=-dV/dx$: the field points toward **decreasing** $V$, and it is zero where the graph is flat.
- $P$ ($x=1.0$ cm): $V$ increases with $x$ (slope $+$), so $\boxed{\vec E\text{ points in }-x}$.
- $Q$ ($x=3.0$ cm): $V$ is constant, so $\boxed{E=0}$.
- $S$ ($x=6.0$ cm): $V$ decreases with $x$ (slope $-$), so $\boxed{\vec E\text{ points in }+x}$.

**B.**
$$E_x=-\frac{dV}{dx}=-\frac{d}{dx}\left[V_1-\beta(x-x_1)^2\right]\quad\Rightarrow\quad\boxed{E_x=2\beta\,(x-x_1)}$$
At $S$: $E_x=2(7.5\times10^4\ \text{V/m}^2)(0.060-0.040)\ \text{m}\Rightarrow\boxed{E_x=3.0\times10^{3}\ \text{V/m}}$ (positive: $+x$, consistent with Part A).

**C.** Region by region:
- $0<x<2.0$ cm: constant slope $\dfrac{60\ \text{V}}{0.020\ \text{m}}=3.0\times10^3$ V/m, so $E_x=-3.0\times10^3$ V/m.
- $2.0<x<4.0$ cm: $E_x=0$.
- $4.0<x<8.0$ cm: $E_x=2\beta(x-x_1)$, a straight line from $0$ at $4.0$ cm to $6.0\times10^3$ V/m at $8.0$ cm.

> **[Figure]** E_x graph: a horizontal segment at -3 x 10^3 V/m from 0 to 2 cm, a horizontal segment at zero from 2 to 4 cm, then a straight line rising from zero at 4 cm to 6 x 10^3 V/m at 8 cm ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-09_E-axes_solution.png))

(The jump at $x=2.0$ cm means a sheet of charge sits there; the field is continuous at $x=4.0$ cm, where the graph of $V$ is smooth.)

**D.**
**i.** $\boxed{x=1.0\ \text{cm}}$ (Point $P$).

**ii.** *Energy (Figure 1):* the electron starts and stops with $K=0$, so $\Delta U=-e\,\Delta V=0$: it stops where $V$ is again equal to its starting value, $V(S)=60-7.5\times10^4(0.020)^2=30$ V. *Force (Part C):* at $S$, $E_x>0$, so the force on the negative electron, $F_x=-eE_x$, points in $-x$: it moves toward lower $x$ (toward higher $V$) and speeds up until $x=4.0$ cm. Between $2.0$ and $4.0$ cm, $E_x=0$, so it coasts at constant speed. For $x<2.0$ cm, $E_x<0$, so the force on it is in $+x$, opposite its motion, and it slows down. On the graph of $V$, the first point to the left of $S$ where $V=30$ V is $x=1.0$ cm.

(Its maximum speed, in $2.0\le x\le4.0$ cm, is from $\tfrac12m_ev^2=e(60-30)\ \text{V}$: $v\approx3.2\times10^6$ m/s.)

**Units check.** $\beta(x-x_1)$: $(\text{V/m}^2)(\text{m})=\text{V/m}$ ✓.
**Limiting case.** At $x=x_1$, $E_x=0$, matching the flat region to its left ✓. At $x=8.0$ cm, $E_x=2\beta(0.040)=6.0\times10^3$ V/m, equal to the slope of the tangent read from Figure 1 ($\approx60$ V/cm) ✓.

##### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For an arrow at $P$ directed in the $-x$-direction. |
| | A2 | For indicating $E=0$ at $Q$ (no arrow). |
| | A3 | For an arrow at $S$ directed in the $+x$-direction. |
| B | B1 | For a multistep derivation that includes $E_x=-\dfrac{dV}{dx}$. |
| | B2 | For a correct expression, $E_x=2\beta(x-x_1)$. *Scoring note: an expression with the opposite sign earns this point only if the direction at $S$ is stated correctly.* |
| | B3 | For a value of $E_x$ at $S$ of $3.0\times10^3$ V/m (or 3000 N/C), with units. |
| C | C1 | For a horizontal segment with negative $E_x$ for $0<x<2.0$ cm, at about $-3\times10^3$ V/m. |
| | C2 | For $E_x=0$ for $2.0<x<4.0$ cm. |
| | C3 | For a straight line with positive slope from $E_x=0$ at $x=4.0$ cm to about $6\times10^3$ V/m at $x=8.0$ cm. *Scoring note: earned for a line consistent with the expression in Part B even if B3 was not earned.* |
| D | D1 | For indicating $x=1.0$ cm. |
| | D2 | For a justification that uses energy conservation: the electron stops where the potential equals its starting potential (30 V), read from Figure 1. |
| | D3 | For a justification that uses the sketch: the force on the electron is opposite $\vec E$, so it speeds up where $E_x>0$, has constant speed where $E_x=0$, and slows down where $E_x<0$. |
| | | **Total: 12 points** |

**Example response for D(ii):** "The electron starts and stops at rest, so its potential energy $-eV$ must be the same at both places, so $V$ must be 30 V again; Figure 1 gives that at 1.0 cm. My $E_x$ graph shows why it gets there: $E_x$ is positive at $S$, so the force on the negative electron points left and it speeds up; it coasts where $E_x=0$; then for $x<2$ cm $E_x$ is negative, the force points right, and it slows to a stop."

##### Typical errors (none here is tied to a specific Chief Reader note)
- Drawing the field toward **higher** potential, or reading the field from the *value* of $V$ instead of its *slope*.
- Putting an arrow at $Q$: a constant potential means zero field, not zero potential.
- Losing the minus sign in $E_x=-dV/dx$, then sketching an $E_x$ graph that disagrees with Part A. Keep the sketch consistent with Part A.
- Drawing the $E_x$ graph as a copy of the shape of $V$ (a downward curve) instead of its negative slope (a rising straight line).
- In D, treating the electron like a positive charge and sending it toward $+x$; or using constant-acceleration kinematics across the whole region.

#### Answer key — u09-wp-09 (TBR, 12 points)

##### Part A
$E_x=-dV/dx$.
- **P (1 cm):** slope $+3000$ V/m so $E_x=-3000$ V/m: arrow points in the $-x$ direction.
- **Q (3 cm):** V constant: write $E=0$.
- **S (6 cm):** slope negative: arrow points in the $+x$ direction.

##### Part B
$E_x=-\dfrac{dV}{dx}$ $\Rightarrow$ $$\boxed{\mathbf{E_x=2\beta(x-x_1)}}$$
At $x=6.0$ cm: $2(7.5\times10^4)(0.020)$ $\Rightarrow$ $$\boxed{\mathbf{E_x(S)=+3.0\times10^3\ V/m}}$$
(Check: $V(6)=60-7.5\times10^4(4\times10^{-4})=30$ V, $V(8)=-60$ V.)

##### Part C

> **[Figure]** E_x versus x ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-09_key_c.png))

$-3.0\times10^3$ V/m for 0–2 cm; 0 for 2–4 cm; straight line from 0 at 4 cm to $+6.0\times10^3$ V/m at 8 cm (through $3.0\times10^3$ at 6 cm).

##### Part D
(i) $$\boxed{\mathbf{x=1.0\ cm}}$$
(ii) Energy (Fig. 1): the electron starts and stops with $K=0$, so it stops where its potential energy $-eV$ is the same as at S, i.e. where $V=V(S)=30$ V again. Moving left from S, $V$ rises to 60 V (flat 2-4 cm), then falls on the straight 2-0 cm segment; $V=30$ V at $x=1.0$ cm.
Force (Part C): at S, $E_x>0$, so $F_x=-eE_x<0$: it accelerates toward $-x$ until 4 cm, coasts where $E_x=0$ (2-4 cm), then for $x<2$ cm $E_x<0$ gives a $+x$ force that decelerates it to rest at 1.0 cm. Check: $\int_{1}^{6}E_x\,dx=-\Delta V=0$.

##### Points table (12)
| Part | Points | Criteria |
|---|---|---|
| A | 3 | P arrow toward $-x$ (1); Q marked $E=0$ (1); S arrow toward $+x$ (1) |
| B | 4 | $E_x=-dV/dx$ (1); differentiates correctly $2\beta(x-x_1)$ (1); substitutes $x-x_1=0.020$ m (1); $3.0\times10^3$ V/m, $+x$ (1) |
| C | 3 | $-3\times10^3$ on 0–2 cm (1); 0 on 2–4 cm (1); linear rise from 0 at 4 cm to $6\times10^3$ at 8 cm (1) |
| D | 2 | (i) 1.0 cm (1); (ii) electron stops where $V$ returns to 30 V (energy / $\int E\,dx=0$), referencing both graphs (1) |

#### u09-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

##### Worked solution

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

> **[Figure]** V (V) against ln(r / 1 cm): six points close to a straight falling line, intercept about 7.49 V, slope about -3.59 V; two points read off the line are marked at (0.2, 6.77) and (1.7, 1.38) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-10_graph_solution.png))

**D.** Slope from two points on the line (not data points):
$$\text{slope}=\frac{\Delta V}{\Delta(\ln r)}=\frac{1.38\ \text{V}-6.77\ \text{V}}{1.7-0.2}=-3.59\ \text{V}$$
$$E=-\frac{dV}{dr}=-\frac{dV}{d(\ln r)}\cdot\frac{d(\ln r)}{dr}=-\frac{\text{slope}}{r}=\frac{3.59\ \text{V}}{0.030\ \text{m}}\quad\Rightarrow\quad\boxed{E\approx1.2\times10^{2}\ \text{V/m}}$$
directed outward, away from the $+10.0$ V dot. (A least-squares fit gives slope $-3.59$ V and $E=120$ V/m.)

**Units check.** The slope of $V$ against the dimensionless $\ln(r/1\ \text{cm})$ is in V; dividing by $r$ in m gives V/m ✓.
**Sanity / limiting checks.** The theory gives slope $-\dfrac{10.0\ \text{V}}{\ln(b/a)}=-\dfrac{10.0}{\ln16}=-3.61$ V, very close to the fit ✓. The line reaches $V=0$ at $\ln r=7.49/3.59=2.09$, i.e. $r\approx8.0$ cm, the ring ✓. If someone plotted $V$ against $\log_{10}r$ instead, the slope would be $2.303$ times larger, and $E=|\text{slope}|/(2.303\,r)$, the same field ✓.

##### Scoring guideline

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

##### Typical errors (items tagged CR are from Chief Reader notes in the Chief Reader reports)
- Saying the ruler "calculates" the distance or the voltmeter "calculates" the field; instruments **measure**, students **calculate** (CR 2025 Q3 A).
- Axes with no units or a unit-only label, or a scale built from the data points rather than equal increments (CR 2025 Q3 C).
- Plotting $V$ against $r$ and drawing a straight line through a clearly curved trend, or trying $1/r$, which is the shape of a point charge's potential, not a line charge's.
- Reading $E$ directly as the slope of $V$ vs $\ln r$, forgetting to divide by $r$ (and to convert cm to m).
- Using two data points instead of two points on the best-fit line for the slope.
- In Experiment 1, measuring $x$ along a slanted line rather than perpendicular to the electrodes, or measuring near the ends of the electrodes, where the field is not uniform.

#### Answer key — u09-wp-10 (LAB, 10 points)

##### Part A
(i) $V$ at several positions, with the voltmeter (probe and common lead on negative electrode); $x$ from the negative electrode with the ruler.
(ii) Take many points (varying $x$) rather than one; repeat readings, and use a best-fit line; also use a sharp probe with firm even contact.

##### Part B
(i) Vertical: $V$; horizontal: $x$.
(ii) $V=Ex$ for uniform field, so $E=$ slope of the line ($\Delta V/\Delta x$).

##### Part C
(i) Vertical: $V$; horizontal: $\ln r$ (or $\log_{10}r$, equivalent). Reason: $V=-\dfrac{\lambda}{2\pi\varepsilon_0}\ln r+C$, so $E=-dV/dr=\dfrac{\lambda}{2\pi\varepsilon_0 r}=\dfrac{-\text{slope}}{r}$.

(ii)/(iii) Plotted points ($\ln(r/1\text{ cm})$, V): (0, 7.46), (0.405, 6.08), (0.693, 4.97), (1.099, 3.57), (1.386, 2.48), (1.792, 1.06).

> **[Figure]** V versus ln r ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-10_key_c.png))

Axes labelled $\ln(r/1\text{ cm})$ (0 to 2, 0.25 per division) and $V$ (V) (0 to 9). Best-fit slope $\approx-3.6$ V.

##### Part D
Slope $\approx-3.6$ V (ideal $-10/\ln16=-3.61$ V; least squares $-3.59$ V).
$$\boxed{\mathbf{E(3.0\text{ cm})=\dfrac{|{\rm slope}|}{r}=\dfrac{3.6}{0.030}\approx1.2\times10^{2}\ V/m}}$$
Acceptable range about 1.15–1.25 $\times10^2$ V/m. (If $\log_{10}$ is used: slope $-8.26$ V, $E=\dfrac{8.26}{\ln10\cdot r}$ — the same 120 V/m; forgetting the $\ln10$ factor gives 275 V/m, wrong.)

##### Points table (10)
| Part | Points | Criteria |
|---|---|---|
| A | 2 | measures $V$ and $x$ with appropriate instruments (1); reasonable uncertainty reduction (1) |
| B | 2 | $V$ vs $x$ (1); $E$ = slope (1) |
| C | 4 | $V$ vs $\ln r$ (1); labelled axes with units and linear scale (1); points plotted correctly (1); best-fit line (1) |
| D | 2 | relates slope to $E=-\text{slope}/r$ (1); value 115–125 V/m (1) |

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
