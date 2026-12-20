# AP Physics C: E&M — Complete Review, Units 8–13 (AI tutor file)

Created by **Jonathan Bardolf** ([@jonathanbardolf](https://github.com/jonathanbardolf)) · source: https://github.com/jonathanbardolf/ap-physics-c-em-review · license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free for non-commercial use with credit to Jonathan Bardolf). AP® is a trademark of the College Board, which did not produce or endorse this.

**AI use disclosure.** Built by Jonathan Bardolf with Claude (Anthropic). I steered the project throughout and supplied a corpus of my own class notes and other human-made study materials. Working from that, the official AP Course and Exam Description, and released past AP exams, Claude wrote the notes and original problems, and separate AI checker agents independently re-solved and verified every problem. I reviewed the results; errors are possible, so report any you find.

*Scope: everything: exam format, equation sheet, notes and 60 problems for Units 8–13, 12 skill drills, then (TUTOR ONLY) all solutions, keys and drill answers.*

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

## Reference: AP exam format

### AP Physics C: Electricity and Magnetism — Exam Format

Source: CED Course Framework V.1, Exam Information section (CED pp. 137–143; approximate, from footers). Text taken from the CED.

---

#### Exam Overview (CED p. 137–138)

- Total time: 3 hours (180 min).
- 42 multiple-choice questions and 4 free-response questions.
- Calculator: a four-function, scientific, or graphing calculator is allowed on both sections.

| Section | Type | Number | Weighting | Timing |
|---|---|---|---|---|
| I | Multiple-choice | 42 | 50% | 85 min |
| II | Free-response | 4 | 50% | 95 min |

---

#### Unit Weighting (Multiple-Choice Section) (CED p. 139)

| Unit | Title | MCQ weighting |
|---|---|---|
| 8 | Electric Charges, Fields, and Gauss's Law | 15–25% |
| 9 | Electric Potential | 10–20% |
| 10 | Conductors and Capacitors | 10–15% |
| 11 | Electric Circuits | 15–25% |
| 12 | Magnetic Fields and Electromagnetism | 10–20% |
| 13 | Electromagnetic Induction | 10–20% |

The CED states that the exam also assesses each unit with these weightings on the MCQ section.

---

#### Science Practice Weighting by Section (CED p. 140)

- Science Practices 2 and 3 are assessed on the multiple-choice section. Practice 1 is not assessed there.
- Science Practices 1, 2, and 3 are all assessed on the free-response section.
- Required content (LOs and EKs) can be assessed with any skill.

| Skill | Description | Approx. MCQ | Approx. FR |
|---|---|---|---|
| 1.A | Create diagrams, tables, charts, or schematics to represent physical situations. | N/A | — |
| 1.B | Create quantitative graphs with appropriate scales and units, including plotting data. | N/A | 20–35% |
| 1.C | Create qualitative sketches of graphs that represent features of a model or the behavior of a physical system. | N/A | — |
| 2.A | Derive a symbolic expression from known quantities by selecting and following a logical mathematical pathway. | 25–30% | 40–45% for Practice 2 as a whole (CED p. 140 gives one FRQ figure spanning 2.A–2.D) |
| 2.B | Calculate or estimate an unknown quantity with units from known quantities, by selecting and following a logical computational pathway. | 20–25% | — |
| 2.C | Compare physical quantities between two or more scenarios or at different times and locations in a single scenario. | 10–15% | — |
| 2.D | Predict new values or factors of change of physical quantities using functional dependence between variables. | 10–15% | — |
| 3.A | Create experimental procedures that are appropriate for a given scientific question. | N/A | — |
| 3.B | Apply an appropriate law, definition, theoretical relationship, or model to make a claim. | 15–25% | 30–35% |
| 3.C | Justify or support a claim using evidence from experimental data, physical representations, or physical principles or laws. | 5–10% | — |

Note: the extracted layout table places the FR figures "20–35%", "40–45%", and "30–35%" without clear row labels. Read them as Practice-level FR subtotals only after checking the printed table on CED p. 140.

---

#### Free-Response Questions (CED pp. 141–142)

The FR section has four question types, in this order:

| # | Question type | Abbrev. | Points | Suggested time | Science practices |
|---|---|---|---|---|---|
| 1 | Mathematical Routines | MR | 10 | 20–25 min | 1.A, 1.C, 2.A, 2.B, 3.B, 3.C |
| 2 | Translation Between Representations | TBR | 12 | 25–30 min | 1.A, 1.C, 2.A, 2.D, 3.B, 3.C |
| 3 | Experimental Design and Analysis | LAB | 10 | 25–30 min | 1.B, 2.B, 2.D, 3.A |
| 4 | Qualitative/Quantitative Translation | QQT | 8 | 15–20 min | 2.A, 2.D, 3.B, 3.C |

Total FR points listed: 40.

##### What each type asks

- **Mathematical Routines (MR, 10 pts):** Analyze a scenario with mathematics and make predictions. Students create and use representations that describe the scenario, either to guide the math (e.g., a free-body diagram) or as applicable to the scenario (e.g., a velocity-versus-time sketch).
- **Translation Between Representations (TBR, 12 pts):** Connect different representations of one scenario. Students create a visual representation, derive relevant equations, and draw graphs relating quantities. They then do one of the following: justify why two answers agree or do not; use representations or math to predict a different situation and justify it; or predict how representations change when scenario properties change and justify that with consistent reasoning.
- **Experimental Design and Analysis (LAB, 10 pts):** Two parts. In Design, students develop a scientifically sound procedure that varies one parameter and measures its effect on one characteristic, using equipment obtainable in a typical high-school lab. They describe how the data would be analyzed (graphical or comparative). In Analysis, students are given data for a similar but not identical question, plot a graph, and use its slope or intercepts (or its shape) to answer the question.
- **Qualitative/Quantitative Translation (QQT, 8 pts):** Connect the nature of a scenario, the governing physical laws, and the mathematical representation. Students make and justify a claim, and derive an equation related to the scenario. They then do one of the following: justify why earlier answers agree or do not; predict another situation and justify it; or predict how representations change when scenario properties change and justify that. The CED notes that points are earned for the explanation and conclusions, not for drawing a diagram.

---

#### Task Verbs (CED p. 143)

The CED defines these task verbs for free-response questions:

| Verb | Meaning (CED) |
|---|---|
| Calculate | Perform mathematical steps to arrive at a final answer, including algebraic expressions, properly substituted numbers, and correct labeling of units and significant figures. |
| Compare | Provide a description or explanation of similarities and/or differences. |
| Derive | Starting with a fundamental law or relationship, perform a series of mathematical steps to arrive at a final answer. |
| Describe | Provide the relevant characteristics of a specified topic. |
| Determine | Make a decision or arrive at a conclusion after reasoning, observation, or applying mathematical routines (calculations). |
| Draw | Create a diagram or schematic that illustrates relationships, depicts physical objects, or demonstrates consistency between different types of representation. Labels may or may not be required. |
| Estimate | Roughly calculate numerical quantities, values (greater than, equal to, less than), or signs (negative, positive) of quantities based on experimental evidence or provided data. Showing steps is not required. |
| Indicate | Provide information about a specified topic, without elaboration or explanation. |
| Justify | Provide qualitative reasoning beyond mathematical derivations or expressions to support, qualify, or defend a claim. |
| Label | Provide labels indicating unit, scale, and/or components in a diagram, graph, model, or representation. |
| Plot | Draw data points in a graph using a given scale or indicating the scale and units, demonstrating consistency between different types of representations. |
| Rank | Arrange quantities in relation to each other, typically by size or magnitude. |
| Sketch | Create a graph, representation, or model that illustrates relationships or phenomena, demonstrating consistency between different types of representations. Labels may or may not be required. |
| Verify | Confirm that the conditions of a scientific definition, law, theorem, or test are met to explain why it applies in a given situation. Also, use empirical data, observations, tests, or experiments to prove, confirm, and/or justify a hypothesis. |

---

#### Notes

- Equations: the CED says not all framework equations appear on the exam's equation sheet. The full list of equations available to students is the "AP Physics C: Electricity and Magnetism Table of Information: Equations" in the CED appendix (CED appendix; not extracted here).
- Vocabulary: the exam does not directly assess physics vocabulary (CED appendix; approximate page ~172).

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

---

## Part 1 — Notes and problems

### Unit 8 — Electric Charges, Fields, and Gauss's Law

#### Unit 8 notes

##### Unit 8: Electric Charges, Fields, and Gauss's Law (concepts)

Quick reference. Full derivations: the derivations section. Traps: the common mistakes section.

###### 8.1 Electric Charge and Electric Force
**Focus question:** How hard, and which way, do two charges push or pull on each other?
- Charge is a signed scalar, quantized in units of $e=1.60\times10^{-19}$ C (electron $-e$, proton $+e$).
- Coulomb: $|\vec F_E|=k\dfrac{|q_1q_2|}{r^2}$, along the line joining them; like repel, unlike attract. Get the direction from the signs, not from the formula.
- Several charges: add force **vectors** (components). Exam limit: ≤4 charges unless highly symmetric.
- Gravity is always attractive and far weaker charge-for-mass; it wins at large scales only because big objects are nearly neutral.
- Permittivity $\varepsilon$ measures how easily a material polarizes; vacuum has $\varepsilon_0$.

**Example A: $+q$ at the origin, $+q$ at $x=d$, $-q$ at $x=2d$; net force on the middle charge.** Both neighbours push/pull it toward $+x$ (left one repels, right one attracts), so the magnitudes add.
$$F=\frac{kq^2}{d^2}+\frac{kq^2}{d^2}\quad\Rightarrow\quad \boxed{\vec F=\dfrac{2kq^2}{d^2}\,\hat x}$$

###### 8.2 Conservation of Electric Charge and the Process of Charging
**Focus question:** How can an object's charge change, and what stays fixed?
- Net charge of a system changes only by transfer across its boundary (usually electrons). Friction and contact transfer charge.
- Induction/polarization rearranges charge *without* changing the net charge; it happens in neutral objects too. Why a neutral object is attracted: the induced opposite charge sits closer than the like charge, so attraction beats repulsion.
- Grounding connects an object to a huge neutral reservoir (Earth); charge flows until the object is at Earth's potential, which does **not** mean it ends neutral (details in Unit 10).

**Example A: Charged rod near a neutral conducting sphere, sphere briefly grounded, ground removed, then rod removed.** Ground supplies charge opposite to the rod's while the rod holds it there; once isolated, that charge is trapped.
$$\boxed{\text{sphere ends with charge opposite in sign to the rod}}$$

###### 8.3 Electric Fields
**Focus question:** What does a charge do to the space around it?
- Definition: $\vec E=\vec F/q$ for a small positive test charge; units N/C (= V/m). Then $\vec F=q\vec E$ for any charge.
- Point charge: $E=\dfrac{k|q|}{r^2}$, away from $+$, toward $-$. Net field is a vector sum.
- Field lines: start on $+$, end on $-$, never cross; denser lines = stronger field.
- Conductor in equilibrium: $E=0$ inside, excess charge on the surface, $\vec E\perp$ surface just outside. Why: any interior field would push free charges until it is cancelled.
- Insulator: charge stays where placed (inside and on the surface), so the interior field can be nonzero.
- Outside any spherically symmetric charge, $E$ is the point-charge field of the total $Q$ at the centre.

**Example A: Electron released from rest in uniform $E$ between plates, distance $d$.** Constant force, so constant acceleration, opposite to $\vec E$ because $q<0$.
$$a=\frac{eE}{m_e},\qquad v^2=2ad\quad\Rightarrow\quad\boxed{v=\sqrt{\dfrac{2eEd}{m_e}}}$$

###### 8.4 Electric Fields of Charge Distributions
**Focus question:** How do you get $\vec E$ from a continuous object?
- Chop into $dq$ ($\lambda\,dx$, $\sigma\,dA$, $\rho\,dV$), each a point charge: $\vec E=k\displaystyle\int\frac{dq}{r^2}\hat r$. This is a **vector** integral.
- Use symmetry first: decide which components cancel, then integrate only the surviving one (e.g. multiply by $\cos\theta$).
- In scope for calculus (CED boundary): infinite wire/cylinder off axis; thin ring on its axis; semicircular arc (or part) at its centre; finite rod at a collinear point or on its perpendicular bisector. A disk on its axis is **not** on the list.
- Always check limits: far away it must look like $kQ/r^2$.

**Example A: Ring, radius $R$, charge $Q$, point on axis at $x$.** Every $dq$ is the same distance $\sqrt{x^2+R^2}$; perpendicular parts cancel by symmetry, axial parts carry $\cos\theta=x/\sqrt{x^2+R^2}$.
$$E_x=\int\frac{k\,dq}{x^2+R^2}\cdot\frac{x}{\sqrt{x^2+R^2}}\quad\Rightarrow\quad\boxed{E_x=\dfrac{kQx}{(x^2+R^2)^{3/2}}}$$
**Example B: Rod, length $L$, charge $Q$, point on its line at distance $d$ past one end.** No components cancel (all $dq$ push the same way), so integrate the magnitude: $E=\int_d^{d+L}\frac{k\lambda\,ds}{s^2}$.
$$\boxed{E=\dfrac{kQ}{d(d+L)}}\qquad(\to kQ/d^2\text{ for }d\gg L)$$

###### 8.5 Electric Flux
**Focus question:** How much field "passes through" a surface?
- Uniform $\vec E$, flat area: $\Phi_E=\vec E\cdot\vec A=EA\cos\theta$, $\theta$ measured from the area **normal**. Units N·m²/C.
- General: $\Phi_E=\int\vec E\cdot d\vec A$. On a closed surface $d\vec A$ points **outward**: field leaving is $+$, entering is $-$.
- Field parallel to a surface gives zero flux through it.

**Example A: Uniform $E$ along $+x$; closed cube of side $s$.** In through one face, out through the opposite one, zero through the four side faces.
$$\Phi=-Es^2+Es^2+0\quad\Rightarrow\quad\boxed{\Phi_{\text{net}}=0}\quad(\text{no charge inside})$$

###### 8.6 Gauss's Law
**Focus question:** When does symmetry let you find $E$ without integrating over the source?
- $\displaystyle\oint\vec E\cdot d\vec A=\frac{q_{\text{enc}}}{\varepsilon_0}$ for **any** closed surface; it is Maxwell's first equation. Total flux does not depend on the surface's size or shape, only on $q_{\text{enc}}$.
- It *solves* for $E$ only with spherical, cylindrical or planar symmetry (CED boundary): pick a surface where $E$ is constant and $\perp$ (or $\parallel$) to each piece, so $\oint\to E\cdot(\text{area})$.
- Sphere $\to$ concentric sphere ($4\pi r^2$); line/cylinder $\to$ coaxial cylinder (curved side $2\pi rL$ only, caps 0); plane $\to$ pillbox through the sheet.
- Non-uniform $\rho$: $q_{\text{enc}}=\int\rho\,dV$, with $dV=4\pi r^2dr$ (sphere) or $2\pi rL\,dr$ (cylinder).
- Sheet of charge alone: $\sigma/2\varepsilon_0$ (flux leaves both faces). Just outside a conductor: $\sigma/\varepsilon_0$ (no field inside the metal).

**Example A: Solid sphere, radius $R$, $\rho=Ar$; field inside.** Spherical symmetry, so a concentric Gaussian sphere of radius $r<R$ has constant radial $E$.
$$q_{\text{enc}}=\int_0^r As\,4\pi s^2ds=\pi Ar^4,\quad E\,4\pi r^2=\frac{\pi Ar^4}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\dfrac{Ar^2}{4\varepsilon_0}}$$
**Example B: Long uniform cylinder, radius $R$, density $\rho$; field inside.** Coaxial Gaussian cylinder, radius $r$, length $L$; only the curved side carries flux.
$$E\,(2\pi rL)=\frac{\rho\,\pi r^2L}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\dfrac{\rho r}{2\varepsilon_0}}\qquad(\text{grows like }r\text{, not }r^2)$$

> **[Figure]** E(r) by region: uniform sphere rises like r then falls like 1/r^2; rho=Ar sphere rises like r^2; uniform cylinder rises like r then falls like 1/r; conducting sphere is zero inside then jumps to kQ/R^2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-08/figures/u08-notes_E-vs-r.png))

##### Unit 8 derivations (exam-expected only)

Scope: CED 8.4 boundary (rod, ring, arc, infinite line) and 8.6 boundary (sphere, cylinder, plane). Disk on axis is out of scope. All results checked with SymPy. $k=1/4\pi\varepsilon_0$.

> **[Figure]** Setup: rod with dq at x and point P on the bisector at height y; ring of radius R with point P on its axis at distance x, showing dE and the surviving component ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-08/figures/u08-deriv-rod-ring_setup.png))

---
###### u08-deriv-rod-bisector: finite rod on its perpendicular bisector, and the infinite line
Rod length $L$, uniform $\lambda=Q/L$ along $x\in[-L/2,L/2]$; point P at height $y$ on the bisector.
1. $dq=\lambda\,dx$, distance $r=\sqrt{x^2+y^2}$.
2. Symmetry: $x$-components from $\pm x$ cancel; keep $dE_y=\dfrac{k\lambda\,dx}{r^2}\cdot\dfrac{y}{r}$.
3. $E_y=k\lambda y\displaystyle\int_{-L/2}^{L/2}\frac{dx}{(x^2+y^2)^{3/2}}=k\lambda y\left[\frac{x}{y^2\sqrt{x^2+y^2}}\right]_{-L/2}^{L/2}$
$$\boxed{E=\frac{2k\lambda L}{y\sqrt{L^2+4y^2}}=\frac{kQ}{y\sqrt{y^2+L^2/4}}}$$
- Units: $kQ/(\text{m}\cdot\text{m})$ = N/C. ✓
- Limit $y\gg L$: $E\to kQ/y^2$ (point charge). ✓
- Limit $L\to\infty$: $\boxed{E=\dfrac{2k\lambda}{y}=\dfrac{\lambda}{2\pi\varepsilon_0 y}}$, the infinite line (matches Gauss below). ✓

###### u08-deriv-rod-collinear: finite rod, point on its own line
Rod from $s=d$ to $s=d+L$ measured from P. All $dq$ push along the same line, so no cancellation.
$$E=\int_d^{d+L}\frac{k\lambda\,ds}{s^2}=k\lambda\left(\frac1d-\frac1{d+L}\right)\quad\Rightarrow\quad\boxed{E=\frac{kQ}{d(d+L)}}$$
- Units N/C ✓. Limit $d\gg L$: $kQ/d^2$ ✓. Note it is **not** $kQ/(d+L/2)^2$.

###### u08-deriv-ring-axis: thin ring on its axis
Ring radius $R$, charge $Q$; P on axis at distance $x$ from centre.
1. Every $dq$ is at $r=\sqrt{x^2+R^2}$; perpendicular components cancel around the ring.
2. $dE_x=\dfrac{k\,dq}{r^2}\cos\theta$, $\cos\theta=x/r$; $x$ and $r$ are constant over the ring, so $\int dq=Q$.
$$\boxed{E_x=\frac{kQx}{(x^2+R^2)^{3/2}}}$$
- Limits: $x=0\Rightarrow E=0$ (symmetry) ✓; $x\gg R\Rightarrow kQ/x^2$ ✓. Maximum at $x=R/\sqrt2$.

###### u08-deriv-arc-center: arc at its centre of curvature
Arc radius $R$, uniform $\lambda$, subtending angle $\phi$ symmetric about the $x$-axis.
1. $dq=\lambda R\,d\theta$, all at distance $R$.
2. Off-axis components cancel; keep $dE_x=\dfrac{k\lambda R\,d\theta}{R^2}\cos\theta$.
$$E=\frac{k\lambda}{R}\int_{-\phi/2}^{\phi/2}\cos\theta\,d\theta=\frac{2k\lambda}{R}\sin\frac{\phi}{2}$$
Semicircle ($\phi=\pi$): $\boxed{E=\dfrac{2k\lambda}{R}=\dfrac{2kQ}{\pi R^2}}$, pointing away from the arc's midpoint (for $Q>0$).
- Units: $k\lambda/R$ = N·m²/C² · C/m / m = N/C ✓. Limit: full circle $\phi=2\pi\Rightarrow E=0$ ✓.

---
###### Gauss's-law recipe (what a reader rewards)

> **[Figure]** Gaussian surfaces: concentric sphere radius r, coaxial cylinder radius r and length L with zero-flux caps, pillbox of face area A through a sheet ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-08/figures/u08-deriv-gauss_surfaces.png))

1. State the symmetry and name the surface. 2. Say where $\vec E\parallel d\vec A$ (flux $=EA$) and where $\vec E\perp d\vec A$ (flux 0). 3. Find $q_{\text{enc}}$ (integrate if $\rho$ varies). 4. Solve. 5. Units + a limit.

###### u08-deriv-gauss-sphere: sphere, radius $R$ (uniform, $\rho(r)$, thick shell)
Surface: concentric sphere radius $r$; $E$ radial and constant on it, so $\oint\vec E\cdot d\vec A=E\,4\pi r^2$.
- **Uniform $\rho$, $r<R$:** $q_{\text{enc}}=\rho\frac43\pi r^3=Q\frac{r^3}{R^3}$ $\Rightarrow\ \boxed{E=\dfrac{\rho r}{3\varepsilon_0}=\dfrac{kQr}{R^3}}$. $r\ge R$: $\boxed{E=kQ/r^2}$.
- **Non-uniform $\rho=Ar$, $r<R$:** $q_{\text{enc}}=\int_0^r As\cdot4\pi s^2\,ds=\pi Ar^4$ $\Rightarrow\ \boxed{E=\dfrac{Ar^2}{4\varepsilon_0}}$; outside, $Q=\pi AR^4$ and $E=kQ/r^2$.
- **Thick shell $a<r<b$, uniform $\rho$:** $q_{\text{enc}}=\rho\frac43\pi(r^3-a^3)$ $\Rightarrow\ \boxed{E=\dfrac{\rho(r^3-a^3)}{3\varepsilon_0r^2}}$; $E=0$ for $r<a$ (no charge enclosed).
- Units: $\rho r/\varepsilon_0$ = (C/m³)(m)/(C²/N·m²) = N/C ✓ ($A$ has units C/m⁴).
- Limits: $\rho=Ar$ inside and outside agree at $r=R$ ($AR^2/4\varepsilon_0$) ✓; thick shell with $a\to0$ gives the solid result ✓.

###### u08-deriv-gauss-cylinder: long cylinder, radius $R$ (uniform, $\rho(r)$, thick shell, line)
Surface: coaxial cylinder radius $r$, length $L$. $E$ radial: flux $E\,2\pi rL$ through the curved side, **0** through the caps.
- **Line charge $\lambda$ (or any $r>R$, $\lambda$ = charge per length):** $E\,2\pi rL=\lambda L/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\lambda}{2\pi\varepsilon_0 r}=\dfrac{2k\lambda}{r}}$.
- **Uniform $\rho$, $r<R$:** $q_{\text{enc}}=\rho\pi r^2L$ (fraction $r^2/R^2$, not $r^3/R^3$) $\Rightarrow\ \boxed{E=\dfrac{\rho r}{2\varepsilon_0}}$.
- **Non-uniform $\rho=Ar$, $r<R$:** $q_{\text{enc}}=\int_0^r As\cdot2\pi sL\,ds=\frac23\pi ALr^3\Rightarrow\boxed{E=\dfrac{Ar^2}{3\varepsilon_0}}$.
- **Thick shell $a<r<b$, uniform $\rho$:** $q_{\text{enc}}=\rho\pi(r^2-a^2)L\Rightarrow\boxed{E=\dfrac{\rho(r^2-a^2)}{2\varepsilon_0 r}}$.
- Units N/C ✓ ($L$ cancels, as it must for an infinite cylinder).
- Limit: uniform case at $r=R$ gives $\rho R/2\varepsilon_0=\lambda/(2\pi\varepsilon_0R)$ with $\lambda=\rho\pi R^2$, matching the outside field ✓.

###### u08-deriv-gauss-plane: infinite sheet and slab
Surface: pillbox (cylinder) of face area $A$ straddling the plane, faces parallel to it. $E\perp$ the plane, so flux $EA$ through each face, 0 through the side.
- **Thin non-conducting sheet $\sigma$:** both faces carry flux: $2EA=\sigma A/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\sigma}{2\varepsilon_0}}$, independent of distance.
- **Slab thickness $2h$, uniform $\rho$** (pillbox faces at $\pm x$): $2EA=\rho(2x)A/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\rho x}{\varepsilon_0}}\ (|x|<h)$; outside $E=\rho h/\varepsilon_0$.
- **Slab with $\rho=B|x|$:** $q_{\text{enc}}=2\int_0^xBs\,A\,ds=BAx^2\Rightarrow\boxed{E=\dfrac{Bx^2}{2\varepsilon_0}}$.
- Units: $\sigma/\varepsilon_0$ = (C/m²)/(C²/N·m²) = N/C ✓.
- Limit: slab outside field $\rho h/\varepsilon_0=\sigma_{\text{eff}}/2\varepsilon_0$ with $\sigma_{\text{eff}}=2h\rho$ (a thin slab looks like a sheet) ✓.

###### u08-deriv-conductor-surface: just outside a conductor
Pillbox with one face just outside the metal (area $A$), one face inside the metal.
1. Inside the conductor $E=0$ (electrostatic equilibrium) → no flux through the inner face.
2. Just outside, $\vec E\perp$ surface (else charges would slide) → no flux through the side.
3. $EA=\sigma A/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\sigma}{\varepsilon_0}}$.
- Why twice the sheet value: all the flux leaves through **one** face. (A conductor plate's charge splits $\sigma/2$ per face if you quote "total" $\sigma$; always use the density on the face you are next to.)
- Check: conducting sphere radius $R$, $\sigma=Q/4\pi R^2$ gives $\sigma/\varepsilon_0=kQ/R^2$, the point-charge value at the surface ✓.

##### Unit 8 formula sheet

"Sheet?" = printed on the official reference sheet (the equation sheet notes section). Anything marked **no**: memorize or re-derive (see the derivations section).

| Formula | Sheet? | Use when | Don't use when |
|---|---|---|---|
| $\lvert\vec F_E\rvert=k\dfrac{\lvert q_1q_2\rvert}{r^2}$ | yes | two point charges, or outside spherical charges | extended objects (integrate); direction comes from signs |
| $\vec E=\vec F_E/q$, so $\vec F=q\vec E$ | yes | converting field ↔ force on any charge | — ($q$ is the charge feeling the field, not the source) |
| $E=\dfrac{k\lvert q\rvert}{r^2}$ | no | point charge, or outside a spherical distribution | inside a charged sphere, near lines/sheets |
| $\vec E=k\displaystyle\int\frac{dq}{r^2}\hat r$ | yes | rod, ring, arc (CED list) | as a scalar integral when components cancel |
| $dq=\lambda\,dx=\sigma\,dA=\rho\,dV$ | no | setting up any integral or $q_{\text{enc}}$ | — check units: C/m, C/m², C/m³ |
| $\Phi_E=\vec E\cdot\vec A=EA\cos\theta$ | no (sheet has $\Phi_E=\oint\vec E\cdot d\vec A$) | uniform $E$ through a flat area; $\theta$ from the normal | non-uniform $E$ or curved surface (integrate) |
| $\Phi_E=\displaystyle\int\vec E\cdot d\vec A$ | yes | flux through any surface | — |
| $\displaystyle\oint\vec E\cdot d\vec A=\frac{q_{\text{enc}}}{\varepsilon_0}$ | yes | flux through any **closed** surface; solving for $E$ with sphere/cylinder/plane symmetry | low symmetry (true but useless for $E$); open surfaces |
| $Q=\displaystyle\int\rho\,dV$, $dV=4\pi r^2dr$ or $2\pi rL\,dr$ | yes ($\int\rho\,dV$ only) | non-uniform $\rho(r)$ | uniform $\rho$ (just $\rho\times$volume) |
| Sphere, $r\ge R$: $E=\dfrac{kQ}{r^2}$; uniform, $r<R$: $E=\dfrac{kQr}{R^3}$ | no | spherical symmetry | non-uniform $\rho$ inside (redo $q_{\text{enc}}$) |
| Line / outside cylinder: $E=\dfrac{\lambda}{2\pi\varepsilon_0r}=\dfrac{2k\lambda}{r}$ | no | infinite line or long cylinder, $r>R$ | finite rods (use bisector formula), points near the ends |
| Uniform cylinder inside: $E=\dfrac{\rho r}{2\varepsilon_0}$ | no | $r<R$, uniform $\rho$ | — ($q_{\text{enc}}\propto r^2$, not $r^3$) |
| Non-conducting sheet: $E=\dfrac{\sigma}{2\varepsilon_0}$ | no | isolated sheet of charge, any distance | next to a conductor surface |
| Conductor surface: $E=\dfrac{\sigma}{\varepsilon_0}$ | no | just outside a conductor ($\sigma$ on that face) | an isolated insulating sheet |
| Ring axis: $E=\dfrac{kQx}{(x^2+R^2)^{3/2}}$ | no | on the axis only | off axis |
| Rod bisector: $E=\dfrac{kQ}{y\sqrt{y^2+L^2/4}}$; collinear: $E=\dfrac{kQ}{d(d+L)}$ | no | finite uniform rod, those two locations | other points (not in scope) |
| Semicircle at centre: $E=\dfrac{2k\lambda}{R}$ | no | uniform semicircular arc | quarter arcs etc.: redo the $\cos\theta$ integral |

Constants (on sheet): $k=9.0\times10^9$ N·m²/C², $\varepsilon_0=8.85\times10^{-12}$ C²/(N·m²), $e=1.60\times10^{-19}$ C.
Integrals **not** on the sheet: $\int\frac{dx}{(x^2+a^2)^{3/2}}=\frac{x}{a^2\sqrt{x^2+a^2}}$, $\int\frac{x\,dx}{(x^2+a^2)^{3/2}}=-\frac{1}{\sqrt{x^2+a^2}}$.

##### Unit 8 common mistakes (wrong → right)

###### Gauss's law: enclosed charge
1. **Cylinder fraction.** Uniform cylinder, $r<R$: ✗ $q_{\text{enc}}=Q\,r^3/R^3$ → ✓ $q_{\text{enc}}=Q\,r^2/R^2$ (volume $\pi r^2L$ grows like $r^2$; $r^3/R^3$ is for spheres only).
2. **Density in place of charge.** ✗ $E\,4\pi r^2=\rho/\varepsilon_0$ → ✓ $E\,4\pi r^2=q_{\text{enc}}/\varepsilon_0$ with $q_{\text{enc}}=\rho\cdot\frac43\pi r^3$. Units check: $\rho/\varepsilon_0$ has units N/(C·m), not N·m²/C.
3. **Non-uniform sphere.** $\rho=Ar$: ✗ $q_{\text{enc}}=Ar\cdot\frac43\pi r^3$ → ✓ $q_{\text{enc}}=\int_0^rAs\,4\pi s^2\,ds=\pi Ar^4$. You can't multiply by volume when $\rho$ varies (CR 2019 Set 2 Q2).
4. **Non-uniform cylinder.** $\rho=Ar$: ✗ $dV=4\pi r^2dr$ or $dV=\pi r^2L$ → ✓ $dV=2\pi rL\,dr$, so $q_{\text{enc}}=\frac23\pi ALr^3$.
5. **Charge at the wrong radius.** Charge on a thin shell at $R_1$: ✗ "charge fills out to $r$" → ✓ $q_{\text{enc}}=\sigma_1\,2\pi R_1L$ for every $r>R_1$ (CR 2025 Q1).
6. **Thick shell.** $a<r<b$: ✗ $q_{\text{enc}}=\rho\frac43\pi r^3$ → ✓ $\rho\frac43\pi(r^3-a^3)$; the hollow core has no charge.
7. **Mixing $\lambda,\sigma,\rho$.** ✗ $q_{\text{enc}}=\sigma L$ → ✓ match the density to its dimension: $\lambda L$, $\sigma A$, $\rho V$ (CR 2025 Q1).

###### Gauss's law: the surface
8. **Cylinder area.** ✗ flux $=E(2\pi rL+2\pi r^2)$ or $E\pi r^2$ → ✓ $E\,2\pi rL$; caps carry zero flux because $\vec E\parallel$ the caps (CR 2025 Q1).
9. **Using a fixed radius.** ✗ $E\,2\pi R_1L$ → ✓ the Gaussian radius is the variable $r$ where you want $E$ (CR 2025 Q1).
10. **Surface vs volume.** ✗ "Gaussian volume $\frac43\pi r^3$" in the flux → ✓ flux uses the *area* $4\pi r^2$; volume only enters $q_{\text{enc}}$.
11. **No symmetry argument.** ✗ $EA=q/\varepsilon_0$ with no justification → ✓ state why $E$ is constant and $\perp$ the surface (readers award this; CR 2019 Set 1 Q1).
11a. ✗ Gaussian surface must enclose the *whole* line charge → ✓ a coaxial cylinder shorter than the (long) line works; only its curved side carries flux (CR 2019 Set 1 Q1).
11b. ✗ Gauss's law for a *finite* cylinder's field → ✓ true but useless there: $E$ is not constant on any simple surface (CR 2019 Set 1 Q1).

###### Sheets and conductors
12. ✗ Isolated charged sheet: $E=\sigma/\varepsilon_0$ → ✓ $\sigma/2\varepsilon_0$ (flux exits both faces).
13. ✗ Just outside a conductor: $E=\sigma/2\varepsilon_0$ → ✓ $\sigma/\varepsilon_0$ (no field inside the metal, so all flux exits one face).
14. ✗ Sheet field falls off with distance → ✓ infinite sheet: same $E$ at every distance.
15. ✗ Field inside a charged *insulating* sphere is zero → ✓ only conductors have $E=0$ inside; an insulator has $E\propto r$ (uniform).

###### Flux
16. ✗ Flux $=E\times$ area of a weird closed surface → ✓ $\Phi=q_{\text{enc}}/\varepsilon_0$ for any closed surface (CR 2024 Q1a).
17. ✗ $\Phi=EA\sin\theta$ with $\theta$ from the surface → ✓ $EA\cos\theta$ with $\theta$ from the **normal**.
18. ✗ Flux units N/C or none; nC left unconverted → ✓ N·m²/C, and $1$ nC $=10^{-9}$ C (CR 2024 Q1a, Set 2 Q1a).
19. ✗ Charge outside the surface changes the net flux → ✓ it changes $\vec E$ on the surface but not $\oint\vec E\cdot d\vec A$.

###### Field by integration
20. ✗ $E=k\int dq/r^2$ as a scalar for a ring → ✓ keep only the axial part: multiply by $\cos\theta=x/r$ first. Scalar integration gives $kQ/(x^2+R^2)$, wrong.
21. ✗ Rod on its axis: $E=kQ/(d+L/2)^2$ (charge at the midpoint) → ✓ $kQ/[d(d+L)]$; you must integrate $r$ over the rod (CR 2024 Q1, potential version).
22. ✗ Pulling $r$ out of the integral when it varies → ✓ write $r$ in terms of the integration variable ($r=\sqrt{x^2+y^2}$) before integrating.
23. ✗ Infinite-line result for a short rod → ✓ $2k\lambda/r$ needs $r\ll L$ and a point far from the ends.
24. ✗ Working backward from a given answer → ✓ start from $\vec E=k\int dq\,\hat r/r^2$ or Gauss's law; readers give no credit to reverse-engineering (CR 2023 Q1, 2024 Q1).

###### Forces and fields
25. ✗ Adding Coulomb magnitudes from different directions → ✓ add components.
26. ✗ Force on a negative charge along $\vec E$ → ✓ opposite to $\vec E$.
27. ✗ Neutral conductor feels no force from a charge → ✓ it polarizes and is attracted (induced opposite charge is closer). Polarized spheres: the like excess charges sit *farther* apart than the centres, so the force is weaker than $kq_1q_2/d^2$ (CR 2021 Q2).
28. ✗ Grounding makes the object neutral → ✓ grounding fixes $V$, and the object can keep a nonzero (induced) charge.
29. ✗ Field-vs-$r$ sketch with the wrong shape between regions → ✓ $\propto r$ (uniform solid), $\propto1/r$ (outside cylinder), $\propto1/r^2$ (outside sphere), $0$ where $q_{\text{enc}}=0$; mark jumps at charged surfaces (CR 2025 Q1).

#### Unit 8 problems (in increasing difficulty)

| ID | Tier | Title | CED topics | Skills | Min |
|---|---|---|---|---|---|
| u08-wp-01 | 1 | Two point charges: field, force, null point | 8.1, 8.3 | coulomb-superposition, qualitative-justification | 12 |
| u08-wp-02 | 1 | Flux through flat and closed surfaces | 8.5, 8.6 | flux, gauss-law-setup, qualitative-justification | 12 |
| u08-wp-03 | 2 | Quarter-circle arc versus its chord | 8.3, 8.4 | field-by-integration, coulomb-superposition, qualitative-justification, limiting-case-check | 18 |
| u08-wp-04 | 2 | Sphere inside a thick oppositely charged shell | 8.3, 8.6 | gauss-law-setup, field-by-region-sketch, flux, qualitative-justification | 20 |
| u08-wp-05 | 2 | A charged sheet and a parallel line charge | 8.3, 8.6 | gauss-law-setup, coulomb-superposition, qualitative-justification | 18 |
| u08-wp-06 | 3 | Sphere with $\rho=\rho_0(1-r/R)$ | 8.3, 8.6 | q-enclosed-nonuniform, gauss-law-setup, field-by-region-sketch, qualitative-justification, limiting-case-check | 25 |
| u08-wp-07 | 3 | Cylinder with $\rho\propto1/r$ inside a neutralizing shell | 8.3, 8.6 | q-enclosed-nonuniform, gauss-law-setup, field-by-region-sketch, qualitative-justification | 25 |
| u08-wp-08 | 4 (MR, 10 pts) | Nonuniform slab and a charged sheet | 8.3, 8.5, 8.6 | gauss-law-setup, q-enclosed-nonuniform, field-by-region-sketch, coulomb-superposition | 22 |
| u08-wp-09 | 4 (TBR, 12 pts) | Two coaxial charged rings | 8.3, 8.4 | field-by-integration, coulomb-superposition, graph-translation, field-by-region-sketch, qualitative-justification | 28 |
| u08-wp-10 | 4 (LAB, 10 pts) | Coulomb's law on a digital balance | 8.1, 8.3 | experimental-design, linearization-graph, coulomb-superposition | 25 |

##### u08-wp-01 — Two point charges: field, force, and the null point

Tier 1 · CED 8.1, 8.3 · coulomb-superposition, qualitative-justification · ~12 min

A point charge $q_1=+4.0\ \mu\text{C}$ is fixed at the origin and a point charge $q_2=-1.0\ \mu\text{C}$ is fixed on the $x$-axis at $x=0.30$ m. Point $P$ is on the $y$-axis at $y=0.40$ m. Use $k=8.99\times10^{9}\ \text{N·m}^2/\text{C}^2$.

> **[Figure]** Charge q1 = +4.0 microcoulombs at the origin, q2 = -1.0 microcoulombs at x = 0.30 m, point P at y = 0.40 m on the y-axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-01_setup.png))

**(a)** Calculate the $x$- and $y$-components of the net electric field at $P$, and its magnitude and direction (angle from the $+x$-axis).

**(b)** A small object with charge $-2.0$ nC is placed at $P$. Calculate the magnitude of the electric force on it and describe its direction relative to the net field.

**(c)** There is exactly one location on the $x$-axis (other than at infinity) where the net electric field is zero.
  - (i) Indicate which region contains it: $x<0$, $0<x<0.30$ m, or $x>0.30$ m. Justify your answer without calculation.
  - (ii) Calculate its position.

##### u08-wp-02 — Flux through flat and closed surfaces

Tier 1 · CED 8.5, 8.6 · flux, gauss-law-setup, qualitative-justification · ~12 min

Use $\varepsilon_0=8.85\times10^{-12}\ \text{C}^2/(\text{N·m}^2)$.

**(a)** A flat rectangle, $0.30$ m by $0.20$ m, is in a uniform electric field of magnitude $4.0\times10^{3}$ N/C. The **plane of the rectangle** makes an angle of $30^\circ$ with the field direction, as shown edge-on in Figure 1. Calculate the magnitude of the electric flux through the rectangle.

**(b)** The rectangle from part (a) is one face of a closed surface that contains no charge; the field is the same uniform field. Determine the total flux through all the *other* faces of the closed surface (take the rectangle's outward normal to make an acute angle with $\vec E$). Justify your answer.

**(c)** A point charge $q=+6.0$ nC is placed at the centre of a cube of side $0.10$ m.
  - (i) Calculate the flux through one face of the cube.
  - (ii) Indicate whether your answer to (i) would increase, decrease, or stay the same if the cube's side were doubled. Justify your answer.

**(d)** The same charge is moved to one corner of a cube (Figure 2), so that the charge sits exactly at the corner.
  - (i) Determine the flux through each of the three faces that meet at that corner.
  - (ii) Determine the total flux through the cube and the flux through each of the three far faces. Justify your answer using symmetry.

> **[Figure]** Figure 1: uniform horizontal field lines crossing a rectangle seen edge-on, tilted 30 degrees from the field. Figure 2: a cube with charge +q at one corner ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-02_setup.png))

##### u08-wp-03 — Quarter-circle arc versus its chord

Tier 2 · CED 8.3, 8.4 · field-by-integration, coulomb-superposition, qualitative-justification, limiting-case-check · ~18 min

A thin nonconducting rod is bent into a quarter circle of radius $R$ centred on the origin $O$, lying in the first quadrant from $(R,0)$ to $(0,R)$. It carries total charge $+Q$ spread uniformly along its length.

> **[Figure]** Quarter-circle arc of radius R in the first quadrant with charge +Q; dashed chord joining its ends; a point charge q0 on the line y = x in the third quadrant at distance R from O ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-03_setup.png))

**(a)** Derive expressions for the $x$- and $y$-components of the electric field at $O$, and for its magnitude, in terms of $Q$, $R$ and physical constants. Begin your derivation by writing a fundamental equation.

**(b)** A point charge $q_0$ is placed on the line $y=x$ in the third quadrant, a distance $R$ from $O$. Determine $q_0$ (sign and magnitude, in terms of $Q$) such that the net field at $O$ is zero.

**(c)** The charge $q_0$ is removed. The arc is now replaced by a straight rod along the chord from $(R,0)$ to $(0,R)$, with the same total charge $+Q$ spread uniformly. Indicate whether the magnitude of the field at $O$ is greater than, less than, or equal to the arc's. Justify your answer without deriving anything.

**(d)** Derive the magnitude of the field at $O$ due to the straight rod and confirm your answer to (c).

##### u08-wp-04 — Sphere inside a thick oppositely charged shell

Tier 2 · CED 8.3, 8.6 · gauss-law-setup, field-by-region-sketch, flux, qualitative-justification · ~20 min

A solid insulating sphere of radius $a$ has charge $+Q$ distributed uniformly through its volume. It is concentric with a thick insulating spherical shell of inner radius $b$ and outer radius $c$ that has charge $-2Q$ distributed uniformly through its volume. Let $r$ be the distance from the common centre.

> **[Figure]** Cross-section: inner sphere radius a with +Q, empty gap, thick shell from b to c with -2Q ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-04_setup.png))

**(a)** Using Gauss's law, derive the radial component $E_r$ of the electric field (positive = outward) in each region, in terms of $Q$, $a$, $b$, $c$, $r$ and physical constants: (i) $r<a$; (ii) $a<r<b$; (iii) $b<r<c$; (iv) $r>c$. For one region, describe the Gaussian surface and why it works.

**(b)** There is a radius $r_0$ inside the shell where the field is zero. Derive $r_0$ in terms of $b$ and $c$, and evaluate it for $b=2a$, $c=3a$.

**(c)** For $b=2a$ and $c=3a$, sketch $E_r$ versus $r$ from $r=0$ to $r=4a$. Label the values at $r=a$, $r=b$ and just outside $r=c$.

**(d)** Indicate whether $E_r$ is continuous or jumps at $r=b$. Justify your answer.

**(e)** Determine the net electric flux through a sphere of radius $4a$ concentric with the charges.

##### u08-wp-05 — A charged sheet and a parallel line charge

Tier 2 · CED 8.3, 8.6 · gauss-law-setup, coulomb-superposition, qualitative-justification · ~18 min

A very large nonconducting sheet with uniform surface charge density $+\sigma$ lies in the $yz$-plane ($x=0$). A very long thin line charge with uniform linear density $-\lambda$ ($\lambda>0$) runs parallel to the $z$-axis through the point $x=d$, $y=0$. The figure looks down the $z$-axis.

> **[Figure]** Sheet +sigma edge-on along the y-axis; line charge -lambda pointing out of the page at x = d on the x-axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-05_setup.png))

**(a)** Using Gauss's law, derive the magnitude of the field of the line charge alone at distance $s$ from it. State the Gaussian surface and why the end caps contribute no flux.

**(b)** Using Gauss's law, show that the sheet alone produces a field of magnitude $\sigma/2\varepsilon_0$ on each side.

**(c)** Derive the net field (magnitude and direction) on the $x$-axis at (i) $x=d/2$ and (ii) $x=2d$, in terms of $\sigma$, $\lambda$, $d$ and physical constants.

**(d)** (i) Indicate in which of the regions $x<0$, $0<x<d$, $x>d$ the net field on the $x$-axis can be zero, and justify by referring to directions. (ii) Derive the location(s) of zero field. (iii) For $\sigma=4.0\ \mu\text{C/m}^2$, $\lambda=0.50\ \mu\text{C/m}$, $d=0.10$ m, calculate the location(s).

**(e)** Determine the magnitude and direction of the force per unit length that the sheet exerts on the line charge.

##### u08-wp-06 — A sphere whose charge thins out toward the surface

Tier 3 · CED 8.3, 8.6 · q-enclosed-nonuniform, gauss-law-setup, field-by-region-sketch, qualitative-justification, limiting-case-check · ~25 min

A solid insulating sphere of radius $R$ has volume charge density
$$\rho(r)=\rho_0\left(1-\frac{r}{R}\right),\qquad 0\le r\le R,$$
where $\rho_0$ is a positive constant and $r$ is the distance from the centre. There is no other charge nearby.

**(a)** Derive the total charge $Q$ of the sphere in terms of $\rho_0$ and $R$.

**(b)** Using Gauss's law, derive the magnitude of the electric field $E(r)$ for $r<R$ in terms of $\rho_0$, $R$, $r$ and physical constants.

**(c)** Derive the radius at which the field inside is greatest, and the maximum field magnitude.

**(d)** Derive $E(r)$ for $r>R$ and verify that it agrees with part (b) at $r=R$.

**(e)** A second sphere has the same radius $R$ and the same total charge $Q$, but its charge is spread **uniformly**.
  - (i) Without calculating, indicate whether, at $r=R/2$, the field of the nonuniform sphere is greater than, less than, or equal to the field of the uniform sphere. Justify your answer.
  - (ii) Calculate the ratio $E_{\text{nonuniform}}/E_{\text{uniform}}$ at $r=R/2$.
  - (iii) Indicate whether the two fields are equal anywhere for $r>0$, and explain.

**(f)** On one set of axes, sketch $E(r)$ for both spheres from $r=0$ to $r=3R$. Label the location and value of the nonuniform sphere's maximum.

##### u08-wp-07 — A cylinder with $\rho\propto1/r$ inside a neutralizing shell

Tier 3 · CED 8.3, 8.6 · q-enclosed-nonuniform, gauss-law-setup, field-by-region-sketch, qualitative-justification · ~25 min

A very long solid insulating cylinder of radius $a$ has volume charge density $\rho(r)=C/r$ for $0<r<a$, where $C$ is a positive constant and $r$ is the distance from the axis. It is surrounded by a coaxial, very long insulating cylindrical shell of inner radius $b$ and outer radius $c$ ($a<b<c$) with **uniform** volume charge density $\rho_s$. The region $a<r<b$ is empty. It is observed that the electric field is zero everywhere outside the shell ($r>c$).

> **[Figure]** Cross-section: inner cylinder of radius a with density C/r (shaded darker at centre), empty gap, cylindrical shell from b to c with uniform density rho_s ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-07_setup.png))

**(a)** Indicate the units of $C$.

**(b)** Using Gauss's law, derive $E(r)$ for $0<r<a$. Describe your Gaussian surface and why the field is constant on the part that carries flux.

**(c)** A student says: "The charge density becomes infinite at the axis, so the field must become infinite there too." Indicate whether you agree, and justify your answer using your result from (b).

**(d)** Derive $\rho_s$ in terms of $C$, $a$, $b$ and $c$. Indicate its sign.

**(e)** Derive $E(r)$ for $a<r<b$ and for $b<r<c$.

**(f)** For $b=2a$ and $c=3a$, sketch $E(r)$ from $r=0$ to $r=4a$. Label the values at $r=a$ and $r=b$.

##### u08-wp-08 — Nonuniform slab and a charged sheet

Tier 4 · CED 8.3, 8.5, 8.6 · gauss-law-setup, q-enclosed-nonuniform, field-by-region-sketch, coulomb-superposition · ~22 min · exam-mimic: Mathematical Routines (MR), 10 points

**1.** A very large, thick, nonconducting slab occupies the region $-d\le x\le d$ and extends to infinity in the $y$- and $z$-directions, as shown in Figure 1. The slab has a nonuniform volume charge density $\rho(x)=\rho_0\dfrac{x^2}{d^2}$, where $\rho_0$ is a positive constant. The slab is the only charged object until Part B.

> **[Figure]** Figure 1: a slab between x = -d and x = d, shaded darker toward its faces; a dashed line at x = 2d marks the sheet added in Part B ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-08_setup.png))

**Part A**

i. Using Gauss's law, derive an expression for the magnitude $E$ of the electric field at a position $x$ inside the slab, where $0<x<d$. Express your answer in terms of $\rho_0$, $d$, $x$, and physical constants, as appropriate.

ii. Derive an expression for the magnitude $E_{\text{out}}$ of the electric field at a position outside the slab, where $x>d$. Express your answer in terms of $\rho_0$, $d$, and physical constants, as appropriate.

iii. On the axes shown in Figure 2, sketch a graph of the $x$-component $E_x$ of the electric field as a function of position $x$ from $x=-2d$ to $x=2d$.

> **[Figure]** Figure 2: blank axes, E_x vertical, x horizontal with ticks at -2d, -d, d, 2d ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-08_axes.png))

**Part B**

A very large, thin, nonconducting sheet with uniform surface charge density $\sigma$ is placed parallel to the slab at $x=2d$. The charge distribution of the slab does not change. It is observed that the net electric field at $x=3d$ is zero.

Derive an expression for $\sigma$ in terms of $\rho_0$, $d$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

##### u08-wp-09 — Two coaxial charged rings

Tier 4 · CED 8.3, 8.4 · field-by-integration, coulomb-superposition, graph-translation, field-by-region-sketch, qualitative-justification · ~28 min · exam-mimic: Translation Between Representations (TBR), 12 points

**2.** Two identical thin, nonconducting rings each have radius $R$ and uniform positive charge $+Q$. The rings are held fixed, parallel to the $yz$-plane, and their centers lie on the $x$-axis at $x=-R$ and $x=+R$, as shown in Figure 1. Four points lie on the $x$-axis: Point $O$ at the origin, Point $P$ at $x=R/2$, Point $T$ at $x=R$ (the center of the right-hand ring), and Point $S$ at $x=2R$.

> **[Figure]** Figure 1: two rings seen in perspective, centred on the x-axis at x = -R and x = +R, each of radius R and charge +Q; points O at the origin, P at R/2, T at R (centre of the right ring) and S at 2R on the axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-09_setup.png))

**Part A**

Use Figure 1 for all three of the following.

- At Point $T$, draw an arrow, beginning on the point, showing the direction of the net electric field $\vec E_T$ produced by the two rings.
- At Point $S$, draw an arrow, beginning on the point, showing the direction of the net electric field $\vec E_S$ produced by the two rings.
- A small sphere carrying negative charge is held at rest at Point $T$ and then let go. At Point $T$, draw an arrow labeled $\vec a$, beginning on the point, showing the direction of the sphere's acceleration at the moment it is let go.

**Part B**

Derive an expression for the magnitude $E_P$ of the net electric field at Point $P$ due to both rings in terms of $Q$, $R$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

**Part C**

On the axes shown in Figure 2, sketch a graph of the $x$-component $E_x$ of the net electric field due to both rings as a function of position $x$ along the $x$-axis for the region $0\le x\le3R$.

> **[Figure]** Figure 2: blank axes, E_x vertical, x horizontal with ticks R/2, R, 3R/2, 2R, 5R/2, 3R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-09_axes.png))

**Part D**

A positively charged bead can slide without friction on a thin nonconducting rod laid along the $x$-axis. The bead is moved slightly to the $+x$ side of Point $O$ and let go from rest. Indicate whether the bead starts to move toward Point $O$ or away from Point $O$. Briefly justify your answer using the graph you sketched in Part C.

##### u08-wp-10 — Coulomb's law on a digital balance

Tier 4 · CED 8.1, 8.3 · experimental-design, linearization-graph, coulomb-superposition · ~25 min · exam-mimic: Experimental Design and Analysis (LAB), 10 points

**3.** Parts A and B refer to Experiment 1.

A group of students wants to find the value of the permittivity of free space $\varepsilon_0$ from the slope or intercept of a graph. Their equipment:
- two identical small conducting spheres, each of radius $1.0$ cm, each on its own insulating rod;
- a digital balance with a resolution of $0.001$ g;
- a ring stand with an insulating clamp, and a meterstick;
- a charging wand powered by an adjustable high-voltage supply;
- a charge sensor that reports the charge on a sphere lowered into it without contact.

The rod holding Sphere B stands on the balance pan. The clamp holds Sphere A a center-to-center distance $r$ directly above Sphere B (Figure 1). Assume $r$ is always at least five times the sphere radius, so each sphere may be treated as a point charge.

> **[Figure]** Figure 1: sphere B on an insulating rod standing on a digital balance; sphere A held directly above it by an insulating arm on a ring stand; centre-to-centre distance r ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-10_setup.png))

**Part A**

i. Indicate the quantities the students should measure, and the instrument used for each, so that a linear graph can be used to find $\varepsilon_0$.

ii. Briefly describe one way the students could reduce experimental uncertainty.

**Part B**

i. Indicate the quantities the students could plot on the vertical and horizontal axes to obtain a straight line from which $\varepsilon_0$ can be found.

ii. Briefly describe how $\varepsilon_0$ is related to a feature of the graph from Part B (i). Your answer may include an equation.

Parts C and D refer to Experiment 2.

The students now use the same equipment to find the unknown charge $Q_A$ on Sphere A. They place charge $q_B=+25$ nC on Sphere B; neither sphere's charge changes during the experiment. After zeroing the balance with both spheres uncharged, they hold Sphere A at several heights and record the separation $r$ and the increase $\Delta m$ in the balance reading. The results are in Table 1. Take $g=9.8\ \text{m/s}^2$ and $k=\dfrac{1}{4\pi\varepsilon_0}=8.99\times10^9\ \text{N·m}^2/\text{C}^2$.

**Table 1**

| $r$ (m) | $\Delta m$ (g) |
|---|---|
| 0.050 | 0.290 |
| 0.060 | 0.208 |
| 0.070 | 0.147 |
| 0.080 | 0.112 |
| 0.100 | 0.075 |

**Part C**

i. Name a pair of quantities (taken directly from Table 1 or calculated from it) that would give a linear graph from which $Q_A$ can be found.

  Vertical axis: ________  Horizontal axis: ________

ii. Graph the quantities you named in Part C (i) on the grid in Figure 2. Your graph should include:
  - a quantity and its units on each axis;
  - a numerical scale on each axis;
  - every data point, plotted.

iii. Draw the straight line that best fits your plotted points.

> **[Figure]** Figure 2: blank grid for the graph ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-10_grid.png))

**Part D**

Calculate an experimental value of $Q_A$ from the line you drew in Part C (iii).

### Unit 9 — Electric Potential

#### Unit 9 notes

##### Unit 9: Electric Potential — concepts

CED 9.1–9.3 · MCQ 10–20% · Full steps: the derivations section · Traps: the common mistakes section

###### 9.1 Electric Potential Energy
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

###### 9.2 Electric Potential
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

###### 9.3 Conservation of Electric Energy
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

##### Unit 9: Electric Potential — derivations

Only what the exam asks. Each: setup → steps → units → limit check. $k=1/4\pi\varepsilon_0$. All results checked with SymPy (SymPy).

**Two routes to $V$.** (1) $V=k\int dq/r$ when you know the charges (rods, rings, arcs). (2) $\Delta V=-\int\vec E\cdot d\vec r$ when Gauss's law already gave $E$ (spheres, cylinders). CR reports: on rod problems, route 1 earns the points; route 2 with a "constant" point-charge field does not (CR 2024 Set 1 Q1, Set 2 Q1).

---

####### u09-deriv-point-charge — $V$ of a point charge from $-\int\vec E\cdot d\vec r$
1. Reference $V(\infty)=0$. Path: radially in from $\infty$ to $r$; $\vec E=\dfrac{kq}{s^2}\hat r$, $d\vec r=\hat r\,ds$, so $\vec E\cdot d\vec r=\dfrac{kq}{s^2}ds$.
2. $V(r)-0=-\displaystyle\int_\infty^r\frac{kq}{s^2}\,ds=-\Big[-\frac{kq}{s}\Big]_\infty^r=\boxed{\mathbf{\dfrac{kq}{r}}}$
3. Sign sense: walking in against the field of a $+q$ raises $V$. ✓ (The minus sign and the reversed limits both matter: do not drop either.)
- Units: (N·m²/C²)(C)/m = N·m/C = J/C = V ✓. Limit: $r\to\infty$ gives $V\to0$ ✓.

####### u09-deriv-system-energy — potential energy of a system of point charges
1. Assemble slowly from infinity ($\Delta K=0$, so $W_{\text{ext}}=\Delta U$). Bring $q_1$: no other charges, $W_1=0$.
2. Bring $q_2$ to $r_{12}$: $W_2=q_2V_1=kq_1q_2/r_{12}$.
3. Bring $q_3$: $W_3=q_3(V_1+V_2)=kq_1q_3/r_{13}+kq_2q_3/r_{23}$.
4. Total: $\boxed{\mathbf{U=\sum_{i<j}\dfrac{kq_iq_j}{r_{ij}}}}$ — one term per pair; order of assembly does not matter.
- Units: $kq^2/r$ → N·m = J ✓. Limit: move one charge to $\infty$ and every term containing it vanishes ✓.

####### u09-deriv-solid-sphere — $V(r)$ for a uniformly charged insulating sphere ($Q$, $R$)
Fields (Gauss, unit 8): $E=kQ/r^2$ for $r\ge R$; $E=kQr/R^3$ for $r<R$.
1. Outside ($r\ge R$): same integral as a point charge, $V=\boxed{\mathbf{kQ/r}}$.
2. Inside: start from $\infty$, cross region 1 to $R$, then region 2 to $r$:
$$V(r)=-\int_\infty^R\frac{kQ}{s^2}ds-\int_R^r\frac{kQs}{R^3}ds=\frac{kQ}{R}+\frac{kQ}{2R^3}(R^2-r^2)=\boxed{\mathbf{\dfrac{kQ}{2R^3}\left(3R^2-r^2\right)}}$$
- Units: $kQ/R$ → V ✓. Checks: at $r=R$ both pieces give $kQ/R$ (continuous) ✓; $V(0)=\tfrac32kQ/R$ (maximum, since $E$ points outward) ✓; $-dV/dr=kQr/R^3$ recovers the inside field ✓.

####### u09-deriv-nested-shells — two concentric thin shells, $q_1$ at $a$, $q_2$ at $b$ ($a<b$)
Fields: $r>b$: $E=k(q_1+q_2)/r^2$; $a<r<b$: $E=kq_1/r^2$; $r<a$: $E=0$.
1. $r>b$: $V=\boxed{\mathbf{k(q_1+q_2)/r}}$.
2. $a<r<b$: $V(r)=V(b)-\displaystyle\int_b^r\frac{kq_1}{s^2}ds=\frac{k(q_1+q_2)}{b}+kq_1\Big(\frac1r-\frac1b\Big)=\boxed{\mathbf{\dfrac{kq_1}{r}+\dfrac{kq_2}{b}}}$
3. $r<a$ (**zero-field region**): $\Delta V=-\int0\,dr=0$, so $V$ stays at its value at $a$: $V=\boxed{\mathbf{\dfrac{kq_1}{a}+\dfrac{kq_2}{b}}}$ — constant, **not zero**.
- Shortcut check: each shell contributes $kq/r$ outside itself and $kq/(\text{its radius})$ inside itself; superpose ✓. Limit: $q_2=-q_1$ gives $V(a)-V(b)=kq_1\left(\frac1a-\frac1b\right)$, the spherical-capacitor $\Delta V$ (unit 10) ✓. Units ✓.
- Same pattern for conductors: inside the metal $E=0$, so $V$ is flat across the metal. Sketch check: $V(r)$ pieces must join (continuous); vertical dashed lines mark region boundaries, not asymptotes (CR 2022 Set 1 & Set 2 Q1).

####### u09-deriv-line-charge — $\Delta V$ near an infinite line/cylinder ($\lambda$)
1. Gauss: $E=\dfrac{\lambda}{2\pi\varepsilon_0 r}$ outside. $V(\infty)=0$ fails (the integral diverges), so use a difference.
2. $V(b)-V(a)=-\displaystyle\int_a^b\frac{\lambda}{2\pi\varepsilon_0s}ds=\boxed{\mathbf{-\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{b}{a}}}$
- Sign: $b>a$, $\lambda>0$ → $V(b)<V(a)$ (farther is lower) ✓. Limit: $b=a$ gives 0 ✓. Units: C/m ÷ C²/(N·m²) = N·m/C = V ✓. Write the integral first and keep $r$ as the variable; substitute limits at the end (CR 2025 Q1).

####### u09-deriv-ring-axis — ring ($Q$, $R$) on its axis, plus semicircular arc at center
1. Every $dq$ is at distance $\sqrt{x^2+R^2}$ from the point. $V$ is a scalar: no components.
2. $V=k\displaystyle\int\frac{dq}{\sqrt{x^2+R^2}}=\boxed{\mathbf{\dfrac{kQ}{\sqrt{x^2+R^2}}}}$
3. $E_x=-\dfrac{dV}{dx}=\dfrac{kQx}{(x^2+R^2)^{3/2}}$.
- Limits: $x\gg R$ → $kQ/x$ ✓; $x=0$ → $V=kQ/R$ but $E=0$ (V nonzero where E is zero) ✓.
- **Arc at its center** (any fraction of a circle, total charge $Q$, radius $R$): every $dq$ is at distance $R$, so $V=\boxed{\mathbf{kQ/R}}$ (same as a full ring).
- Disk on axis is **outside** the CED calculus list; skip unless a problem walks you through it.

####### u09-deriv-rod — finite rod (length $L$, uniform $\lambda=Q/L$)

> **[Figure]** Rod setups: (a) P on the rod's line a distance d before the near end, element dq at u, distance d+u; (b) P at height y on the perpendicular bisector, element dq at u, distance square root of u squared plus y squared ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-09/figures/u09-deriv-rod_setup.png))

**(a) Collinear point**, distance $d$ beyond one end. Put the near end at the origin, rod along $+u$, point at $u=-d$. Element $dq=\lambda\,du$ at distance $d+u$.
$$V=k\lambda\int_0^L\frac{du}{d+u}=k\lambda\big[\ln(d+u)\big]_0^L=\boxed{\mathbf{k\lambda\ln\dfrac{d+L}{d}}}$$
- Limit: $d\gg L$: $\ln(1+L/d)\approx L/d$ → $kQ/d$ (point charge) ✓. Units: $k\lambda$ → V; log is dimensionless ✓.

**(b) Perpendicular bisector**, distance $y$ from the center. Rod on $-L/2\le u\le L/2$; distance $\sqrt{u^2+y^2}$.
$$V=k\lambda\int_{-L/2}^{L/2}\frac{du}{\sqrt{u^2+y^2}}=\boxed{\mathbf{2k\lambda\ln\!\left(\dfrac{L/2+\sqrt{L^2/4+y^2}}{y}\right)}}$$
(uses $\int du/\sqrt{u^2+y^2}=\ln(u+\sqrt{u^2+y^2})$, not on the sheet.)
- Limit: $y\gg L$ → $kQ/y$ ✓. Then $E_y=-dV/dy=\dfrac{k\lambda L}{y\sqrt{y^2+L^2/4}}$, matching the unit 8 result ✓.

####### u09-deriv-E-from-V — field from $V(x)$, including graphs
1. Along $x$: $dV=-E_x\,dx$ ⇒ $E_x=-dV/dx$. On a graph: $E_x=-(\text{slope})$.
2. Example graph: $V$ rises linearly 0 → 40 V over $0\le x\le2.0$ cm, is flat at 40 V for $2\le x\le4$ cm, falls linearly to 0 by $x=5$ cm, then stays at 0.
   - $0$–$2$ cm: slope $=40/0.020=2000$ V/m ⇒ $\boxed{\mathbf{E_x=-2.0\times10^3\ V/m}}$ (points $-x$).
   - $2$–$4$ cm: slope 0 ⇒ $E_x=0$ (even though $V=40$ V).
   - $4$–$5$ cm: slope $=-40/0.010$ ⇒ $\boxed{\mathbf{E_x=+4.0\times10^3\ V/m}}$.

> **[Figure]** Top: V(x) rises from 0 to 40 V over 0 to 2 cm, is flat to 4 cm, falls to 0 at 5 cm, then flat. Bottom: E_x is -2000 V/m, then 0, then +4000 V/m, then 0 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-09/figures/u09-deriv-E-from-V_graph.png))

- Units: V/m = N/C ✓. Check: $\vec E$ points from high to low $V$ in every region ✓. Convert cm → m before dividing.
- Equipotential map: pick the two isolines bracketing the point, $|E|\approx|\Delta V|/\Delta s$ (use the grid scale), direction $\perp$ isolines toward lower $V$.

####### u09-deriv-energy-conservation — charge moving through a potential difference
1. Only electric forces: $K_i+qV_i=K_f+qV_f$ ⇒ $\Delta K=-q\,\Delta V$.
2. From rest: $\tfrac12mv^2=-q\,\Delta V$ ⇒ $\boxed{\mathbf{v=\sqrt{2|q\,\Delta V|/m}}}$ (needs $q\,\Delta V<0$).
3. Example: charge $q$ (mass $m$) released from rest at $r_0$ from a fixed like charge $Q$:
$$\tfrac12mv^2=kqQ\Big(\frac1{r_0}-\frac1r\Big)\ \Rightarrow\ \boxed{\mathbf{v(r)=\sqrt{\dfrac{2kqQ}{m}\Big(\dfrac1{r_0}-\dfrac1r\Big)}}}$$
- Units: $\sqrt{\text{J/kg}}$ = m/s ✓. Limits: $r=r_0$ → $v=0$ ✓; $r\to\infty$ → $v=\sqrt{2kqQ/(mr_0)}$, finite ✓.
- If both charges are free, add momentum conservation: $m_1v_1=m_2v_2$.

##### Unit 9: Electric Potential — formula sheet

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

##### Unit 9: Electric Potential — common mistakes

Format: ✗ wrong → ✓ right. "CR" = Chief Reader / student-performance report.

###### Integrating $E$ to get $V$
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

###### Scalar $V$ vs vector $\vec E$
11. **Superposing $V$ as a vector.** ✗ Splitting $kq/r$ from each charge into $x$ and $y$ parts. → ✓ $V$ is a scalar: $V=k\sum q_i/r_i$ with signs, no components.
12. **Superposing $E$ as a scalar.** ✗ $E$ at the midpoint of $+q,+q$ is $2kq/d^2$. → ✓ Vectors cancel: $E=0$ there, while $V=2kq/d\ne0$.
13. **"$V=0$ so $E=0$" (or reverse).** ✗ Midpoint of $+q$ and $-q$ ($d$ apart) has $V=0$, so no field. → ✓ $E=-dV/dx$ depends on the slope; that midpoint has $V=0$ but $E=2\cdot kq/(d/2)^2=8kq/d^2$, toward $-q$.
14. **Dropping signs in $V$ or $U$.** ✗ $V=k|q|/r$ for a negative charge. → ✓ $V=kq/r$ with $q<0$ gives $V<0$.
15. **Ring/rod by components when you wanted $V$.** ✗ Projecting $dV$ onto the axis ($\cos\theta$ factor). → ✓ No projection for $V$; that is only for $\vec E$.

###### Reading $E$ from $V$
16. **Slope sign.** ✗ $V$ increases with $x$, so $E$ points $+x$. → ✓ $E_x=-dV/dx$: $E$ points toward *lower* $V$ ($-x$). Given $V(r)$ piecewise, differentiate each region separately (CR 2009 Q1).
17. **Units on a graph.** ✗ $40\ \text{V}/2\ \text{cm}=20$ V/m. → ✓ $40/0.020=2.0\times10^3$ V/m. Read the grid scale (CR 2024 Set 1 & Set 2 Q1).
18. **Far-away isolines.** ✗ Using $\Delta V/\Delta s$ between isolines far from the point. → ✓ Use the two isolines bracketing the point (CR 2024 Set 2 Q1).
19. **Equipotentials parallel to $\vec E$.** ✗ Charge released on an isoline moves along it. → ✓ Force is $\perp$ isolines, toward lower $V$ for $+q$ (CR 2024 Set 1 & Set 2 Q1).

###### Energy
20. **Missing pairs or double-counting.** ✗ Four charges: four terms, or all 12 ordered $(i,j)$ terms (double-counts). → ✓ Six pairs, each once.
21. **Sign of $q$ in $\Delta U=q\,\Delta V$.** ✗ Electron moving to higher $V$ gains $U$. → ✓ $q=-e$, $\Delta V>0$ ⇒ $\Delta U<0$, so it speeds up.
22. **Work by field vs by agent.** ✗ $W_{\text{field}}=q\,\Delta V$. → ✓ $W_{\text{field}}=-q\,\Delta V$; $W_{\text{ext}}=+q\,\Delta V$ for a slow move.
23. **Not using proportionality.** ✗ Recomputing from scratch. → ✓ Half the $\Delta V$ means half the work; along an isoline, zero work (CR 2024 Set 1 & Set 2 Q1).
24. **Kinematics in a non-uniform field.** ✗ $v^2=2ad$ with $a=qE/m$ near a point charge. → ✓ Energy conservation; $a$ is not constant (CR 2008 Q1; CR 2010 Q1).
25. **Both charges free.** ✗ All of $\Delta U$ goes to one particle. → ✓ Split $K$ using momentum conservation.
26. **Units.** ✗ Answering $V$ in J, or nC left unconverted. → ✓ V = J/C; $1\ \text{nC}=10^{-9}$ C (nC→C slip: CR 2024 Set 1 & Set 2 Q1).
27. **Reverse-engineering a "show that".** ✗ Choosing an integrand that yields the given $\ln$. → ✓ Start from $V=k\int dq/r$, state $dq=\lambda\,dx$ and $r$, then integrate (CR 2024 Set 1 Q1).

#### Unit 9 problems (in increasing difficulty)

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

##### u09-wp-01 — Potential of two point charges, and where it is zero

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

##### u09-wp-02 — Field and motion from a potential function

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

##### u09-wp-03 — A rod whose charge grows along its length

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

##### u09-wp-04 — Three concentric shells with zero net charge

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

##### u09-wp-05 — Reading an equipotential map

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

##### u09-wp-06 — A sphere with $\rho\propto r$ inside a neutralizing shell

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

##### u09-wp-07 — Three charged spheres: assembling and releasing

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

##### u09-wp-08 — Launching a charge from the center of an arc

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

##### u09-wp-09 — From a potential graph to a field graph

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

##### u09-wp-10 — Mapping potential on conductive paper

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

### Unit 10 — Conductors and Capacitors

#### Unit 10 notes

##### Unit 10: Conductors and Capacitors (concepts)

MCQ weight 10–15%. Full derivations: the derivations section. Traps: the common mistakes section.

###### 10.1 Electrostatics with Conductors
**Focus question:** Where does charge sit on a conductor in equilibrium, and what is the field inside it?
- Electrons in a conductor move freely, so they keep moving until the force on them is zero: **$E=0$ inside the conducting material** (in equilibrium, reached almost instantly).
- $E=0$ inside means $\Delta V=-\int\vec E\cdot d\vec r=0$: **the whole conductor is one equipotential**.
- Gauss's law on a surface just inside the metal gives $q_{\text{enc}}=0$, so **all excess charge is on surfaces**.
- Just outside, $\vec E$ is **perpendicular to the surface**, $E=\sigma/\varepsilon_0$ (a tangential part would push charge along the surface). $\sigma$ is largest at sharp points.
- A neutral conductor in an external field **polarizes** (+ on one side, − on the other) and stays an equipotential. A closed shell **shields** its cavity from outside fields.

> **[Figure]** Point charge +q inside a conducting shell: neutral shell has -q on the inner surface and +q on the outer; grounded shell has -q inner and zero outer ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-10/figures/u10-notes_shell-charges.png))

**Example A: point charge $+q$ at the centre of a neutral conducting shell (radii $a<b$).** A Gaussian sphere inside the metal ($a<r<b$) has $E=0$, so it encloses zero net charge: the inner surface must carry $-q$. The shell is neutral, so the outer surface carries $+q$.
$$\boxed{Q_{\text{inner}}=-q,\qquad Q_{\text{outer}}=Q_{\text{shell}}+q}$$

**Example B: field just outside a conductor.** Pillbox with one cap in the metal ($E=0$), one cap outside; only the outside cap has flux: $EA=\sigma A/\varepsilon_0$.
$$\boxed{E=\dfrac{\sigma}{\varepsilon_0}}\quad(\text{not }\sigma/2\varepsilon_0\text{, which is an isolated thin sheet})$$

###### 10.2 Redistribution of Charge Between Conductors
**Focus question:** When conductors touch (or are joined by a wire, or grounded), where does charge go?
- Charge flows until **every connected conductor is at the same potential**. Total charge is conserved.
- **Ground** = a zero-potential reservoir that supplies or absorbs any charge. Grounding fixes $V=0$; it does **not** force $Q=0$.
- Charge by induction: hold a charge near a conductor, ground it, break the ground, then remove the charge: the conductor keeps a charge opposite to the nearby one.
- Why: charge only moves when there is a potential difference to drive it, so "equal $V$" is the end state.

**Example A: spheres $R_1$, $R_2$ far apart, joined by a wire, total charge $Q$.** Equal $V$: $kq_1/R_1=kq_2/R_2$ with $q_1+q_2=Q$.
$$\boxed{q_1=\dfrac{R_1}{R_1+R_2}Q,\qquad \dfrac{\sigma_1}{\sigma_2}=\dfrac{R_2}{R_1}}$$
The smaller sphere holds less charge but has the larger $\sigma$ and surface field (why points discharge).

**Example B: grounded outer shell around $+q$.** $V_{\text{shell}}=0$ requires zero charge on the outer surface (a nonzero outer charge would give $V=kQ_{\text{outer}}/b\neq0$); the inner surface still holds $-q$.
$$\boxed{Q_{\text{shell, net}}=-q\neq0}$$

###### 10.3 Capacitors
**Focus question:** How much charge does a pair of conductors store per volt, and where is the energy?
- Capacitor = two conductors with $+Q$ and $-Q$. $\boxed{C=Q/\Delta V}$ depends **only on geometry and the material between the plates**, not on $Q$ or $\Delta V$.
- Recipe for any $C$: assume $\pm Q$ → $E$ by Gauss → $\Delta V=\int E\,dr$ (use magnitudes, from $+$ to $-$) → $C=Q/\Delta V$.
- Parallel plates: uniform $E=Q/(\varepsilon_0A)$ between plates (edges ignored), so a charge between them moves like a projectile (constant acceleration $qE/m$).
- Energy = work to move charge from one plate to the other: $U_C=\tfrac12Q\Delta V=\tfrac12C\Delta V^2=\dfrac{Q^2}{2C}$. It is stored in the field, $u=\tfrac12\varepsilon_0E^2$.
- Combining capacitors in series/parallel is Topic 11.8 (Unit 11 notes).
- **Isolated** (battery removed) → $Q$ fixed. **Connected** to a battery → $\Delta V$ fixed. Decide this first in every problem.
- Boundary: quantitative work only for parallel-plate, concentric spherical and coaxial cylindrical capacitors.

**Example A: isolated parallel-plate capacitor, separation doubled.** $Q$ fixed; $C\to C/2$; $E=Q/\varepsilon_0A$ unchanged; $\Delta V=Ed$ doubles; $U=Q^2/2C$ doubles (you did work pulling the attracting plates apart).
$$\boxed{U_f=2U_i}$$

**Example B: same, but battery still connected.** $\Delta V$ fixed; $C\to C/2$, $Q\to Q/2$, $E=\Delta V/d$ halves.
$$\boxed{U_f=\tfrac12U_i}$$

###### 10.4 Dielectrics
**Focus question:** What does filling the gap with an insulator do to $C$, $Q$, $\Delta V$, $E$ and $U$?
- An insulator's charges can't flow but its molecules **polarize**; the bound surface charges make a field **opposite** to the applied one, so the net field is reduced.
- $\kappa=\varepsilon/\varepsilon_0\ge1$. Filling the whole gap: $\boxed{C=\kappa C_0}$. For an isolated capacitor $\kappa=E_0/E$.
- Partial fills (beyond-CED extension; CED 10.4 is qualitative): slab spanning the full area but part of the gap = **series**; slab filling the full gap but part of the area = **parallel**. A metal slab is the $\kappa\to\infty$ limit (gap effectively shrinks by its thickness).

| Fill gap with $\kappa$ | $C$ | $Q$ | $\Delta V$ | $E$ | $U$ |
|---|---|---|---|---|---|
| Isolated ($Q$ fixed) | $\times\kappa$ | same | $\div\kappa$ | $\div\kappa$ | $\div\kappa$ |
| Battery ($\Delta V$ fixed) | $\times\kappa$ | $\times\kappa$ | same | **same** ($=\Delta V/d$) | $\times\kappa$ |

**Example A: isolated capacitor ($Q_0$, $C_0$), dielectric inserted.** $Q$ can't change; $U=Q^2/2C$.
$$\boxed{U=\dfrac{U_0}{\kappa}}\quad(\text{the field pulls the slab in; energy goes to that work})$$

**Example B (extension): slab of thickness $t<d$, full area.** Two capacitors in series (air gap $d-t$, dielectric $t$):
$$\boxed{C=\dfrac{\varepsilon_0A}{d-t+t/\kappa}}\quad(t=d\Rightarrow\kappa\varepsilon_0A/d;\ \kappa\to\infty\Rightarrow\varepsilon_0A/(d-t))$$

##### Unit 10: Derivations

Recipe for every capacitor: **assume $\pm Q$ → Gauss's law for $E$ in the gap → $\Delta V=\int_{\text{inner}}^{\text{outer}}E\,dr$ (magnitude) → $C=Q/\Delta V$.** Readers reward starting from $C=Q/\Delta V$ and Gauss's law, not a memorized result (CR 2025 Q1). Checked with SymPy. Series/parallel **combinations** of capacitors are CED Topic 11.8 (see Unit 11), not derived here.

> **[Figure]** Three capacitor geometries with their Gaussian surfaces: pillbox with one cap inside the positive plate; Gaussian sphere of radius r between concentric spheres a and b; Gaussian cylinder of radius r between coaxial cylinders a and b ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-10/figures/u10-deriv-capacitor_geometries.png))

###### u10-deriv-parallel-plate — parallel-plate capacitor
1. Charge sits on the inner faces, $\sigma=Q/A$. Pillbox: flux only through the gap cap, $EA_{\text{cap}}=\sigma A_{\text{cap}}/\varepsilon_0$, so $E=\sigma/\varepsilon_0=Q/(\varepsilon_0A)$. (Or superpose two sheets: $\sigma/2\varepsilon_0+\sigma/2\varepsilon_0$ between, $0$ outside.)
2. $E$ uniform: $\Delta V=Ed=Qd/(\varepsilon_0A)$.
3. $$\boxed{C=\dfrac{\varepsilon_0A}{d}}$$
- Units: $\mathrm{C^2/(N\,m^2)}\cdot\mathrm{m^2/m}=\mathrm{C^2/(N\,m)}=\mathrm{C/V}=\mathrm F$. ✓
- Limit: $d\to0$ gives $C\to\infty$ (no voltage needed to hold charge); $C\propto A$ like adding capacitors in parallel. ✓

###### u10-deriv-spherical-cap — concentric spherical capacitor
Inner sphere radius $a$ ($+Q$), outer shell radius $b$ ($-Q$).
1. Gaussian sphere, $a<r<b$ (spherical symmetry: $E$ radial, constant on the sphere): $E\,4\pi r^2=Q/\varepsilon_0\Rightarrow E=\dfrac{Q}{4\pi\varepsilon_0r^2}$.
2. $\Delta V=V_a-V_b=\displaystyle\int_a^b\frac{Q\,dr}{4\pi\varepsilon_0r^2}=\frac{Q}{4\pi\varepsilon_0}\left(\frac1a-\frac1b\right)=\frac{Q}{4\pi\varepsilon_0}\frac{b-a}{ab}>0$.
3. $$\boxed{C=4\pi\varepsilon_0\dfrac{ab}{b-a}}$$
- Units: $\varepsilon_0\times$ length → F. ✓
- Limit $b\to\infty$: $C\to4\pi\varepsilon_0a$ (isolated sphere, $V=kQ/a$). ✓
- Limit thin gap $b=a+d$, $d\ll a$: $C\approx4\pi\varepsilon_0a^2/d=\varepsilon_0A/d$ with $A=4\pi a^2$ (parallel plate). ✓

###### u10-deriv-cylindrical-cap — coaxial cylindrical capacitor
Inner conductor radius $a$ ($+Q$), outer shell radius $b$ ($-Q$), length $L\gg b$, $\lambda=Q/L$.
1. Gaussian cylinder radius $r$, length $L$, $a<r<b$; flux only through the curved side (no end-cap flux): $E\,2\pi rL=Q/\varepsilon_0\Rightarrow E=\dfrac{Q}{2\pi\varepsilon_0Lr}$.
2. $\Delta V=V_a-V_b=\displaystyle\int_a^b\frac{Q\,dr}{2\pi\varepsilon_0Lr}=\frac{Q}{2\pi\varepsilon_0L}\ln\frac ba$. Since $b>a$, $\ln(b/a)>0$. ✓
3. $$\boxed{C=\dfrac{2\pi\varepsilon_0L}{\ln(b/a)}}\qquad\text{with dielectric filling the gap: }C=\dfrac{2\pi\kappa\varepsilon_0L}{\ln(b/a)}$$
- Units: $\varepsilon_0\times$ length → F. ✓
- Limit thin gap $b=a+d$: $\ln(1+d/a)\approx d/a$, so $C\approx\varepsilon_0(2\pi aL)/d=\varepsilon_0A/d$. ✓
- Sign check: writing $\ln(a/b)$ gives $C<0$, impossible → you integrated in the wrong direction.
- Dielectric fills the gap (2025 Q1B): $E\to E/\kappa$ everywhere in the gap, so $\Delta V\to\Delta V/\kappa$ and $C=\kappa C_0$. Do **not** plug $A=2\pi rL$, $d=b-a$ into $\kappa\varepsilon_0A/d$.

> **[Figure]** E versus r for a charged coaxial capacitor: zero inside the inner conductor, Q/(2 pi eps0 L r) between a and b, zero outside, with jumps at both surfaces ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-10/figures/u10-deriv-coax_E-vs-r.png))

###### u10-deriv-energy — energy stored, $U=\tfrac12Q\Delta V$, $u=\tfrac12\varepsilon_0E^2$
1. Move $dq$ from the $-$ plate to the $+$ plate when the capacitor already holds $q$: $dW=\Delta V(q)\,dq=(q/C)\,dq$.
2. $U=\displaystyle\int_0^Q\frac qC\,dq=\frac{Q^2}{2C}$. With $Q=C\Delta V$:
$$\boxed{U_C=\tfrac12Q\Delta V=\tfrac12C\Delta V^2=\dfrac{Q^2}{2C}}$$
   Factor $\tfrac12$: the average voltage during charging is half the final one.
3. Energy density (parallel plate): $U=\tfrac12\dfrac{\varepsilon_0A}{d}(Ed)^2=\tfrac12\varepsilon_0E^2(Ad)$, volume $Ad$:
$$\boxed{u_E=\tfrac12\varepsilon_0E^2}$$
- Units: $\mathrm{C^2/(N\,m^2)}\cdot\mathrm{N^2/C^2}=\mathrm{N/m^2}=\mathrm{J/m^3}$. ✓
- Check: $\int\tfrac12\varepsilon_0E^2\,dV$ over the gap of the spherical ($dV=4\pi r^2dr$) and cylindrical ($dV=2\pi rL\,dr$) capacitors gives exactly $Q^2/2C$ (SymPy). ✓

###### u10-deriv-dielectric-partial — slab in series, slab in parallel, metal slab
*Beyond-CED extension:* CED 10.4 treats dielectrics qualitatively (a full fill multiplies $C$ by $\kappa$); quantitative partial fills are enrichment and use series/parallel ideas from 11.8.
Plates area $A$, gap $d$, free charge $\pm Q$ ($\sigma=Q/A$). In a dielectric $E=\sigma/(\kappa\varepsilon_0)$.

> **[Figure]** Partial fills: (a) slab of thickness t over the full area acts in series; (b) slab filling the full gap over area A1 acts in parallel with air over A2; (c) uncharged metal slab of thickness t with induced charges on its faces ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-10/figures/u10-deriv-dielectric_fills.png))

**(a) Slab, thickness $t$, covering the full area (series).**
1. Air region: $E_0=\sigma/\varepsilon_0$ over $d-t$; slab: $\sigma/(\kappa\varepsilon_0)$ over $t$.
2. $\Delta V=\dfrac{\sigma}{\varepsilon_0}\left(d-t+\dfrac t\kappa\right)$ (same as $\frac{\varepsilon_0A}{d-t}$ in series with $\frac{\kappa\varepsilon_0A}{t}$). Position of the slab in the gap doesn't matter.
3. $$\boxed{C=\dfrac{\varepsilon_0A}{d-t+t/\kappa}}$$
- Limits: $t=d\Rightarrow\kappa\varepsilon_0A/d$; $t=0$ or $\kappa=1\Rightarrow\varepsilon_0A/d$. ✓

**(b) Slab filling the full gap over area $A_1$, air over $A_2=A-A_1$ (parallel).** Both parts share the same $\Delta V$ (same two plates), so $E=\Delta V/d$ is the **same** in both parts; only $\sigma$ differs.
$$\boxed{C=\dfrac{\varepsilon_0(\kappa A_1+A_2)}{d}}\qquad(A_1=A/2:\ C=\tfrac{(\kappa+1)}2\dfrac{\varepsilon_0A}{d})$$
- Limit: $A_1=A\Rightarrow\kappa\varepsilon_0A/d$. ✓

**(c) Uncharged metal slab, thickness $t$, full area.** $E=0$ inside the metal (induced $\mp Q$ on its faces); field $\sigma/\varepsilon_0$ only in the remaining gap $d-t$, wherever the slab sits.
$$\boxed{C=\dfrac{\varepsilon_0A}{d-t}}$$
- Limit: equals (a) with $\kappa\to\infty$. ✓ $t\to d$: $C\to\infty$ (short). ✓

###### u10-deriv-concentric-shells — induced charges on conducting shells
Point charge $q$ at centre; conducting shell $a<r<b$ with net charge $Q_s$.
1. Gaussian sphere inside the metal: $E=0\Rightarrow q_{\text{enc}}=0\Rightarrow Q_{\text{inner}}=-q$.
2. Charge conservation: $Q_{\text{outer}}=Q_s-Q_{\text{inner}}=Q_s+q$.
3. Fields: $r<a$: $kq/r^2$; $a<r<b$: $0$; $r>b$: $k(q+Q_s)/r^2$.
$$\boxed{Q_{\text{inner}}=-q,\qquad Q_{\text{outer}}=Q_s+q}$$
4. **Grounded** shell: grounding sets $V(b)=0$. Let the shell's *new* net charge be $Q_s'$; then $V(b)=k(q+Q_s')/b=0\Rightarrow Q_s'=-q$ (charge flows up from ground; the original $Q_s$ no longer matters). So $Q_{\text{outer}}=Q_s'+q=0$ and $Q_{\text{inner}}=-q$ is unchanged.
- Limit: $q=0$ gives no inner charge and $Q_s$ all on the outer surface (excess charge on the outside). ✓
- Units: all terms are charges. ✓

###### u10-deriv-spheres-wire — two spheres connected by a wire
Spheres radii $R_1$, $R_2$, far apart (each acts like an isolated sphere), joined by a thin wire, total charge $Q$.
1. Equal potential: $\dfrac{kq_1}{R_1}=\dfrac{kq_2}{R_2}$. Conservation: $q_1+q_2=Q$.
2. $$\boxed{q_1=\dfrac{R_1Q}{R_1+R_2},\quad q_2=\dfrac{R_2Q}{R_1+R_2},\quad\dfrac{\sigma_1}{\sigma_2}=\dfrac{R_2}{R_1}}$$
3. Common potential $V=kQ/(R_1+R_2)$; surface field $E=\sigma/\varepsilon_0$ is larger on the smaller sphere.
- Limit: $R_1=R_2\Rightarrow q_1=q_2=Q/2$. ✓ $R_2\to\infty$ (Earth/ground) $\Rightarrow q_1\to0$. ✓

**Same idea for two capacitors joined plate-to-plate (CR 2023 Q3):** charged $C$ (charge $Q_0$) connected to uncharged $2C$ (like-polarity plates joined: positive to positive, negative to negative): equal $\Delta V$ plus conservation gives $Q_0/3$ and $2Q_0/3$; stored energy falls to $U_i/3$ (the rest is dissipated in the wires/resistors).

##### Unit 10: Formula sheet

"Sheet" = printed on the official AP reference sheet. Everything marked **no** you must derive or remember.

| Formula | Sheet? | Use when | Do NOT use when |
|---|---|---|---|
| $C=Q/\Delta V$ | yes | Always (definition); start every derivation here | — |
| $C=\kappa\varepsilon_0A/d$ | yes | Parallel plates, gap fully filled | Cylinder/sphere (CR 2025 Q1); partial fills |
| $U_C=\tfrac12Q\Delta V$ | yes | Any capacitor | — |
| $U_C=\tfrac12C\Delta V^2$ | no | $\Delta V$ is fixed (battery connected) | Isolated capacitor whose $C$ changes |
| $U_C=Q^2/2C$ | no | $Q$ is fixed (isolated) | Battery connected while $C$ changes |
| $\kappa=\varepsilon/\varepsilon_0$ | yes | Define $\kappa$; replace $\varepsilon_0\to\kappa\varepsilon_0$ in the filled region | — |
| $C=\kappa C_0$ | no (CED) | Dielectric fills the **whole** gap | Partial fills (use series/parallel) |
| $\kappa=E_0/E$ | no (CED) | Isolated capacitor, dielectric inserted | Battery connected ($E$ stays $\Delta V/d$) |
| $C_p=\sum C_i$, $1/C_s=\sum1/C_i$ | yes | Topic 11.8 (Unit 11): parallel = same $\Delta V$; series = same $Q$ | Mixing up with resistor rules |
| $E=Q/(\varepsilon_0A)=\sigma/\varepsilon_0$ | no (CED) | Between parallel plates; just outside any conductor | Isolated single sheet ($\sigma/2\varepsilon_0$) |
| $E=\sigma/2\varepsilon_0$ | no | One isolated, thin, infinite sheet | At a conductor's surface |
| $\Delta V=Ed$ | no | Uniform field (parallel plates) | Spherical/cylindrical gaps (integrate) |
| $C_{\text{sph}}=4\pi\varepsilon_0ab/(b-a)$ | no | Concentric spheres | — (derive it: recipe in the derivations section) |
| $C_{\text{iso}}=4\pi\varepsilon_0a$ | no | Isolated sphere ($b\to\infty$) | — |
| $C_{\text{cyl}}=2\pi\varepsilon_0L/\ln(b/a)$ | no | Coaxial cylinders, $L\gg b$ | — (always $\ln(\text{outer}/\text{inner})$) |
| $C=\varepsilon_0A/(d-t+t/\kappa)$ | no | Slab of thickness $t$, full area | Slab covering part of the area |
| $C=\varepsilon_0(\kappa A_1+A_2)/d$ | no | Slab fills gap over part of the area | Slab partly fills the gap |
| $C=\varepsilon_0A/(d-t)$ | no | Uncharged metal slab, thickness $t$ | — |
| $u_E=\tfrac12\varepsilon_0E^2$ | no | Energy per volume; integrate over the gap | In a dielectric use $\tfrac12\kappa\varepsilon_0E^2$ |
| $q_1/q_2=R_1/R_2$ | no | Far-apart spheres joined by a wire | Spheres close together |
| $V=kQ/R$ | no | Surface (and interior) of a charged conducting sphere | — |

**Decide first:** isolated → $Q$ constant; battery connected → $\Delta V$ constant; grounded → $V=0$ (not $Q=0$).

**Quick changes, parallel plate** ($d\to2d$): isolated: $C\div2$, $\Delta V\times2$, $E$ same, $U\times2$. Battery: $C\div2$, $Q\div2$, $E\div2$, $U\div2$.

##### Unit 10: Common mistakes (wrong → right)

###### Isolated vs connected
- **Using $\tfrac12C\Delta V^2$ when $\Delta V$ isn't fixed.** Wrong: isolated capacitor, $d$ doubled, "$C$ halves so $U=\tfrac12C V^2$ halves." → Right: $Q$ is fixed, so use $U=Q^2/2C$: $U$ **doubles**.
- **Not deciding what is held constant.** Wrong: treating an isolated capacitor as battery-connected (CR 2025 Q1). → Right: battery removed ⇒ $Q$ const; battery attached ⇒ $\Delta V$ const. A circuit diagram with an open switch is still isolated.
- **"$U$ depends only on $C$."** Wrong: "$C$ doubles so $U$ doubles." → Right: $U$ also depends on $Q$ or $\Delta V$; pick the form with the constant quantity (CR 2023 Q3).

###### Dielectrics
- **Claiming $E$ changes when a dielectric is inserted with the battery connected.** Wrong: "$E=E_0/\kappa$." → Right: $\Delta V$ and $d$ are fixed, so $E=\Delta V/d$ is **unchanged**; $Q$ rises by $\kappa$ to keep it so. $E=E_0/\kappa$ is the **isolated** case.
- **"Field doesn't change" for an isolated capacitor.** Wrong: $E$ same (CR 2025 Q1). → Right: isolated ⇒ $E=E_0/\kappa$.
- **Applying $C=\kappa C_0$ to a partial fill.** Wrong: slab of thickness $d/2$ ⇒ $C=\kappa C_0$. → Right: series: $C=\dfrac{2\kappa}{\kappa+1}C_0$.
- **Mixing up series and parallel fills.** Slab over full area, part of gap → series. Slab across full gap, part of area → parallel ($C=\tfrac{\kappa+1}{2}C_0$ for half).
- **Metal slab treated as a dielectric of some finite $\kappa$ or as "no effect."** → Right: $E=0$ inside metal; $C=\varepsilon_0A/(d-t)$, independent of position.
- **Energy with dielectric, isolated.** Wrong: $U\to\kappa U_0$. → Right: $U\to U_0/\kappa$ (battery case is $\kappa U_0$).

###### Geometry and integration
- **Parallel-plate formula on a cylinder** (the most common 2025 error, CR 2025 Q1). Wrong: $C=\kappa\varepsilon_0(2\pi rL)/(b-a)$. → Right: Gauss → $E\propto1/r$ → integrate → $C=2\pi\kappa\varepsilon_0L/\ln(b/a)$.
- **Sign of $\ln(b/a)$ ⇒ negative $C$.** Wrong: $C=2\pi\varepsilon_0L/\ln(a/b)<0$. → Right: $\Delta V$ is a magnitude, integrate inner→outer of $E\,dr$: $\ln(\text{outer}/\text{inner})>0$. Negative $C$ is always a sign error.
- **Spherical: $1/a-1/b$ flipped.** Wrong: $\Delta V\propto(1/b-1/a)<0$. → Right: $(1/a-1/b)=(b-a)/ab>0$ for $a<b$.
- **Gaussian surface errors** (CR 2025 Q1). Wrong: cross-section $\pi r^2$, counting end caps, using $R_1$ as the radius, or $Q_{\text{enc}}$ filling out to $r$. → Right: lateral area $2\pi rL$, caps carry no flux, $Q_{\text{enc}}=\sigma_1(2\pi R_1L)$ sits at $R_1$.
- **Integral shortcuts** (CR 2025 Q1). Wrong: substituting limits in one leap or replacing $r$ by $R_1$ in the integrand. → Right: write $\int E\,dr$, keep $r$ variable, show limits.
- **$E(r)$ sketch for coax** (CR 2025 Q1). Wrong: linear/parabolic curve, nonzero inside or outside. → Right: $0$ for $r<R_1$, $\propto1/r$ between, $0$ outside (net $Q_{\text{enc}}=0$); mark jumps.

###### Conductors and grounding
- **$\sigma/2\varepsilon_0$ vs $\sigma/\varepsilon_0$.** Wrong: field just outside a conductor $=\sigma/2\varepsilon_0$. → Right: $\sigma/\varepsilon_0$ (field is zero on the metal side). $\sigma/2\varepsilon_0$ is a lone thin sheet. Between plates: $\sigma/2\varepsilon_0+\sigma/2\varepsilon_0=\sigma/\varepsilon_0$.
- **Grounding makes net charge zero.** Wrong: grounded shell around $+q$ has $Q=0$. → Right: grounding sets $V=0$; shell holds $-q$ (inner surface $-q$, outer $0$).
- **Inner-surface charge depends on the shell's net charge.** Wrong: $Q_{\text{inner}}=Q_s$. → Right: $Q_{\text{inner}}=-q_{\text{inside}}$ always; $Q_{\text{outer}}=Q_s+q$.
- **"Charge spreads uniformly on a sphere" with another charge nearby** (CR 2023 Q1). → Right: the conductor polarizes; opposite charge gathers on the near side.
- **Connected spheres get equal charge.** Wrong: $q_1=q_2$. → Right: equal **potential**, $q\propto R$; smaller sphere has larger $\sigma$.
- **$E=0$ inside ⇒ $V=0$ inside.** → Right: $V$ is constant (equal to the surface value), not zero.

###### Charge sharing and energy (CR 2023 Q3)
- **Ignoring charge conservation.** Wrong: each ends with $Q_0$, or $Q_0/2$ each (only true for equal $C$). → Right: $Q_1+Q_2=Q_0$ and equal $\Delta V$: $Q_0/3$ on $C$, $2Q_0/3$ on $2C$.
- **Integrating $I^2R$ to get dissipated energy.** → Right: $E_{\text{diss}}=U_i-U_f$ of the capacitors.
- **Assuming energy is conserved when capacitors share charge.** → Right: $U_f=U_i/3$ in the example above; the loss is real (resistance/radiation).

#### Unit 10 problems (in increasing difficulty)

| ID | Tier | Title | CED topics | Skills | Min |
|---|---|---|---|---|---|
| u10-wp-01 | 1 | A negative charge in the cavity of a charged shell | 10.1 | conductor-shielding, gauss-law-setup, qualitative-justification | 12 |
| u10-wp-02 | 1 | A parallel-plate capacitor and an electron beam | 10.3 | capacitance-derivation, capacitor-energy | 15 |
| u10-wp-03 | 2 | Charging a sphere by grounding it near a charge | 10.1, 10.2 | grounding, conductor-shielding, qualitative-justification | 18 |
| u10-wp-04 | 2 | Two spheres joined by a long wire | 10.2 | charge-redistribution, capacitor-energy, qualitative-justification | 18 |
| u10-wp-05 | 2 | A dielectric slab, a battery, and where the energy goes | 10.3, 10.4 | isolated-vs-connected, capacitor-energy, qualitative-justification | 22 |
| u10-wp-06 | 3 | Grounding the inner shell of a nested set | 10.1, 10.2 | grounding, conductor-shielding, gauss-law-setup, field-by-region-sketch, qualitative-justification | 28 |
| u10-wp-07 | 3 | Designing a coaxial cable | 10.3, 10.4 | capacitance-derivation, gauss-law-setup, capacitor-energy, dielectric-partial-fill, limiting-case-check | 30 |
| u10-wp-08 | 4 (TBR, 12 pts) | Pulling the plates apart, with and without the battery | 10.3 | isolated-vs-connected, capacitor-energy, graph-translation, qualitative-justification | 28 |
| u10-wp-09 | 4 (QQT, 8 pts) | Grounding the outer shell of a spherical capacitor | 10.1, 10.2, 10.3 | grounding, capacitance-derivation, gauss-law-setup, qualitative-justification | 18 |
| u10-wp-10 | 4 (LAB, 10 pts) | Capacitance and plate separation | 10.3, 10.4 | experimental-design, linearization-graph, capacitance-derivation | 25 |

##### u10-wp-01 — A negative charge in the cavity of a charged shell

Tier 1 · CED 10.1 · conductor-shielding, gauss-law-setup, qualitative-justification · ~12 min

A thick spherical conducting shell has a cavity of radius $a=4.0$ cm and an outer radius $b=6.0$ cm. The shell carries net charge $+5.0\ \mu\text{C}$. A small metal bead with charge $q=-2.0\ \mu\text{C}$ is held fixed inside the empty cavity, $1.5$ cm from the centre $O$ (not at the centre). The system is in electrostatic equilibrium. Use $k=8.99\times10^{9}\ \text{N·m}^2/\text{C}^2$.

> **[Figure]** Cross-section: thick conducting shell (grey) with cavity radius a and outer radius b; a negative bead q = -2.0 microcoulombs sits off-centre in the cavity; shell net charge +5.0 microcoulombs ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-01_setup.png))

**(a)** Determine the charge on the inner surface ($r=a$) and on the outer surface ($r=b$) of the shell. Describe the Gaussian surface you use.

**(b)** Indicate whether the charge on (i) the inner surface and (ii) the outer surface is spread uniformly. Justify each answer.

**(c)** Calculate the magnitude and direction of the electric field at a point $10.0$ cm from $O$, and calculate the potential of the shell (zero at infinity).

**(d)** The bead is moved until it touches the cavity wall and is then removed through a tiny hole. Indicate whether the field at the point in (c) increases, decreases or stays the same. Justify your answer.

##### u10-wp-02 — A parallel-plate capacitor and an electron beam

Tier 1 · CED 10.3 · capacitor-energy · ~15 min

Two square metal plates, each $12.0$ cm on a side, are held parallel with an air gap $d=1.50$ mm. The plates are connected to a $12.0$ V battery. Ignore edge effects and gravity. Use $\varepsilon_0=8.85\times10^{-12}\ \text{C}^2/(\text{N·m}^2)$, $e=1.60\times10^{-19}$ C, $m_e=9.11\times10^{-31}$ kg.

> **[Figure]** Side view: + plate above, - plate below, separation d, length L = 12.0 cm; an electron enters midway between the plates moving parallel to them with speed v0; Delta V = 12.0 V ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-02_setup.png))

**(a)** Calculate the capacitance $C$, the charge $Q$ on the positive plate, and the surface charge density $\sigma$ on that plate.

**(b)** Calculate the magnitude of the electric field between the plates and the energy density $u$ there. Use $u$ to calculate the total stored energy, and check your answer with $U_C=\tfrac12Q\Delta V$.

**(c)** An electron enters the gap midway between the plates, moving parallel to them with speed $v_0=2.0\times10^{7}$ m/s. Determine which plate it strikes and how far from the entrance edge it strikes it.

##### u10-wp-03 — Charging a sphere by grounding it near a charge

Tier 2 · CED 10.1, 10.2 · grounding, conductor-shielding, qualitative-justification · ~18 min

An isolated, uncharged metal sphere of radius $R=10.0$ cm sits on an insulating stand. A small bead with charge $q=+6.0$ nC is held fixed a distance $D=30.0$ cm from the sphere's centre $O$. A wire with an open switch S connects the sphere to ground. Ignore the stand and the wire except as a path for charge. Use $k=8.99\times10^{9}\ \text{N·m}^2/\text{C}^2$.

> **[Figure]** A neutral conducting sphere of radius R with centre O; a +q bead a distance D from O; a wire from the sphere through open switch S to ground ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-03_setup.png))

**(a)** With S open, describe how charge is arranged on the sphere and indicate the electric field at $O$.

**(b)** With S still open, calculate the potential of the sphere (zero at infinity). *Hint: think about the potential at the centre $O$.*

**(c)** S is closed. Calculate the net charge on the sphere, and indicate whether electrons move from ground onto the sphere or from the sphere into ground.

**(d)** S is then opened, and after that the bead is carried far away. Determine the sphere's charge and how it is distributed, and calculate the magnitude and direction of the electric field just outside its surface.

**(e)** A student repeats the experiment but carries the bead away *before* opening S. Determine the sphere's final charge. Justify your answer.

##### u10-wp-04 — Two spheres joined by a long wire

Tier 2 · CED 10.2 · charge-redistribution, capacitor-energy, qualitative-justification · ~18 min

Two metal spheres sit very far apart on insulating stands, so each can be treated as isolated. Sphere A has radius $R$ and charge $+4Q$. Sphere B has radius $3R$ and charge $-2Q$. A very long, thin wire with an open switch S runs between them. The wire's own charge and capacitance are negligible. S is closed and the system reaches equilibrium. Give answers in terms of $Q$, $R$ and $k=\dfrac{1}{4\pi\varepsilon_0}$.

> **[Figure]** Small sphere A (radius R, +4Q) and large sphere B (radius 3R, -2Q) joined by a long thin wire through switch S ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-04_setup.png))

**(a)** Derive the final charge on each sphere.

**(b)** Determine the final potential of the spheres (zero at infinity).

**(c)** Determine the ratio $E_A/E_B$ of the field magnitudes just outside the surfaces of the two spheres. Indicate which sphere has the greater surface charge density.

**(d)** Determine how much charge passes through the wire, and indicate the direction in which electrons move through it. Justify the direction using the initial potentials.

**(e)** Derive the energy converted to other forms (thermal energy in the wire, radiation) while the charge redistributes.

##### u10-wp-05 — A dielectric slab, a battery, and where the energy goes

Tier 2 · CED 10.3, 10.4 · isolated-vs-connected, capacitor-energy, qualitative-justification · ~22 min

An air-filled parallel-plate capacitor has capacitance $C_0=50.0$ pF and plate separation $d=2.00$ mm. It is connected through switch S to a battery of potential difference $\Delta V_0=20.0$ V. A slab of dielectric constant $\kappa=3.0$ is exactly the size of the gap, so when inserted it fills the space between the plates completely. The steps below happen in order; each step ends in equilibrium.

> **[Figure]** Battery Delta V0, switch S and a parallel-plate capacitor with gap d; a dielectric slab with kappa = 3.0 is about to slide into the gap ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-05_setup.png))

- **Step 1.** S is closed and the capacitor charges (air gap).
- **Step 2.** With S still closed, the slab is slid in until it fills the gap.
- **Step 3.** S is opened, and then the slab is pulled back out.
- **Step 4.** S is closed again.

**(a)** Complete a table giving $C$, $Q$, $\Delta V$, $E$ (between the plates) and $U$ at the end of each of Steps 1, 2 and 3.

**(b)** For Step 2, calculate the work done by the battery. Use it to determine the work done by the person handling the slab, and indicate whether the electric field pulls the slab into the gap or pushes it out.

**(c)** For Step 3, calculate the work the person must do to pull the slab out. Explain why the field between the plates gets stronger even though no charge is added.

**(d)** For Step 4, calculate the charge that flows through the battery, the work done *on* the battery, and the energy dissipated in the wires.

##### u10-wp-06 — Grounding the inner shell of a nested set

Tier 3 · CED 10.1, 10.2 · grounding, conductor-shielding, gauss-law-setup, field-by-region-sketch, qualitative-justification · ~28 min

A point charge $+q$ is fixed at the centre of a thin conducting spherical shell of radius $R$. That shell is concentric with a thick conducting shell with inner radius $2R$ and outer radius $3R$. The thick shell carries net charge $+5q$. A thin insulated wire runs from the thin shell, through a tiny hole in the thick shell (not touching it), to switch S and then to ground. The wire carries negligible charge, and the hole and wire do not disturb the spherical symmetry. Use $k=\dfrac{1}{4\pi\varepsilon_0}$; zero potential is at infinity (and ground).

> **[Figure]** Cross-section: +q at centre, thin shell radius R, thick grey shell from 2R to 3R with net charge +5q; a wire from the thin shell passes through a hole in the thick shell to switch S and ground ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-06_setup.png))

**Case 1: S open, and the thin shell is uncharged.**

**(a)** Determine the charge on each of the four surfaces: inside and outside of the thin shell, and $r=2R$ and $r=3R$ of the thick shell.

**(b)** Derive the potential of the thin shell in terms of $q$, $R$ and $k$.

**Case 2: S is closed and the system returns to equilibrium.** The thick shell stays isolated with net charge $+5q$.

**(c)** Derive the net charge $Q_1$ on the thin shell.

**(d)** Determine the radial component $E_r$ (positive outward) of the electric field in each region: $r<R$, $R<r<2R$, $2R<r<3R$, $r>3R$. Sketch $E_r$ versus $r$ from $r=0$ to $r=4R$.

**(e)** A student argues: "A grounded conductor has no net charge, so closing S should leave the thin shell neutral." Explain what is wrong with the argument, referring to your result for (b).

##### u10-wp-07 — Designing a coaxial cable

Tier 3 · CED 10.3, 10.4 · capacitance-derivation, gauss-law-setup, capacitor-energy, dielectric-partial-fill, limiting-case-check · ~30 min

A long coaxial cable has a solid inner conductor of radius $a=0.45$ mm and a thin outer conducting shell of radius $b=1.47$ mm. The inner conductor carries charge $+\lambda$ per unit length and the outer $-\lambda$ per unit length. Consider a length $\ell$ far from the ends.

> **[Figure]** Cross-section of a coaxial cable: inner conductor radius a with +lambda, polyethylene filling between a and b, outer conductor at b with -lambda ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-07_setup.png))

**(a)** With **air** between the conductors, use Gauss's law to derive $E(r)$ for $a<r<b$, then derive the potential difference $\Delta V$ between the conductors and the capacitance per unit length $C_0/\ell$, in terms of $a$, $b$ and physical constants.

**(b)** The space between the conductors is completely filled with polyethylene, $\kappa=2.25$. Calculate the capacitance per unit metre. A classmate instead writes $C=\dfrac{\kappa\varepsilon_0(2\pi a\ell)}{b-a}$. Calculate what that gives and explain why it is wrong.

**(c)** Show that exactly half of the stored energy lies within $r<\sqrt{ab}$, whatever the values of $a$, $b$ and $\kappa$.

**(d)** Polyethylene breaks down if the field anywhere exceeds $E_{\max}$; take $E_{\max}=2.0\times10^{7}$ V/m. (i) Calculate the largest potential difference this cable can hold. (ii) For a fixed outer radius $b$, derive the inner radius $a$ that gives the largest safe potential difference, and calculate that potential difference.

**(e) Extension (partial fill, beyond the CED's quantitative scope).** Suppose the polyethylene fills only $a<r<c$ with $c=1.00$ mm, and air fills $c<r<b$. Derive the capacitance per unit length and calculate it.

##### u10-wp-08 — Pulling the plates apart, with and without the battery

Tier 4 · CED 10.3 · isolated-vs-connected, capacitor-energy, graph-translation, qualitative-justification · ~28 min · exam-mimic: Translation Between Representations (TBR), 12 points

**2.** Two identical, parallel, square conducting plates of area $A$ are a distance $x$ apart, where $x$ is much smaller than the side length of the plates. The plates are connected through switch S to a battery of potential difference $\Delta V_0$, as shown in Figure 1. The top plate is connected to the positive terminal. The bottom plate is fixed; the top plate can be moved up or down by an insulating handle (not shown). Points 1 and 2 are between the plates, and Point 3 is a short distance above the top plate, away from its edges. Initially S is closed and $x=d_0$. Edge effects are negligible.

> **[Figure]** Figure 1: battery with + terminal wired through closed switch S to the top plate and - terminal to the bottom plate; plate separation x; Point 1 between plates near the top plate, Point 2 between plates near the bottom plate, Point 3 just above the top plate ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-08_setup.png))

**Part A**

Use Figure 1 for the following. At Points 1, 2 and 3, draw an arrow, beginning on the point, showing the direction of the electric field at that point. The relative lengths of the arrows should reflect the relative magnitudes of the fields. If the field at a point is zero, write "$E=0$" beside the point.

**Part B**

With S closed, the top plate is slowly raised. Derive an expression for the energy $U$ stored in the capacitor as a function of the separation $x$, in terms of $A$, $\Delta V_0$, $x$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

**Part C**

$U_0$ is the energy stored when $x=d_0$ with S closed. The plates are returned to $x=d_0$ with S closed. The experiment is then done two ways:
- **Trial 1:** S stays closed while the top plate is raised from $x=d_0$ to $x=3d_0$.
- **Trial 2:** S is opened at $x=d_0$, and then the top plate is raised from $x=d_0$ to $x=3d_0$.

On the axes in Figure 2, sketch and label a graph of $U$ as a function of $x$ for Trial 1 and a graph of $U$ as a function of $x$ for Trial 2, from $x=d_0$ to $x=3d_0$. The point at $(d_0,U_0)$ is shown.

> **[Figure]** Figure 2: axes, U vertical with ticks U0, 2U0, 3U0; x horizontal with ticks d0, 2d0, 3d0; one dot at (d0, U0) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-08_axes.png))

**Part D**

The plates attract each other, so in both trials the person raising the top plate does positive work on it. A student says: "Because positive work is done on the plates in Trial 1, the energy stored in the capacitor must increase during Trial 1."

i. Indicate whether the student's statement is consistent with the graph you sketched for Trial 1.

ii. Justify your answer by describing how the charge on the plates changes during Trial 1 and what happens to the energy that is transferred.

##### u10-wp-09 — Grounding the outer shell of a spherical capacitor

Tier 4 · CED 10.1, 10.2, 10.3 · grounding, capacitance-derivation, gauss-law-setup, qualitative-justification · ~18 min · exam-mimic: Qualitative/Quantitative Translation (QQT), 8 points

**4.** A solid conducting sphere of radius $a$ carries charge $+Q$. It is centered inside a thin, initially uncharged conducting spherical shell of radius $2a$, as shown in Figure 1. The sphere is supported by an insulating rod (not shown). The shell can be connected to ground by closing switch S, which is initially open. The potential is zero at ground and at infinity.

> **[Figure]** Figure 1: solid sphere radius a with +Q at the centre of a thin conducting shell of radius 2a; a wire from the shell leads through open switch S to ground ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-09_setup.png))

**Part A**

Switch S is closed. $V_1$ is the potential of the sphere before S is closed, and $V_2$ is the potential of the sphere after S is closed and equilibrium is reached.

Indicate whether $V_2$ is greater than, less than, or equal to $V_1$ by writing one of the following.
- $V_2>V_1$
- $V_2<V_1$
- $V_2=V_1$

Justify your answer without deriving an expression for either potential.

**Part B**

The sphere and the grounded shell form a capacitor. Derive an expression for the capacitance $C$ of this capacitor in terms of $a$ and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

**Part C**

After S is closed, a student calculates the potential of the sphere as $V_2=\dfrac{Q}{C}$, using the capacitance $C$ from Part B. Indicate whether the student's value of $V_2$ is consistent with your answer to Part A. Justify your answer by comparing the student's value with the potential the sphere had before S was closed.

##### u10-wp-10 — Capacitance and plate separation

Tier 4 · CED 10.3, 10.4 · experimental-design, linearization-graph, capacitance-derivation · ~25 min · exam-mimic: Experimental Design and Analysis (LAB), 10 points

**3.** In Experiment 1, a lab group plans to find the dielectric constant $\kappa$ of a clear plastic from a graph. Their equipment:
- two identical square aluminum plates, each $20.0$ cm on a side;
- a stack of identical square sheets of the plastic, each about $0.5$ mm thick and slightly larger than the plates;
- a digital capacitance meter with two leads;
- a vernier caliper and a meterstick;
- a heavy, flat wooden block.

A plate can rest on the bench with one or more plastic sheets laid on it, the second plate on top of them, and the meter leads attached to the two plates. Fringing may be ignored.

**Part A**

Outline how the group should take measurements so that a graph can give $\kappa$, and include the steps that would keep the uncertainty small.

**Part B**

Say what the group should graph from their data and how they would use that graph to obtain $\kappa$.

In Experiment 2 the same plates enclose only air, and the group aims to extract $\varepsilon_0$. Nylon spacers at the corners fix the gap $d$ (Figure 1), and the capacitance $C$ is read for five spacer thicknesses. The meter leads contribute a small capacitance that is the same in every reading. Table 1 lists the results.

> **[Figure]** Figure 1: two horizontal aluminum plates separated by an air gap d set by nylon spacers at the corners, lying on a wooden bench; leads connect each plate to a capacitance meter ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-10_setup.png))

**Table 1**

| $d$ (mm) | $C$ (pF) |
|---|---|
| 1.00 | 386 |
| 1.50 | 265 |
| 2.00 | 209 |
| 3.00 | 147 |
| 4.00 | 119 |

**Part C**

i. Name two quantities, listed in Table 1 or worked out from it, whose graph is a straight line from which $\varepsilon_0$ can be found.

  Vertical axis: ________  Horizontal axis: ________

ii. Use the grid in Figure 2 to graph your two quantities from C (i).
  - Tabulate the values you will plot.
  - Label each axis with its quantity and units where appropriate.
  - Plot your tabulated points.

iii. Draw the straight line that best fits your plotted points.

> **[Figure]** Figure 2: blank grid ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-10_grid.png))

**Part D**

Use your line from C (iii) to calculate an experimental value of $\varepsilon_0$.

### Unit 11 — Electric Circuits

#### Unit 11 notes

##### Unit 11: Electric Circuits (concepts)

Quick reference. Full derivations: the derivations section. Traps: the common mistakes section. Unless stated, batteries, wires and meters are ideal and current is conventional (direction $+$ charge would move).

###### 11.1 Electric Current
**Focus question:** What is current, and what is actually moving?
- $I=dq/dt$ (A = C/s): charge per time through a cross-section. In a wire, carriers drift slowly: $I=nqv_dA$; current density $\vec J=nq\vec v_d$ (A/m², a vector).
- A potential difference makes a field inside the conductor, $\vec E=\rho\vec J$ (resistivity $\rho$); that field drives the drift.
- Non-uniform $J$: $I=\int\vec J\cdot d\vec A$; for a round wire with $J(r)$ use $dA=2\pi r\,dr$.
- Current has a direction but is a **scalar** (no components). In metals electrons move opposite to $I$. $I=0$ means zero *net* drift, not motionless carriers.

**Example A: Copper wire, $A=1.0$ mm², $I=2.0$ A, $n=8.5\times10^{28}$ m⁻³; drift speed.** Why a bulb lights instantly anyway: the field is set up along the whole wire at nearly light speed; every carrier starts drifting at once.
$$v_d=\frac{I}{neA}=\frac{2.0}{(8.5\times10^{28})(1.6\times10^{-19})(1.0\times10^{-6})}\quad\Rightarrow\quad\boxed{v_d\approx1.5\times10^{-4}\ \text{m/s}}$$

###### 11.2 Simple Circuits
**Focus question:** When does charge flow, and how do you read a schematic?
- Charge flows only around a **closed** loop. Open switch or gap → no current in that loop. A **short** is a zero-resistance path: no potential difference across it, so anything in parallel with it gets no current.
- One element can belong to several loops. The arrangement (what connects to what), not the drawing's shape, sets the behaviour. A diagonal arrow through a symbol = variable element.

**Example A: Wire connected across bulb B in a series string of bulbs A and B.** The wire and B share the same two nodes, so $\Delta V_B=I_{\text{wire}}\cdot0=0$.
$$\boxed{\text{B goes out; A gets brighter (less total resistance, more current)}}$$

###### 11.3 Resistance, Resistivity, and Ohm's Law
**Focus question:** What sets an object's resistance?
- $R=\dfrac{\rho\ell}{A}$: longer → more $R$; thicker → less. $\rho$ (Ω·m) is a material property; it usually rises with temperature in conductors.
- $\rho$ varying along the length (uniform $A$): slices are in series, so $R=\displaystyle\int\frac{\rho(\ell)\,d\ell}{A}$.
- Ohm's law $I=\Delta V/R$. Ohmic = constant $R$, so $I$ vs $\Delta V$ is a straight line through the origin with **slope $1/R$**. Resistors turn electrical energy into thermal energy.

**Example A: Bar, length $L$, area $A$, $\rho(x)=\rho_0(1+x/L)$.** Each slice $dx$ has $dR=\rho\,dx/A$; the slices carry the same current, so add them.
$$R=\int_0^L\frac{\rho_0(1+x/L)}{A}dx\quad\Rightarrow\quad\boxed{R=\dfrac{3\rho_0L}{2A}}\qquad(\text{the average }\rho\text{ is }1.5\rho_0)$$

###### 11.4 Electric Power
**Focus question:** How fast does an element transfer energy, and which bulb is brightest?
- $P=I\Delta V$ for any element; for a resistor $P=I^2R=\Delta V^2/R$. Battery supplies $P=\mathcal E I$.
- **Brightness tracks power**, not current alone. Same $I$ (series): bigger $R$ is brighter. Same $\Delta V$ (parallel): smaller $R$ is brighter.

**Example A: Identical bulbs: A in series with the parallel pair B, C.** B and C each carry half of A's current.
$$\frac{P_A}{P_B}=\frac{I^2R}{(I/2)^2R}\quad\Rightarrow\quad\boxed{P_A=4P_B}$$
Unscrew C: $R_{\text{tot}}$ goes $1.5R\to2R$, so A dims ($I_A\times\frac34$) but B brightens ($I_B\times\frac32$).

###### 11.5 Compound Direct Current Circuits
**Focus question:** How do you collapse a network, and what do real batteries and meters change?
- Series (same $I$): $R_{\text{eq}}=\sum R_i$. Parallel (same $\Delta V$): $1/R_{\text{eq}}=\sum1/R_i$; adding a parallel path always **lowers** $R_{\text{eq}}$.
- Real battery = ideal emf $\mathcal E$ in series with internal $r$: $\Delta V_{\text{terminal}}=\mathcal E-Ir$. $\mathcal E$ is the terminal voltage only when $I=0$. Wire resistance may be ignored only if other resistors are present.
- Ammeter: **in series**, ideal $R=0$. Voltmeter: **in parallel** (across the element), ideal $R=\infty$. Real meters change the circuit they measure.

> **[Figure]** Battery with internal resistance r (dashed box) driving R; ammeter in series, voltmeter in parallel with R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-11/figures/u11-notes_meters.png))

**Example A: $\mathcal E=9.0$ V, $r=0.50$ Ω, $R=4.0$ Ω.** Same current through $r$ and $R$ (series).
$$I=\frac{\mathcal E}{R+r}=2.0\ \text{A},\quad \Delta V_{\text{term}}=\mathcal E-Ir\quad\Rightarrow\quad\boxed{\Delta V_{\text{term}}=8.0\ \text{V}}$$

###### 11.6 Kirchhoff's Loop Rule
**Focus question:** How does energy conservation constrain a loop?
- $\sum\Delta V=0$ around any closed loop (energy conservation: $\Delta U_E=q\Delta V$, a charge returns to its starting potential).
- Signs, walking **with** your chosen current: resistor $-IR$; battery $-\to+$ terminal $+\mathcal E$; capacitor $+$ plate $\to-$ plate $-q/C$. Walking against the current flips the resistor sign.
- A graph of $V$ vs position around a loop: jumps up at the battery, steps down across each resistor, flat along wires.

###### 11.7 Kirchhoff's Junction Rule
**Focus question:** How does charge conservation constrain a node?
- $\sum I_{\text{in}}=\sum I_{\text{out}}$: charge isn't stored at a node. Guess directions; a negative answer just means the current flows the other way. Two-loop worked setup: the derivations section.

###### 11.8 Resistor–Capacitor (RC) Circuits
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

##### Unit 11 derivations (exam-expected only)

On the sheet: $I=dq/dt$, $I=\int\vec J\cdot d\vec A$, $\vec E=\rho\vec J$, $R=\rho\ell/A$, $I=\Delta V/R$, $P=I\Delta V$, series/parallel rules, $\tau=R_{\text{eq}}C_{\text{eq}}$. **Not** on the sheet: the loop/junction rules, the RC solutions $q(t)$, $I(t)$. All results checked with SymPy.

---
###### u11-deriv-resistance: $R=\rho\ell/A$ from $\vec E=\rho\vec J$, and non-uniform cases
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
###### u11-deriv-equivalent-resistance: series and parallel
- **Series:** same $I$; loop rule: $\Delta V=IR_1+IR_2+\dots=I\sum R_i\Rightarrow\boxed{R_{\text{eq}}=\sum R_i}$.
- **Parallel:** same $\Delta V$; junction rule: $I=\dfrac{\Delta V}{R_1}+\dfrac{\Delta V}{R_2}+\dots\Rightarrow\boxed{\dfrac1{R_{\text{eq}}}=\sum\dfrac1{R_i}}$. Two resistors: $R_{\text{eq}}=\dfrac{R_1R_2}{R_1+R_2}$.
- Limits: $N$ equal resistors in parallel → $R/N$ ✓; one parallel branch $\to0$ (short) → $R_{\text{eq}}\to0$ ✓.

###### u11-deriv-capacitor-combinations (Topic 11.8)
- **Parallel:** same $\Delta V$; charges add: $Q=C_1\Delta V+C_2\Delta V\Rightarrow\boxed{C_{\text{eq}}=\sum C_i}$.
- **Series:** the inner plates are an isolated conductor (net charge 0), so every capacitor holds the **same** $Q$. Voltages add: $\Delta V=\dfrac Q{C_1}+\dfrac Q{C_2}\Rightarrow\boxed{\dfrac1{C_{\text{eq}}}=\sum\dfrac1{C_i}}$.
- Limit: series pair with $C_2\to\infty$ gives $C_{\text{eq}}\to C_1$ (a huge capacitor acts like a wire) ✓. Check: series $C_{\text{eq}}$ is below the smallest $C_i$.

---
###### u11-deriv-terminal-voltage: battery with internal resistance
Real battery = ideal $\mathcal E$ in series with $r$, driving external $R$.
1. Loop rule (with the current): $\mathcal E-Ir-IR=0\Rightarrow I=\dfrac{\mathcal E}{R+r}$.
2. Terminal voltage = emf minus the drop inside: $\boxed{\Delta V_{\text{term}}=\mathcal E-Ir=\dfrac{\mathcal ER}{R+r}}$.
- Limits: $R\to\infty$ (open, or ideal voltmeter only): $\Delta V_{\text{term}}\to\mathcal E$ ✓. $R\to0$ (short): $I\to\mathcal E/r$, $\Delta V_{\text{term}}\to0$ ✓.
- Linearize for data (CR 2015 Q2): $\dfrac1{\Delta V_{\text{term}}}=\dfrac1{\mathcal E}+\dfrac r{\mathcal E}\cdot\dfrac1R$. Plot $1/\Delta V$ vs $1/R$: intercept $1/\mathcal E$, slope $r/\mathcal E$. Or $\Delta V$ vs $I$: slope $-r$, intercept $\mathcal E$.

---
###### u11-deriv-two-loop: Kirchhoff setup for a two-loop circuit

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
###### u11-deriv-rc-charging: charging from the differential equation

> **[Figure]** RC circuit: battery emf E, two-way switch S (a = charging, b = discharging with battery removed), resistor R carrying I, capacitor C with +q on the top plate ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-11/figures/u11-deriv-rc-circuit.png))

Switch to a at $t=0$, capacitor uncharged. Current $I=+dq/dt$ (charge piling onto the $+$ plate).
1. Loop rule: $\boxed{\mathcal E-R\dfrac{dq}{dt}-\dfrac qC=0}$ ← if asked to "write the differential equation", **stop here** (CR 2023 Q3, 2024 Q2).
2. Separate: $\dfrac{dq}{C\mathcal E-q}=\dfrac{dt}{RC}$. Integrate $0\to q$, $0\to t$: $-\ln\dfrac{C\mathcal E-q}{C\mathcal E}=\dfrac t{RC}$.
$$\boxed{q(t)=C\mathcal E\left(1-e^{-t/RC}\right)},\quad\boxed{I(t)=\frac{dq}{dt}=\frac{\mathcal E}Re^{-t/RC}},\quad\boxed{\Delta V_C(t)=\mathcal E\left(1-e^{-t/RC}\right)}$$
- $t=0$: $q=0$, $I=\mathcal E/R$ (capacitor = wire). $t\to\infty$: $I\to0$, $q\to C\mathcal E$ (capacitor = open) ✓.
- $\tau=RC$: units Ω·F = (V/A)(C/V) = C/A = s ✓. At $t=\tau$, $q=0.63\,C\mathcal E$; at $5\tau$, 99.3%. Never exactly full.
- Check by substitution: $R\cdot\frac{\mathcal E}Re^{-t/\tau}+\mathcal E(1-e^{-t/\tau})=\mathcal E$ ✓.

###### u11-deriv-rc-discharging: discharging
Switch to b at $t=0$, $q(0)=Q_0=C\Delta V_0$. Now the capacitor drives the current, so $I=-dq/dt$ (charge leaving the plates).
1. Loop rule: $\dfrac qC-IR=0\Rightarrow\boxed{R\dfrac{dq}{dt}+\dfrac qC=0}$. (Sign errors here are the most common loss, CR 2019 Set 2 Q1.)
2. $\dfrac{dq}q=-\dfrac{dt}{RC}\Rightarrow\boxed{q(t)=Q_0e^{-t/RC}},\ \boxed{I(t)=\dfrac{\Delta V_0}Re^{-t/RC}},\ \boxed{\Delta V_C=\Delta V_0e^{-t/RC}}$.
- $t=0$: $I=\Delta V_0/R$ (use the capacitor's voltage, not the battery's). $t\to\infty$: all zero ✓. At $t=\tau$: 37% left. Half-life $t_{1/2}=\tau\ln2\approx0.69\tau$.
- Linearize (CR 2013 Q2, 2022 Set 1 & Set 2 Q2): $\ln\Delta V_C=\ln\Delta V_0-\dfrac1{RC}t$. Plot $\ln\Delta V_C$ vs $t$: straight line, slope $-1/RC$.
- Several resistors/capacitors: replace by $R_{\text{eq}}$ (what the capacitor "sees" with ideal batteries replaced by wires) and $C_{\text{eq}}$.

###### u11-deriv-rc-energy: energy delivered vs stored (charging)
1. Battery work: every bit of charge is pushed through $\mathcal E$: $W_{\text{batt}}=\int\mathcal EI\,dt=\mathcal EQ_f=C\mathcal E^2$.
2. Stored at the end: $U_C=\tfrac12Q\Delta V=\tfrac12C\mathcal E^2$.
3. Dissipated in $R$: $\displaystyle\int_0^\infty I^2R\,dt=\frac{\mathcal E^2}R\int_0^\infty e^{-2t/RC}dt=\frac{\mathcal E^2}R\cdot\frac{RC}2=\tfrac12C\mathcal E^2$.
$$\boxed{W_{\text{batt}}=C\mathcal E^2=\underbrace{\tfrac12C\mathcal E^2}_{\text{stored}}+\underbrace{\tfrac12C\mathcal E^2}_{\text{heat in }R}}$$
- Half is lost **whatever $R$ is** (smaller $R$: bigger current, shorter time; the product doesn't change). Limit check: energy balance holds for any $R$ ✓.
- Discharge: all of $\tfrac12C\Delta V_0^2$ ends up as heat in the resistors. Use $U_i-U_f$, not an integral of power (CR 2023 Q3).

##### Unit 11 formula sheet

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

##### Unit 11 common mistakes (wrong → right)

###### Capacitors in circuits (the biggest point-losers)
1. **Open/short at the wrong time.** ✗ Uncharged capacitor at $t=0$ blocks current → ✓ it acts like a **wire** at $t=0$ (shorting anything in parallel with it) and like an **open switch** after a long time (CR 2008 Q2, 2017 Q2, 2021 Q1).
2. ✗ Steady state: capacitor voltage = battery emf → ✓ $\Delta V_C$ = voltage across the element(s) its branch is in parallel with, from a resistor divider (CR 2010 Q2).
3. ✗ "$\tau$ is the time to fully charge" → ✓ at $t=\tau$ it is only 63% charged (37% left when discharging). An exponential never reaches its asymptote; ~99% at $5\tau$ (CR 2017 Q2).
4. ✗ $\tau$ unchanged when the discharge path has different resistors → ✓ $\tau=R_{\text{eq}}C$ with the $R_{\text{eq}}$ of *that* path; bigger $R$ → slower (CR 2017 Q2, 2021 Q1).
5. ✗ No battery in the loop, so no current → ✓ a charged capacitor drives current as it discharges (CR 2017 Q2).
6. ✗ Current right after switching to discharge $=\mathcal E/R$ or 0 → ✓ $I_0=\Delta V_C(0)/R$; capacitor voltage can't jump (CR 2019 Set 2 Q1).
7. ✗ Charge on one plate = half the total → ✓ plates carry $+Q$ and $-Q$; "charge on the capacitor" means $Q$ (CR 2011 Q2).
8. ✗ Two capacitors sharing charge: each ends with the battery voltage, or charge lost → ✓ total $Q$ is conserved; final $\Delta V$ equal, so $Q$ splits in the ratio of $C$ ($Q_0/3$ and $2Q_0/3$ for $C$ and $2C$) (CR 2023 Q3).
9. ✗ Series capacitors: $C_{\text{eq}}=C_1+C_2$ (resistor rule) → ✓ series: $1/C_{\text{eq}}=\sum1/C_i$, same $Q$ on each; parallel adds.

###### RC differential equation and graphs
10. ✗ Asked to "write the differential equation" → quote $q=C\mathcal E(1-e^{-t/RC})$ → ✓ start from the loop rule, write $\mathcal E-R\,dq/dt-q/C=0$, and **stop** (CR 2022 Set 1 Q2, 2023 Q3, 2024 Q2).
11. ✗ Discharge DE $\frac qC+IR=0$ combined with $I=-\frac{dq}{dt}$ (gives $\frac qC-R\frac{dq}{dt}=0$, a *growing* exponential) → ✓ keep the signs consistent: $\frac qC-IR=0$ with $I=-\frac{dq}{dt}$, giving $R\frac{dq}{dt}+\frac qC=0$. A sign slip loses the point (CR 2019 Set 2 Q1).
12. ✗ Charging $q(t)$ drawn concave up, current drawn as a straight line → ✓ $q$ rises concave **down** to a dashed asymptote $C\mathcal E$; $I$ decays from a labeled $\mathcal E/R$ (CR 2011 Q2, 2012 Q2, 2023 Q3).
13. ✗ Graph with no starting value or asymptote marked → ✓ label $I_0$, $Q_f$ (as value or expression) and draw the asymptote dashed (CR 2019 Set 2 Q1, 2023 Q3).
14. ✗ Linearize discharge with $1/V$ vs $t$ or $V^2$ vs $t$ → ✓ $\ln V$ vs $t$, slope $-1/RC$ (CR 2013 Q2).
15. ✗ Slope from two raw data points, or "slope = y-label/x-label" → ✓ slope of the best-fit line, from two marked points on it (CR 2013 Q2, 2014 Q1, 2022 Set 1 Q2).
16. ✗ Charging-circuit settings change the discharge curve → ✓ during discharge the battery is out of the loop; only that loop's $R$ and $C$ matter (CR 2022 Set 1 Q2).
17. ✗ Energy dissipated by integrating $I^2R$ when it isn't needed → ✓ $E_{\text{diss}}=U_i-U_f$ of the capacitors (CR 2023 Q3). Charging from a battery: half of $C\mathcal E^2$ is lost in $R$, for any $R$.
18. ✗ $U=CV^2$ (no ½), or $U$ depends only on $C$ → ✓ $U=\frac12C\Delta V^2=Q^2/2C$; decide whether $Q$ or $\Delta V$ is fixed (CR 2010 Q2, 2023 Q3).

###### Loop and junction rules
19. **Loop-rule signs.** ✗ $+IR$ when walking with the current, or $+\mathcal E$ walking $+\to-$ → ✓ with the current: $-IR$; battery $-\to+$: $+\mathcal E$ (CR 2015 Q2).
20. ✗ The same $I$ in every resistor term of a multi-loop equation → ✓ one current per **branch**, linked by the junction rule (CR 2008 Q2).
21. ✗ Negative answer for a current → redo the problem → ✓ it just flows opposite to your arrow; keep the sign in later equations.
22. ✗ Simultaneous equations solved in one hidden step (or "by matrix") → ✓ show the substitution; most lost points here were algebra (CR 2019 Set 1 Q2).
23. ✗ Current is "used up" in a resistor → ✓ current in = current out; *energy* is transferred, not charge (CR 2015 Q2).
24. ✗ Battery voltage across every device → ✓ only elements directly across the battery get $\mathcal E$; mark equipotential nodes to see what's in parallel (CR 2021 Q1, 2009 Q3).

###### Power, brightness, resistance
25. ✗ Brighter bulb = more current, period → ✓ brightness ∝ $P$: in series (same $I$) larger $R$ is brighter; in parallel (same $\Delta V$) smaller $R$ is brighter.
26. ✗ $P=I^2R$ using some other branch's current, or $\mathcal E^2/R$ when other resistors share the loop → ✓ use that element's own $I$ or $\Delta V$ (CR 2010 Q3).
27. ✗ Found $I$, then multiplied by the wrong $R$ for a voltage (or gave $\Delta V$ when $I$ was asked) → ✓ $\Delta V_k=I_kR_k$ for the same element; reread the question (CR 2008 Q2, 2019 Set 1 Q2).
28. ✗ Power vs energy confused → ✓ $P$ in W is a rate; energy $=\int P\,dt$ (CR 2015 Q3, 2017 Q2).
29. ✗ $R=\rho L/A$ with surface area or diameter → ✓ cross-sectional $A=\pi d^2/4$; from an $R$ vs $L$ graph, $\rho=\text{slope}\times A$ (CR 2025 Q3).
30. ✗ $I$ vs $\Delta V$ slope $=R$ → ✓ slope $=1/R$; check which variable is on which axis (CR 2014 Q1, 2015 Q2).
31. ✗ Non-uniform $\rho$: $R=\rho_{\text{max}}L/A$ → ✓ integrate $R=\int\rho\,dx/A$ (series slices).

###### Batteries and meters
32. ✗ emf and current confused ("the battery supplies 9 V of current") → ✓ emf is energy per charge (V); the current depends on the whole circuit; don't write an emf where a current belongs, e.g. $BLv$ is an emf, $I=BLv/R$ (CR 2014, 2025).
33. ✗ Terminal voltage $=\mathcal E$ always → ✓ $\mathcal E-Ir$ while delivering current; equals $\mathcal E$ only when $I=0$ (CR 2015 Q2).
34. **Meter placement.** ✗ Voltmeter in series / ammeter in parallel → ✓ ammeter **in series** (ideal 0 Ω), voltmeter **in parallel** across the element (ideal ∞ Ω) (CR 2017 Q3, 2022 Set 1 & Set 2 Q2, 2024 Q2, 2025 Q3).
35. ✗ "Nonideal meter" ignored → ✓ real ammeter adds series $R$ (lowers $I$); real voltmeter draws current (lowers measured $\Delta V$). Say which way the reading shifts (CR 2022 Set 2 Q2).
36. ✗ Procedure that only describes analysis, or uses equipment not listed → ✓ say where each meter goes, what you vary, what you record, until steady state (CR 2024 Q2, 2025 Q3).
37. ✗ One-loop "RC" circuit drawn when it must charge *and* discharge → ✓ include a two-way switch (or second switch) that removes the battery for discharge (CR 2022 Set 1 & Set 2 Q2).

#### Unit 11 problems (in increasing difficulty)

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

##### u11-wp-01 — A copper wire that narrows

Tier 1 · CED 11.1, 11.3, 11.4 · current-density-resistivity, circuit-power, qualitative-justification · ~12 min

A copper wire carries a steady current $I=3.0$ A from end $P$ to end $Q$. Section 1 (from $P$ to the joint $M$) has diameter $2.0$ mm; Section 2 (from $M$ to $Q$) has diameter $1.0$ mm. Each section is $2.0$ m long. For copper, the density of free electrons is $n=8.5\times10^{28}\ \text{m}^{-3}$ and the resistivity is $\rho=1.7\times10^{-8}\ \Omega\cdot\text{m}$. Use $e=1.60\times10^{-19}$ C.

> **[Figure]** A wire made of a thick section 1 (diameter 2.0 mm, length 2.0 m, from P to M) joined to a thin section 2 (diameter 1.0 mm, length 2.0 m, from M to Q); current I enters at P and leaves at Q ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-01_setup.png))

**(a)** (i) Indicate whether the current in Section 2 is greater than, less than, or equal to the current in Section 1. Justify your answer.
(ii) Calculate the magnitude of the current density in each section. State the direction of $\vec J$ and the direction in which the electrons drift.

**(b)** Calculate the drift speed of the electrons in each section.

**(c)** (i) Calculate the magnitude of the electric field inside the copper in each section.
(ii) Calculate the potential difference $V_P-V_Q$ between the ends of the wire.
(iii) Calculate the rate at which thermal energy is produced in each section, and indicate which section gets warmer per meter of length.

##### u11-wp-02 — Four identical bulbs

Tier 1 · CED 11.4, 11.5 · kirchhoff, circuit-power, qualitative-justification · ~12 min

Four identical light bulbs A, B, C and D are connected to an ideal $12$ V battery as shown. Treat each bulb as an ohmic resistor of resistance $6.0\ \Omega$.

> **[Figure]** Bulb A in series with the battery; after A the circuit splits into two branches: bulb B alone, and bulbs C and D in series ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-02_setup.png))

**(a)** Calculate the equivalent resistance of the four bulbs and the current in the battery.

**(b)** Calculate the power dissipated in each bulb, and rank the bulbs from brightest to dimmest. If two bulbs have the same brightness, state so.

**(c)** Bulb D is unscrewed from its socket, which leaves a gap in that branch.
(i) Indicate whether bulb A becomes brighter, dimmer, or stays the same, and whether bulb B becomes brighter, dimmer, or stays the same. Justify your answers without calculating numerical values.
(ii) Calculate the new power in bulb A and in bulb B to confirm your answers to (c)(i).

##### u11-wp-03 — An unbalanced bridge

Tier 2 · CED 11.5, 11.6, 11.7 · kirchhoff, circuit-power, qualitative-justification, limiting-case-check · ~20 min

Five resistors are connected to an ideal $12$ V battery as shown. Point a is connected to the positive terminal and point b to the negative terminal. Resistor $R_5$ connects points c and d.

> **[Figure]** Bridge circuit: from node a, R1 = 2.0 ohm goes up to node c and R3 = 4.0 ohm goes down to node d; from c, R2 = 4.0 ohm goes to node b; from d, R4 = 2.0 ohm goes to node b; R5 = 4.0 ohm connects c and d; a 12 V battery connects a (+) and b (-) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-03_setup.png))

**(a)** Indicate whether the current in $R_5$ is directed from c to d, from d to c, or is zero. Justify your answer without solving Kirchhoff's equations. (Hint: think about the potentials of c and d if $R_5$ were removed.)

**(b)** Write a complete set of equations, using Kirchhoff's junction and loop rules, that could be solved for the currents in the circuit. Then solve them to calculate the current in each of the five resistors.

**(c)** Calculate the equivalent resistance of the network between a and b, and the power delivered by the battery.

**(d)** Determine the resistance to which $R_4$ alone must be changed so that the current in $R_5$ is zero.

##### u11-wp-04 — Finding a battery's emf and internal resistance

Tier 2 · CED 11.4, 11.5 · kirchhoff, circuit-power, limiting-case-check · ~18 min

A battery has unknown emf $\mathcal E$ and internal resistance $r$. It is connected through an ammeter to a load resistor $R$, with a voltmeter across $R$, as shown. Unless stated otherwise the meters are ideal.

> **[Figure]** Battery drawn as an ideal emf in series with internal resistance r inside a dashed box with terminals X and Y; X connects through an ammeter to a load resistor R; a voltmeter is connected across R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-04_setup.png))

With $R=4.0\ \Omega$ the voltmeter reads $8.0$ V. With $R=1.5\ \Omega$ it reads $6.0$ V.

**(a)** Calculate $\mathcal E$ and $r$.

**(b)** For $R=4.0\ \Omega$, calculate the power delivered to the load, the power dissipated inside the battery, and the fraction of the battery's output that reaches the load.

**(c)** Derive an expression for the power $P_R$ delivered to the load as a function of $R$, in terms of $\mathcal E$, $r$ and $R$. Use it to determine the value of $R$ that makes $P_R$ as large as possible, and calculate that maximum power.

**(d)** The ideal ammeter is replaced by a real ammeter with resistance $0.20\ \Omega$, and $R=4.0\ \Omega$ again. Calculate the new ammeter and voltmeter readings. Explain why the ammeter's reading is no longer the current that flowed before it was inserted.

##### u11-wp-05 — Charging a capacitor through a resistor

Tier 2 · CED 11.8 · rc-circuit, differential-equation, capacitor-energy, limiting-case-check · ~20 min

An ideal battery of emf $\mathcal E=9.0$ V, a resistor $R=20$ kΩ, an initially uncharged capacitor $C=50\ \mu$F and an open switch S are connected in series as shown. The switch is closed at $t=0$.

> **[Figure]** Series loop: battery 9.0 V, switch S, resistor 20 kilo-ohm, capacitor 50 microfarad ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-05_setup.png))

**(a)** Calculate the current in the resistor immediately after the switch is closed, and the charge on the capacitor a long time after.

**(b)** Starting from Kirchhoff's loop rule, derive the differential equation for the charge $q(t)$ on the capacitor, and solve it to obtain $q(t)$ in terms of $\mathcal E$, $R$, $C$ and $t$.

**(c)** Calculate the time at which the potential difference across the capacitor is $6.0$ V.

**(d)** After a long time, calculate (i) the total work done by the battery, (ii) the energy stored in the capacitor, and (iii) the total energy dissipated in the resistor.

**(e)** The fully charged capacitor is disconnected and then connected across a $40$ kΩ resistor. Calculate the time it takes for the stored energy to fall to 10% of its initial value.

##### u11-wp-06 — Resistors whose cross-section or resistivity changes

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

##### u11-wp-07 — Charging a capacitor network that is shunted by a resistor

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

##### u11-wp-08 — A capacitor charged by a nonideal battery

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

##### u11-wp-09 — Where the capacitor's energy goes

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

##### u11-wp-10 — Measuring capacitance from the discharge of a capacitor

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

### Unit 12 — Magnetic Fields and Electromagnetism

#### Unit 12 notes

##### Unit 12: Magnetic Fields and Electromagnetism (concepts)

Quick reference. Full derivations: the derivations section. Traps: the common mistakes section. $\otimes$ = into the page, $\odot$ = out of the page. $\mu_0=4\pi\times10^{-7}$ T·m/A; 1 T = 1 N/(A·m).

###### 12.1 Magnetic Fields
**Focus question:** What makes a magnetic field, and what does it do to magnets and materials?
- $\vec B$ is a vector field that pushes on **moving** charges, currents and magnetic materials. Sources are dipoles (spinning/circulating charge), never monopoles: a broken magnet gives two magnets.
- Field lines are closed loops: out of N, into S outside a magnet, S → N inside. So $\oint\vec B\cdot d\vec A=0$ through **any** closed surface (Gauss's law for magnetism, Maxwell's 2nd equation).
- A dipole (compass, current loop) in $\vec B$ twists to line up with the field. Like poles repel, unlike attract; a dipole's field weakens with distance. Earth ≈ a dipole.
- Materials: ferromagnets (Fe, Ni, Co) align domains and can stay magnetized; paramagnets (Al, Ti, Mg) align weakly, then lose it; every material is weakly diamagnetic (opposes $\vec B$). Permeability measures how much a material magnetizes; vacuum has the constant $\mu_0$, matter's $\mu$ is not a constant.
- *Extension (not CED-named):* a loop with $N$ turns, current $I$, area $A$ has $\mu=NIA$ (normal by the right-hand curl), and $\tau=\mu B\sin\theta$ turns it toward alignment.

**Example A: Closed box around the N end of a bar magnet; 3.0 mWb leaves through the five faces in the air.** The magnet itself passes through the sixth face, and inside the magnet $\vec B$ runs S → N, into the box. Lines are closed, so $\oint\vec B\cdot d\vec A=0$.
$$\Phi_6+3.0\text{ mWb}=0\quad\Rightarrow\quad\boxed{\Phi_6=-3.0\text{ mWb (flux enters through the magnet)}}$$

###### 12.2 Magnetism and Moving Charges
**Focus question:** What force does $\vec B$ put on a moving charge, and what field does the charge make?
- $\vec F_B=q\,\vec v\times\vec B$, size $|q|vB\sin\theta$. Right hand for $+q$; **flip it for $-q$**. No force if $v=0$ or $\vec v\parallel\vec B$.
- $\vec F_B\perp\vec v$ always, so it **does no work**: speed and KE stay constant; only the direction changes.
- $\vec v\perp$ uniform $\vec B$ → circle: $|q|vB=mv^2/r$ gives $r=mv/|q|B$, $T=2\pi m/|q|B$ (period independent of speed). A $\vec v$ component along $\vec B$ makes a helix. (Circular motion is not named in the CED; it is Newton's 2nd law applied to 12.2.B.)
- $\vec E$ and $\vec B$ act independently: $\vec F=q\vec E+q\vec v\times\vec B$. Crossed fields pass undeflected only the speed $v=E/B$ (velocity selector).
- Hall effect (CED: describe it): in a current-carrying strip in $\vec B$, carriers are pushed to one side; the separated charge makes a transverse $\Delta V$. Its sign tells you the carriers' sign.
- A moving charge makes $\vec B\perp$ both $\vec v$ and $\vec r$, largest when $\vec v\perp\vec r$, zero straight ahead or behind.

> **[Figure]** Positive charge moving +x in a field into the page: force +y, counterclockwise circle of radius mv/|q|B; a negative charge would circle clockwise ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-12/figures/u12-notes_charge-paths.png))

**Example A: Proton, $v=2.0\times10^6$ m/s, $\perp B=0.50$ T.** Magnetic force is the centripetal force.
$$r=\frac{mv}{eB}=\frac{(1.67\times10^{-27})(2.0\times10^6)}{(1.60\times10^{-19})(0.50)}\quad\Rightarrow\quad\boxed{r\approx4.2\text{ cm}}$$
**Example B: Electron moving $+x$, $\vec B$ along $+z$.** $\hat x\times\hat z=-\hat y$, then flip for $-e$.
$$\boxed{\vec F_B\text{ along }+\hat y,\ \ |F|=evB}$$

###### 12.3 Magnetic Fields of Current-Carrying Wires and the Biot–Savart Law
**Focus question:** What field does a current make, and what force does a field put on a current?
- Biot–Savart: $d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\vec\ell\times\hat r}{r^2}$, $\hat r$ from the element to the point. Vector integral: cancel by symmetry first.
- $\vec B$ circles **around** a wire (right thumb along $I$, fingers curl with $\vec B$); never along, toward or away from it.
- CED boundary: compute only on the perpendicular bisector of a straight segment, on a loop's axis, or at the centre of an arc. Straight leads aimed at the point add zero ($d\vec\ell\parallel\hat r$).
- Force on a wire: $\vec F=\int I\,d\vec\ell\times\vec B$; straight wire in uniform $\vec B$: $F=ILB\sin\theta$. Any wire in uniform $\vec B$ feels the same force as the straight wire joining its ends; a closed loop in uniform $\vec B$ feels zero net force.
- Parallel currents attract, antiparallel repel: $F/\ell=\mu_0I_1I_2/2\pi d$.

**Example A: Semicircle of radius $R$ with straight leads; field at the centre.** Leads point at the centre (zero); every arc element is $\perp\hat r$ at distance $R$, and its contribution is the same: $B=\frac{\mu_0I}{4\pi R^2}(\pi R)$.
$$\boxed{B=\frac{\mu_0I}{4R}}\qquad(\text{full loop: }\mu_0I/2R)$$
**Example B: Two long parallel wires 4.0 cm apart, 10 A each, same direction.** Each sits in the other's field $\mu_0I/2\pi d$.
$$\frac{F}{\ell}=\frac{(4\pi\times10^{-7})(10)(10)}{2\pi(0.040)}\quad\Rightarrow\quad\boxed{5.0\times10^{-4}\text{ N/m, attractive}}$$

###### 12.4 Ampère's Law
**Focus question:** When can symmetry give $B$ without integrating over the source?
- $\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$ around **any** closed loop; it solves for $B$ only where $B$ is constant and tangent along the loop (CED boundary: long straight wires, long solenoids, slabs and cylinders carrying current density).
- Wire → circle; solenoid → rectangle, one side inside; slab → rectangle straddling it. $I_{\text{enc}}=\int\vec J\cdot d\vec A$ ($dA=2\pi r\,dr$) when $J$ varies; currents in opposite directions subtract.
- Results: wire outside $\mu_0I/2\pi r$; uniform wire inside $\mu_0Ir/2\pi R^2$; solenoid inside $\mu_0nI$ ($n$ = turns per metre), outside ≈ 0. Net field from several sources: add vectors.
- Maxwell's 4th equation adds $\mu_0\varepsilon_0\,d\Phi_E/dt$: a changing $\vec E$ also makes $\vec B$. Qualitative only (CED boundary).

> **[Figure]** B(r): uniform-J wire rises like r then falls like 1/r; J proportional to r rises like r^2; coax rises, falls like 1/r, drops to zero at the outer surface ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-12/figures/u12-notes_B-vs-r.png))

**Example A: Long wire, radius $R$, uniform $J$, current $I$; field inside.** Circle of radius $r<R$, coaxial: $B$ same everywhere on it and tangent; encloses fraction $r^2/R^2$.
$$B(2\pi r)=\mu_0I\frac{r^2}{R^2}\quad\Rightarrow\quad\boxed{B=\frac{\mu_0Ir}{2\pi R^2}}$$
**Example B: Solenoid, 2000 turns/m, 3.0 A.**
$$B=\mu_0nI=(4\pi\times10^{-7})(2000)(3.0)\quad\Rightarrow\quad\boxed{B\approx7.5\times10^{-3}\text{ T}}$$

##### Unit 12 derivations (exam-expected only)

Scope: CED 12.3 boundary (Biot–Savart only on a segment's perpendicular bisector, a loop's axis, an arc's centre) and 12.4 boundary (Ampère only for long wires, long solenoids, current-carrying slabs and cylinders). Items marked *extension* are standard applications that the CED does not name. All results checked with SymPy.

---
###### u12-deriv-charge-in-B: circular motion, velocity selector, Hall voltage
Charge $q$, mass $m$, speed $v\perp$ uniform $\vec B$.
1. $\vec F_B\perp\vec v$, constant size $|q|vB$ → uniform circular motion (no work, so $v$ is constant).
2. Newton's 2nd law, centripetal: $|q|vB=\dfrac{mv^2}{r}$ $\Rightarrow\ \boxed{r=\dfrac{mv}{|q|B}}$, $\boxed{T=\dfrac{2\pi r}{v}=\dfrac{2\pi m}{|q|B}}$.
3. Crossed $\vec E$ and $\vec B$, forces opposite: no deflection when $qE=qvB$ $\Rightarrow\ \boxed{v=E/B}$ (independent of $q$ and $m$).
4. *Extension (CED treats Hall qualitatively):* carriers drift at $v_d$ in a strip of width $w$; charge piles up on one edge until $qE_H=qv_dB$, so $\Delta V_H=E_Hw=\boxed{v_dBw}$.
- Units: $mv/qB$ = (kg·m/s)/(C·N/(A·m)) = (kg·m/s)/(N·s/m) = m ✓.
- Limit: $B\to0\Rightarrow r\to\infty$ (straight line) ✓. Faster particle → bigger circle, same $T$.
- If the charge enters after accelerating from rest through $\Delta V$: $\frac12mv^2=|q|\Delta V$ first, then $r=\frac1B\sqrt{2m\Delta V/|q|}$.

###### u12-deriv-force-on-wire: force on a current, and between parallel wires
1. Charge $dq$ in length $d\ell$ moving at $v_d$: $dq\,\vec v_d=I\,d\vec\ell$, so $d\vec F=I\,d\vec\ell\times\vec B$ and $\vec F=\int I\,d\vec\ell\times\vec B$.
2. Straight wire, uniform $\vec B$: $\boxed{F=ILB\sin\theta}$, direction $\vec L\times\vec B$.
3. Any shape in **uniform** $\vec B$: $\int d\vec\ell$ = vector from start to end, so $\vec F=I\vec L_{\text{ends}}\times\vec B$. Semicircle of radius $R$, $\vec B\perp$ its plane: $\boxed{F=I(2R)B}$. Closed loop: $\vec F=0$.
4. Parallel wires distance $d$: wire 2 sits in $B_1=\mu_0I_1/2\pi d$, perpendicular to it: $\boxed{\dfrac{F}{\ell}=\dfrac{\mu_0I_1I_2}{2\pi d}}$, attractive if currents are parallel.
- Units: $ILB$ = A·m·N/(A·m) = N ✓. Limit: $\theta=0$ (wire along $\vec B$) gives $F=0$ ✓.

###### u12-deriv-loop-torque: torque on a current loop (*extension*)
Rectangle $a\times b$, current $I$, in uniform $\vec B$; the normal $\hat n$ makes angle $\theta$ with $\vec B$; axis of rotation through the centre, parallel to sides $a$.
1. Net force is zero (closed loop). The two sides of length $a$ ($\perp\vec B$) each feel $F=IaB$, in opposite directions.
2. Lever arm of each is $\frac b2\sin\theta$: $\tau=2\,(IaB)\frac b2\sin\theta=IabB\sin\theta$.
$$\boxed{\tau=\mu B\sin\theta,\qquad \vec\tau=\vec\mu\times\vec B,\qquad \mu=NIA}$$
- Units: A·m²·T = N·m ✓. Limits: $\theta=0$ (aligned) gives $\tau=0$, stable, which is CED 12.1.B.2 "dipoles align with $\vec B$" ✓; maximum at $90^\circ$.

---
###### Biot–Savart recipe (what a reader rewards)

> **[Figure]** Biot–Savart setups: (a) straight segment with point P on the perpendicular bisector, all dB out of page; (b) arc of angle phi with radial leads, B at centre out of page; (c) loop axis with dB perpendicular to r and its axial component ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-12/figures/u12-deriv-biot_setups.png))

1. Pick $d\vec\ell$ and write $r$ in the integration variable. 2. Get the direction of $d\vec\ell\times\hat r$; state which components cancel. 3. $|d\vec\ell\times\hat r|=d\ell\sin\theta$ (angle between $d\vec\ell$ and $\hat r$). 4. Integrate, then units + a limit.

###### u12-deriv-bs-segment: straight segment, perpendicular bisector
Wire along $x\in[-L/2,L/2]$, current $+x$; P at distance $y$ (figure a).
1. Every $d\vec\ell\times\hat r$ points out of the page ($\odot$), so magnitudes add.
2. $\sin\theta=y/r$, $r=\sqrt{x^2+y^2}$: $dB=\dfrac{\mu_0I}{4\pi}\dfrac{y\,dx}{(x^2+y^2)^{3/2}}$.
3. $B=\dfrac{\mu_0Iy}{4\pi}\left[\dfrac{x}{y^2\sqrt{x^2+y^2}}\right]_{-L/2}^{L/2}$
$$\boxed{B=\frac{\mu_0IL}{4\pi y\sqrt{y^2+L^2/4}}}$$
- Units: $\mu_0I/\text{m}$ = T ✓. Limit $L\to\infty$: $\boxed{B=\mu_0I/2\pi y}$, the long-wire result (matches Ampère) ✓.

###### u12-deriv-bs-arc: arc at its centre
Arc of radius $R$, angle $\phi$ (radians), current $I$ (figure b).
1. $d\vec\ell\perp\hat r$ everywhere ($\sin\theta=1$), all at distance $R$, all $d\vec B$ the same direction ($\odot$ for counterclockwise $I$).
2. Radial leads: $d\vec\ell\parallel\hat r$, so they add 0.
$$B=\frac{\mu_0I}{4\pi R^2}\int_0^{\phi}R\,d\theta'\quad\Rightarrow\quad\boxed{B=\frac{\mu_0I\phi}{4\pi R}}$$
- Full loop $\phi=2\pi$: $\boxed{B=\mu_0I/2R}$ (CED derived equation) ✓; semicircle $\mu_0I/4R$. Units T ✓.

###### u12-deriv-bs-loop-axis: circular loop, on its axis
Loop radius $R$, P on the axis at distance $x$ (figure c).
1. Each $d\vec\ell\perp\hat r$, distance $r=\sqrt{x^2+R^2}$, so $dB=\dfrac{\mu_0I\,d\ell}{4\pi r^2}$.
2. $d\vec B\perp\vec r$; components $\perp$ the axis cancel in opposite pairs. Keep $dB_x=dB\cdot\dfrac{R}{r}$.
3. $r$ is constant around the loop and $\oint d\ell=2\pi R$:
$$B_x=\frac{\mu_0I}{4\pi}\frac{R}{r^3}(2\pi R)\quad\Rightarrow\quad\boxed{B=\frac{\mu_0IR^2}{2(x^2+R^2)^{3/2}}}$$
- Limits: $x=0$ gives $\mu_0I/2R$ ✓; $x\gg R$ gives $\mu_0IR^2/2x^3\propto1/x^3$ (dipole falloff, CED 12.1.B.1.iv) ✓.
- Note the axial factor is $R/r$ (not $x/r$ as for the charged ring's $E$): $d\vec B$ is perpendicular to $\vec r$.

---
###### Ampère's-law recipe

> **[Figure]** Amperian loops: circle of radius r around a wire; two circles in a coaxial cable (inside the core, outside everything); rectangle with one side inside a solenoid ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-12/figures/u12-deriv-amperian_loops.png))

1. State the symmetry and that $B$ is tangent and constant on the loop (or $\perp$ / zero on some sides). 2. Evaluate $\oint\vec B\cdot d\vec\ell$ as $B\times$(length). 3. Find $I_{\text{enc}}$ (integrate $J$ if it varies; opposite currents subtract). 4. Solve. 5. Units + a limit.

###### u12-deriv-ampere-wire: long straight wire, radius $R$, current $I$
Loop: coaxial circle radius $r$; $\oint\vec B\cdot d\vec\ell=B\,2\pi r$.
- **Outside ($r\ge R$):** $I_{\text{enc}}=I$ $\Rightarrow\ \boxed{B=\dfrac{\mu_0I}{2\pi r}}$.
- **Inside, uniform $J$:** $I_{\text{enc}}=I\dfrac{\pi r^2}{\pi R^2}$ $\Rightarrow\ \boxed{B=\dfrac{\mu_0Ir}{2\pi R^2}}$.
- **Inside, $J=\alpha r$:** $I_{\text{enc}}=\int_0^r\alpha s\,(2\pi s\,ds)=\frac23\pi\alpha r^3$ $\Rightarrow\ \boxed{B=\dfrac{\mu_0\alpha r^2}{3}}$; total $I=\frac23\pi\alpha R^3$.
- **Hollow tube $a<r<b$, total current $I$ uniform over the wall:** $I_{\text{enc}}=I\dfrac{r^2-a^2}{b^2-a^2}$.
  - $r<a$: $I_{\text{enc}}=0\Rightarrow B=0$.
  - $a<r<b$: $\boxed{B=\dfrac{\mu_0I}{2\pi r}\,\dfrac{r^2-a^2}{b^2-a^2}}$.
  - $r>b$: $I_{\text{enc}}=I\Rightarrow\boxed{B=\dfrac{\mu_0I}{2\pi r}}$. At $r=b$ the middle formula reduces to this ✓ and at $r=a$ it is $0$ ✓.
- Units: $\alpha$ is A/m³, so $\mu_0\alpha r^2$ = (T·m/A)(A/m³)(m²) = T ✓.
- Limit: inside and outside agree at $r=R$ in each case ($B$ is continuous) ✓.

###### u12-deriv-ampere-coax: coaxial cable
Solid core radius $a$ carries $I$ (uniform); thin or thick shell $b<r<c$ carries $I$ back.
- $r<a$: $\mu_0Ir/2\pi a^2$. $a<r<b$: $\boxed{\mu_0I/2\pi r}$ (only the core enclosed).
- $b<r<c$ (uniform shell): $I_{\text{enc}}=I-I\dfrac{r^2-b^2}{c^2-b^2}$ $\Rightarrow\ B=\dfrac{\mu_0I}{2\pi r}\dfrac{c^2-r^2}{c^2-b^2}$.
- $r>c$: $I_{\text{enc}}=I-I=0$ $\Rightarrow\ \boxed{B=0}$ (why coax doesn't leak field).
- Limits: shell formula gives $\mu_0I/2\pi b$ at $r=b$ and 0 at $r=c$ ✓.

###### u12-deriv-ampere-solenoid: long ideal solenoid
$n$ turns per metre, current $I$. Long-solenoid assumption: $\vec B$ inside is uniform and along the axis, $B\approx0$ outside.
1. Rectangle, side $\ell$ inside along the axis, opposite side outside (figure c).
2. Inside side: $B\ell$. Outside side: 0 ($B\approx0$). Two short sides: $\vec B\perp d\vec\ell$ inside, $B=0$ outside → 0.
3. $I_{\text{enc}}=(n\ell)I$: $B\ell=\mu_0n\ell I\ \Rightarrow\ \boxed{B=\mu_0nI}$.
- Independent of where the inside side sits → uniform field ✓. Units: (T·m/A)(1/m)(A) = T ✓. Direction: right hand curls with $I$, thumb gives $\vec B$.
- *Extension (not CED-named), toroid* with $N$ turns: circle of radius $r$ inside the core encloses $NI$: $B=\mu_0NI/2\pi r$; for a large toroid $N/2\pi r=n$, recovering $\mu_0nI$ ✓.

###### u12-deriv-ampere-slab: current-carrying slab (CED-named)
Slab of thickness $2h$ (infinite in $y,z$), uniform $J$ along $+z$, midplane $x=0$. Symmetry argument: split the slab into thin filaments along $z$. A filament at displacement $(\Delta x,\Delta y)$ from the filament *to* the field point gives $d\vec B\propto\hat z\times(\Delta x\,\hat x+\Delta y\,\hat y)=\Delta x\,\hat y-\Delta y\,\hat x$. So (i) $B_z=0$ (no $\hat z$ term); (ii) $B_x=0$, because filaments at $+\Delta y$ and $-\Delta y$ have equal $\Delta x$ and give opposite $x$ components that cancel; (iii) $B_y$ has the sign of $\Delta x$ for every filament, so at a point with $x>0$ the net effect is $+\hat y$ (outside every filament has $\Delta x>0$; inside, filaments on either side of the point cancel in mirror pairs and the surplus on the $x=0$ side wins) and $\vec B=+B\hat y$; on the $x<0$ side $\vec B=-B\hat y$ (thumb along $+z$, fingers curl toward $+y$ at $+x$). By mirror symmetry $B(-x)=B(x)$ in size.
1. Rectangle in the $xy$-plane, length $\ell$ along $y$, sides at $\pm x$; the sides along $x$ are $\perp\vec B$ → 0.
2. $\oint\vec B\cdot d\vec\ell=2B\ell$; $I_{\text{enc}}=J(2x)\ell$ inside, $J(2h)\ell$ outside.
$$\boxed{B=\mu_0Jx\ \ (|x|<h)},\qquad \boxed{B=\mu_0Jh\ \ (|x|\ge h,\ \text{independent of distance})}$$
- Limit: thin sheet with current per width $K=2hJ$: $B=\mu_0K/2$ ✓ (the magnetic twin of $\sigma/2\varepsilon_0$). Units T ✓.

##### Unit 12 formula sheet

"Sheet?" = printed on the official reference sheet (the equation sheet notes section). Anything marked **no**: memorize or re-derive (see the derivations section).

| Formula | Sheet? | Use when | Don't use when |
|---|---|---|---|
| $\displaystyle\oint\vec B\cdot d\vec A=0$ | yes | any closed surface: flux in = flux out | finding $B$ (it's a constraint, not a solver) |
| $\vec F_B=q\,\vec v\times\vec B$ | yes | moving point charge; $\lvert F\rvert=\lvert q\rvert vB\sin\theta$ | charge at rest ($F=0$); flip direction for $q<0$ |
| $\vec F=q\vec E+q\vec v\times\vec B$ | no | both fields present: forces add independently | — |
| $r=\dfrac{mv}{\lvert q\rvert B}$, $T=\dfrac{2\pi m}{\lvert q\rvert B}$ | no | $\vec v\perp$ uniform $\vec B$ (derive from $\lvert q\rvert vB=mv^2/r$) | $\vec v$ has a component along $\vec B$ (use $v_\perp$; helix) |
| $v=E/B$ | no | velocity selector: crossed fields, no deflection | fields not perpendicular |
| $\Delta V_H=v_dBw$ | no | Hall effect, only if a problem asks (CED: qualitative) | — |
| $d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\vec\ell\times\hat r}{r^2}$ | yes | segment bisector, loop axis, arc centre (CED list) | symmetric cases Ampère does faster (long wire, solenoid) |
| $\vec B=\dfrac{\mu_0}{4\pi}\dfrac{q\,\vec v\times\hat r}{r^2}$ | no | field of one moving charge (direction questions) | — |
| $\vec F=\displaystyle\int I\,d\vec\ell\times\vec B$; straight: $F=ILB\sin\theta$ | yes (integral) | force on wires; any shape in uniform $B$: use the end-to-end vector | $B$ varies along the wire (integrate) |
| $\dfrac{F}{\ell}=\dfrac{\mu_0I_1I_2}{2\pi d}$ | no | long parallel wires; same direction attract | short or non-parallel wires |
| $\tau=\mu B\sin\theta$, $\mu=NIA$ | no (extension) | torque on a loop in uniform $B$ | net **force** on a loop in uniform $B$ (it's 0) |
| $\displaystyle\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$ | yes | long wire, solenoid, slab, cylinder, coax | finite wires, loops, arcs (true but useless) |
| $I_{\text{enc}}=\displaystyle\int\vec J\cdot d\vec A$, $dA=2\pi r\,dr$ | yes (Unit 11) | non-uniform $J(r)$ | uniform $J$ (just $J\times$area) |
| Long wire: $B=\dfrac{\mu_0I}{2\pi r}$ | no (CED derived eq.) | outside any long straight wire | inside the wire; near the ends of a short wire |
| Inside uniform wire: $B=\dfrac{\mu_0Ir}{2\pi R^2}$ | no | $r<R$, uniform $J$ | non-uniform $J$ (redo $I_{\text{enc}}$) |
| Solenoid: $B=\mu_0nI$ | yes | inside a long solenoid; $n$ = turns per **metre** | outside ($\approx0$), near the ends; $N$ in place of $n$ |
| Loop centre $\dfrac{\mu_0I}{2R}$; arc $\dfrac{\mu_0I\phi}{4\pi R}$ | no (centre is a CED derived eq.) | at the centre only; $\phi$ in radians | off-centre points |
| Loop axis: $B=\dfrac{\mu_0IR^2}{2(x^2+R^2)^{3/2}}$ | no | on the axis only | off axis |
| Segment bisector: $B=\dfrac{\mu_0IL}{4\pi y\sqrt{y^2+L^2/4}}$ | no | finite straight wire, perpendicular bisector | other points (not in scope) |
| Slab: $\mu_0Jx$ inside, $\mu_0Jh$ outside; sheet $\mu_0K/2$ | no | wide flat conductor with uniform $J$ | narrow strips |
| Toroid: $B=\dfrac{\mu_0NI}{2\pi r}$ | no (extension) | inside the core | outside the core ($B=0$) |

Constant (on sheet): $\mu_0=4\pi\times10^{-7}$ T·m/A. Units: 1 T = 1 N/(A·m) = 1 N·s/(C·m).
Integral **not** on the sheet: $\int\frac{dx}{(x^2+a^2)^{3/2}}=\frac{x}{a^2\sqrt{x^2+a^2}}$ (segment bisector).

##### Unit 12 common mistakes (wrong → right)

###### Directions and right-hand rules
1. **Negative charge.** Electron moving $+x$, $\vec B$ along $+z$: ✗ force along $-y$ (from $\hat x\times\hat z$) → ✓ $+y$; do the right-hand rule, then **flip for $q<0$**. A charged particle problem where many forgot the particle was negative (CR 2019 Set 2 Q3).
2. **Field along the wire.** ✗ $\vec B$ of a wire points along $I$, or radially away → ✓ $\vec B$ circles around the wire (thumb along $I$, fingers curl); it has no component along, toward or away from the wire.
3. **Two rules, two steps.** ✗ "by the right-hand rule, the force is up" → ✓ first get $\vec B$ at the location (curl rule), then the force ($\vec v\times\vec B$ or $I\vec L\times\vec B$), and say which way each points (CR 2025 Q4: justifications that skipped the field directions lost credit).
4. ✗ Field direction drawn as a curved line far from the point → ✓ draw the tangent arrow **at** the point (CR 2011 Q3).
5. **Solenoid direction.** ✗ describing the coil's winding → ✓ curl right fingers with the **current**; thumb gives $\vec B$ inside (CR 2019 Set 1 Q3).
6. **Superposing two wires.** ✗ adding the two $B$ magnitudes (or subtracting them) without checking directions → ✓ find each wire's $\vec B$ direction at the point; antiparallel currents give fields in the **same** direction between the wires; perpendicular fields add as $\sqrt{B_1^2+B_2^2}$, not $B_1+B_2$ (CR 2025 Q4; CR 2018 Q3).
7. ✗ Parallel currents repel → ✓ parallel currents **attract**, antiparallel repel (opposite of "like charges repel").
8. ✗ "Magnetic force" and "magnetic field" used interchangeably → ✓ $\vec B$ is a field (T); $\vec F_B$ is a force (N) on something in it (CR 2018 Q3).

###### Magnetic force on charges
9. ✗ A charge at rest in $\vec B$ feels a magnetic force → ✓ $F_B=0$ for $v=0$; a stationary charge moves only if there is an $\vec E$ (CR 2011 Q3).
10. **No work.** ✗ $\vec B$ speeds the particle up or changes its KE → ✓ $\vec F_B\perp\vec v$, so $W=0$ and speed is constant; only direction changes.
11. ✗ "The path curves" → ✓ say **circular** (uniform $\vec B$, $\vec v\perp\vec B$) or semicircular in a half-space (CR 2019 Set 2 Q3).
12. ✗ Speed taken as given when it comes from acceleration → ✓ start from energy, $|q|\Delta V=\frac12mv^2$, then $|q|vB=mv^2/r$; carry the algebra to the end (CR 2019 Set 2 Q3).
13. ✗ Period depends on speed → ✓ $T=2\pi m/|q|B$; faster particles make bigger circles in the same time.
14. ✗ Using $v$ instead of $v_\perp$ when $\vec v$ is tilted to $\vec B$ → ✓ $r=mv_\perp/|q|B$; $v_\parallel$ is unchanged (helix).
15. ✗ Hall voltage from a memorized formula → ✓ CED wants the idea: carriers deflect sideways, charge builds up until $qE_H=qv_dB$.

###### Force and torque on wires
16. ✗ $F=ILB$ for a wire at angle $\theta$ to $\vec B$ → ✓ $F=ILB\sin\theta$; zero for a wire parallel to $\vec B$.
17. ✗ Net force on a closed loop in uniform $\vec B$ is nonzero → ✓ $\vec F=0$; only a torque (or a force if $B$ is non-uniform).
18. ✗ Semicircular wire: integrate the magnitude $\int IB\,d\ell=\pi RIB$ → ✓ components cancel; uniform $B$ gives $I(2R)B$ (end-to-end chord).

###### Biot–Savart
19. ✗ Trying Ampère's law for a loop, arc or finite segment → ✓ no symmetric Amperian loop exists; use Biot–Savart (CR 2008 Q3).
20. ✗ Arc element $r\,d\theta$ or wrong distance ($R/2$, $R$ for the wrong arc) → ✓ $d\ell=R\,d\theta$ with $R$ the arc's own radius (CR 2008 Q3).
21. ✗ Straight leads add to $B$ at the arc's centre → ✓ $d\vec\ell\parallel\hat r$ there, so they add 0.
22. ✗ Loop axis: integrate $dB$ as a scalar → ✓ keep only the axial part, $dB\cdot R/r$; scalar integration gives $\mu_0IR/2r^2$, wrong.
23. ✗ Biot–Savart for a long straight wire on an exam → ✓ Ampère is faster and readers prefer it; students rarely finish Biot–Savart (CR 2025 Q4).

###### Ampère's law
24. **Whole current inside.** Inside a uniform wire: ✗ $B\,2\pi r=\mu_0I$ → ✓ $I_{\text{enc}}=I\,r^2/R^2$, so $B=\mu_0Ir/2\pi R^2$ (CR 2011 Q3).
25. **Non-uniform $J$.** $J=\alpha r$: ✗ $I_{\text{enc}}=\alpha r\cdot\pi r^2$ → ✓ $\int_0^r\alpha s\,2\pi s\,ds=\frac23\pi\alpha r^3$.
26. ✗ Applying Ampère without enough symmetry (finite wire, square loop, a loop entering a field) → ✓ only long wires, long solenoids, slabs, cylinders (CR 2014 Q2; CR 2023 Set 1 Q2: Ampère confused with Faraday).
27. ✗ Not evaluating the line integral, or treating it as a surface integral → ✓ $\oint\vec B\cdot d\vec\ell=B\cdot2\pi r$ (circle) or $B\ell$ (one side of a rectangle) (CR 2011 Q3; CR 2019 Set 1 Q3).
28. ✗ Using $2\pi R$ (a fixed radius) or a loop around the wrong wire, $I_{\text{enc}}=2I$ → ✓ circle of radius $r$ through the field point, around the wire you're finding $B$ for (CR 2025 Q4).
29. ✗ No Amperian loop drawn for the solenoid → ✓ rectangle, one long side inside along the axis, one outside (CR 2019 Set 1 Q3).
30. ✗ $B=\mu_0NI$ for a solenoid → ✓ $\mu_0nI$, $n=N/\ell$ turns per metre (CR 2022 Set 2 Q3).
31. ✗ Coax outside: $B=\mu_0I/2\pi r$ → ✓ equal and opposite currents: $I_{\text{enc}}=0$, $B=0$.
32. ✗ $\oint\vec B\cdot d\vec\ell=0$ means $B=0$ on the loop → ✓ it means $I_{\text{enc}}=0$; $B$ itself can be nonzero (e.g. a loop beside a wire).
33. ✗ Toroid field outside the core $\ne0$ / toroid on the CED list → ✓ $B=0$ outside; toroid is an extension, not a named CED shape.

###### Labs (Ampère / solenoid data)
34. ✗ Slope from data points off the best-fit line → ✓ use two points on the line; a nonzero intercept (e.g. Earth's field) doesn't change the slope (CR 2011 Q3; CR 2017 Q3; CR 2019 Set 1 Q3).

#### Unit 12 problems (in increasing difficulty)

| ID | Tier | Title | CED topics | Skills | Min |
|---|---|---|---|---|---|
| u12-wp-01 | 1 | An alpha particle enters a magnetic field | 12.2 | magnetic-force-charge, qualitative-justification | 12 |
| u12-wp-02 | 1 | Two wires with opposite currents | 12.3, 12.4 | ampere-law, magnetic-force-current, qualitative-justification | 12 |
| u12-wp-03 | 2 | Biot–Savart for straight segments and arcs | 12.3 | biot-savart, limiting-case-check, qualitative-justification | 20 |
| u12-wp-04 | 2 | A solenoid, an electron spiral, and a toroid | 12.4, 12.2 | ampere-law, magnetic-force-charge, limiting-case-check | 22 |
| u12-wp-05 | 2 | Sorting lithium isotopes | 12.2 | magnetic-force-charge, qualitative-justification | 20 |
| u12-wp-06 | 3 | A wire whose current is concentrated near its axis | 12.4, 12.2 | ampere-law, q-enclosed-nonuniform, field-by-region-sketch, magnetic-force-charge, limiting-case-check | 30 |
| u12-wp-07 | 3 | Forces on a loop and a tilted rod near a long wire | 12.3, 12.4 | magnetic-force-current, ampere-law, limiting-case-check | 28 |
| u12-wp-08 | 4 (MR, 10 pts) | A pair of coaxial coils | 12.3, 12.2, 12.4 | biot-savart, magnetic-force-charge, graph-translation, limiting-case-check | 22 |
| u12-wp-09 | 4 (TBR, 12 pts) | A thick sheet of current | 12.4 | ampere-law, field-by-region-sketch, graph-translation, qualitative-justification | 28 |
| u12-wp-10 | 4 (LAB, 10 pts) | Measuring magnetic fields with a field sensor | 12.4, 12.3 | experimental-design, linearization-graph, ampere-law | 25 |

##### u12-wp-01 — An alpha particle enters a magnetic field

Tier 1 · CED 12.2 · magnetic-force-charge, qualitative-justification · ~12 min

An alpha particle (charge $q=+2e=3.20\times10^{-19}$ C, mass $m=6.64\times10^{-27}$ kg) moves in the $+x$-direction with speed $v=1.5\times10^{6}$ m/s. At point $O$ it crosses the straight edge of a region filled with a uniform $0.40$ T field pointing into the page. There is no field to the left of the edge. Gravity is negligible.

> **[Figure]** An alpha particle moving in the +x direction toward point O on the vertical left edge of a region filled with a magnetic field into the page (0.40 T); no field to the left of the edge ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-01_setup.png))

**(a)** Indicate the direction of the magnetic force on the alpha particle just after it passes $O$, and describe the shape of its path while it is in the field. Justify your answer.

**(b)** Calculate:
(i) the radius of the path;
(ii) the time the particle spends in the field;
(iii) the distance from $O$ to the point where the particle leaves the field, and the direction of its velocity as it leaves.

**(c)** (i) Indicate whether the kinetic energy of the particle when it leaves the field is greater than, less than, or equal to its kinetic energy at $O$. Justify your answer.
(ii) An electron ($m_e=9.11\times10^{-31}$ kg) crosses the edge at $O$ with the same velocity. Indicate which way it curves, and calculate the radius of its path.

##### u12-wp-02 — Two wires with opposite currents

Tier 1 · CED 12.3, 12.4 · ampere-law, magnetic-force-current, qualitative-justification · ~12 min

Two long, straight, parallel wires are perpendicular to the page. Wire 1 is at $x=0$ and carries $I_1=6.0$ A out of the page. Wire 2 is at $x=8.0$ cm and carries $I_2=2.0$ A into the page. Point $P$ is on the $x$-axis halfway between the wires.

> **[Figure]** Wire 1 at x = 0 with current 6.0 A out of the page and wire 2 at x = 8.0 cm with current 2.0 A into the page; point P is midway between them on the x-axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-02_setup.png))

**(a)** Calculate the magnitude and indicate the direction of the net magnetic field at $P$.

**(b)** There is one point on the $x$-axis (other than at infinity) where the net magnetic field is zero. Indicate the region in which it lies (left of wire 1, between the wires, or right of wire 2), justify your choice without calculation, and then calculate its $x$-coordinate.

**(c)** Calculate the magnitude of the magnetic force per unit length that wire 1 exerts on wire 2, and indicate its direction.

##### u12-wp-03 — Biot–Savart for straight segments and arcs

Tier 2 · CED 12.3 · biot-savart, limiting-case-check, qualitative-justification · ~20 min

All wires lie in the plane of the page. Answer directions as "out of the page" or "into the page."

> **[Figure]** Figure 1: a straight wire segment of length 2L carrying current I to the right, with point P a distance d above its midpoint M. Figure 2: a square loop of side s with counterclockwise current I and centre C. Figure 3: a closed loop made of a quarter-circle arc of radius a (counterclockwise), a radial segment out to radius 2a, a quarter-circle arc of radius 2a (clockwise) and a radial segment back in, all centred on point O ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-03_setup.png))

**(a)** A straight segment of length $2L$ carries current $I$ (Figure 1). Point $P$ is a distance $d$ from the segment, on its perpendicular bisector. Starting from the Biot–Savart law, derive an expression for the field strength $B$ that the segment produces at $P$, in terms of $I$, $L$, $d$ and physical constants. Indicate its direction.

**(b)** Show that your answer to (a) gives the field of a long straight wire when $L\gg d$.

**(c)** A square loop of side $s$ carries current $I$ counterclockwise (Figure 2). Derive an expression for the magnetic field at its centre $C$, and indicate its direction. Then calculate its magnitude for $s=10.0$ cm and $I=5.0$ A.

**(d)** The closed loop in Figure 3 has two quarter-circle arcs centred on $O$, of radii $a$ and $2a$, joined by two radial segments. It carries current $I$ in the direction shown. Derive an expression for the magnetic field at $O$ and indicate its direction. Calculate its magnitude for $a=4.0$ cm and $I=5.0$ A.

##### u12-wp-04 — A solenoid, an electron spiral, and a toroid

Tier 2 · CED 12.4, 12.2 · ampere-law, magnetic-force-charge, limiting-case-check · ~22 min

A long solenoid has length $\ell=0.50$ m, radius $3.0$ cm and $N=800$ turns, and carries current $I=2.5$ A. Figure 1 is a side view cut along its axis: the wires on top carry current out of the page ($\odot$) and the wires on the bottom carry current into the page ($\otimes$). Point $C$ is at the centre. Treat the solenoid as ideal.

> **[Figure]** Figure 1: side view of a solenoid of length 0.50 m and 800 turns, cut along its axis; the top row of wire cross-sections shows current out of the page and the bottom row shows current into the page; point C on the axis at the centre. Figure 2: top view of a toroid, radii a (inner) and b (outer), wound with turns of wire ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-04_setup.png))

**(a)** (i) On a copy of Figure 1, draw an Amperian loop that you can use to find the field inside the solenoid.
(ii) Use Ampère's law with that loop to derive an expression for the field magnitude $B$ inside, and calculate it.
(iii) Indicate the direction of the field at $C$ (left or right). Justify your answer.

**(b)** An electron is released at $C$ with speed $v=2.0\times10^{6}$ m/s, moving at $30^\circ$ to the axis. Assume it stays inside the solenoid's uniform field.
(i) Describe its path.
(ii) Calculate the radius of the path's circular part and the time for one revolution.
(iii) Calculate the distance the electron moves along the axis during one revolution.

**(c)** The same 800 turns of wire, still carrying $2.5$ A, are rewound evenly onto a toroid (Figure 2) whose radii are $a=10.0$ cm (inner) and $b=14.0$ cm (outer).
(i) Use Ampère's law to derive an expression for $B$ inside the windings at distance $r$ from the toroid's centre ($a<r<b$).
(ii) Calculate the largest and smallest field magnitudes inside the windings.
(iii) Indicate the field magnitude for $r<a$ and for $r>b$. Justify your answer.

##### u12-wp-05 — Sorting lithium isotopes

Tier 2 · CED 12.2 · magnetic-force-charge, qualitative-justification · ~20 min

A beam of singly charged lithium ions ($q=+e$) contains two isotopes: $^6$Li$^+$ (mass $6.015$ u) and $^7$Li$^+$ (mass $7.016$ u), where $1\ \text{u}=1.661\times10^{-27}$ kg. The ions have a range of speeds. They first pass through a velocity selector: two parallel plates 1.0 cm apart with a potential difference of 600 V (top plate positive), in a uniform magnetic field of 0.15 T directed into the page. Ions that pass straight through go through slit $S$ into a second region with a uniform 0.15 T field into the page, where they travel in semicircles and strike a detector plate along the edge of that region.

> **[Figure]** Ions moving in the +x direction enter a velocity selector between a positive top plate and a negative bottom plate with a magnetic field into the page; ions that pass straight through go through slit S into a spectrometer region with a field into the page, bounded on the left by a vertical detector plate above the slit ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-05_setup.png))

**(a)** For a positive ion moving through the selector, indicate the direction (up or down the page) of the electric force and of the magnetic force. Justify your answer.

**(b)** Calculate the speed of the ions that pass through the selector undeflected. Explain why this speed is the same for both isotopes.

**(c)** In the spectrometer, calculate the distance from $S$ to the point where each isotope strikes the detector, and the separation between the two spots.

**(d)** An ion moving slightly faster than the speed found in (b) enters the selector. Indicate whether it is deflected toward the top plate, toward the bottom plate, or not at all. Justify your answer.

**(e)** *Extension (beyond CED 12.1–12.4; qualitative).* A thin copper strip carrying a current in the $+x$-direction is placed in the selector's 0.15 T field (into the page), with no plates present. The charge carriers in copper are electrons. Indicate which edge of the strip, top or bottom, ends up at the higher electric potential. Explain how the potential difference across the strip develops and why it stops growing.

##### u12-wp-06 — A wire whose current is concentrated near its axis

Tier 3 · CED 12.4, 12.2 · ampere-law, q-enclosed-nonuniform, field-by-region-sketch, magnetic-force-charge, limiting-case-check · ~30 min

A long, solid, cylindrical wire of radius $R$ carries a total current $I$ out of the page. The current density is greatest on the axis and falls to zero at the surface:
$$J(r)=J_0\left(1-\frac{r}{R}\right)\qquad(0\le r\le R),$$
where $J_0$ is a positive constant. The wire is surrounded by a thin, coaxial, cylindrical conducting shell of radius $2R$ that carries the same current $I$ back into the page, spread uniformly around the shell. The space between them is empty. Point $P$ is inside the wire, a distance $R/2$ to the right of the axis.

> **[Figure]** Cross-section: a solid wire of radius R with current out of the page, surrounded by a thin shell of radius 2R carrying current into the page; point P is inside the wire, R/2 to the right of the axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-06_setup.png))

**(a)** Derive an expression for $J_0$ in terms of $I$, $R$ and physical constants, as appropriate.

**(b)** Use Ampère's law to derive expressions for the field strength $B(r)$, in terms of $J_0$, $R$, $r$ and physical constants, in each region:
(i) $0<r<R$; (ii) $R<r<2R$; (iii) $r>2R$.

**(c)** (i) Determine the distance from the axis at which the field is strongest, and the maximum value of $B$.
(ii) Show that the field at $P$ is equal to the field at the surface of the wire.
(iii) On the axes below, sketch $B$ against $r$ for $0\le r\le3R$. Label the values at $r=R/2$, $3R/4$, $R$ and $2R$.

> **[Figure]** Blank axes: B versus r, with r ticks R/2, 3R/4, R, 2R, 3R and B ticks mu0 J0 R/6 and 3 mu0 J0 R/16 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-06_B-vs-r_axes.png))

**(d)** At the instant an electron passes through $P$, it is moving with speed $v$ out of the page (parallel to the current). Derive an expression for the size of the magnetic force it feels, in terms of $J_0$, $R$, $v$, $e$ and physical constants, and indicate its direction (toward or away from the axis). Neglect any electric force on the electron.

##### u12-wp-07 — Forces on a loop and a tilted rod near a long wire

Tier 3 · CED 12.3, 12.4 · magnetic-force-current, ampere-law, limiting-case-check · ~28 min

A long, straight wire lies along the $y$-axis in the plane of the page and carries current $I_1=20$ A in the $+y$-direction. A rigid rectangular loop lies in the same plane (Figure 1). Its sides 1 and 3 are parallel to the wire, at distances $a=2.0$ cm and $b=6.0$ cm from it, and have length $L=10.0$ cm. Sides 2 and 4 are perpendicular to the wire. The loop carries current $I_2=5.0$ A clockwise, as shown.

> **[Figure]** Figure 1: a long wire along the y-axis with current 20 A upward and a rectangular loop to its right, sides 1 (near, at distance a) and 3 (far, at distance b) parallel to the wire and of length L, sides 2 (top) and 4 (bottom) perpendicular; loop current 5.0 A clockwise. Figure 2: the same wire with a straight rod from (a, 0) to (b, b minus a) carrying current I2 from the lower end to the upper end ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-07_setup.png))

**(a)** Indicate the direction of the wire's magnetic field everywhere in the region of the loop, and write an expression for its magnitude at distance $x$ from the wire.

**(b)** Calculate the magnitude and indicate the direction of the magnetic force on sides 1 and 3.

**(c)** The field is not uniform along sides 2 and 4. Derive an expression, by integration, for the force on side 2 in terms of $I_1$, $I_2$, $a$, $b$ and physical constants. Calculate its magnitude and indicate its direction. Then state the force on side 4.

**(d)** Calculate the net force on the loop, and explain why it is not zero even though the loop is closed.

**(e)** The loop is removed and replaced by a straight rod running from $(a,0)$ to $(b,\,b-a)$ (Figure 2), carrying current $I_2$ from its lower end to its upper end. (The leads that bring the current to the rod are far away and can be ignored.) Derive the $x$- and $y$-components of the force on the rod, and calculate the magnitude of the force.

##### u12-wp-08 — A pair of coaxial coils

Tier 4 · CED 12.3, 12.2, 12.4 · biot-savart, magnetic-force-charge, graph-translation, limiting-case-check · ~22 min · exam-mimic: Mathematical Routines (MR), 10 points

**1.** Loops 1 and 2 are identical thin circular loops of wire, each of radius $R$. They share a common axis, the $z$-axis, and their planes are a distance $R$ apart. Each loop carries current $I$ in the same sense. Figure 1 shows the loops edge-on: where each loop crosses the top of the figure its current points out of the page, and where it crosses the bottom its current points into the page. Point $O$ is on the axis, midway between the loops, and is the origin of the $z$-axis.

> **[Figure]** Figure 1: two identical circular loops of radius R seen edge-on, a distance R apart, sharing the horizontal z-axis; at the top of each loop the current is out of the page and at the bottom it is into the page; point O on the axis halfway between them ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-08_setup.png))

**Part A**

i. Consider Loop 1 by itself. Let $B_1$ be the field strength it produces on its axis, a distance $z$ from its center. Derive an expression for $B_1$. Express your answer in terms of $I$, $R$, $z$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

ii. On the axes in Figure 2, sketch the magnitude $B$ of the net magnetic field due to both loops as a function of position $z$ along the axis, for $-2R\le z\le2R$.

> **[Figure]** Figure 2: grid with vertical axis B on the axis from 0 to 0.8 mu0 I / R and horizontal axis z from -2R to 2R; dashed vertical lines mark the planes of loop 1 at z = -R/2 and loop 2 at z = +R/2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-08_B-vs-z_axes.png))

**Part B**

An electron of mass $m$ and charge $-e$ passes through $O$ with speed $v$, moving perpendicular to the $z$-axis. It then travels in a circle that is small compared with $R$, so the magnetic field everywhere along its path can be taken to equal the field at $O$. Derive an expression for $r$, the radius of that circle. Express your answer in terms of $m$, $e$, $v$, $I$, $R$, and physical constants, as appropriate.

##### u12-wp-09 — A thick sheet of current

Tier 4 · CED 12.4 · ampere-law, field-by-region-sketch, graph-translation, qualitative-justification · ~28 min · exam-mimic: Translation Between Representations (TBR), 12 points

**2.** A wide, flat conducting slab has thickness $2d$. Its two faces are the planes $y=-d$ and $y=d$, and the slab extends very far in the $x$- and $z$-directions. The slab carries a steady current of uniform current density $J$ in the $+z$-direction (out of the page). Figure 1 shows a cross-section of the slab in the $xy$-plane. Point $O$ is on the slab's central plane, $y=0$. Points $P_1$, $P_2$, and $P_3$ lie on the $y$-axis at $y=2d$, $y=d/2$, and $y=-2d$, respectively.

> **[Figure]** Figure 1: cross-section of a slab between y = -d and y = d carrying current out of the page; points P1 at y = 2d above the slab, P2 at y = d/2 inside the slab, O at y = 0, and P3 at y = -2d below the slab ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-09_setup.png))

**Part A**

On a copy of Figure 1, draw an arrow starting on each of the points $P_1$, $P_2$, and $P_3$ to indicate the direction of the magnetic field at that point. If the field at a point is zero, write "0" next to that point. Also indicate whether the field at $O$ is zero.

**Part B**

Inside the slab, at a distance $y$ from the central plane ($0<y<d$), the field has magnitude $B$. Derive an expression for $B$. Express your answer in terms of $J$, $y$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information. Clearly describe the Amperian loop you use.

**Part C**

Let $B_x$ be the $x$-component of the magnetic field (positive to the right). On the axes in Figure 2, sketch $B_x$ as a function of $y$ for $-3d\le y\le3d$.

> **[Figure]** Figure 2: axes with Bx vertical (ticks plus and minus mu0 J d) and y horizontal from -3d to 3d (ticks at -3d, -2d, -d, d, 2d, 3d) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-09_Bx-vs-y_axes.png))

**Part D**

The slab is replaced by a new slab of thickness $4d$, centered on the same plane, that carries uniform current density $J/2$ in the $+z$-direction. The total current through any width $w$ of slab, measured along $x$, is the same as before.

i. Indicate whether the magnitude of the field at $P_2$ due to the new slab is greater than, less than, or equal to the magnitude of the field at $P_2$ due to the original slab. Justify your answer by referencing your derivation in Part B.

ii. Indicate whether the magnitude of the field at $P_1$ changes. Justify your answer.

##### u12-wp-10 — Measuring magnetic fields with a field sensor

Tier 4 · CED 12.4, 12.3 · experimental-design, linearization-graph, ampere-law · ~25 min · exam-mimic: Experimental Design and Analysis (LAB), 10 points

**3.** Parts A and B concern Experiment 1.

A long solenoid has its windings covered by tape, so the turns cannot be counted. Students are asked to find $n$, the number of turns per unit length, using a graph. They have:
- an adjustable DC power supply (0 to 3 A);
- an ammeter;
- a magnetic field sensor whose small probe is at the end of a thin rod and which measures the field component along the rod;
- a meterstick, and connecting wires.

The solenoid is much longer than its diameter. The probe can be slid into the solenoid along its axis, as shown in Figure 1.

> **[Figure]** Figure 1: a long solenoid whose windings are hidden under tape, connected in series with an ammeter and an adjustable power supply; a magnetic field sensor rod is inserted along the solenoid's axis with its probe near the middle ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-10_exp1.png))

**Part A**

i. Describe how the students should take data so that $n$ can be found from a linear graph. Say what they change, what they measure, and which piece of equipment they use for each.

ii. Describe one thing the students could do to make their value of $n$ more reliable.

**Part B**

i. Indicate the quantities the students should graph on the vertical and horizontal axes to obtain a straight line from which $n$ can be found.

ii. Explain how the students can determine $n$ from a feature of the graph in Part B (i). You may include an equation.

Parts C and D concern Experiment 2.

In Experiment 2, the students use the same sensor to measure the field near a long, straight wire carrying a steady current $I=6.00$ A. With the wire vertical, they hold the probe at different perpendicular distances $r$ from the center of the wire and record the field magnitude $B$, as shown in Figure 2. The sensor was zeroed with the current off. Distances are measured with a ruler to the nearest millimeter, and the sensor reads to $0.1\ \mu$T. Their data are in Table 1.

> **[Figure]** Figure 2: a long vertical wire carrying 6.00 A upward; the probe of the field sensor is a perpendicular distance r from the wire ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-10_exp2.png))

**Table 1**

| $r$ (cm) | $B$ ($\mu$T) |
|---|---|
| 1.5 | 81.6 |
| 2.0 | 60.9 |
| 3.0 | 40.3 |
| 4.0 | 31.0 |
| 6.0 | 21.1 |
| 8.0 | 15.6 |

**Part C**

i. Indicate two quantities, taken from Table 1 or calculated from its values, that could be graphed to give a straight line from which the permeability of free space $\mu_0$ can be found.

   Vertical axis: ________  Horizontal axis: ________

ii. On the grid in Figure 3, graph the quantities you indicated in Part C (i).
  - Label each axis with the quantity plotted and its units, and mark a linear numerical scale.
  - Plot every data point.

iii. Draw the straight line that best fits the points you plotted.

> **[Figure]** Figure 3: blank square grid, 20 by 20 squares ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-10_grid.png))

**Part D**

Calculate a value of $\mu_0$ from the line you drew in Part C (iii).

### Unit 13 — Electromagnetic Induction

#### Unit 13 notes

##### Unit 13: Electromagnetic Induction (concepts)

Quick reference. Full derivations: the derivations section. Traps: the common mistakes section.

###### 13.1 Magnetic Flux
**Focus question:** How much magnetic field "threads" a loop?
- Uniform $\vec B$, flat area: $\Phi_B=\vec B\cdot\vec A=BA\cos\theta$, with $\theta$ measured from the area **normal**. Units: T·m² = Wb.
- Non-uniform $\vec B$: $\Phi_B=\int\vec B\cdot d\vec A$. Pick strips on which $B$ is constant (near a long wire: $dA=a\,dr$).
- Only the part of the loop that is actually **in** the field counts. The sign of $\Phi_B$ comes from the dot product.

**Example A: $B=0.40$ T, square loop of side $0.20$ m, normal at $60^\circ$ to $\vec B$.**
$$\Phi_B=BA\cos\theta=(0.40)(0.040)\cos60^\circ\quad\Rightarrow\quad\boxed{\Phi_B=8.0\times10^{-3}\ \text{Wb}}$$
**Example B: Rectangle (side $a$ parallel to a long wire, from $r=d$ to $r=d+b$).** $B=\mu_0I/2\pi r$ varies across the loop, so integrate strips (see the derivations section):
$$\boxed{\Phi_B=\dfrac{\mu_0Ia}{2\pi}\ln\dfrac{d+b}{d}}\qquad(\text{not }B\times\text{area})$$

###### 13.2 Electromagnetic Induction
**Focus question:** What makes an emf appear in a loop, and which way does the current go?
- Faraday: $\mathcal E=-\dfrac{d\Phi_B}{dt}$; for $N$ turns $|\mathcal E|=N\left|\dfrac{d\Phi_B}{dt}\right|$. Only a **change** in flux matters: change $B$, change the area in the field, or change the angle.
- Fixed area: $|\mathcal E|=A\,|dB_\perp/dt|$. Fixed field: $|\mathcal E|=B\,|dA_\perp/dt|$.
- Lenz (the minus sign): the induced current makes a field that **opposes the change in flux**, not the flux. Recipe: (1) direction of $\vec B$ through the loop, (2) is $\Phi$ growing or shrinking, (3) induced $\vec B$ opposite to the change, (4) right-hand rule → current direction. Write all four on the exam.
- Why: a changing $\vec B$ creates a curly (non-conservative) $\vec E$, $\oint\vec E\cdot d\vec\ell=-d\Phi_B/dt$ (Maxwell's third equation). Charges in the wire are pushed around by it.
- Maxwell's four equations together predict EM waves moving at $c=1/\sqrt{\varepsilon_0\mu_0}$. Know the statement only; deriving it is **not** expected (CED boundary).

**Example A: 200-turn coil, area $0.010$ m², $B_\perp$ (into page) rising at $0.50$ T/s, $R=4.0\ \Omega$.** Flux into the page grows, so the induced field points out of the page inside the loop → counterclockwise current.
$$|\mathcal E|=NA\frac{dB}{dt}=(200)(0.010)(0.50)=1.0\text{ V},\qquad\boxed{I=\dfrac{\mathcal E}{R}=0.25\text{ A, counterclockwise}}$$
**Example B: Coil ($N$, $A$) spinning at $\omega$ in uniform $B$.** $\Phi=NBA\cos\omega t$, so $\boxed{\mathcal E=NBA\omega\sin\omega t}$. The emf is **zero when flux is maximum** and largest when the loop is edge-on, where flux changes fastest.

###### 13.3 Induced Currents and Magnetic Forces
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

###### 13.4 Inductance
**Focus question:** Why does a coil fight changes in its own current?
- A coil's own current makes flux through its own turns. Change the current and the flux changes, so Faraday gives a self-induced emf $\mathcal E=-L\,dI/dt$ that opposes the change.
- $L=N\Phi_B/I$ depends only on geometry and core. Long solenoid: $L=\dfrac{\mu_{\text{core}}N^2A}{\ell}$. Connecting wires in circuit problems: treat as ideal, $L\approx0$.
- Energy stored in the field: $U_L=\tfrac12LI^2$ (energy density $B^2/2\mu_0$). The inductor's current cannot jump; its voltage can.
- Unit: henry, $1$ H $=1$ V·s/A. (Mutual inductance is **not** in the CED.)

**Example A: Air-core solenoid, $N=500$, $\ell=0.25$ m, $A=4.0\times10^{-4}$ m², $I=2.0$ A.**
$$L=\frac{\mu_0N^2A}{\ell}=5.0\times10^{-4}\text{ H},\qquad\boxed{U_L=\tfrac12LI^2=1.0\times10^{-3}\text{ J}}$$

###### 13.5 Circuits with Resistors and Inductors (LR Circuits)
**Focus question:** How does current build up and die away through an inductor?
- Loop rule: $\mathcal E=IR+L\,dI/dt$. Time constant $\tau=L/R_{\text{eq}}$ ($R_{\text{eq}}$ = resistance the inductor "sees").
- **Just after a switch changes:** inductor current = its value just before (0 if it was off). Unenergized inductor acts as an **open circuit**; $|\Delta V_L|$ equals the applied voltage on its branch.
- **Long after ($t\gg\tau$):** $dI/dt=0$, so the inductor is a **plain wire**.
- Growth: $I=\dfrac{\mathcal E}{R}(1-e^{-t/\tau})$ (63% at $t=\tau$). Decay: $I=I_0e^{-t/\tau}$ (37% at $t=\tau$). $\tau$ = time to finish if the initial rate kept going.
- The resistor turns the inductor's stored $\tfrac12LI^2$ into heat during decay.

> **[Figure]** (a) series LR circuit: battery, switch, R and L; (b) LC circuit: capacitor with charge Q0, switch and L ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-13/figures/u13-notes_LR-LC_circuits.png))

**Example A: Series $\mathcal E=12$ V, $R=4.0\ \Omega$, $L=2.0$ H; close S at $t=0$.** At $t=0$: $I=0$, $\Delta V_L=12$ V. Long after: inductor is a wire.
$$I_{\max}=\frac{\mathcal E}{R}=3.0\text{ A},\quad\tau=\frac LR=0.50\text{ s},\quad\boxed{U_{L,\max}=\tfrac12LI_{\max}^2=9.0\text{ J}}$$

###### 13.6 Circuits with Capacitors and Inductors (LC Circuits)
**Focus question:** What happens when a charged capacitor discharges through an inductor?
- No resistor, so no loss: energy sloshes between $\dfrac{q^2}{2C}$ and $\tfrac12LI^2$; total stays constant.
- Loop rule: $L\dfrac{d^2q}{dt^2}=-\dfrac qC$, simple harmonic, so $q=Q_0\cos\omega t$ with $\omega=\dfrac1{\sqrt{LC}}$, $T=2\pi\sqrt{LC}$.
- $I_{\max}$ (from energy): $\tfrac12LI_{\max}^2=\dfrac{Q_0^2}{2C}\Rightarrow I_{\max}=\dfrac{Q_0}{\sqrt{LC}}=\omega Q_0$. Current is max when $q=0$, and zero when $|q|$ is max.
- Analogy: $q\leftrightarrow x$, $L\leftrightarrow m$, $1/C\leftrightarrow k$ (mass on a spring).

**Example A: $C=10\ \mu$F charged to $20$ V, then connected across $L=40$ mH.**
$$U=\tfrac12CV^2=2.0\times10^{-3}\text{ J}=\tfrac12LI_{\max}^2\ \Rightarrow\ \boxed{I_{\max}=0.32\text{ A}},\ \text{first reached at }t=\tfrac T4=\tfrac\pi2\sqrt{LC}=9.9\times10^{-4}\text{ s}$$

> **[Figure]** LR growth: current rises to 63% at one tau while inductor voltage falls; LR decay: current falls to 37% at one tau; LC: charge and current are sinusoids a quarter period apart, with capacitor and inductor energy trading off ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-13/figures/u13-notes_LR-LC-graphs.png))

##### Unit 13 derivations (exam-expected only)

Scope: CED 13.1–13.6. Self-inductance only (mutual inductance is not in the CED); deriving $c=1/\sqrt{\varepsilon_0\mu_0}$ is not expected. All results checked with SymPy. Signs: Faraday's minus sign gives direction only; magnitudes below are $|\mathcal E|$.

**What a reader rewards:** start from $\Phi_B=\int\vec B\cdot d\vec A$ and $\mathcal E=-d\Phi_B/dt$ (or the loop rule), not from Ohm's law alone. A derivation with no fundamental equation earns nothing (CR 2024 Set 1 & Set 2 Q3).

---
###### u13-deriv-wire-loop-flux: flux near a long wire, and the emf when $I$ changes

> **[Figure]** Long wire carrying I to the right; rectangular loop below it with side a parallel to the wire, from distance d to d+b; a strip of width dr at distance r; B into page ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-13/figures/u13-deriv-wire-loop_setup.png))

1. $B=\dfrac{\mu_0I}{2\pi r}$ (Ampère), into the page below the wire. $B$ varies with $r$ but is constant along a strip parallel to the wire.
2. Strip: $dA=a\,dr$, so $d\Phi=\dfrac{\mu_0I}{2\pi r}\,a\,dr$.
3. $\Phi_B=\dfrac{\mu_0Ia}{2\pi}\displaystyle\int_d^{d+b}\frac{dr}{r}$
$$\boxed{\Phi_B=\frac{\mu_0Ia}{2\pi}\ln\frac{d+b}{d}}$$
4. If $I$ changes (geometry fixed): $\boxed{|\mathcal E|=\dfrac{\mu_0a}{2\pi}\ln\dfrac{d+b}{d}\,\left|\dfrac{dI}{dt}\right|}$, and $I_{\text{loop}}=|\mathcal E|/R$.
5. Lenz, $I$ increasing: flux into page grows → induced $\vec B$ out of page inside → **counterclockwise**. Its near side carries current opposite to the wire's, so the loop is pushed away (opposes the change) ✓.
- Units: $\mu_0Ia$ = (T·m/A)(A)(m) = T·m² = Wb ✓ (ln is dimensionless).
- Limit $b\ll d$: $\ln(1+b/d)\approx b/d$, so $\Phi\to\dfrac{\mu_0I}{2\pi d}\,ab$ = (field at $d$) × area ✓.

###### u13-deriv-rotating-coil: coil spinning in uniform $B$
$N$ turns, area $A$, angle between normal and $\vec B$ is $\theta=\omega t$.
$$\Phi=NBA\cos\omega t\ \Rightarrow\ \mathcal E=-\frac{d\Phi}{dt}=NBA\omega\sin\omega t,\qquad\boxed{I_{\max}=\frac{NBA\omega}{R}}$$
- $\mathcal E=0$ when $\Phi$ is extreme ($t=0,T/2$); $|\mathcal E|$ max when the coil is edge-on ($T/4,3T/4$). Doubling $\omega$ doubles the amplitude **and** the frequency (CR 2021 Q3, 2025 Q2).
- Units: T·m²·s⁻¹ = V ✓. Limit $\omega\to0$: $\mathcal E\to0$ ✓.

###### u13-deriv-energy-dissipated: energy, not power, when the emf changes
Loop of area $A$, resistance $R$, field $\perp$ to it: $B=B_0e^{-t/\tau}$.
1. $\Phi=AB_0e^{-t/\tau}$, $|\mathcal E|=\dfrac{AB_0}{\tau}e^{-t/\tau}$.
2. $P=\mathcal E^2/R$ changes with time, so $E=\int P\,dt$, **not** $Pt$:
$$E=\int_0^\infty\frac{A^2B_0^2}{R\tau^2}e^{-2t/\tau}dt\quad\Rightarrow\quad\boxed{E=\frac{A^2B_0^2}{2R\tau}}$$
- Units: (m⁴T²)/(Ω·s) = V²·s/Ω = J ✓. Limit $\tau\to\infty$ (field barely changes): $E\to0$ ✓.

---
###### u13-deriv-motional-emf: rod on rails, $\mathcal E=BLv$, current, force

> **[Figure]** Rod of length L slides right at v on rails closed by R, uniform B into page; induced current up the rod; magnetic force on the rod to the left ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-13/figures/u13-deriv-rails_setup.png))

1. Area in the field $=Lx$, so $\Phi=BLx$. $\dfrac{d\Phi}{dt}=BL\dfrac{dx}{dt}$ ⇒ $\boxed{\mathcal E=BLv}$.
   (Same result from forces: charges in the rod feel $qvB$; equilibrium $qE=qvB$ ⇒ $\Delta V=EL=BLv$.)
2. $I=\dfrac{BLv}{R}$. Lenz: flux into page grows → counterclockwise → current **up** the rod.
3. $\vec F=I\vec L\times\vec B$: up × into = **left**, opposing $\vec v$. $\boxed{F=ILB=\dfrac{B^2L^2v}{R}}$.
- Units: T·m·(m/s) = V ✓. Energy: $Fv=\dfrac{B^2L^2v^2}{R}=I^2R$ ✓.

###### u13-deriv-rod-terminal: $v(t)$ from Newton's second law
Let $\tau_m=\dfrac{mR}{B^2L^2}$ (units kg·Ω/(T²·m²) = s ✓).
- **Coasting from $v_0$ (no other force):** $m\dfrac{dv}{dt}=-\dfrac{B^2L^2}{R}v$ ⇒ $\displaystyle\int_{v_0}^v\frac{dv'}{v'}=-\int_0^t\frac{dt'}{\tau_m}$ ⇒ $\boxed{v=v_0e^{-t/\tau_m}}$. Total distance $\int_0^\infty v\,dt=v_0\tau_m=\dfrac{mv_0R}{B^2L^2}$; all of $\tfrac12mv_0^2$ ends up as heat ✓.
- **Constant pull $F_0$ from rest** (or a rod falling on vertical rails: $F_0=mg$): $m\dfrac{dv}{dt}=F_0-\dfrac{B^2L^2}{R}v$.
  Terminal ($dv/dt=0$): $\boxed{v_T=\dfrac{F_0R}{B^2L^2}}$ (falling: $\dfrac{mgR}{B^2L^2}$). Separate variables: $\boxed{v=v_T\left(1-e^{-t/\tau_m}\right)}$.
- Limits: $t=0$ gives $a=F_0/m$ (no current yet) ✓; $B\to0$: $v_T\to\infty$ (no braking) ✓. At $v_T$, $F_0v_T=I^2R$ ✓.

---
###### u13-deriv-solenoid-L: inductance and stored energy
Solenoid: $N$ turns, length $\ell$, area $A$, $n=N/\ell$.
1. $B=\mu_0nI$ inside (Ampère), uniform over $A$; flux through one turn $\Phi_1=BA=\dfrac{\mu_0NIA}{\ell}$.
2. $L=\dfrac{N\Phi_1}{I}$ ⇒ $\boxed{L=\dfrac{\mu_0N^2A}{\ell}}$ ($\mu_{\text{core}}$ replaces $\mu_0$ with a core). $L\propto N^2$: more turns → more flux **and** more turns linking it.
3. Energy: power into the inductor $P=I\Delta V_L=LI\dfrac{dI}{dt}$, so $U=\displaystyle\int_0^{I}LI'\,dI'$ ⇒ $\boxed{U_L=\tfrac12LI^2}$.
- Units: H = Wb/A = V·s/A; $\tfrac12LI^2$ → V·s·A = J ✓.
- Check: $\tfrac12LI^2=\dfrac{B^2}{2\mu_0}(A\ell)$, energy density × volume ✓.

###### u13-deriv-lr-growth-decay: LR circuit from the loop rule
**Growth** (series $\mathcal E$, $R$, $L$; $I(0)=0$):
1. Loop rule: $\mathcal E-IR-L\dfrac{dI}{dt}=0$ ⇒ $\dfrac{dI}{\mathcal E/R-I}=\dfrac{R}{L}dt$.
2. $\displaystyle\int_0^I\frac{dI'}{\mathcal E/R-I'}=\int_0^t\frac{dt'}{\tau}$ ⇒ $-\ln\left(1-\frac{IR}{\mathcal E}\right)=\frac t\tau$
$$\boxed{I=\frac{\mathcal E}{R}\left(1-e^{-t/\tau}\right),\quad\tau=\frac LR},\qquad \Delta V_L=L\frac{dI}{dt}=\mathcal Ee^{-t/\tau}$$
**Decay** (battery removed, $I(0)=I_0$): $IR+L\dfrac{dI}{dt}=0$ ⇒ $\boxed{I=I_0e^{-t/\tau}}$.
- Units: H/Ω = (V·s/A)/(V/A) = s ✓.
- Limits: $t=0$: $I=0$, $\Delta V_L=\mathcal E$ (open circuit) ✓; $t\to\infty$: $I=\mathcal E/R$, $\Delta V_L=0$ (wire) ✓. Initial slope $\mathcal E/L$ would reach $\mathcal E/R$ at exactly $t=\tau$ ✓. Decay heat $\int I^2R\,dt=\tfrac12LI_0^2$ ✓.
- Exam form (CR 2024 Set 2 Q2): "derive the differential equation" means write the loop rule and solve for $dI/dt$, e.g. $\dfrac{dI}{dt}=\dfrac{\mathcal E-IR_{\text{eq}}}{L}$, then **stop**.

###### u13-deriv-lc-oscillation: LC circuit
Capacitor charged to $Q_0$, connected to $L$ at $t=0$; $I=dq/dt$.
1. Loop rule: $\dfrac qC+L\dfrac{dI}{dt}=0$ ⇒ $\boxed{\dfrac{d^2q}{dt^2}=-\dfrac{1}{LC}q}$, the SHM equation ($\ddot x=-\omega^2x$).
2. So $\omega=\dfrac1{\sqrt{LC}}$, $q=Q_0\cos\omega t$, $I=-\omega Q_0\sin\omega t$.
3. Energy: $\dfrac{q^2}{2C}+\tfrac12LI^2=\dfrac{Q_0^2}{2C}$ (constant) ⇒ $\boxed{I_{\max}=\dfrac{Q_0}{\sqrt{LC}}}$.
- Units: $\sqrt{\text{H·F}}=\sqrt{(\text{V·s/A})(\text{A·s/V})}$ = s ✓.
- Check: $q=0$ ↔ $|I|$ max and all energy in $L$; $L\to0$ gives $\omega\to\infty$ (instant discharge) ✓.

##### Unit 13 formula sheet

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

##### Unit 13 common mistakes (wrong → right)

###### Flux
1. **Field times area near a wire.** ✗ $\Phi=\dfrac{\mu_0I}{2\pi d}\,ab$ (field at the near side × area) → ✓ $\int_d^{d+b}\dfrac{\mu_0I}{2\pi r}a\,dr=\dfrac{\mu_0Ia}{2\pi}\ln\dfrac{d+b}{d}$ (CR 2004 Q3, 2010 Q3, 2022 Set 1 Q3).
2. **Wrong integral.** ✗ integrate $B$ over $r$ and then also multiply by the area; or integrate over time → ✓ flux is an **area** integral, $d\Phi=B\,(a\,dr)$; emf is a **time derivative** of that (CR 2009 Q3, 2010 Q3, 2013 Q3).
3. **Angle.** ✗ $\Phi=BA\sin\theta$ with $\theta$ from the loop's plane mixed with $\theta$ from the normal → ✓ $BA\cos\theta$, $\theta$ between $\vec B$ and the **normal** (CR 2015 Q3, 2008 Q3).
4. **Area not in the field.** ✗ whole loop area $L^2$ while it is half-way into the field → ✓ only the part inside: $\Phi=BLx$ (CR 2012 Q3, 2014 Q2).

###### Faraday's law
5. **Flux vs change in flux.** ✗ "Big flux, so big emf" → ✓ emf depends on $d\Phi/dt$. A loop sitting still in a strong constant field has $\mathcal E=0$ (CR 2022 Set 2 Q3).
6. **Graphing.** ✗ after the loop is fully inside a uniform field, a steady nonzero current → ✓ $\Phi$ is constant there, so $I=0$. Sketch $\Phi$, then its slope, then $\mathcal E$ (CR 2024 Set 1 & 2 Q3).
7. **Rotating coil.** ✗ emf largest when the coil faces the field (max flux) → ✓ emf is **zero** there and largest edge-on: $\mathcal E=NBA\omega\sin\omega t$ (CR 2025 Q2).
8. **Not a derivative.** ✗ $\mathcal E=\Delta(BA)/\Delta t$ when $B(t)$ is given as a function → ✓ differentiate: $B_0A\cos\omega t\to B_0A\omega\sin\omega t$ (CR 2021 Q3).
9. **$BLv$ is an emf, not a current.** ✗ $I=BLv$ → ✓ $\mathcal E=BLv$, $I=BLv/R$ (CR 2014 Q2).
10. **Ohm's law alone.** ✗ "derive $I$": $I=V/R$ with $V$ pulled from nowhere → ✓ start from $\mathcal E=-d\Phi/dt$, then $I=\mathcal E/R$. Watch the active length: two edges in the field can mean $2L$ (CR 2024 Set 1 Q3).
11. **Ampère instead of Faraday.** ✗ $\oint\vec B\cdot d\vec\ell$ to find an induced current → ✓ Faraday: changing flux → emf → current (CR 2014 Q2, 2023 Set 1 Q2).
12. **Double-counting $N$.** ✗ $\Phi$ already for $N$ turns, then $\mathcal E=N\,d\Phi/dt$ → ✓ use $N$ once.

###### Lenz's law
13. **Opposes the field.** ✗ "induced $\vec B$ is opposite to $\vec B$" → ✓ it opposes the **change**: if flux is shrinking, the induced field points the **same** way as $\vec B$ (CR 2010 Q3, 2022 Set 1 Q3).
14. **Name-dropping.** ✗ "by Lenz's law / RHR, clockwise" → ✓ state: direction of $\vec B$, flux increasing or decreasing, induced field direction, then current direction (CR 2013 Q3, 2015 Q3, 2024 Set 1 Q3).
15. **Force direction on a rod.** ✗ force along $\vec v$, or flips when $\vec B$ flips → ✓ get $I$ by Lenz, then $\vec F=I\vec L\times\vec B$; it always opposes the motion, and flipping $\vec B$ flips $I$ too, so $\vec F$ is unchanged (CR 2023 Set 1 & 2 Q2).
16. **Falling rod.** ✗ only the magnetic force in $\Sigma F$ → ✓ $mg-\dfrac{B^2L^2v}{R}=m\dfrac{dv}{dt}$; terminal when they balance (CR 2012 Q3).
17. **v–t shape.** ✗ straight-line slowing for magnetic braking → ✓ $F\propto v$ gives an exponential curve. Also, velocity does not jump at a field boundary (CR 2023 Set 2 Q2).

###### Inductors and LR circuits
18. **Open/short at the wrong time.** ✗ inductor is a wire just after closing → ✓ just after: carries its previous current (0 if off), acts like an **open** circuit; long after: a **wire**. (Capacitor is the reverse.) (CR 2008 Q2)
19. ✗ "Inductor blocks current, so no current anywhere" at $t=0$ → ✓ only the inductor's branch has $I=0$; parallel branches still carry current (CR 2008 Q2).
20. ✗ Long after, "the inductor takes all the current" as the reason → ✓ it is a zero-resistance path that shorts whatever is in parallel with it (topic of CR 2019 Set 1 Q2).
21. **Inductor voltage tracks $I$.** ✗ $\Delta V_L$ largest when $I$ is largest → ✓ $\Delta V_L=L\,dI/dt$: largest at $t=0$ of growth, zero at steady state.
22. **$\tau$ meaning.** ✗ $\tau$ = time to finish, or $\tau=RL$, or $\tau=RC$ → ✓ $\tau=L/R_{\text{eq}}$: 63% of final (growth) or 37% left (decay); ≈5$\tau$ to finish.
23. **Wrong $R$ in $\tau$.** ✗ use the same $R$ after the switch changes → ✓ $R_{\text{eq}}$ of the loop the inductor discharges through (may differ from charging).
24. **"Derive the DE" ≠ "solve it".** ✗ solve and give $I(t)$, or write it with disallowed variables → ✓ loop rule, rearrange to $dI/dt=\dots$, stop (CR 2024 Set 2 Q2).
25. **Graph shape.** ✗ resistor voltage in LR growth drawn concave up or decreasing → ✓ concave down, rising to an asymptote (label it) (CR 2024 Set 2 Q2).
26. **Voltmeter placement.** ✗ across the inductor to see a *rising* voltage → ✓ across a resistor ($\Delta V_R=IR$ rises) (CR 2024 Set 1 & 2 Q2).

###### Energy and LC
27. **Power vs energy.** ✗ energy dissipated $=Pt$ when $\mathcal E$ changes, or $P=I^2R$ with the wrong current → ✓ $E=\int\dfrac{\mathcal E(t)^2}{R}dt$ (CR 2004 Q3, 2013 Q3, 2021 Q3, 2010 Q3).
28. ✗ $P\propto\mathcal E$ → ✓ $P=\mathcal E^2/R$: doubling the emf quadruples the power (CR 2025 Q2).
29. ✗ Inductor energy $LI$ or $\tfrac12LI$ → ✓ $\tfrac12LI^2$ (J).
30. **LC timing.** ✗ $I$ max when $q$ is max → ✓ $I$ max when $q=0$; quarter period apart. $\omega=1/\sqrt{LC}$ is angular frequency, $T=2\pi\sqrt{LC}$.
31. **Units.** ✗ mH or µF left unconverted; "milli" = $10^6$ → ✓ $10^{-3}$ H, $10^{-6}$ F (CR 2011 Q2).
32. **Out of scope.** ✗ spending time on mutual inductance or deriving $c$ → ✓ neither is assessed (CED 13.2 boundary; 13.4 is self-inductance only).

#### Unit 13 problems (in increasing difficulty)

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

##### u13-wp-01 — A loop in a weakening field

Tier 1 · CED 13.1, 13.2 · flux, faraday-lenz, qualitative-justification · ~12 min

A flat rectangular loop of wire, $0.25$ m by $0.15$ m, lies in the plane of the page. Its total resistance is $R=0.50\ \Omega$. A uniform magnetic field points out of the page. For $0\le t\le4.0$ s its magnitude is $B(t)=0.80-0.20\,t$, with $B$ in teslas and $t$ in seconds.

> **[Figure]** A rectangular loop 0.25 m by 0.15 m with resistance 0.50 ohm in a uniform magnetic field pointing out of the page, B(t) = 0.80 - 0.20 t tesla ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-01_setup.png))

**(a)** Calculate the magnetic flux through the loop at $t=0$.

**(b)** (i) Calculate the magnitude of the induced emf and the induced current during $0<t<4.0$ s.
(ii) Indicate whether the induced current is clockwise or counterclockwise as seen in the figure. Justify your answer by describing what happens to the flux.

**(c)** Calculate the total charge that passes a point in the wire during the 4.0 s.

**(d)** The loop is now tilted so that its normal makes a $60^\circ$ angle with the field, and the field changes in the same way. Calculate the new induced emf.

##### u13-wp-02 — A solenoid as an inductor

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

##### u13-wp-03 — A loop moving away from a long wire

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

##### u13-wp-04 — A rod coasting on rails

Tier 2 · CED 13.3, 13.2 · motional-emf, differential-equation, faraday-lenz · ~22 min

Two long horizontal conducting rails, $L=0.25$ m apart, are joined at the left end by a resistor $R=0.30\ \Omega$. A uniform $0.60$ T magnetic field points into the page. A metal rod of mass $m=0.050$ kg rests across the rails, perpendicular to them. At $t=0$ the rod is given a speed $v_0=4.0$ m/s to the right and then released. Ignore friction and the resistance of the rails and rod.

> **[Figure]** Two horizontal rails a distance L apart joined on the left by resistor R, in a magnetic field into the page; a rod of mass m across the rails moves right with initial velocity v0 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-04_setup.png))

**(a)** In which direction does current flow in the rod (toward the top rail or toward the bottom rail) just after $t=0$? Justify your answer.

**(b)** Calculate the magnitude of the current and the magnitude of the magnetic force on the rod at $t=0$.

**(c)** (i) Write a differential equation for the rod's speed $v$ while it moves.
(ii) Solve it to find $v(t)$ in terms of $v_0$, $m$, $R$, $B$, $L$, and $t$, and calculate the time constant.

**(d)** Calculate the total distance the rod travels.

**(e)** Calculate the total energy dissipated in the resistor and the total charge that flows through it.

##### u13-wp-05 — Closing and opening an RL circuit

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

##### u13-wp-06 — A rod sliding down inclined rails in a vertical field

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

##### u13-wp-07 — The electric field induced by a solenoid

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

##### u13-wp-08 — An inductor that charges a capacitor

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

##### u13-wp-09 — A loop crossing two field regions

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

##### u13-wp-10 — Measuring with induced emf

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

### Skill drills

##### Drill: Enclosed charge by geometry

**Skill tags:** **q-enclosed-nonuniform** (primary), gauss-law-setup · **CED:** 8.5, 8.6 · **Time:** ~12 min

**What this drill trains:** picking the Gaussian surface from the symmetry, then finding $Q_{enc}$ with the right volume element.
Uniform charge: density × volume. Charge density that varies: integrate $\rho\,dV$ over thin shells. Stop at the edge of the charge.

---

**1.** A solid insulating sphere of radius $R$ has total charge $Q$ spread uniformly through it. Find $Q_{enc}$ for a concentric Gaussian sphere of radius (a) $R/2$ and (b) $2R$.

**2.** A thick insulating spherical shell has inner radius $2.0$ cm, outer radius $4.0$ cm and uniform charge density $\rho = 6.0\times10^{-4}\ \text{C/m}^3$. The hollow inside is empty. Calculate $Q_{enc}$ for concentric Gaussian spheres of radius (a) $1.0$ cm, (b) $3.0$ cm, (c) $5.0$ cm.

**3.** A solid insulating sphere of radius $R$ has charge density $\rho(r) = \rho_0\, r/R$.
(a) Derive $Q_{enc}(r)$ for $r<R$.
(b) What fraction of the sphere's total charge lies inside $r = R/2$?

**4.** A very long insulating cylinder of radius $R$ has charge density $\rho(r) = \rho_0\,(1 - r/R)$, where $r$ is the distance from the axis.
(a) Describe the Gaussian surface you would use and say in one sentence why the end caps carry no flux.
(b) Derive $Q_{enc}$ for a Gaussian surface of length $L$ and radius $r<R$.
(c) Find the charge per unit length $\lambda$ of the whole cylinder.

**5.** (Quick check.) A very large insulating slab occupies $-d \le x \le d$. A Gaussian "pillbox" (a cylinder of end area $A$) is placed with its axis along $x$ and its two ends at $-x$ and $+x$.
(a) The slab has uniform density $\rho$. Find $Q_{enc}$ for $x<d$ and for $x>d$.
(b) The slab instead has density $\rho_0\,|x|/d$. Find $Q_{enc}$ for $x<d$.

**6.** A point charge $-q$ sits at the centre of a thick insulating shell ($a \le r \le b$) whose charge density is $\rho(r) = \alpha/r$, where $\alpha$ is a positive constant.
(a) Derive $Q_{enc}(r)$ for $a<r<b$, including the point charge.
(b) Find $\alpha$ such that the electric field is zero everywhere outside the shell.

**7.** For the sphere in Problem 3, a student writes $Q_{enc} = \rho(r)\cdot\tfrac{4}{3}\pi r^3$.
(a) By what factor is the student's answer too large or too small?
(b) State in one sentence what is wrong with the method.
##### Drill: Field by region

**Skill tags:** **field-by-region-sketch** (primary), gauss-law-setup · **CED:** 8.6, 10.1 · **Time:** ~20 min

**What this drill trains:** working out $E$ one region at a time, with $Q_{enc}$ updated at each boundary, then sketching $E(r)$.
A surface charge makes $E$ jump by $\sigma/\varepsilon_0$. A volume charge never makes a jump. Mark the jumps and the signs.

Use $k = 1/4\pi\varepsilon_0$. Take outward (or $+x$) as positive.

---

**1.** A thin insulating spherical shell of radius $R$ has charge $Q$ spread evenly over it. Give $E$ for $r<R$ and $r>R$. Show that the jump in $E$ at $r=R$ equals $\sigma/\varepsilon_0$.

**2.** A solid insulating sphere of radius $R$ has uniform charge $Q$. Derive $E(r)$ inside and outside, and sketch $E$ from $r=0$ to $r=3R$. Is there a jump at $R$? Why or why not?

**3.** A solid conducting sphere of radius $a$ carries charge $+2Q$. It sits at the centre of a thick conducting shell (inner radius $b$, outer radius $c$) with net charge $-Q$.
(a) Give the charge on the surfaces $r=a$, $r=b$, $r=c$.
(b) Give $E(r)$ in all four regions.
(c) Sketch $E(r)$ and mark each jump.

**4.** A long solid conducting cylinder of radius $a$ carries charge $+\lambda$ per unit length. A thin coaxial cylindrical shell of radius $b$ carries $-2\lambda$ per unit length. Give the radial component $E_r$ in all three regions (include the sign), and sketch $E_r$ against $r$.

**5.** (Quick check.) Two very large parallel sheets lie at $x=0$ (charge density $+2\sigma$) and $x=d$ (charge density $-\sigma$). Find $E_x$ in the three regions $x<0$, $0<x<d$, $x>d$. Check that each jump equals (charge density of that sheet)$/\varepsilon_0$.

**6.** An insulating sphere of radius $R$ has $\rho(r)=\rho_0\,r/R$. A thin conducting shell of radius $2R$ around it carries charge equal and opposite to the sphere's total charge.
(a) Derive $E$ for $r<R$, $R<r<2R$ and $r>2R$.
(b) Sketch $E(r)$ from $0$ to $3R$, labelling the values at $R$ and just inside $2R$.

**7.** The graph shows the radial field $E(r)$ of a spherically symmetric charge arrangement, where $E_0$ is a known constant.

> **[Figure]** E(r) graph: rises linearly from 0 to E0 at r = R; falls as 1/r^2 to E0/4 at 2R; jumps up to E0/2 at 2R; then falls as 1/r^2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/field_by_region_p7_graph.png))

Describe the charge arrangement. Give the type of charge in each region (volume charge, surface charge or none), its sign, and its size in terms of $Q = E_0R^2/k$.
##### Drill: Potential by integration, region by region

**Skill tags:** **potential-by-integration** (primary), field-by-region-sketch · **CED:** 9.2, 10.1 · **Time:** ~15 min

**What this drill trains:** writing $V_b - V_a = -\int_a^b \vec E\cdot d\vec r$ first, then integrating in from the reference point through every region.
Use each region's own $E(r)$ and add the pieces. $V$ is continuous even where $E$ jumps.

Use $k = 1/4\pi\varepsilon_0 = 8.99\times10^9\ \text{N·m}^2/\text{C}^2$. $V=0$ at infinity unless stated.

---

**1.** A thin spherical shell of radius $R$ carries charge $Q$. Starting from $V(r) = -\int_\infty^r E\,dr$, derive $V$ for $r>R$ and for $r<R$.

**2.** A conducting sphere of radius $a = 2.0$ cm carries $+3.0$ nC. It is centred inside a thick conducting shell (inner radius $b = 5.0$ cm, outer radius $c = 6.0$ cm) carrying $-3.0$ nC.
(a) Find $V$ for $r>c$ and for $b<r<c$.
(b) Derive $V(r)$ for $a<r<b$, then calculate the potential of the inner sphere.
(c) Sketch $V(r)$ from $r=0$ to $r=8$ cm.
(d) A student says, "The field is zero inside the inner sphere, so the potential there is zero." Correct the student in one sentence.

**3.** A solid insulating sphere of radius $R = 5.0$ cm has uniform charge $Q = 4.0$ nC.
(a) Derive $V(r)$ for $r<R$.
(b) Calculate $V$ at the centre and at $r = R/2$.

**4.** A long conducting cylinder of radius $a$ carries charge $\lambda$ per unit length.
(a) Explain why $V=0$ at infinity cannot be used here.
(b) Taking $V=0$ at $r=b$ (with $b>a$), derive $V(r)$ for $a<r<b$.
(c) For $\lambda = 2.0$ nC/m, calculate $V(a) - V(3a)$.

**5.** A solid insulating sphere of radius $R$ has $\rho(r) = \rho_0\,r/R$. Its field is $E = \rho_0 r^2/(4\varepsilon_0R)$ inside and $E = \rho_0R^3/(4\varepsilon_0r^2)$ outside. Derive the potential (a) at the surface and (b) at the centre.

**6.** A point charge $+q$ is at the centre of a neutral, thick conducting shell (inner radius $a$, outer radius $b$).
(a) Write $V$ for $r>b$ and for $a<r<b$.
(b) Derive $V(r)$ for $r<a$, then evaluate it at $r = a/2$.
(c) Explain why the answer to (b) is *not* just $kq/r$.
##### Drill: Conductors, induced charge and grounding

**Skill tags:** **conductor-shielding** (primary), grounding, charge-redistribution · **CED:** 8.2, 10.1, 10.2 · **Time:** ~20 min

**What this drill trains:** using $E=0$ in the metal plus Gauss's law to find induced surface charges, and handling grounding and wires.
Grounding fixes $V=0$, not $Q=0$. Conductors joined by a wire end up at the same $V$, not with the same $Q$.

Use $k = 8.99\times10^9\ \text{N·m}^2/\text{C}^2$. All conductors are in electrostatic equilibrium.

> **[Figure]** Panel A: thick conducting shell with net charge -4.0 microcoulombs and a +6.0 microcoulomb point charge off-centre in the cavity. Panel B: conducting sphere of radius a at the centre of a thin conducting shell of radius b with charge +9.0 nC; the sphere is grounded by an insulated wire passing through a tiny hole in the shell ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/conductors_and_grounding_setup.png))

---

**1.** A point charge $+3.0\ \mu$C sits at the centre of the cavity in an uncharged, thick conducting shell. Give the charge on the inner surface and on the outer surface, and state $E$ inside the metal.

**2.** (Panel A) The shell has net charge $-4.0\ \mu$C, and a $+6.0\ \mu$C charge sits off-centre in the cavity.
(a) Find the charge on the inner and on the outer surface. Describe the Gaussian surface you use.
(b) Which surface charge is spread evenly, and which is not? Explain briefly.

**3.** (Panel A continued) The shell is now connected to the ground, with the $+6.0\ \mu$C still inside.
(a) Find the new charges on the inner and outer surfaces.
(b) How much charge moves through the ground wire, and in which direction do electrons move?
(c) The ground wire is removed. Then the $+6.0\ \mu$C charge is taken out through a tiny hole without touching the shell. Give the final charge on each surface.

**4.** Two metal spheres, $R_1 = 2.0$ cm and $R_2 = 6.0$ cm, are far apart. Sphere 1 has $+8.0$ nC and sphere 2 is neutral. A thin wire then joins them.
(a) Find the final charge on each sphere.
(b) Find their common potential.
(c) Find the ratio of the surface fields $E_1/E_2$.
(d) Does the total stored energy go up, down or stay the same? By how much?

**5.** A neutral metal sphere is on an insulating stand. A negatively charged rod is held near it (no contact). The sphere is touched briefly by a grounded wire. The wire is removed, and *then* the rod is taken away. Give the sign of the sphere's final charge and where that charge ends up. Explain the role of the ground in one or two sentences.

**6.** (Panel B) The inner sphere ($a = 3.0$ cm) is grounded by an insulated wire passing through a tiny hole. The thin outer shell ($b = 9.0$ cm) carries $+9.0$ nC.
(a) A student says the grounded sphere must have zero charge. Explain why that is wrong.
(b) Find the charge on the inner sphere.
(c) Find the charge on the inner and outer faces of the shell, and the potential of the shell.

**7.** A conducting sphere with charge $+Q$ is centred inside a thick conducting shell with net charge $+2Q$. A wire is then connected from the sphere to the inner surface of the shell. Give the final charge on the sphere, on the shell's inner surface and on its outer surface, and $E$ in the gap between them.
##### Drill: Isolated vs. connected capacitors

**Skill tags:** **isolated-vs-connected** (primary), capacitor-energy · **CED:** 10.3, 10.4 · **Time:** ~12 min

**What this drill trains:** deciding first what stays fixed. Isolated means $Q$ is fixed. Connected to a battery means $\Delta V$ is fixed.
Then compare $Q$, $\Delta V$, $E$ and $U$ before and after. A battery symbol in the drawing does not mean the battery is connected.

All capacitors are parallel-plate with air gaps unless stated. Meters are ideal.

> **[Figure]** Circuit: battery of emf 9.0 V, switch S shown open, capacitor C, and an ideal voltmeter connected across C ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/isolated_vs_connected_circuit.png))

---

**1.** A capacitor is charged by a battery, and then the battery is removed. The plate separation is then doubled. By what factor does each of $Q$, $\Delta V$, $E$ and $U$ change?

**2.** Repeat Problem 1, but the battery stays connected the whole time.

**3.** (Circuit above) Switch $S$ was closed for a long time and has just been opened, as shown. A slab with $\kappa = 3$ is then slid in to fill the gap completely. By what factor does each of $Q$, $\Delta V$, $E$ and $U$ change? What does the voltmeter read afterwards?

**4.** A $4.0\ \mu$F capacitor is charged to $12$ V and taken off the battery. It is then connected across an uncharged $2.0\ \mu$F capacitor.
(a) Find the final potential difference and the charge on each capacitor.
(b) Compare the total stored energy before and after.

**5.** An isolated $20$ pF capacitor holds $200$ pC. Its plates are slowly pulled apart until the separation is doubled. How much work does the external agent do?

**6.** The same $20$ pF capacitor is now kept connected to a $10$ V battery while the separation is slowly doubled.
(a) Find the change in charge and the change in stored energy.
(b) Find the work done *on* the battery. (Hint: the battery's energy changes by $\Delta Q\cdot\mathcal{E}$.)
(c) Find the work done by the external agent. Is it positive?

**7.** (Circuit above) $S$ was closed for a long time, then opened. The plates are then pushed together to half their original separation.
(a) What does the voltmeter read now? Does the stored energy go up or down?
(b) $S$ is then closed again. What does the voltmeter read, and how does the charge compare with the charge before the plates were moved?
##### Drill: Partly filled capacitors (dielectric and metal slabs)

**Skill tags:** **dielectric-partial-fill** (primary), isolated-vs-connected, limiting-case-check · **CED:** 10.3, 10.4 (**extension:** partial fills go beyond the 10.4 statements, which cover a full dielectric only; the same ideas still apply) · **Time:** ~15 min

**What this drill trains:** turning a partly filled gap into capacitors in series (layers stacked across the gap) or in parallel (pieces side by side).
A metal slab is the $\kappa\to\infty$ limit: it simply removes its thickness from the gap.

$C_0 = \varepsilon_0A/d$ is the empty (air) capacitor. $\varepsilon_0 = 8.85\times10^{-12}\ \text{F/m}$.

> **[Figure]** Four parallel-plate setups. A: dielectric kappa fills the lower half of the gap (layer d/2) with air above. B: dielectric fills the left half of the plate area across the full gap. C: metal slab of thickness t in a gap d, plate area A. D: left half of the area filled with kappa1; right half has a kappa2 layer of thickness d/2 with air above ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/dielectric_partial_fill_setups.png))

---

**1.** A dielectric with $\kappa$ fills the whole gap. Give $C$ in terms of $C_0$.

**2.** (Setup A) A layer with $\kappa$ fills half the gap. Is this series or parallel? Derive $C$ in terms of $\kappa$ and $C_0$, then evaluate for $\kappa = 3$.

**3.** (Setup B) The dielectric fills half the plate area across the full gap. Series or parallel? Derive $C$ and evaluate for $\kappa = 3$.

**4.** (Setup C) The plates have $A = 0.020\ \text{m}^2$ and $d = 4.0$ mm. A metal slab with $t = 1.0$ mm is placed in the gap, parallel to the plates.
(a) Calculate $C$ with and without the slab.
(b) Does it matter how close the slab is to one plate? Explain briefly.

**5.** Take your answer to Problem 2 and let $\kappa\to\infty$, then let $\kappa\to1$. Explain why each limit makes physical sense.

**6.** (Setup A, isolated) The capacitor holds $Q = 6.0$ nC with $A = 0.010\ \text{m}^2$, $d = 2.0$ mm and $\kappa = 4.0$. It is not connected to anything.
(a) Find $E$ in the air and in the dielectric.
(b) Find $\Delta V$ across the plates, then $C$.

**7.** (Setup D) Derive $C$ in terms of $\kappa_1$, $\kappa_2$ and $C_0$, then evaluate for $\kappa_1 = 3$, $\kappa_2 = 2$.

**8.** (Quick check.) (Setup B, connected) The capacitor stays connected to a battery $\Delta V$ while the dielectric is slid in to fill half the area.
(a) Compare $E$ in the dielectric half and in the air half.
(b) Compare the free charge density on the plate over the dielectric half and over the air half.
(c) Does charge flow out of or into the battery?
##### Drill: Linearizing data

**Skill tags:** linearization-graph · **CED:** 8.4, 8.6, 9.2, 9.3, 10.3, 10.4 (science practices 2.D, 3.C) · **Time:** ~15 min

**What this drill trains:** rearranging an equation into $y = mx + b$, picking the axes, and saying what the slope and intercept mean, in symbols and with units.
Then reading a value off the best-fit line (never off a single data point) and converting the units.

$k = 8.99\times10^9\ \text{N·m}^2/\text{C}^2$, $\varepsilon_0 = 8.85\times10^{-12}\ \text{F/m}$, $e = 1.60\times10^{-19}$ C.

---

**1.** A probe measures the field $E$ at distances $r$ from a long, uniformly charged wire.
(a) What should be graphed to get a straight line? Write slope and intercept in symbols.
(b) The slope is $27.0$ V. Find $\lambda$. What intercept do you expect?

**2.** A student measures the capacitance $C$ of two parallel plates at several separations $d$. The leads add a fixed stray capacitance $C_s$, so $C = \varepsilon_0A/d + C_s$.
(a) Choose axes for a straight line. What do the slope and intercept represent?
(b) The best-fit line of $C$ (pF) against $1/d$ (mm$^{-1}$) has slope $177$ pF·mm and intercept $12$ pF. Find the plate area $A$ in m$^2$, and give $C_s$.

**3.** The potential $V$ outside a charged metal sphere is measured at several distances $r$ from its centre. The best-fit line of $V$ (V) against $1/r$ (cm$^{-1}$) has slope $450$ V·cm. Find the sphere's charge.

**4.** Particles of one kind start from rest and are accelerated through a potential difference $\Delta V$; their final speed $v$ is measured.
(a) Show that $v^2$ against $\Delta V$ is a straight line, and state what the slope means.
(b) The best-fit slope is $3.52\times10^5\ (\text{km/s})^2/\text{V}$. Find $|q|/m$ in C/kg. What particle could this be?

**5. (Realistic data)** Two identical small conducting spheres each carry the same charge $q$ (small spheres; values chosen near the breakdown limit of air). The force between them is measured at several centre-to-centre distances $r$ using a digital balance.

| $r$ (cm) | 3.0 | 4.0 | 5.0 | 6.0 | 7.0 | 8.0 |
|---|---|---|---|---|---|---|
| $F$ (mN) | 25.6 | 14.1 | 9.4 | 6.4 | 5.0 | 3.7 |

(a) Choose quantities to graph that should give a straight line. Add a row to the table with the calculated values.
(b) Plot the graph, draw a best-fit line, and find its slope in SI units.
(c) Use the slope to find $q$.
(d) The line does not pass exactly through the origin. Suggest one reason, and say whether it affects your value of $q$.

**6.** An isolated parallel-plate capacitor ($d = 4.0$ mm, $A = 0.010\ \text{m}^2$) holds a fixed charge. Slabs of one unknown dielectric with thickness $t$ (from 0 to 3.0 mm) are slid in one at a time, each lying flat against one plate. $\Delta V$ is measured for each. The best-fit line is $\Delta V = 200\ \text{V} - (35\ \text{V/mm})\,t$.
(a) Starting from the field in each layer, show that $\Delta V$ against $t$ is linear. State what the slope and intercept represent.
(b) Find $\kappa$ and the charge $Q$.

**7.** A field probe is used near a charged object of unknown shape. A graph of $\ln E$ against $\ln r$ (with $E$ in V/m and $r$ in m) is a straight line with slope $-1.02$ and intercept $4.20$.
(a) What does the slope tell you about the shape of the object?
(b) Use the intercept to find the object's charge per unit length.
##### Drill: Justify without equations

**Skill tags:** qualitative-justification · **CED:** 8.5, 8.6, 9.2, 9.3, 10.1, 10.2, 10.3 · **Time:** ~15 min

**What this drill trains:** writing a claim and then the physics reason for it, in 2–4 sentences. Restating the claim does not count as a reason.
Name the principle (Gauss's law, $E=0$ in a conductor, $Q$ or $\Delta V$ held fixed, energy). Say what stays the same and what changes.

Answer each in words. You may refer to a principle by name, but do not calculate.

---

**1.** A closed Gaussian sphere surrounds a fixed charge $+Q$. A second charge $+q$, outside the sphere, is moved closer to it (but stays outside). Does the total electric flux through the sphere increase, decrease or stay the same? Does the field at points on the sphere change? Justify your answer.

**2.** Three metal spheres with radii $R$, $2R$ and $3R$ are far apart and joined by long thin wires. The system carries a net positive charge. Rank the spheres by (a) charge, (b) potential and (c) field just outside the surface. Include ties.

**3.** A charged parallel-plate capacitor is not connected to anything. Its plates are pulled farther apart. Does the stored energy increase, decrease or stay the same? Justify your answer *without* using $U = Q^2/2C$.

**4.** A closed, uncharged metal box is placed near a positively charged rod. Is the electric field inside the empty space of the box zero, or not zero? Justify your answer.

**5.** In a region, the electric potential increases steadily toward the right. An electron is released from rest there. Which way does it move, and does its kinetic energy increase or decrease? Justify your answer.

**6.** Sphere X is a solid insulator with charge $Q$ spread evenly through its volume. Sphere Y is a solid conductor of the same radius $R$ with the same charge $Q$. Compare the field magnitudes of X and Y (a) at $R/2$ from the centre and (b) at $2R$ from the centre. For each, say whether X's is greater than, less than or equal to Y's. Justify your answer.

**7.** An isolated, teardrop-shaped conductor carries a net positive charge. Is the surface charge density greater at the rounded end or at the pointed end? Justify your answer.
##### Drill: Kirchhoff's rules and RC circuits

**Skill tags:** **kirchhoff**, rc-circuit, differential-equation · **CED:** 11.5, 11.6, 11.7, 11.8 · **Time:** ~25 min

**What this drill trains:** writing loop and junction equations with a fixed direction of travel, then using them for RC circuits.
An uncharged capacitor acts as a wire at $t=0$; after a long time it acts as an open circuit. $\tau = R_{eq}C$, where $R_{eq}$ is the resistance the *capacitor* sees with the battery replaced by a wire.

Batteries, wires and meters are ideal unless stated.

> **[Figure]** Figure A: 12 V battery, R1 = 2.0 ohm in series, then R2 = 6.0 ohm and R3 = 3.0 ohm in parallel, with currents I1, I2, I3 marked. Figure B: 12 V battery, open switch S, R1 = 4.0 ohm to node a; between a and b, R2 = 8.0 ohm in one branch and R3 = 4.0 ohm in series with C = 50 uF in the other ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/kirchhoff_and_rc_circuits.png))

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
##### Drill: Ampère's-law loops

**Skill tags:** ampere-law · **CED:** 12.4 · **Time:** ~20 min

**What this drill trains:** picking an Amperian loop on which $\vec B$ is either along the path with a constant size, or perpendicular to it.
Then find $I_{enc}$ for *that loop*. Integrate $J$ when it is not uniform, and keep the signs: curl the fingers of your right hand along the path, and current along your thumb counts as positive.

Use $\mu_0 = 4\pi\times10^{-7}$ T·m/A. ⊙ = out of the page, ⊗ = into the page. Counterclockwise (CCW) means as seen in the figure.

> **[Figure]** Panel A: dashed circular loop traversed counterclockwise, enclosing a 4.0 A wire out of the page and a 6.0 A wire into the page; a 3.0 A wire out of the page lies outside the loop. Panel B: coaxial cable cross-section, solid inner conductor radius a with current out of the page, thin outer shell radius b with current into the page; point Q between a and b and point P outside b, both on the +x axis. Panel C: slab from x = -d to x = d with current density out of the page ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/ampere_loops_setups.png))

---

**1.** A long straight wire carries $5.0$ A.
(a) Describe the Amperian loop you would use to find $B$ at $2.0$ cm from the wire, and say why $B$ is tangent to it and the same size all the way round. Find $B$.
(b) Find $\oint\vec B\cdot d\vec\ell$ around a square of side $10$ cm centred on the wire. Then find it around a circle of radius $1.0$ cm whose centre is $5.0$ cm from the wire. In the second case, is $B$ zero on the circle?

**2.** (Panel A) Find $\oint\vec B\cdot d\vec\ell$ around the dashed loop, going in the direction of the arrow. Does the $3.0$ A wire change $\vec B$ at points on the loop? Does it change the integral?

**3.** (a) A long solenoid has $2000$ turns per metre and carries $1.5$ A. Use a rectangular loop with one long side inside the solenoid and one outside to find $B$ inside. What does a rectangle lying entirely inside give, and what does that tell you about $B$ inside?
(b) *(Extension: toroids are not named in the CED's Ampère boundary, but the loop method is identical.)* A toroid has $500$ turns, carries $2.0$ A, and has inner radius $10$ cm and outer radius $15$ cm. Find $B$ just inside the inner and outer edges of the core. Find $B$ in the central hole and outside the toroid.

**4.** A long solid wire of radius $2.0$ mm carries $8.0$ A spread uniformly over its cross-section. Find $B$ at $r = 1.0$ mm, $2.0$ mm and $4.0$ mm. Which two points have the same $B$? Sketch $B(r)$ from $0$ to $4R$.

**5.** (Panel B) The inner conductor carries current $I$ out of the page, spread uniformly. The thin outer shell carries $2I$ into the page.
(a) Find $B$ for $r<a$, $a<r<b$ and $r>b$.
(b) Give the direction of $\vec B$ at $Q$ and at $P$ as $+x$, $-x$, $+y$ or $-y$.
(c) What would the outer shell's current have to be for $B=0$ everywhere outside the cable?

**6.** (Panel C) A very large slab of thickness $2d$ carries a uniform current density $J$ out of the page. It extends without limit in $y$ and in and out of the page.
(a) Explain why $\vec B$ points along $\pm y$ and is zero at $x = 0$. Describe your Amperian loop.
(b) Find $B$ for $|x|<d$ and for $|x|>d$.
(c) Give the direction of $\vec B$ for $x>d$ and for $x<-d$.
(d) Calculate $B$ outside the slab if $J = 2.0\times10^6$ A/m² and $d = 1.0$ mm.

**7.** A long cylindrical wire of radius $R$ carries current along its axis with current density $J(r) = J_0(1 - r/R)$.
(a) Find the current enclosed by a circle of radius $r<R$, and the total current $I$.
(b) Find $B$ inside and outside the wire.
(c) Show that the largest $B$ is *inside* the wire, at $r = 3R/4$. Compare $B_{max}$ with $B(R)$ and sketch $B(r)$.

**8.** A thin wire along the axis carries current $I$ out of the page. A coaxial thick cylindrical shell ($a<r<b$) carries current into the page, with current density magnitude $J(r) = \alpha/r$.
(a) Find $\alpha$, with its units, so that $B = 0$ for $r>b$.
(b) With that $\alpha$, find $B$ in the three regions $r<a$, $a<r<b$, $r>b$.
(c) Sketch $B(r)$. Is $B$ continuous at $r=a$ and $r=b$? Why?
##### Drill: Magnetic forces and the right-hand rule

**Skill tags:** magnetic-force-charge, magnetic-force-current · **CED:** 12.2, 12.3 · **Time:** ~20 min

**What this drill trains:** getting the *direction* of $\vec F = q\vec v\times\vec B$ and $\vec F = I\vec L\times\vec B$ right every time, from a ⊙/⊗ figure.
Give each answer as $\pm x$, $\pm y$, into or out of the page. Reverse the result for a negative charge. Magnetic force is always perpendicular to $\vec v$, so it does no work.

Axes for every panel: $+x$ to the right, $+y$ up the page, $+z$ out of the page. Use $e = 1.60\times10^{-19}$ C, $m_p = 1.67\times10^{-27}$ kg, $m_e = 9.11\times10^{-31}$ kg, $g = 9.8$ m/s².

> **[Figure]** Panels A to I. A: proton moving +x in B into the page. B: electron moving +y in B out of the page. C: positive charge moving +x in B pointing +x. D: wire with current +x in B pointing +y. E: horizontal rod PQ (P on the left) in B into the page, gravity down. F: velocity selector, plates at top and bottom, B into page, positive ion entering moving +x. G: three wires on a line; wire 1 carries 2I out of the page, wire 2 (distance d to its right) carries I into the page, wire 3 (a further 2d to the right) carries I out of the page. H: conducting strip with current +x in B into the page, top and bottom edges labelled. I: two vertical wires a distance d apart, wire 1 on the left with current I1 up, wire 2 on the right with current I2 down ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/magnetic_forces_rhr_panels.png))

---

**1.** (Panels A–D) Give the direction of the magnetic force on the charge or wire in each panel. Write "zero" if there is none.

**2.** (Panel A) The proton moves at $2.0\times10^5$ m/s and $B = 0.050$ T.
(a) Find the radius and period of its circular path.
(b) Does it go clockwise or counterclockwise as seen in the figure?
(c) An electron with the same velocity replaces the proton. Find its radius and its sense of rotation.
(d) How much work does the magnetic field do on the proton in half a revolution? What happens to its speed?

**3.** (Panel E) The rod has mass $30$ g and length $L = 0.20$ m, and $B = 0.25$ T. Flexible leads (not shown) let a current flow through the rod. Find the size of the current, and whether it must flow from $P$ to $Q$ or from $Q$ to $P$, for the rod to float at rest.

**4.** (Panel F) The plates make a uniform electric field between them. Ions moving at $2.0\times10^5$ m/s should pass straight through, and $B = 0.20$ T.
(a) Give the direction of the magnetic force on the ion. Which plate must be positive? Find the size of $E$.
(b) An electron enters at the same velocity. Does it go straight through? Explain.
(c) An ion enters faster than $2.0\times10^5$ m/s. Toward which plate does it bend?

**5.** (Panel I) $I_1 = 10$ A, $I_2 = 5.0$ A and $d = 4.0$ cm.
(a) Find the size and direction of the magnetic field made by wire 1 at the location of wire 2.
(b) Find the force per unit length on wire 2 and its direction.
(c) Find the force per unit length on wire 1 and its direction.
(d) $I_2$ is reversed. What changes?

**6.** (Panel G) $I = 4.0$ A and $d = 2.0$ cm. Find the size and direction of the net magnetic force per unit length on wire 2.

**7.** (Panel H) The current in the strip is steady. Answer without equations.
(a) The charge carriers are electrons. Which edge of the strip ends up at the higher potential? Explain.
(b) Which edge would be at the higher potential if the carriers were positive?
(c) Explain why charge stops piling up on the edges after a very short time.

**8.** A uniform field $B = 2.0$ mT points along $+z$. An electron moves at $3.0\times10^6$ m/s, with its velocity at $30°$ to $+z$ and its perpendicular part along $+x$ at $t=0$.
(a) Find the radius and period of the circular part of its motion.
(b) Find the pitch of the helix (the distance moved along $z$ in one period).
(c) Seen from a point far out on the $+z$ axis, looking back toward the origin (so $\vec B$ points at you), does the electron circle clockwise or counterclockwise?
##### Drill: Lenz's law, motional emf and RL circuits

**Skill tags:** **faraday-lenz**, motional-emf, rl-circuit · **CED:** 13.1, 13.2, 13.3, 13.5 · **Time:** ~30 min

**What this drill trains:** getting the direction of an induced current in three steps, every time.
(1) Which way does the flux point, and is it growing or shrinking? (2) The induced field opposes that *change*. (3) Use the right-hand rule to get the current that makes that field.
For the size, write $\Phi$ first and then take $\mathcal{E} = -d\Phi/dt$. Steady flux gives no emf, however large the flux is.

Clockwise (CW) and counterclockwise (CCW) mean as seen in the figure. Use $g = 9.8$ m/s².

> **[Figure]** Panels (a) to (h). (a) loop in B out of the page, increasing. (b) loop in B into the page, increasing. (c) loop moving right, partly inside a region of constant B into the page whose right edge is a dashed line; B = 0 to the right. (d) loop moving right entirely inside constant B into the page. (e) rectangular loop above a long straight wire carrying current I to the right. (f) horizontal rails joined by R on the left; rod on the right moving right in B into the page. (g) vertical rails joined by R at the top; horizontal rod falling in B into the page. (h) 18 V battery, switch S, R1 = 6.0 ohm, then R2 = 3.0 ohm in parallel with L = 0.30 H ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/lenz_and_motional_emf_setups.png))

---

**1.** (Panels a–d) For each loop, state the direction of the flux and whether it is increasing or decreasing. Then give the direction of the induced current (CW, CCW or none).

**2.** (Panel e) Say whether the loop's induced current is CW, CCW or zero when:
(a) $I$ is increasing and the loop is held still;
(b) $I$ is steady and the loop is moved straight up, away from the wire;
(c) $I$ is steady and the loop is moved to the right, parallel to the wire.

**3.** A flat coil of $50$ turns, each of area $0.020$ m², has total resistance $2.0\ \Omega$. A uniform field perpendicular to the coil is $B(t) = 0.40 - 0.10t$ (in T, with $t$ in s). Positive $B$ points out of the page, toward you.
(a) Find the induced emf, the current, and its direction (CW or CCW as you look at the page).
(b) At $t = 4.0$ s the field is zero. What are the emf and current at that instant?
(c) How much charge passes through the coil from $t=0$ to $t=6.0$ s?

**4.** (Panel f) The rails are $0.20$ m apart, $B = 0.50$ T, $R = 1.5\ \Omega$, and the rod moves at a constant $3.0$ m/s. The rails and rod have no resistance.
(a) Let $x$ be the rod's distance from $R$. Write the flux through the circuit and use it to find the emf.
(b) Find the current. Does it flow up or down the page in the rod? Is that CW or CCW around the circuit?
(c) Find the size and direction of the magnetic force on the rod, and the applied force needed to keep $v$ constant.
(d) Show that the power delivered by the applied force equals the power dissipated in $R$.

**5.** The graph shows the flux through a single loop of resistance $2.0\ \Omega$. Take CCW emf as positive (CCW current makes flux out of the page).

> **[Figure]** Flux versus time: rises linearly from 0 to 6 mWb between t = 0 and 2 s, stays at 6 mWb until 4 s, falls linearly to -2 mWb at 6 s, then rises linearly to 0 at 8 s ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/lenz_and_motional_emf_p5_flux.png))

(a) Sketch the emf against $t$ from $0$ to $8$ s, with values.
(b) At $t = 3$ s the flux is largest. What is the emf then?
(c) At $t = 5.5$ s the flux is zero. What are the emf and current then?
(d) When is the current largest, and what is it?

**6.** (Panel g) The rod has mass $30$ g and length $0.30$ m. $R = 0.40\ \Omega$ and $B = 0.50$ T. The rod is released from rest and slides down the frictionless vertical rails without tipping.
(a) While the rod falls, does the current in it flow left or right? Which way does the magnetic force on it point?
(b) Use Newton's second law to write a differential equation for $v(t)$.
(c) Find the terminal speed and the current at terminal speed.
(d) Find the time constant, and the time to reach $90\%$ of the terminal speed.
(e) At terminal speed, show that the rate at which gravitational potential energy is lost equals $I^2R$.

**7.** A $12$ V battery, a $4.0\ \Omega$ resistor, a $0.20$ H inductor and a switch are in series. The switch is closed at $t=0$.
(a) Use the loop rule to write the differential equation for $I(t)$.
(b) Find $I$, $dI/dt$ and the potential difference across the inductor at $t=0$.
(c) Find $\tau$, the final current, and the time at which $I = 2.0$ A.
(d) Find the energy stored in the inductor after a long time.

**8.** (Panel h) $S$ is closed at $t=0$ with no current anywhere.
(a) Find the current in $R_1$, $R_2$ and $L$, and the potential difference across $L$, just after $S$ is closed.
(b) Find the same currents a long time later.
(c) Find the time constant for the growth of the inductor current. (Hint: what resistance does the inductor see with the battery replaced by a wire?)
(d) After a long time, $S$ is opened. Find the current in $R_2$ just afterwards and compare its direction with before. Find the potential difference across $R_2$, the new time constant, and the total energy dissipated in $R_2$ after the switch opens.
---

## Part 2 — Solutions, answer keys and drill answers — TUTOR ONLY (do not show until the student has attempted the part)

#### Unit 8 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

##### u08-wp-01 — Solution

**Setup.** Find each charge's field at $P$ separately (magnitude from $k|q|/r^2$, direction from the sign), resolve into components, then add. $r_1=0.40$ m; $r_2=\sqrt{0.30^2+0.40^2}=0.50$ m.

###### (a)
$$E_1=\frac{k|q_1|}{r_1^2}=\frac{(8.99\times10^9)(4.0\times10^{-6})}{(0.40)^2}=2.25\times10^{5}\ \text{N/C},\quad\text{along }+y\ (\text{away from }+q_1).$$
$$E_2=\frac{k|q_2|}{r_2^2}=\frac{(8.99\times10^9)(1.0\times10^{-6})}{(0.50)^2}=3.60\times10^{4}\ \text{N/C},\quad\text{toward }q_2.$$
The unit vector from $P$ toward $q_2$ is $(0.30,-0.40)/0.50=(0.60,-0.80)$, so $\vec E_2=(2.16\times10^4,\,-2.88\times10^4)$ N/C.
$$E_x=2.16\times10^{4}\ \text{N/C},\qquad E_y=2.25\times10^5-2.88\times10^4=1.96\times10^{5}\ \text{N/C}$$
$$\boxed{|\vec E|=\sqrt{E_x^2+E_y^2}=1.97\times10^{5}\ \text{N/C},\quad \theta=\tan^{-1}\frac{E_y}{E_x}=83.7^\circ\text{ above }+x}$$

###### (b)
$$|\vec F|=|q|\,|\vec E|=(2.0\times10^{-9})(1.97\times10^5)\quad\Rightarrow\quad\boxed{F=3.9\times10^{-4}\ \text{N},\ \text{opposite to }\vec E\ (\text{down and slightly left})}$$
The charge is negative, so $\vec F=q\vec E$ points opposite the field.

###### (c)
**(i)** $\boxed{x>0.30\ \text{m}}$. Between the charges, $q_1$'s field points $+x$ (away from $+$) and $q_2$'s field also points $+x$ (toward $-$), so they cannot cancel. Outside the pair the two fields point in opposite directions, but cancellation also needs equal magnitudes, so the point must be closer to the *smaller* charge, $|q_2|$. For $x<0$ the point is always closer to the larger charge $q_1$, so $E_1>E_2$ there.

**(ii)** At $x>0.30$ m:
$$\frac{k(4.0\,\mu\text{C})}{x^2}=\frac{k(1.0\,\mu\text{C})}{(x-0.30)^2}\ \Rightarrow\ 2(x-0.30)=x\ \Rightarrow\ \boxed{x=0.60\ \text{m}}$$
(The other algebraic root, $x=0.20$ m, lies between the charges where the directions do not oppose: reject it.)

**Units check.** $\text{N·m}^2/\text{C}^2\cdot\text{C}/\text{m}^2=\text{N/C}$; $\text{C}\cdot\text{N/C}=\text{N}$. ✓
**Limiting case.** If $q_2\to0$, $\vec E\to2.25\times10^5$ N/C straight up ($\theta=90^\circ$); our $83.7^\circ$ is a small tilt toward $q_2$, as expected since $q_2$ is weak. In (c), if $|q_2|=|q_1|$ the null point would move to infinity (equal and opposite charges never cancel on the axis outside): $2(x-0.3)=x$ becomes $(x-0.3)=x$, no solution. ✓

> **Points a reader would look for**
> - Correct magnitudes $E_1$, $E_2$ with $r_2=0.50$ m (not 0.30 m).
> - Direction of $\vec E_2$ **toward** the negative charge, resolved with $0.60$/$0.80$.
> - Vector (component) addition, not adding magnitudes.
> - $\vec F$ opposite $\vec E$ for a negative charge.
> - Null-point region justified by *directions and* by *closer to the smaller charge*; the extraneous root rejected.

##### u08-wp-01 — Answer key

*Independent solution (SymPy).*

###### (a) Net field at P

- $E_1=\dfrac{kq_1}{(0.40)^2}=2.2475\times10^5$ N/C, directed $+\hat y$ (away from $q_1$).
- $E_2=\dfrac{k|q_2|}{(0.50)^2}=3.596\times10^4$ N/C, directed **toward** $q_2$: unit vector $(0.6,-0.8)$, so $E_{2x}=+2.158\times10^4$, $E_{2y}=-2.877\times10^4$ N/C.

$$\boxed{E_x=+2.16\times10^{4}\ \text{N/C},\quad E_y=+1.96\times10^{5}\ \text{N/C}}$$
$$\boxed{E=1.97\times10^{5}\ \text{N/C at } 83.7^\circ \text{ above the } +x \text{ axis}}$$

###### (b) Force on $-2.0$ nC at P

$F=|q|E=(2.0\times10^{-9})(1.972\times10^5)$

$$\boxed{F=3.9\times10^{-4}\ \text{N}}$$

Direction: **opposite** to $\vec E$ (negative charge), i.e. $83.7^\circ$ below the $-x$ axis, pointing toward the lower left, at $263.7^\circ$ from $+x$.

###### (c) Null point on the x-axis

(i) **$x>0.30$ m.** Between the charges both fields point $+x$ (repelled by $q_1$, attracted by $q_2$), so no cancellation. For $x<0$ the fields oppose, but every point there is closer to the larger charge $|q_1|>|q_2|$, so $E_1>E_2$ always. Beyond $q_2$ the fields oppose and the point is closer to the smaller charge, so they can balance.

(ii) $\dfrac{kq_1}{x^2}=\dfrac{k|q_2|}{(x-0.30)^2}\Rightarrow 2(x-0.30)=x$

$$\boxed{x=0.60\ \text{m}}$$

(Squaring also gives $x=0.20$ m, rejected: there the fields add.)

##### u08-wp-02 — Solution

**Setup.** For uniform $\vec E$ through a flat area, $\Phi_E=\vec E\cdot\vec A=EA\cos\theta$ with $\theta$ measured between $\vec E$ and the **area normal**. For closed surfaces use Gauss's law $\oint\vec E\cdot d\vec A=q_{\text{enc}}/\varepsilon_0$, outward normals.

###### (a)
The plane makes $30^\circ$ with $\vec E$, so the normal makes $90^\circ-30^\circ=60^\circ$ with $\vec E$.
$$\Phi=EA\cos60^\circ=(4.0\times10^3)(0.30\times0.20)(0.50)\quad\Rightarrow\quad\boxed{\Phi=1.2\times10^{2}\ \text{N·m}^2/\text{C}}$$

###### (b)
Gauss's law: no charge inside, so $\Phi_{\text{net}}=0$. Field lines that leave through the rectangle must enter somewhere else.
$$\Phi_{\text{others}}=0-(+120)\quad\Rightarrow\quad\boxed{\Phi_{\text{others}}=-1.2\times10^{2}\ \text{N·m}^2/\text{C}}\ (\text{net inward})$$

###### (c)
**(i)** Total flux $q/\varepsilon_0$; the six faces are identical relative to the charge at the centre, so they share it equally:
$$\Phi_{\text{face}}=\frac{q}{6\varepsilon_0}=\frac{6.0\times10^{-9}}{6(8.85\times10^{-12})}\quad\Rightarrow\quad\boxed{\Phi_{\text{face}}=1.13\times10^{2}\ \text{N·m}^2/\text{C}}$$
**(ii)** $\boxed{\text{Stays the same.}}$ The enclosed charge is unchanged, so the total flux $q/\varepsilon_0$ is unchanged, and symmetry still splits it equally among six faces. (Each face is larger, but the field on it is weaker by the same factor: $A\propto s^2$, $E\propto1/s^2$.)

###### (d)
**(i)** $\boxed{0}$ for each of the three faces touching the corner: the field of the charge is radial from the corner, so on those faces $\vec E$ lies *in* the face, parallel to the surface, and $\vec E\cdot d\vec A=0$.

**(ii)** Imagine eight identical cubes meeting at the charge; together they form one large cube with the charge at its centre, through which the flux is $q/\varepsilon_0$. By symmetry each small cube gets one-eighth:
$$\Phi_{\text{cube}}=\frac{q}{8\varepsilon_0}=\boxed{84.7\ \text{N·m}^2/\text{C}}$$
All of it passes through the three far faces, which are equivalent by symmetry:
$$\Phi_{\text{far face}}=\frac{q}{24\varepsilon_0}=\boxed{28.2\ \text{N·m}^2/\text{C}}$$

**Units check.** $\text{N/C}\cdot\text{m}^2$ and $\text{C}/(\text{C}^2/\text{N·m}^2)=\text{N·m}^2/\text{C}$. ✓
**Limiting cases.** Angle in (a): plane parallel to $\vec E$ ($0^\circ$) gives $\cos90^\circ=0$, no flux; plane perpendicular gives the full $EA=240$. ✓ In (d), $3\times28.2=84.7$ and $8\times84.7=678=q/\varepsilon_0$. ✓

> **Points a reader would look for**
> - Angle measured from the **normal** (the $\cos60^\circ$, not $\cos30^\circ$, trap).
> - Gauss's law applied to the closed surface: net zero, so the remainder is $-120$ (sign!).
> - Symmetry argument for $1/6$ and size independence.
> - Zero flux through faces where $\vec E$ is parallel to the face; the eight-cube argument for $1/8$.

##### u08-wp-02 — Answer key

*Independent solution (SymPy).*

###### (a) Flux through the tilted rectangle

The plane is $30^\circ$ from $\vec E$, so the normal is $60^\circ$ from $\vec E$: $\Phi=EA\cos60^\circ=EA\sin30^\circ$.

$A=0.30\times0.20=0.060$ m$^2$

$$\boxed{\Phi=(4.0\times10^3)(0.060)(0.50)=1.2\times10^{2}\ \text{N·m}^2/\text{C}}$$

###### (b) Other faces

The surface encloses no charge, so $\Phi_{\text{net}}=0$ (Gauss's law). The rectangle contributes $+120$ N·m$^2$/C (outward normal at an acute angle, field exits).

$$\boxed{\Phi_{\text{other faces}}=-1.2\times10^{2}\ \text{N·m}^2/\text{C}}$$

(Field lines entering through the other faces exactly equal those leaving through the rectangle.)

###### (c) Charge at the centre of a cube

(i) Total $q/\varepsilon_0$, six equal faces by symmetry:
$$\boxed{\Phi_{\text{face}}=\frac{q}{6\varepsilon_0}=\frac{6.0\times10^{-9}}{6(8.85\times10^{-12})}=1.1\times10^{2}\ \text{N·m}^2/\text{C}\ (113)}$$

(ii) **Stays the same.** Gauss's law: flux depends only on enclosed charge, not on size.

###### (d) Charge at a corner

(i) The field is radial from the corner, so it lies **in** the three faces that meet there, so $\vec E\cdot\hat n=0$:
$$\boxed{\Phi=0\ \text{through each of the three faces at the corner}}$$

(ii) Eight identical cubes around the charge form a closed surface about it carrying $q/\varepsilon_0$, so each cube gets one eighth:
$$\boxed{\Phi_{\text{total}}=\frac{q}{8\varepsilon_0}=85\ \text{N·m}^2/\text{C}}$$
The three far faces are equivalent by symmetry:
$$\boxed{\Phi_{\text{far face}}=\frac{q}{24\varepsilon_0}=28\ \text{N·m}^2/\text{C}}$$

##### u08-wp-03 — Solution

**Setup.** Linear density $\lambda=\dfrac{Q}{\pi R/2}=\dfrac{2Q}{\pi R}$. An element at angle $\theta$ has $dq=\lambda R\,d\theta$, is a distance $R$ from $O$, and (being positive) pushes on $O$ in the direction **away** from itself, i.e. along $-(\cos\theta,\sin\theta)$. No component cancels (all elements are in one quadrant), so both components must be integrated.

###### (a)
$$d\vec E=\frac{k\,dq}{R^2}\,(-\cos\theta,\,-\sin\theta)=\frac{k\lambda}{R}(-\cos\theta,-\sin\theta)\,d\theta$$
$$E_x=-\frac{k\lambda}{R}\int_0^{\pi/2}\cos\theta\,d\theta=-\frac{k\lambda}{R},\qquad E_y=-\frac{k\lambda}{R}\int_0^{\pi/2}\sin\theta\,d\theta=-\frac{k\lambda}{R}$$
$$\boxed{E_x=E_y=-\frac{2kQ}{\pi R^2},\qquad |\vec E|=\frac{2\sqrt2\,kQ}{\pi R^2}\approx0.90\,\frac{kQ}{R^2}}$$
directed toward the third quadrant along $y=x$ (away from the arc's midpoint), as symmetry about $y=x$ requires.

###### (b)
$q_0$ must create a field at $O$ along $+45^\circ$ of magnitude $|\vec E_{\text{arc}}|$. A **positive** charge at $225^\circ$ pushes $O$ away from itself, i.e. toward $45^\circ$. ✓
$$\frac{kq_0}{R^2}=\frac{2\sqrt2\,kQ}{\pi R^2}\quad\Rightarrow\quad\boxed{q_0=+\frac{2\sqrt2}{\pi}Q\approx+0.90\,Q}$$

###### (c)
$\boxed{\text{Greater.}}$ The chord spans exactly the same range of directions as seen from $O$ (from the $+x$ axis to the $+y$ axis), so the amount of cancellation between perpendicular components is similar, but every point of the chord except its ends is **closer** to $O$ than $R$ (as close as $R/\sqrt2$ at its midpoint), and the field of each piece grows as $1/r^2$. Same total charge, nearer on average, so a larger field.

###### (d)
The chord has length $\ell=\sqrt2R$, $\lambda'=Q/(\sqrt2R)$, and $O$ lies on its perpendicular bisector at distance $y_0=R/\sqrt2$ from its midpoint. Let $s$ be the position along the rod from its midpoint; components along the rod cancel in pairs, the perpendicular parts add:
$$E=\int_{-\ell/2}^{\ell/2}\frac{k\lambda'\,ds}{s^2+y_0^2}\cdot\frac{y_0}{\sqrt{s^2+y_0^2}}=\frac{k\lambda'\ell}{y_0\sqrt{y_0^2+\ell^2/4}}=\frac{kQ}{(R/\sqrt2)\sqrt{R^2/2+R^2/2}}$$
$$\boxed{E_{\text{rod}}=\frac{\sqrt2\,kQ}{R^2}\approx1.41\,\frac{kQ}{R^2}}\qquad\frac{E_{\text{rod}}}{E_{\text{arc}}}=\frac{\pi}{2}\approx1.57>1\ \checkmark$$
directed along $y=x$ toward the third quadrant, like the arc's.

**Units check.** $kQ/R^2$: $(\text{N·m}^2/\text{C}^2)(\text{C})/\text{m}^2=\text{N/C}$. ✓
**Limiting cases.** Extending the same integral to a semicircle ($0$ to $\pi$) gives $E_x=0$, $|E_y|=2k\lambda/R$, the known semicircle result. ✓ A full circle ($0$ to $2\pi$) gives zero. ✓ Squeezing the arc to a tiny angle $\Delta\theta$ around $45^\circ$ gives $k(\lambda R\Delta\theta)/R^2=kQ/R^2$, a point charge. ✓

> **Points a reader would look for**
> - $\vec E=k\int dq\,\hat r/r^2$ with $dq=\lambda R\,d\theta$ and $\lambda=2Q/(\pi R)$ (arc length $\pi R/2$, not $\pi R$).
> - Both components integrated with limits $0$ to $\pi/2$; magnitude by Pythagoras; direction stated.
> - Sign of $q_0$ argued from direction, magnitude matched.
> - Comparison justified by distance (closer) with equal angular spread, not "a rod is stronger".
> - Perpendicular-bisector integral set up with $\cos$ factor $y_0/\sqrt{s^2+y_0^2}$ and correct limits.

##### u08-wp-03 — Answer key

*Independent solution (SymPy).*

###### (a) Field at O due to the arc

Start from $d\vec E=\dfrac{k\,dq}{r^2}\hat r$ (field points away from $dq$). Linear density $\lambda=\dfrac{Q}{\pi R/2}=\dfrac{2Q}{\pi R}$, $dq=\lambda R\,d\theta$, element at angle $\theta$ from $+x$, $0\le\theta\le\pi/2$. The field at $O$ points from the element toward $O$: components $-\cos\theta,-\sin\theta$.

$$E_x=-\int_0^{\pi/2}\frac{k\lambda}{R}\cos\theta\,d\theta=-\frac{k\lambda}{R},\qquad E_y=-\frac{k\lambda}{R}$$

$$\boxed{E_x=E_y=-\frac{2kQ}{\pi R^2},\qquad E=\frac{2\sqrt2\,kQ}{\pi R^2}\approx0.900\,\frac{kQ}{R^2}}$$
directed along $225^\circ$ (toward the third quadrant).

###### (b) Cancelling charge

Needed field from $q_0$ at $O$: magnitude $\frac{2\sqrt2kQ}{\pi R^2}$ pointing along $+(1,1)$, i.e. away from $q_0$, so $q_0$ is **positive**.

$$\boxed{q_0=+\frac{2\sqrt2}{\pi}Q\approx+0.90\,Q}$$

###### (c) Chord versus arc

$$\boxed{\text{Greater}}$$

The same charge $Q$ sits on the same side of $O$, spanning the same $90^\circ$ of directions, but every point of the chord is closer to $O$ ($R/\sqrt2\le r\le R$) than the arc's constant $R$. With $E\propto1/r^2$ each bit of charge contributes more along the symmetry axis, and the perpendicular parts cancel in both cases. (Heuristic: it is not a strict proof because the uniform-length charge on the chord is spread differently in angle; part (d) settles it quantitatively.)

###### (d) Straight rod

$h=R/\sqrt2$, $\lambda_c=\dfrac{Q}{\sqrt2R}$, rod subtends $\phi=\pm\pi/4$ about the symmetry axis; transverse components cancel.

$$E=\frac{k\lambda_c}{h}\left(\sin\tfrac{\pi}{4}+\sin\tfrac{\pi}{4}\right)$$
$$\boxed{E_{\text{rod}}=\frac{\sqrt2\,kQ}{R^2}\approx1.41\,\frac{kQ}{R^2}}$$

Ratio $E_{\text{rod}}/E_{\text{arc}}=\pi/2\approx1.57>1$, confirming (c).

##### u08-wp-04 — Solution

**Setup (Gaussian surface).** The charge is spherically symmetric, so $\vec E$ is radial and has the same magnitude everywhere on any concentric sphere. Choose a concentric Gaussian sphere of radius $r$: $\vec E\parallel d\vec A$ everywhere and $E$ is constant on it, so $\oint\vec E\cdot d\vec A=E_r(4\pi r^2)$. Then $E_r=\dfrac{q_{\text{enc}}}{4\pi\varepsilon_0r^2}=\dfrac{kq_{\text{enc}}}{r^2}$.

###### (a)
- **(i) $r<a$:** $q_{\text{enc}}=Q\dfrac{r^3}{a^3}$ $\Rightarrow$ $\boxed{E_r=\dfrac{kQr}{a^3}}$
- **(ii) $a<r<b$:** $q_{\text{enc}}=Q$ $\Rightarrow$ $\boxed{E_r=\dfrac{kQ}{r^2}}$
- **(iii) $b<r<c$:** the enclosed part of the shell is the fraction $\dfrac{r^3-b^3}{c^3-b^3}$ of its volume:
$$q_{\text{enc}}=Q-2Q\frac{r^3-b^3}{c^3-b^3}\quad\Rightarrow\quad\boxed{E_r=\frac{kQ}{r^2}\left[1-\frac{2(r^3-b^3)}{c^3-b^3}\right]}$$
- **(iv) $r>c$:** $q_{\text{enc}}=Q-2Q=-Q$ $\Rightarrow$ $\boxed{E_r=-\dfrac{kQ}{r^2}}$ (points inward).

###### (b)
$E_r=0$ where $q_{\text{enc}}=0$: $\dfrac{2(r_0^3-b^3)}{c^3-b^3}=1$
$$\boxed{r_0=\left(\frac{b^3+c^3}{2}\right)^{1/3}}\qquad b=2a,\ c=3a:\ r_0=(17.5)^{1/3}a\approx\boxed{2.60\,a}$$
It lies inside the shell ($2a<2.60a<3a$). ✓

###### (c)

> **[Figure]** E_r versus r: linear rise to kQ/a^2 at a, 1/r^2 fall to kQ/b^2 at b, continues falling through zero at 2.60a to -kQ/c^2 at c, then negative and approaching zero like -1/r^2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-04_E-vs-r.png))

Key values: $E_r(a)=kQ/a^2$; $E_r(b)=kQ/(4a^2)$; $E_r(c^+)=-kQ/(9a^2)$; zero at $r_0\approx2.60a$; approaches $0^-$ as $r\to\infty$.

###### (d)
$\boxed{\text{Continuous.}}$ A jump in $E$ needs a *surface* charge (a finite charge in zero thickness). The shell's charge is spread through its volume, so as the Gaussian sphere grows past $r=b$, $q_{\text{enc}}$ changes smoothly from $Q$; at $r=b$ both expressions (ii) and (iii) give $kQ/b^2$. Only the slope changes. (Likewise at $r=a$ and $r=c$.)

###### (e)
$$\Phi=\frac{q_{\text{enc}}}{\varepsilon_0}=\boxed{-\frac{Q}{\varepsilon_0}}\quad(\text{net inward})$$

**Units check.** $kQ/r^2$ in N/C; the bracket in (iii) is dimensionless. ✓
**Limiting cases.** In (iii), $r=b$ gives $kQ/b^2$ and $r=c$ gives $kQ(1-2)/c^2=-kQ/c^2$, matching (ii) and (iv). ✓ If the shell were thin ($c\to b$), $r_0\to b$: the field would flip sign abruptly at the shell, as a surface charge does. ✓

> **Points a reader would look for**
> - Gaussian sphere justified by symmetry; $E$ constant and parallel to $d\vec A$; area $4\pi r^2$.
> - Volume fractions $r^3/a^3$ and $(r^3-b^3)/(c^3-b^3)$ (not $r/a$ or $r^2$).
> - Sign: field points inward for $r>c$ because $q_{\text{enc}}<0$.
> - Graph: linear, then $1/r^2$, then a smooth curve through zero inside the shell, then negative $1/r^2$; no jumps.
> - Continuity argued from the absence of surface charge.

##### u08-wp-04 — Answer key

*Independent solution (SymPy). Let $k=1/4\pi\varepsilon_0$.*

###### (a) Field in each region (Gauss: $E_r\,4\pi r^2=Q_{\text{enc}}/\varepsilon_0$, concentric spherical surface; $E$ is radial with equal magnitude everywhere on it by symmetry)

| Region | $Q_{\text{enc}}$ | $E_r$ |
|---|---|---|
| (i) $r<a$ | $Q\,r^3/a^3$ | $\boxed{\dfrac{Qr}{4\pi\varepsilon_0a^3}}$ |
| (ii) $a<r<b$ | $Q$ | $\boxed{\dfrac{Q}{4\pi\varepsilon_0r^2}}$ |
| (iii) $b<r<c$ | $Q-2Q\dfrac{r^3-b^3}{c^3-b^3}$ | $\boxed{\dfrac{Q}{4\pi\varepsilon_0r^2}\left[1-\dfrac{2(r^3-b^3)}{c^3-b^3}\right]}$ |
| (iv) $r>c$ | $-Q$ | $\boxed{-\dfrac{Q}{4\pi\varepsilon_0r^2}}$ |

###### (b) Zero of the field

$Q_{\text{enc}}=0\Rightarrow r_0^3-b^3=\tfrac12(c^3-b^3)$

$$\boxed{r_0=\left[\frac{b^3+c^3}{2}\right]^{1/3}}\qquad b=2a,\ c=3a:\ \boxed{r_0=(17.5)^{1/3}a\approx2.60\,a}$$

###### (c) Graph ($kQ/a^2$ units)

> **[Figure]** E_r versus r ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/answer_keys/figures/u08-wp-04_key_c.png))

Linear rise to $kQ/a^2$ at $r=a$; $1/r^2$ decrease to $kQ/4a^2$ at $r=b=2a$ (no jump); continues falling, crosses zero at $2.60a$, reaches $-kQ/9a^2$ at $r=c$ (continuous), then $-kQ/r^2$ (negative, magnitude falling).

###### (d) Continuity at $r=b$

$$\boxed{\text{Continuous.}}$$
Only volume charge is present; there is no surface charge at $r=b$, and a discontinuity in $E_r$ requires a surface charge ($\Delta E_r=\sigma/\varepsilon_0$). Formula check: region (ii) and (iii) both give $kQ/b^2$ at $r=b$.

###### (e) Flux through sphere of radius $4a$

$$\boxed{\Phi=\frac{Q_{\text{enc}}}{\varepsilon_0}=-\frac{Q}{\varepsilon_0}}$$

##### u08-wp-05 — Solution

###### (a) Line charge alone
**Surface:** a coaxial cylinder of radius $s$ and length $\ell$ around the line. By symmetry $\vec E$ is radial and constant in magnitude on the curved side; on the end caps $\vec E$ is parallel to the cap's surface (perpendicular to $d\vec A$), so the caps carry zero flux.
$$\oint\vec E\cdot d\vec A=E(2\pi s\ell)=\frac{\lambda\ell}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E_{\text{line}}=\frac{\lambda}{2\pi\varepsilon_0 s}}\quad(\text{toward the line, since it is negative})$$

###### (b) Sheet alone
**Surface:** a pillbox (cylinder) of cap area $A$ straddling the sheet, axis perpendicular to it. By symmetry $\vec E$ is perpendicular to the sheet, equal in magnitude on both sides; it pierces both caps outward and is parallel to the curved side (zero flux there).
$$2EA=\frac{\sigma A}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E_{\text{sheet}}=\frac{\sigma}{2\varepsilon_0}}\quad(\text{away from the sheet, independent of distance})$$

###### (c) Superposition on the $x$-axis
- **(i) $x=d/2$** (between): sheet field $+x$; line field toward the line, also $+x$; $s=d/2$.
$$\boxed{\vec E=\left(\frac{\sigma}{2\varepsilon_0}+\frac{\lambda}{\pi\varepsilon_0 d}\right)\hat x}$$
- **(ii) $x=2d$** (beyond the line): sheet field $+x$; line field toward the line, now $-x$; $s=d$.
$$\boxed{\vec E=\left(\frac{\sigma}{2\varepsilon_0}-\frac{\lambda}{2\pi\varepsilon_0 d}\right)\hat x}\quad(\text{direction depends on which term is larger})$$

###### (d)
**(i)** In $0<x<d$ both fields point $+x$: never zero. For $x>d$ the sheet field is $+x$ and the line field is $-x$; the line field is huge near the line and falls toward zero far away while the sheet field stays constant, so they are equal somewhere: **always one zero**. For $x<0$ the sheet field is $-x$ and the line field is $+x$, but the line field is at most $\lambda/(2\pi\varepsilon_0 d)$ there (largest at $x=0^-$), so a zero exists only if $\lambda/(2\pi\varepsilon_0 d)>\sigma/2\varepsilon_0$, i.e. $\lambda>\pi\sigma d$.

**(ii)** Set magnitudes equal: $\dfrac{\sigma}{2\varepsilon_0}=\dfrac{\lambda}{2\pi\varepsilon_0 s}\Rightarrow s=\dfrac{\lambda}{\pi\sigma}$ from the line.
$$\boxed{x_1=d+\frac{\lambda}{\pi\sigma}\ (\text{always});\qquad x_2=d-\frac{\lambda}{\pi\sigma}\ (\text{only if }\lambda>\pi\sigma d,\ \text{then }x_2<0)}$$

**(iii)** $\lambda/(\pi\sigma)=\dfrac{0.50\times10^{-6}}{\pi(4.0\times10^{-6})}=0.040$ m $<d$, so only $x_1$ exists:
$$\boxed{x=0.14\ \text{m}}$$

###### (e)
The sheet's field at the line is $\sigma/2\varepsilon_0$ in $+x$; the line's charge is negative, so the force is in $-x$ (toward the sheet, attraction).
$$\frac{F}{\ell}=\lambda\,\frac{\sigma}{2\varepsilon_0}\quad\Rightarrow\quad\boxed{\frac{F}{\ell}=\frac{\lambda\sigma}{2\varepsilon_0},\ \text{toward the sheet}}$$

**Units check.** $\lambda/(\varepsilon_0 s)$: $(\text{C/m})/(\text{C}^2/\text{N·m}^2\cdot\text{m})=\text{N/C}$ ✓; $\lambda/\sigma$ is (C/m)/(C/m²) = m ✓; $\lambda\sigma/\varepsilon_0$ is N/m ✓.
**Limiting cases.** Check by substitution: at $s=\lambda/(\pi\sigma)$ the line field is $\dfrac{\lambda}{2\pi\varepsilon_0}\cdot\dfrac{\pi\sigma}{\lambda}=\dfrac{\sigma}{2\varepsilon_0}$, equal to the sheet's. ✓ $\sigma\to0$: $x_1\to\infty$, since a lone line charge has no finite null point. ✓ $\lambda\to0$: the null point closes in on the line itself, where the line's field can still match any finite $\sigma/2\varepsilon_0$. ✓

> **Points a reader would look for**
> - Cylinder (line) and pillbox (sheet) surfaces named, with why the caps/curved side carry no flux; areas $2\pi s\ell$ and $2A$.
> - Directions of each field stated in each region before adding (vector superposition).
> - Region argument for the zero(s), including the condition $\lambda>\pi\sigma d$.
> - Force direction from the **negative** line charge.

##### u08-wp-05 — Answer key

*Independent solution (SymPy).*

###### (a) Line charge (Gauss)

Coaxial cylinder radius $s$, length $L$. By symmetry $\vec E$ is radial (toward the line since $-\lambda$), constant on the curved wall, parallel to the end caps so $\vec E\cdot\hat n=0$ there (zero flux).
$$E(2\pi sL)=\frac{\lambda L}{\varepsilon_0}\Rightarrow\boxed{E=\frac{\lambda}{2\pi\varepsilon_0 s}}\ \text{(directed toward the line)}$$

###### (b) Sheet (Gauss)

Pillbox of face area $A$ straddling the sheet, $\vec E\perp$ sheet, pointing away, symmetric on both sides: $2EA=\sigma A/\varepsilon_0$, so
$$\boxed{E=\frac{\sigma}{2\varepsilon_0}}$$

###### (c) Net field on the x-axis

(i) $x=d/2$: sheet $+\hat x$ and line (attracting, at distance $d/2$) $+\hat x$:
$$\boxed{E=\left(\frac{\sigma}{2\varepsilon_0}+\frac{\lambda}{\pi\varepsilon_0d}\right)\hat x}$$

(ii) $x=2d$: sheet $+\hat x$, line (distance $d$) pulls $-\hat x$:
$$\boxed{E=\left(\frac{\sigma}{2\varepsilon_0}-\frac{\lambda}{2\pi\varepsilon_0d}\right)\hat x=\frac{\pi d\sigma-\lambda}{2\pi\varepsilon_0d}\,\hat x}$$
($+\hat x$ if $\sigma>\lambda/\pi d$, else $-\hat x$.)

###### (d) Zero field

(i) $0<x<d$: both fields $+\hat x$, never zero. Possible in $x<0$ (sheet $-\hat x$, line $+\hat x$) and in $x>d$ (sheet $+\hat x$, line $-\hat x$).

(ii) Setting $\sigma/2\varepsilon_0=\lambda/2\pi\varepsilon_0|x-d|$ gives $|x-d|=\lambda/\pi\sigma$:
$$\boxed{x=d+\frac{\lambda}{\pi\sigma}\ (x>d)\quad\text{and}\quad x=d-\frac{\lambda}{\pi\sigma}\ (\text{valid only if }\lambda/\pi\sigma>d)}$$

(iii) $\lambda/\pi\sigma=0.0398$ m $<d$, so the $x<0$ candidate ($x=+0.060$ m) is not in $x<0$: rejected.
$$\boxed{x=0.14\ \text{m (only)}}$$

###### (e) Force per unit length on the line from the sheet

$F/L=\lambda E_{\text{sheet}}$; sheet is positive, line negative: attraction.
$$\boxed{\frac{F}{L}=\frac{\sigma\lambda}{2\varepsilon_0},\ \text{directed in }-\hat x\text{ (toward the sheet)}}$$

##### u08-wp-06 — Solution

**Setup.** $\rho$ depends only on $r$, so the distribution is spherically symmetric: $\vec E$ is radial and uniform in magnitude on any concentric sphere. Use a concentric Gaussian sphere of radius $r$; $\oint\vec E\cdot d\vec A=E(4\pi r^2)$. Because $\rho$ varies, $q_{\text{enc}}$ must be built from thin shells $dV=4\pi s^2\,ds$ (use a dummy variable $s$ for the integration, $r$ for the limit).

###### (a)
$$Q=\int_0^R\rho_0\left(1-\frac{s}{R}\right)4\pi s^2\,ds=4\pi\rho_0\left[\frac{R^3}{3}-\frac{R^3}{4}\right]\quad\Rightarrow\quad\boxed{Q=\frac{\pi\rho_0R^3}{3}}$$

###### (b)
$$q_{\text{enc}}(r)=4\pi\rho_0\left(\frac{r^3}{3}-\frac{r^4}{4R}\right)$$
$$E(4\pi r^2)=\frac{q_{\text{enc}}}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E(r)=\frac{\rho_0}{\varepsilon_0}\left(\frac{r}{3}-\frac{r^2}{4R}\right)}\qquad(r<R)$$

###### (c)
$$\frac{dE}{dr}=\frac{\rho_0}{\varepsilon_0}\left(\frac13-\frac{r}{2R}\right)=0\quad\Rightarrow\quad\boxed{r_{\max}=\frac{2R}{3}}$$
$$E_{\max}=\frac{\rho_0}{\varepsilon_0}\left(\frac{2R}{9}-\frac{R}{9}\right)=\boxed{\frac{\rho_0R}{9\varepsilon_0}}$$
($d^2E/dr^2=-\rho_0/(2\varepsilon_0R)<0$, so it is a maximum.) The maximum is *inside* the sphere: beyond $2R/3$ the extra charge added per shell is too small to keep up with the growing $4\pi r^2$.

###### (d)
$q_{\text{enc}}=Q$ for $r>R$:
$$E(4\pi r^2)=\frac{\pi\rho_0R^3}{3\varepsilon_0}\quad\Rightarrow\quad\boxed{E(r)=\frac{\rho_0R^3}{12\varepsilon_0r^2}}\qquad(r>R)$$
At $r=R$: outside gives $\rho_0R/(12\varepsilon_0)$; inside gives $\frac{\rho_0}{\varepsilon_0}\left(\frac R3-\frac R4\right)=\frac{\rho_0R}{12\varepsilon_0}$. ✓ Continuous (no surface charge; in fact $\rho(R)=0$).

###### (e)
**(i)** $\boxed{\text{Greater.}}$ Both spheres have the same total $Q$, but the nonuniform one has its charge concentrated toward the centre (density largest at $r=0$, zero at $R$). So a Gaussian sphere of radius $R/2$ encloses **more** charge for the nonuniform sphere, and with the same Gaussian area $4\pi(R/2)^2$, Gauss's law gives a larger $E$.

**(ii)** Uniform sphere: $E_u=\dfrac{kQr}{R^3}=\dfrac{Qr}{4\pi\varepsilon_0R^3}=\dfrac{\rho_0r}{12\varepsilon_0}$. At $r=R/2$:
$$E_{nu}=\frac{\rho_0R}{\varepsilon_0}\left(\frac16-\frac1{16}\right)=\frac{5\rho_0R}{48\varepsilon_0},\qquad E_u=\frac{\rho_0R}{24\varepsilon_0}\quad\Rightarrow\quad\boxed{\frac{E_{nu}}{E_u}=\frac52}$$

**(iii)** $E_{nu}-E_u=\dfrac{\rho_0}{\varepsilon_0}\left(\dfrac r4-\dfrac{r^2}{4R}\right)=\dfrac{\rho_0\,r(R-r)}{4\varepsilon_0R}>0$ for $0<r<R$, so they are **not equal inside**; they become equal at $r=R$ and **remain equal for all $r\ge R$**, because outside, each acts as a point charge $Q$ at the centre.

###### (f)

> **[Figure]** E(r): nonuniform sphere rises steeply to a maximum rho0 R/(9 eps0) at 2R/3, then falls to rho0 R/(12 eps0) at R; the uniform sphere rises linearly to the same value at R; both then fall together as 1/r^2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-06_E-vs-r.png))

**Units check.** $\rho_0R^3$ is C ✓; $\rho_0r/\varepsilon_0$: $(\text{C/m}^3)(\text{m})/(\text{C}^2/\text{N·m}^2)=\text{N/C}$ ✓.
**Limiting cases.** $r\to0$: $E\approx\rho_0r/(3\varepsilon_0)$, the uniform-sphere result for density $\rho_0$, correct because near the centre $\rho\approx\rho_0$. ✓ $r\gg R$: $E\to kQ/r^2$. ✓

> **Points a reader would look for**
> - Gaussian sphere justified by spherical symmetry.
> - $q_{\text{enc}}=\int\rho\,4\pi s^2\,ds$ with limits $0\to r$ (inside) and $0\to R$ (total); not $\rho\cdot\frac43\pi r^3$.
> - Correct $E(r)$ with $4\pi r^2$ in the denominator.
> - Maximum by setting $dE/dr=0$.
> - Comparison justified by **enclosed charge** at equal Gaussian area.
> - Sketch: maximum inside at $2R/3$, continuous at $R$, common $1/r^2$ tail.

##### Answer key: u08-wp-06 (charge thinning toward the surface)

Independent solution; SymPy check.

**(a)** $Q=\int_0^R\rho_0(1-s/R)\,4\pi s^2\,ds=4\pi\rho_0R^3\left(\tfrac13-\tfrac14\right)$

$$\boxed{Q=\dfrac{\pi\rho_0R^3}{3}}$$

**(b)** Concentric Gaussian sphere: $E(4\pi r^2)=q_{enc}/\varepsilon_0$, $q_{enc}=4\pi\rho_0\left(\tfrac{r^3}{3}-\tfrac{r^4}{4R}\right)$.

$$\boxed{E(r)=\dfrac{\rho_0}{\varepsilon_0}\left(\dfrac r3-\dfrac{r^2}{4R}\right)=\dfrac{\rho_0 r(4R-3r)}{12\varepsilon_0R},\quad r<R}$$

**(c)** $dE/dr=0 \Rightarrow \tfrac13-\tfrac{r}{2R}=0$.

$$\boxed{r_{max}=\dfrac{2R}{3},\qquad E_{max}=\dfrac{\rho_0R}{9\varepsilon_0}}$$

**(d)** $q_{enc}=Q$:

$$\boxed{E(r)=\dfrac{\rho_0R^3}{12\varepsilon_0r^2},\quad r>R}$$

At $r=R$ both give $\rho_0R/(12\varepsilon_0)$ (SymPy difference = 0).

**(e)**
- (i) **Greater.** Same $Q$, but the nonuniform sphere has more of it near the center, so a Gaussian sphere of radius $R/2$ encloses more charge; same area, so larger $E$.
- (ii) Uniform: $E_u=\rho_0 r/(12\varepsilon_0)$. At $R/2$: $E_{nu}=5\rho_0R/(48\varepsilon_0)$, $E_u=\rho_0R/(24\varepsilon_0)$.

$$\boxed{E_{nu}/E_u=5/2}$$

- (iii) **Yes, for every $r\ge R$** (they are equal at $r=R$ and everywhere outside), because both have the same $q_{enc}=Q$ and spherical symmetry. Not equal anywhere for $0<r<R$: $E_{nu}-E_u=\rho_0r(R-r)/(4\varepsilon_0R)>0$.

**(f)**

> **[Figure]** E(r) for both spheres: nonuniform peaks at 2R/3 with value rho0 R/(9 eps0), uniform rises linearly; both equal rho0 R/(12 eps0) at R and share a 1/r^2 tail ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/answer_keys/figures/u08-wp-06_key_f.png))

##### u08-wp-07 — Solution

**Setup.** Everything depends only on $r$ and the cylinders are very long, so $\vec E$ is radial (perpendicular to the axis) and depends only on $r$. Gaussian surface: a coaxial cylinder of radius $r$ and length $L$. On its curved side $\vec E\parallel d\vec A$ with constant magnitude; on the end caps $\vec E$ is parallel to the cap surface, so they carry no flux. Thus $\oint\vec E\cdot d\vec A=E(2\pi rL)$. Volume element: thin cylindrical shell $dV=2\pi sL\,ds$.

###### (a)
$[\rho]=\text{C/m}^3$ and $[r]=\text{m}$, so $\boxed{[C]=\text{C/m}^2}$.

###### (b)
$$q_{\text{enc}}=\int_0^r\frac{C}{s}\,2\pi sL\,ds=2\pi CLr$$
$$E(2\pi rL)=\frac{2\pi CLr}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\frac{C}{\varepsilon_0}\ \ (\text{constant, radially outward})}$$

###### (c)
$\boxed{\text{Disagree.}}$ The density does blow up as $1/r$, but the volume of each thin shell shrinks as $r$ (its volume is $2\pi rL\,dr$), so each shell holds the same charge, $2\pi CL\,dr$. The enclosed charge $2\pi CLr$ therefore goes to zero linearly as $r\to0$, exactly as fast as the Gaussian area $2\pi rL$, and their ratio, $E=C/\varepsilon_0$, stays finite.

###### (d)
$E=0$ for $r>c$ means a Gaussian cylinder there encloses zero charge (and by symmetry $E$ would otherwise be nonzero):
$$2\pi CLa+\rho_s\,\pi(c^2-b^2)L=0\quad\Rightarrow\quad\boxed{\rho_s=-\frac{2Ca}{c^2-b^2}}\quad(\text{negative})$$

###### (e)
**$a<r<b$:** $q_{\text{enc}}=2\pi CLa$ $\Rightarrow$ $\boxed{E=\dfrac{Ca}{\varepsilon_0 r}}$ (outward)

**$b<r<c$:** $q_{\text{enc}}=2\pi CLa+\rho_s\pi(r^2-b^2)L=2\pi CLa\left[1-\dfrac{r^2-b^2}{c^2-b^2}\right]$
$$E(2\pi rL)=\frac{q_{\text{enc}}}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\frac{Ca}{\varepsilon_0 r}\cdot\frac{c^2-r^2}{c^2-b^2}}\quad(\text{outward, falling to }0\text{ at }r=c)$$

###### (f)

> **[Figure]** E(r): flat at C/eps0 from 0 to a, then falling as 1/r to C/(2 eps0) at b=2a, then falling faster to zero at c=3a, zero beyond ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-07_E-vs-r.png))

Labels: $E(a)=C/\varepsilon_0$; $E(b)=Ca/(\varepsilon_0b)=C/(2\varepsilon_0)$; $E=0$ for $r\ge c$. The graph is continuous everywhere (all charge is volume charge).

**Units check.** $C/\varepsilon_0$: $(\text{C/m}^2)/(\text{C}^2/\text{N·m}^2)=\text{N/C}$ ✓; $\rho_s$: $(\text{C/m}^2)(\text{m})/\text{m}^2=\text{C/m}^3$ ✓.
**Limiting cases.** Continuity: at $r=a$, $Ca/(\varepsilon_0a)=C/\varepsilon_0$ ✓; at $r=b$ the shell formula gives $Ca/(\varepsilon_0b)$ ✓; at $r=c$ it gives $0$ ✓. Far from a lone inner cylinder (no shell), $E=Ca/(\varepsilon_0 r)=\lambda/(2\pi\varepsilon_0r)$ with $\lambda=2\pi Ca$, the line-charge field ✓.

> **Points a reader would look for**
> - Coaxial Gaussian cylinder; curved area $2\pi rL$; caps carry no flux (stated why).
> - $q_{\text{enc}}=\int\rho\,2\pi sL\,ds$ (shell volume element includes $s$, which cancels $1/s$).
> - Constant $E$ inside, with the "shell charge is constant" argument for (c).
> - Zero net charge per length from $E=0$ outside; sign of $\rho_s$.
> - Area fraction $(r^2-b^2)/(c^2-b^2)$ (not cubes) in the shell.
> - Sketch flat, then $1/r$, then to zero at $c$, continuous.

##### Answer key: u08-wp-07 (cylinder with rho = C/r inside a neutralizing shell)

Independent solution; SymPy check.

**(a)** $[C]=[\rho][r]$ $\Rightarrow$ $\boxed{\text{C/m}^2}$

**(b)** Gaussian surface: coaxial cylinder, radius $r<a$, length $L$. $\vec E$ is radial by symmetry, so the end caps carry no flux and $|E|$ is the same everywhere on the curved side. Flux $=E\,2\pi rL$. $q_{enc}=\int_0^r (C/s)\,2\pi sL\,ds=2\pi CLr$.

$$\boxed{E=\dfrac{C}{\varepsilon_0}\ \text{(constant, radially outward)},\quad 0<r<a}$$

**(c)** **Disagree.** The enclosed charge goes to zero as $r$ (shell volume $\propto r$ cancels $1/r$ density), as fast as the Gaussian area $2\pi rL$; the ratio $E=C/\varepsilon_0$ stays finite.

**(d)** Net charge per length must vanish for $E=0$ outside: $2\pi Ca+\rho_s\pi(c^2-b^2)=0$.

$$\boxed{\rho_s=-\dfrac{2Ca}{c^2-b^2}\quad(\text{negative})}$$

**(e)**

$$\boxed{a<r<b:\quad E=\dfrac{Ca}{\varepsilon_0 r}}\qquad
\boxed{b<r<c:\quad E=\dfrac{Ca}{\varepsilon_0 r}\,\dfrac{c^2-r^2}{c^2-b^2}}$$

(both outward; second from $q_{enc}/L=2\pi Ca+\rho_s\pi(r^2-b^2)$.)

**(f)** For $b=2a$, $c=3a$: $E(a)=C/\varepsilon_0$, $E(b)=C/(2\varepsilon_0)$ (both sides of $b$), $E(c)=0$; shell region $E=C(9a^2-r^2)/(5\varepsilon_0 a r)$.

> **[Figure]** E(r): flat at C/eps0 to a, falls as 1/r to C/(2 eps0) at 2a, then falls to 0 at 3a, zero beyond ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/answer_keys/figures/u08-wp-07_key_f.png))

##### u08-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

###### Worked solution

**Gaussian surface.** The slab is infinite in $y$ and $z$ and $\rho$ is even in $x$, so $\vec E$ is along $\pm x$, depends only on $|x|$, points away from the midplane ($\rho>0$), and is zero at $x=0$. Use a cylindrical pillbox with its axis along $x$, caps of area $A$ at $-x$ and $+x$. $\vec E$ is perpendicular to both caps and outward on both; on the curved side $\vec E$ is parallel to the surface, so no flux. Thus $\oint\vec E\cdot d\vec A=2EA$.

**A(i).**
$$\oint\vec E\cdot d\vec A=\frac{q_{\text{enc}}}{\varepsilon_0},\qquad q_{\text{enc}}=\int\rho\,dV=\int_{-x}^{x}\rho_0\frac{s^2}{d^2}A\,ds=\frac{2\rho_0Ax^3}{3d^2}$$
$$2EA=\frac{2\rho_0Ax^3}{3\varepsilon_0d^2}\quad\Rightarrow\quad\boxed{E=\frac{\rho_0x^3}{3\varepsilon_0d^2}}$$

**A(ii).** For $x>d$ the pillbox encloses the whole thickness:
$$2E_{\text{out}}A=\frac{1}{\varepsilon_0}\int_{-d}^{d}\rho_0\frac{s^2}{d^2}A\,ds=\frac{2\rho_0Ad}{3\varepsilon_0}\quad\Rightarrow\quad\boxed{E_{\text{out}}=\frac{\rho_0d}{3\varepsilon_0}}$$
(independent of distance, like any infinite planar distribution).

**A(iii).**

> **[Figure]** E_x vs x: flat at -rho0 d/(3 eps0) for x < -d, a cubic curve rising through zero with zero slope at x = 0 for -d < x < d, flat at +rho0 d/(3 eps0) for x > d ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-08_E-vs-x_solution.png))

$E_x$ is an odd function: negative (pointing $-x$) for $x<0$ and positive for $x>0$; cubic inside (flat at the origin, concave up for $0<x<d$), continuous at $\pm d$, constant outside.

**B.** Superposition at $x=3d$ (to the right of both). Slab: $+\rho_0d/(3\varepsilon_0)$ along $+x$. Sheet (by Gauss's law, $\oint\vec E\cdot d\vec A=q_{\text{enc}}/\varepsilon_0$ with a pillbox through the sheet: $2E_sA=|\sigma|A/\varepsilon_0$): magnitude $|\sigma|/(2\varepsilon_0)$, along $+x$ on the right if $\sigma>0$. For zero net field the sheet's field must point $-x$ at $x=3d$, so $\sigma<0$:
$$\frac{\rho_0d}{3\varepsilon_0}+\frac{\sigma}{2\varepsilon_0}=0\quad\Rightarrow\quad\boxed{\sigma=-\frac{2\rho_0d}{3}}$$
Check: the total charge per area is $\frac{2\rho_0d}{3}+\sigma=0$, so the system is neutral per unit area and the field outside both (to the far left as well) vanishes. ✓

**Units check.** $\rho_0x^3/(\varepsilon_0d^2)$: $(\text{C/m}^3)\text{m}/(\text{C}^2/\text{N·m}^2)=\text{N/C}$ ✓; $\rho_0d$ is C/m² ✓.
**Limiting case.** At $x=d$, A(i) gives $\rho_0d/(3\varepsilon_0)$, matching A(ii): continuous because there is no surface charge. ✓ If $\rho$ were uniform ($\rho_0$), the same method gives $E=\rho_0x/\varepsilon_0$, the known uniform-slab result. ✓

###### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A(i) | A1 | For a multistep derivation that includes the equation $\oint\vec E\cdot d\vec A=\dfrac{q_{\text{enc}}}{\varepsilon_0}$. *Scoring note: vector notation not required.* |
| | A2 | For a correct expression for the flux through an appropriate Gaussian surface (e.g. $2EA$ for a pillbox with both faces inside the slab, or $EA$ with one face at the midplane where $E=0$). |
| | A3 | For an attempt to integrate the charge density to obtain $q_{\text{enc}}$ that includes correct limits (e.g. $\int_{-x}^{x}\rho_0\frac{s^2}{d^2}A\,ds$ or $\int_0^x$ with a one-sided surface), leading to $E=\dfrac{\rho_0x^3}{3\varepsilon_0d^2}$ or equivalent. |
| A(ii) | A4 | For enclosing the full slab thickness: limits $-d$ to $d$ (or $0$ to $d$ for a one-sided surface). |
| | A5 | For a correct expression, $E_{\text{out}}=\dfrac{\rho_0d}{3\varepsilon_0}$ or algebraic equivalent. *Scoring note: consistent with A(i) setup earns this point.* |
| A(iii) | A6 | For a curve inside the slab ($-d<x<d$) that passes through $E_x=0$ at $x=0$, is positive and increasing for $0<x<d$, and is negative for $-d<x<0$ (odd symmetry). *Scoring note: a zero slope at $x=0$ and a precise cubic shape are not required; any smooth increasing curve consistent with A(i) earns this point.* |
| | A7 | For horizontal lines for $|x|>d$, with $E_x>0$ for $x>d$ and $E_x<0$ for $x<-d$, meeting the interior curve at $x=\pm d$. |
| B | B1 | For a multistep derivation that includes Gauss's law for the sheet or the expression $E_{\text{sheet}}=\dfrac{\sigma}{2\varepsilon_0}$. |
| | B2 | For indicating that the net field at $x=3d$ is the sum of the slab and sheet fields and that they must point in opposite directions. |
| | B3 | For a correct expression, $\sigma=-\dfrac{2\rho_0d}{3}$. *Scoring note: the magnitude $\frac{2\rho_0d}{3}$ with sign stated or clearly indicated as negative earns this point; a positive answer does not.* |
| | | **Total: 10 points** |

**Acceptable alternatives.** A one-sided pillbox from $x=0$ (where $E=0$ by symmetry) to $x$ with flux $EA$ and $q_{\text{enc}}=\int_0^x$; superposition of thin sheets $dE=\rho\,ds/(2\varepsilon_0)$ (earns A2–A5 if correct; A1 requires Gauss's law as asked).

###### Common mistakes (drawn from Chief Reader commentary on Gauss's-law questions)
- Using $q_{\text{enc}}=\rho\cdot(\text{volume})$ with the nonuniform $\rho$ (gives $\rho_0x^3/(\varepsilon_0d^2)$, missing the $1/3$). The 2025 CR report flagged confusion among linear, area and volume densities and among enclosed-charge regions.
- Counting flux through the curved side of the pillbox, or only one cap when the surface straddles the midplane.
- Using a radius-like variable or $d$ in place of $x$ in the integrand (the CR noted students replacing the variable with a boundary value).
- Sketch inconsistent with the derived expression: linear or parabolic inside, or field decaying outside. Readers check the sketch against A(i)–(ii).
- Taking $\sigma>0$ by assuming "the sheet must cancel" without checking directions on the right of the sheet.

##### Answer key: u08-wp-08 (exam-mimic MR, 10 points)

Independent solution; SymPy check.

**A(i)** Pillbox, caps of area $A$ at $\pm x$ (E outward, zero flux through the side): $2EA=q_{enc}/\varepsilon_0$, $q_{enc}=2A\int_0^x\rho_0 s^2/d^2\,ds=2A\rho_0x^3/(3d^2)$.

$$\boxed{E=\dfrac{\rho_0x^3}{3\varepsilon_0d^2}}$$

**A(ii)** Limits $-d$ to $d$:

$$\boxed{E_{out}=\dfrac{\rho_0 d}{3\varepsilon_0}}$$

**A(iii)** $E_x$ is odd: cubic through the origin (zero slope there) inside, flat at $\pm\rho_0d/(3\varepsilon_0)$ outside, continuous at $\pm d$.

> **[Figure]** E_x versus x: constant negative for x<-d, cubic through origin for |x|<d, constant positive for x>d ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/answer_keys/figures/u08-wp-08_key_Aiii.png))

**B** At $x=3d$ the slab gives $+\rho_0d/(3\varepsilon_0)$; a sheet gives $\sigma/(2\varepsilon_0)$ (pointing $+x$ there if $\sigma>0$). Zero net field:

$$\boxed{\sigma=-\dfrac{2\rho_0 d}{3}}$$

###### Points (official scoring-guideline style)

| Part | Point | For ... |
|---|---|---|
| A(i) | A1 | a multistep derivation that includes $\oint\vec E\cdot d\vec A=q_{enc}/\varepsilon_0$ |
| | A2 | correct flux through the Gaussian surface (e.g. $2EA$) |
| | A3 | integrating $\rho$ over the enclosed volume with correct limits, giving $E=\rho_0x^3/(3\varepsilon_0d^2)$ |
| A(ii) | A4 | enclosing the full thickness (limits $-d$ to $d$, or $0$ to $d$ one-sided) |
| | A5 | correct $E_{out}=\rho_0d/(3\varepsilon_0)$ |
| A(iii) | A6 | curve zero at origin, increasing with increasing slope for $0<x<d$, odd (negative for $x<0$) |
| | A7 | horizontal lines for $|x|>d$ with correct signs, joined continuously at $\pm d$ |
| B | B1 | derivation that includes Gauss's law for the sheet or $E=\sigma/2\varepsilon_0$ |
| | B2 | indicating slab and sheet fields add and must oppose at $x=3d$ |
| | B3 | $\sigma=-2\rho_0d/3$ (negative) |
| | | **Total 10** |

##### u08-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

###### Worked solution

**A.** A positive ring's axial field points away from the ring's plane and is zero at the ring's own center.
- At $T$ ($x=R$, center of the right ring): the right ring contributes nothing; the left ring, $2R$ to the left, pushes $+x$: $\boxed{\vec E_T\text{ toward }+x}$.
- At $S$ ($x=2R$): both rings are to the left, both push $+x$: $\boxed{\vec E_S\text{ toward }+x}$.
- Negative sphere at $T$: $\vec F=q\vec E$ with $q<0$, so $\boxed{\vec a\text{ toward }-x}$, opposite $\vec E_T$.

(Both directions follow from symmetry alone. At $P$ the two rings oppose each other and the direction is a close numerical contest, which is why it is left to Part B.)

**B.** One ring, point on its axis at axial distance $u$ (signed): each $dq$ is at distance $\sqrt{u^2+R^2}$; perpendicular components cancel by symmetry, and the axial component carries $\cos\theta=u/\sqrt{u^2+R^2}$:
$$\vec E=\int\frac{k\,dq}{r^2}\hat r\quad\Rightarrow\quad E_x=\int\frac{k\,dq}{u^2+R^2}\cdot\frac{u}{\sqrt{u^2+R^2}}=\frac{kQu}{(u^2+R^2)^{3/2}}$$
(everything except $dq$ is constant around the ring, so $\int dq=Q$).

At $P$: left ring $u=+3R/2$, right ring $u=-R/2$.
$$E_x=\frac{kQ(3R/2)}{(9R^2/4+R^2)^{3/2}}-\frac{kQ(R/2)}{(R^2/4+R^2)^{3/2}}=\frac{kQ}{R^2}\left[\frac{12}{13\sqrt{13}}-\frac{4}{5\sqrt5}\right]$$
$$\boxed{E_P=\frac{kQ}{R^2}\left(\frac{4}{5\sqrt5}-\frac{12}{13\sqrt{13}}\right)\approx0.10\,\frac{kQ}{R^2}=\frac{0.10\,Q}{4\pi\varepsilon_0R^2}}\quad(\text{directed }-x)$$

**C.**

> **[Figure]** E_x vs x for 0 to 3R: starts at zero at x = 0, dips negative (minimum about -0.10 kQ/R^2 near 0.44R), crosses zero near 0.77R, rises to a maximum of about 0.50 kQ/R^2 near 1.6R, then decreases toward zero ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-09_E-vs-x_solution.png))

Features: $E_x=0$ at $x=0$ (symmetry); negative just to the right of $O$ (consistent with B); crosses zero between $R/2$ and $R$; positive at $x=R$ (there only the left ring contributes, $E_x=2kQ/(5\sqrt5R^2)\approx0.18\,kQ/R^2$); single maximum, then decreasing toward zero, approaching $2kQ/x^2$.

**D.** $\boxed{\text{Toward }O.}$ The graph shows $E_x<0$ just to the right of $O$, so the force on a positive bead, $F_x=qE_x$, points in $-x$, back toward $O$. (By symmetry $E_x>0$ just to the left, so $O$ is a stable equilibrium *along the axis*.)

**Units check.** $kQ/R^2$ in N/C; bracket dimensionless. ✓
**Limiting cases.** One ring at its own center ($u=0$): $E=0$ ✓. Far away ($x\gg R$): the two rings look like a point charge $2Q$, $E_x\to2kQ/x^2$ ✓. At $x=R$ the right ring contributes zero ✓.

###### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For drawing an arrow at $T$ directed in the $+x$-direction for $\vec E_T$. |
| | A2 | For drawing an arrow at $S$ directed in the $+x$-direction for $\vec E_S$. |
| | A3 | For drawing an arrow for $\vec a$ that is directed opposite the arrow drawn for $\vec E_T$. *Scoring note: earned for consistency with A1 even if A1 is incorrect.* |
| B | B1 | For a multistep derivation that includes $\vec E=k\displaystyle\int\frac{dq}{r^2}\hat r$ (or $\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\frac{dq}{r^2}$). *Scoring note: vector notation not required.* |
| | B2 | For indicating that the components perpendicular to the axis cancel and including the factor $\cos\theta=\dfrac{u}{\sqrt{u^2+R^2}}$ (or equivalent) for the axial component. |
| | B3 | For a correct expression for the axial field of one ring, $\dfrac{kQu}{(u^2+R^2)^{3/2}}$, with the correct distances $R/2$ and $3R/2$ substituted. *Scoring note: the ring-axis result written directly earns B3 but not B2.* |
| | B4 | For combining the two ring fields as opposite in direction, giving $E_P=\dfrac{kQ}{R^2}\left(\dfrac{4}{5\sqrt5}-\dfrac{12}{13\sqrt{13}}\right)$ or equivalent ($\approx0.10\,kQ/R^2$). |
| C | C1 | For a curve that starts at $E_x=0$ at $x=0$ and is negative immediately to the right of $x=0$. *Scoring note: the minimum may be anywhere in $0<x<R/2$ or near $R/2$.* |
| | C2 | For a curve that crosses the horizontal axis once, between $x=R/2$ and $x=R$, and is positive for all larger $x$. |
| | C3 | For a curve that has a single maximum for $x>R$, followed by a decreasing curve that remains positive through $x=3R$. *Scoring note: the curve need not reach or approach the axis within the graphed region.* |
| D | D1 | For indicating that the bead moves toward Point $O$. |
| | D2 | For a justification that references the sign of $E_x$ on the graph just to the right of $O$ and that the force on a positive charge is in the direction of $\vec E$. |
| | | **Total: 12 points** |

**Example response for D:** "My graph is negative just to the right of $O$, so the field there points in $-x$. A positive charge feels a force in the field's direction, so the bead is pushed back toward $O$."

###### Common mistakes (drawn from Chief Reader commentary)
- Using point-charge fields $kQ/u^2$ for each ring (treating each ring as a point at its center) — this gives the wrong direction at $P$. Readers want the $dq$ integral and the cosine factor, built from the reference sheet, not a memorized result (2025 and 2026 CR emphasis on starting from a fundamental equation).
- Adding the two ring fields as magnitudes without directions (the 2025 CR noted students added fields algebraically without checking relative directions).
- Deciding the direction of $\vec E_P$ in Part B by "the nearer ring wins": a ring's axial field is zero at its center and peaks at $u=R/\sqrt2$, so nearness is not decisive.
- Sketches not consistent with Part B (positive at $P$, or no zero crossing). The CR repeatedly asks for sketches that agree with derived expressions.
- In D, answering "away" by reasoning only from repulsion by the nearer ring, without the graph.

##### Answer key: u08-wp-09 (exam-mimic TBR, 12 points)

Independent solution; SymPy/numerics check.

Axial field of one ring, signed distance $u$ from its plane: $E_x=kQu/(u^2+R^2)^{3/2}$.

**A**
- $\vec E_T$ (at $x=R$, center of right ring): toward **$+x$** (right ring contributes zero; left ring, $2R$ away, pushes right; $E_T=2kQ/(5\sqrt5R^2)\approx0.179\,kQ/R^2$).
- $\vec E_S$ (at $2R$): toward **$+x$** (both rings push right).
- $\vec a$ at $T$: toward **$-x$** (negative charge, opposite to $\vec E_T$).

**B** (direction of $\vec E_P$ is $-x$, a numerical contest between the rings) $\vec E=k\int dq\,\hat r/r^2$; transverse components cancel, axial factor $u/\sqrt{u^2+R^2}$. Left ring $u=+3R/2$, right ring $u=-R/2$:

$$\boxed{E_P=\dfrac{kQ}{R^2}\left(\dfrac{4}{5\sqrt5}-\dfrac{12}{13\sqrt{13}}\right)\approx 0.102\dfrac{kQ}{R^2}\ \ (\text{toward }-x)}$$

**C** Computed features (kQ/R$^2$ units): $E_x(0)=0$ with slope $-\sqrt2/4$; minimum $-0.105$ at $x\approx0.44R$; zero at $x\approx0.77R$; $E_x(R)=+0.179$; maximum $+0.500$ at $x\approx1.64R$; $E_x(3R)=+0.236$, still decreasing.

> **[Figure]** E_x versus x for 0 to 3R: zero at origin, small negative dip, zero crossing near 0.77R, maximum near 1.6R, then slow decrease ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/answer_keys/figures/u08-wp-09_key_C.png))

**D** **Toward $O$.** Graph: $E_x<0$ just right of $O$, so the force on a positive bead is in $-x$ (restoring).

###### Points (official scoring-guideline style)

| Part | Point | For ... |
|---|---|---|
| A | A1 | arrow at $T$ in the $+x$ direction |
| | A2 | arrow at $S$ in the $+x$ direction |
| | A3 | $\vec a$ arrow opposite the $\vec E_T$ arrow drawn |
| B | B1 | multistep derivation including $E=k\int dq/r^2$ (or equivalent) |
| | B2 | perpendicular components cancel / axial $\cos\theta$ factor |
| | B3 | correct single-ring axial expression with distances $R/2$ and $3R/2$ |
| | B4 | combining as opposite directions, correct final $E_P$ |
| C | C1 | starts at 0 at $x=0$, negative just right of 0 (minimum anywhere in $0<x<R/2$ or near $R/2$) |
| | C2 | crosses axis once, between $R/2$ and $R$, positive beyond |
| | C3 | single maximum for $x>R$, then decreasing and staying positive through $3R$ (need not approach the axis) |
| D | D1 | toward $O$ |
| | D2 | justification from sign of $E_x$ on the graph and force along $\vec E$ for positive charge |
| | | **Total 12** |

##### u08-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

###### Worked solution

**Physics.** With both spheres positive, A repels B downward, so the balance reads more: the electric force is $F_E=\Delta m\,g$ (after zeroing with uncharged spheres). Coulomb's law for small spheres far apart compared with their size: $F_E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_Aq_B}{r^2}$.

**A(i).** Measure the electric force on Sphere B, from the increase in the balance reading ($F_E=\Delta m\,g$; balance); the charges $q_A$ and $q_B$ (charge sensor); and the separation $r$ (meterstick). Keep $r$ fixed and recharge the spheres to several different values (or keep the charges fixed and change $r$), changing only one variable in each series.

*Example procedure:* zero the balance with uncharged Sphere B on the pan; charge both spheres with the wand; read $q_A$ and $q_B$ with the sensor; clamp A at $r=0.10$ m above B and record $\Delta m$; discharge, recharge with a different supply voltage, and repeat for at least five charge combinations.

**A(ii).** Repeat each trial several times and average. Or: read the charges again right after each balance reading, because charge leaks into humid air. Or: use many values of the independent variable and fit a line.

**B(i).** Vertical: $F_E=\Delta m\,g$. Horizontal: $\dfrac{q_Aq_B}{r^2}$. (Or $F_E$ against $q_Aq_B$ at fixed $r$.)

**B(ii).** Coulomb's law predicts a line through the origin with slope $\dfrac{1}{4\pi\varepsilon_0}$, so $\varepsilon_0=\dfrac{1}{4\pi(\text{slope})}$. (For $F_E$ against $q_Aq_B$ at fixed $r$: $\varepsilon_0=\dfrac{1}{4\pi r^2(\text{slope})}$.)

**C(i).** Vertical: $\Delta m$ (g) [or $F_E=\Delta m\,g$ (N)]. Horizontal: $1/r^2$ (m$^{-2}$). Since $\Delta m=\dfrac{kQ_Aq_B}{g}\cdot\dfrac1{r^2}$, this is linear with slope $kQ_Aq_B/g$.

**C(ii)–(iii).** Calculated values:

| $1/r^2$ (m$^{-2}$) | 400 | 278 | 204 | 156 | 100 |
|---|---|---|---|---|---|
| $\Delta m$ (g) | 0.290 | 0.208 | 0.147 | 0.112 | 0.075 |

> **[Figure]** Graph of Delta m (g) versus 1/r^2 (m^-2): five points close to a straight line through the origin; best-fit line with slope about 7.3 x 10^-4 g m^2; two points read off the line marked at (100, 0.074) and (400, 0.292) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-10_graph_solution.png))

**D.** Slope from two points on the line (not data points):
$$\text{slope}=\frac{0.292\ \text{g}-0.074\ \text{g}}{400\ \text{m}^{-2}-100\ \text{m}^{-2}}=7.27\times10^{-4}\ \text{g·m}^2=7.27\times10^{-7}\ \text{kg·m}^2$$
$$\text{slope}=\frac{kQ_Aq_B}{g}\quad\Rightarrow\quad Q_A=\frac{(\text{slope})\,g}{k\,q_B}=\frac{(7.27\times10^{-7})(9.8)}{(8.99\times10^9)(25\times10^{-9})}$$
$$\boxed{Q_A\approx3.2\times10^{-8}\ \text{C}=32\ \text{nC}}$$
(A least-squares fit gives slope $7.27\times10^{-4}$ g·m² and $Q_A=31.7$ nC; a line forced through the origin gives 31.8 nC.)

**Units check.** $\text{kg·m}^2\cdot\text{m/s}^2/(\text{N·m}^2/\text{C}^2\cdot\text{C})=\text{N·m}^2/(\text{N·m}^2/\text{C})=\text{C}$. ✓
**Limiting case / sanity.** As $1/r^2\to0$ ($r\to\infty$) the force must vanish, so the line should pass close to the origin; the fitted intercept is $0.001$ g, within the balance and reading uncertainty. ✓ Positive $\Delta m$ means repulsion, so $Q_A$ has the same sign as $q_B$: positive. ✓

###### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For indicating that the force (from the change in balance reading) and the charges and/or the separation $r$ are measured, with an appropriate instrument for each. *Scoring note: a response saying an instrument "calculates" a quantity does not earn this point.* |
| | A2 | For indicating a reasonable method of reducing experimental uncertainty, for example: repeated trials that are averaged; many values of the independent variable; re-measuring charge to allow for leakage. |
| B | B1 | For indicating quantities that give a linear graph consistent with Part A (e.g. $F$ vs $q_Aq_B/r^2$; $F$ vs $q_Aq_B$ at fixed $r$; $F$ vs $1/r^2$ at fixed charges). *Scoring note: reversed axes and other equivalent graphs also earn this point.* |
| | B2 | For correctly relating $\varepsilon_0$ to a feature of the graph (e.g. $\varepsilon_0=\dfrac{1}{4\pi\,\text{slope}}$). |
| C | C1 | For indicating quantities that yield a linear graph that can be used to determine $Q_A$, e.g. $\Delta m$ (or $F$) vs $1/r^2$. *Scoring note: axes reversed, or equivalent graphs such as $1/\sqrt{\Delta m}$ vs $r$, also earn this point.* |
| | C2 | For labeling both axes, including units where appropriate, with a linear scale. |
| | C3 | For correctly plotting the data points consistent with C(i). |
| | C4 | For drawing a straight line that approximates the trend of the plotted data (not connecting dots, not forced through only the first and last points). |
| D | D1 | For correctly relating the slope of the best-fit line to $Q_A$ (e.g. $\text{slope}=\dfrac{kQ_Aq_B}{g}$). |
| | D2 | For a value of $Q_A$ within the range $29$ nC to $34$ nC. |
| | | **Total: 10 points** |

###### Common mistakes (drawn from Chief Reader commentary on LAB questions)
- Saying a tool "calculates" (the 2025 CR: "use the ruler to calculate the length"); instruments **measure**, students **calculate**.
- Varying two quantities at once (both charge and distance in the same series).
- Plotting $\Delta m$ vs $r$ and drawing a straight line through a curve; the CR repeatedly rewards linearizing first.
- Axis labels without units, or scales built from the data values instead of equal increments (2025 CR, Q3 C).
- Using data points instead of points on the best-fit line for the slope; forgetting to convert grams to kilograms or nC to C.
- Writing the slope with no link to the physics ("slope $=Q_A$"); the CR wants the equation relating slope to the unknown.

##### Answer key: u08-wp-10 (exam-mimic LAB, 10 points)

Independent solution; numerical fit checked.

**Physics.** Like charges repel, so B is pushed down and the balance reads more: $F=\Delta m\,g=kQ_Aq_B/r^2$ ($\Delta m>0$ means $Q_A>0$).

**A(i)** Measure: the force on B from the increase in balance reading ($F=\Delta m\,g$, digital balance); charges $q_A,q_B$ (charge sensor); center-to-center separation $r$ (meterstick). Change only one variable per series (recharge at fixed $r$, or fix charges and vary $r$).
**A(ii)** Any one: repeat trials and average; many values of the independent variable and fit; re-read charges after each balance reading (leakage).

**B(i)/(ii).** Plot $F=\Delta m\,g$ vs $q_Aq_B/r^2$. Straight line through origin, $\text{slope}=1/(4\pi\varepsilon_0)$, so $\varepsilon_0=1/(4\pi\,\text{slope})$. (Equivalent: $F$ vs $q_Aq_B$ at fixed $r$, slope $=1/(4\pi\varepsilon_0r^2)$.)

**C(i)** Vertical: $\Delta m$ (g). Horizontal: $1/r^2$ (m$^{-2}$). Slope $=kQ_Aq_B/g$.

**C(ii)-(iii)**

| $1/r^2$ (m$^{-2}$) | 400 | 278 | 204 | 156 | 100 |
|---|---|---|---|---|---|
| $\Delta m$ (g) | 0.290 | 0.208 | 0.147 | 0.112 | 0.075 |

> **[Figure]** Delta m versus 1/r^2, five points on a straight best-fit line, slope 7.27e-4 g m^2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/answer_keys/figures/u08-wp-10_key_C.png))

**D** Least-squares slope $=7.27\times10^{-4}$ g·m$^2=7.27\times10^{-7}$ kg·m$^2$ (intercept 0.0008 g):

$$Q_A=\dfrac{(\text{slope})\,g}{k\,q_B}=\dfrac{(7.27\times10^{-7})(9.8)}{(8.99\times10^9)(25\times10^{-9})}\ \Rightarrow\ \boxed{Q_A\approx 3.2\times10^{-8}\ \text{C}\approx 32\ \text{nC (positive)}}$$

Fit 31.7 nC; through origin 31.8 nC; first-to-last-point slope 31.2 nC; individual points 31.3 to 32.7 nC.

###### Points (official scoring-guideline style)

| Part | Point | For ... |
|---|---|---|
| A | A1 | indicating measured quantities (force via balance, charges and/or $r$) with an instrument for each |
| | A2 | a reasonable method of reducing experimental uncertainty (repeat/average, many values, re-measure charge) |
| B | B1 | quantities giving a linear graph consistent with A |
| | B2 | relating slope to $\varepsilon_0$ |
| C | C1 | $\Delta m$ (or $F$) vs $1/r^2$, or an equivalent linear pair |
| | C2 | both axes labeled, including units where appropriate, with a linear scale |
| | C3 | data points correctly plotted |
| | C4 | best-fit line approximating the trend |
| D | D1 | relating slope to $Q_A$ ($\text{slope}=kQ_Aq_B/g$) |
| | D2 | $Q_A$ within 29 to 34 nC |
| | | **Total 10** |

#### Unit 9 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

##### u09-wp-01 — Solution

**Setup.** Potential is a **scalar**: add $kq_i/r_i$ for each charge, keeping the sign of each charge. No components, no directions. Distances: $A$ is $0.30$ m from $q_1$ and $\sqrt{0.40^2+0.30^2}=0.50$ m from $q_2$; $B$ is $0.50$ m from $q_1$ and $0.30$ m from $q_2$.

###### (a)
$$V_A=k\left(\frac{q_1}{r_{1A}}+\frac{q_2}{r_{2A}}\right)=(8.99\times10^9)\left(\frac{3.0\times10^{-9}}{0.30}+\frac{-2.0\times10^{-9}}{0.50}\right)=(8.99\times10^9)(6.0\times10^{-9})$$
$$\boxed{V_A=53.9\ \text{V}}$$
$$V_B=(8.99\times10^9)\left(\frac{3.0\times10^{-9}}{0.50}+\frac{-2.0\times10^{-9}}{0.30}\right)=(8.99\times10^9)(-6.67\times10^{-10})\quad\Rightarrow\quad\boxed{V_B=-5.99\ \text{V}}$$

###### (b)
"Slowly" means $\Delta K=0$, so all the work done by the agent goes into the system's potential energy: $W_{\text{ext}}=\Delta U=q_3(V_B-V_A)$.

**(i)**
$$W_{\text{ext}}=(5.0\times10^{-9})(-5.99-53.9)\quad\Rightarrow\quad\boxed{W_{\text{ext}}=-3.0\times10^{-7}\ \text{J}}$$
Negative: the positive charge "wants" to go toward lower potential, so the agent has to hold it back.

**(ii)** $W_{\text{field}}=-\Delta U=-q_3\,\Delta V$, so $\boxed{W_{\text{field}}=+3.0\times10^{-7}\ \text{J}}$. (The two works add to $\Delta K=0$.)

###### (c)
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

##### Answer key — u09-wp-01 (potential of two point charges)

###### (a) Potentials
$V=k\sum q_i/r_i$ (scalar sum).

- $V_A=k\!\left(\dfrac{3.0\text{ nC}}{0.30}+\dfrac{-2.0\text{ nC}}{0.50}\right)$, using $r_{2A}=\sqrt{0.30^2+0.40^2}=0.50$ m
- $V_B=k\!\left(\dfrac{3.0\text{ nC}}{0.50}+\dfrac{-2.0\text{ nC}}{0.30}\right)$

$$\boxed{\mathbf{V_A=+54\ V}}\qquad\boxed{\mathbf{V_B=-6.0\ V}}$$

###### (b) Moving $q_3=+5.0$ nC from $A$ to $B$
$\Delta V=V_B-V_A=-59.9$ V.

(i) Slowly (no change in KE): $W_{ext}=q_3\Delta V$ $\Rightarrow$ $\boxed{\mathbf{W_{ext}=-3.0\times10^{-7}\ J}}$

(ii) $W_{field}=-q_3\Delta V$ $\Rightarrow$ $\boxed{\mathbf{W_{field}=+3.0\times10^{-7}\ J}}$

###### (c) Zeros of $V$ on the $x$-axis
$V=0\Rightarrow 3/|x|=2/|x-0.40|$.

- Between the charges ($0<x<0.40$): $3(0.40-x)=2x$
- Beyond $q_2$ ($x>0.40$): $3(x-0.40)=2x$
- No solution for $x<0$ (the nearer charge there is the larger one, so $|V_1|>|V_2|$ always)

(i) $$\boxed{\mathbf{x=0.24\ m\ \text{and}\ x=1.2\ m}}$$

(ii) **Not zero.** Between the charges, the field of $+q_1$ points away from $q_1$ ($+x$) and the field of $-q_2$ points toward $q_2$ ($+x$). Both contributions point the same way, so they add and cannot cancel. ($V=0$ does not imply $E=0$; for reference $E\approx1.2\times10^3$ V/m in $+x$.)

##### u09-wp-02 — Solution

**Setup.** When $V$ depends only on $x$, the field has only an $x$-component, $E_x=-\dfrac{dV}{dx}$: the field points "downhill" in $V$. For the motion, energy conservation $\Delta K=-q\,\Delta V$ gives speeds without needing the (non-constant) acceleration.

###### (a)
$$E_x=-\frac{dV}{dx}=-\frac{d}{dx}\left(bx^2-cx\right)\quad\Rightarrow\quad\boxed{E_x(x)=c-2bx}$$
Numerically, $E_x=240-800x$ (V/m, with $x$ in m).

###### (b)
**(i)** $c-2bx=0\Rightarrow x=\dfrac{c}{2b}=\dfrac{240}{800}\quad\Rightarrow\quad\boxed{x=0.30\ \text{m}}$ (the minimum of $V$, where $V=-36$ V).

**(ii)** $\vec F=e\vec E$ for a proton, same direction as $\vec E$.
- $x=0.10$ m: $E_x=240-80=+160$ V/m $\Rightarrow\ \boxed{\text{force toward }+x}$.
- $x=0.50$ m: $E_x=240-400=-160$ V/m $\Rightarrow\ \boxed{\text{force toward }-x}$.

Both forces point toward $x=0.30$ m, the bottom of the potential "valley" for a positive charge.

###### (c)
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

##### Answer key — u09-wp-02 (field and motion from $V(x)$)

###### (a)
$E_x=-\dfrac{dV}{dx}$ $\Rightarrow$ $$\boxed{\mathbf{E_x=c-2bx}}\quad(=240-800x\ \text{V/m})$$

###### (b)
(i) $E_x=0$: $x=\dfrac{c}{2b}$ $\Rightarrow$ $\boxed{\mathbf{x=0.30\ m}}$

(ii) At $0.10$ m, $E_x=+160$ V/m $\Rightarrow$ $\boxed{\mathbf{+x}}$. At $0.50$ m, $E_x=-160$ V/m $\Rightarrow$ $\boxed{\mathbf{-x}}$ (proton force is along $E$). Both push toward $x=0.30$ m.

###### (c) Proton released from rest at $x=0$ ($V=0$)
(i) Speed is greatest where $V$ is least, i.e. where $E=0$, $x=0.30$ m: $V=-36$ V.
$\tfrac12 m_pv^2=e\,(V_0-V_{0.30})=e(36\text{ V})=5.76\times10^{-18}$ J

$$\boxed{\mathbf{v_{max}=8.3\times10^{4}\ m/s\ \text{at}\ x=0.30\ m}}$$

(ii) Rest again where $V=0$ again: $bx^2-cx=0\Rightarrow x=c/b$ $\Rightarrow$ $\boxed{\mathbf{x=0.60\ m}}$.
Motion afterward: $E_x(0.60)=-240$ V/m, so the force is in $-x$; the proton returns toward $x=0.30$, passes it at $v_{max}$, stops at $x=0$ and repeats: **it oscillates back and forth between $x=0$ and $x=0.60$ m** about $x=0.30$ m (here $V$ is quadratic, so the motion is simple harmonic, $\omega=\sqrt{2be/m_p}\approx2.8\times10^5$ s$^{-1}$, $T\approx2.3\times10^{-5}$ s).
(The $0\le x\le0.80$ domain is never left, provided one takes the turning point $x=0$ as inside the region.)

##### u09-wp-03 — Solution

**Setup.** A small piece of rod at position $x$, length $dx$, carries $dq=\lambda\,dx=\alpha x\,dx$ and is a distance $x+d$ from $P$. Potential is a scalar, so $V_P=k\displaystyle\int\frac{dq}{r}$ with no components. Reference: $V=0$ at infinity.

###### (a)
$$Q=\int_0^L\lambda\,dx=\int_0^L\alpha x\,dx\quad\Rightarrow\quad\boxed{Q=\frac{\alpha L^2}{2}}$$

###### (b)
$\boxed{V_P\ \text{(this rod)}<V_P\ \text{(uniform rod)}}$. Each bit of charge contributes $k\,dq/r$, so charge farther from $P$ contributes less. Both rods have the same total charge, but this rod puts more of it near the far end ($x\to L$) and less near $P$. Its charge is, on average, farther from $P$, so the sum $\sum k\,dq/r$ is smaller.

###### (c)
$$V_P=k\int\frac{dq}{r}=k\int_0^L\frac{\alpha x\,dx}{x+d}=k\alpha\int_0^L\left(1-\frac{d}{x+d}\right)dx$$
$$\boxed{V_P=k\alpha\left[L-d\ln\!\left(1+\frac{L}{d}\right)\right]=\frac{\alpha}{4\pi\varepsilon_0}\left[L-d\ln\!\left(1+\frac{L}{d}\right)\right]}$$

**$d\gg L$:** with $u=L/d\ll1$, $\ln(1+u)\approx u-\tfrac12u^2$, so
$$V_P\approx k\alpha\left[L-d\left(\frac{L}{d}-\frac{L^2}{2d^2}\right)\right]=\frac{k\alpha L^2}{2d}=\frac{kQ}{d},$$
the potential of a point charge $Q$. ✓

###### (d)
$V_P$ is the potential at the field point $x_P=-d$. As $d$ grows, $x_P$ decreases: $dx_P=-dd$. So
$$E_x=-\frac{dV}{dx_P}=+\frac{dV_P}{dd}=k\alpha\left[-\ln\!\left(1+\frac{L}{d}\right)+d\cdot\frac{L/d^2}{1+L/d}\right]$$
$$\boxed{E_x=-k\alpha\left[\ln\!\left(1+\frac{L}{d}\right)-\frac{L}{L+d}\right]}$$
The bracket is positive for every $L>0$ (since $\ln(1+u)>\dfrac{u}{1+u}$), so $E_x<0$: $\boxed{\vec E\text{ points in the }-x\text{ direction, away from the rod}}$, as it must for a positively charged rod.

*Check by direct integration:* $E_x=-\displaystyle\int_0^L\frac{k\alpha x\,dx}{(x+d)^2}=-k\alpha\left[\ln\frac{L+d}{d}+\frac{d}{L+d}-1\right]$, which is the same. ✓

###### (e)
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

##### Answer key — u09-wp-03 (rod with $\lambda=\alpha x$)

###### (a)
$Q=\int_0^L\alpha x\,dx$ $\Rightarrow$ $$\boxed{\mathbf{Q=\tfrac12\alpha L^2}}$$

###### (b)
$V=k\int dq/r$: every bit of charge contributes positively and the same total $Q$ is used, so $V$ is larger the closer the charge sits to $P$. The $\lambda=\alpha x$ rod puts more of its charge at large $x$ (farther from $P$) than the uniform rod.
$$\boxed{\mathbf{V_P\ (\text{this rod})<V_P\ (\text{uniform rod})}}$$

###### (c)
$dq=\alpha x\,dx$, distance from $dq$ to $P$ is $x+d$:
$$V_P=k\alpha\int_0^L\frac{x\,dx}{x+d}=k\alpha\int_0^L\Big(1-\frac{d}{x+d}\Big)dx$$
$$\boxed{\mathbf{V_P=\frac{\alpha}{4\pi\varepsilon_0}\left[L-d\ln\!\frac{L+d}{d}\right]}}$$
Limit $d\gg L$: $\ln(1+L/d)=\frac Ld-\frac{L^2}{2d^2}+\frac{L^3}{3d^3}-\dots$, so
$V_P\to k\alpha\big[\frac{L^2}{2d}-\frac{L^3}{3d^2}\big]\to \dfrac{k\alpha L^2}{2d}=\dfrac{kQ}{d}$ (point charge), as expected.

###### (d)
$V_P$ depends on the position $x_P=-d$ of $P$; $E_x=-\partial V/\partial x_P=+\partial V/\partial d$:
$$\boxed{\mathbf{E_x=\frac{\alpha}{4\pi\varepsilon_0}\left[\frac{L}{L+d}-\ln\!\frac{L+d}{d}\right]}}$$
This is negative (since $\ln(1+u)>u/(1+u)$ for $u>0$), so the field points in $\boxed{\mathbf{-x}}$, away from the positively charged rod. (Check $d\gg L$: $E_x\to-kQ/d^2$.)

###### (e) $L=0.20$ m, $\alpha=5.0\times10^{-7}$ C/m$^2$, $d=0.10$ m
(i) $k\alpha=4.495\times10^{3}$ V/m. $V_P=4495\,[0.20-0.10\ln3]$ $\Rightarrow$ $\boxed{\mathbf{V_P=4.05\times10^{2}\ V}}$

Uniform rod: $Q=\tfrac12\alpha L^2=1.0\times10^{-8}$ C, $V_{uni}=\dfrac{kQ}{L}\ln\dfrac{L+d}{d}$ $\Rightarrow$ $\boxed{\mathbf{V_{uni}=4.94\times10^{2}\ V}}$

$405<494$ V, in agreement with (b).

(ii) $qV_P=\tfrac12mv^2$ with $m=1.0\times10^{-4}$ kg, $q=2.0\times10^{-9}$ C: $v=\sqrt{2(2.0\times10^{-9})(405.2)/10^{-4}}$
$$\boxed{\mathbf{v=0.127\ m/s}}$$

##### u09-wp-04 — Solution

**Setup.** Spherical symmetry, so use a concentric Gaussian sphere of radius $r$: $\vec E$ is radial and has the same magnitude everywhere on it, giving $E_r\,4\pi r^2=Q_{\text{enc}}/\varepsilon_0$, i.e. $E_r=kQ_{\text{enc}}/r^2$. Then integrate $V(r)=V(r_0)-\int_{r_0}^{r}E_r\,dr$ inward from infinity, one region at a time. At each boundary, carry the potential across: $V$ is continuous.

###### (a)
| Region | $Q_{\text{enc}}$ | $E_r$ |
|---|---|---|
| $r<R$ | $0$ | $0$ |
| $R<r<2R$ | $+Q$ | $+\dfrac{kQ}{r^2}$ (outward) |
| $2R<r<3R$ | $Q-2Q=-Q$ | $-\dfrac{kQ}{r^2}$ (inward) |
| $r>3R$ | $0$ | $0$ |

###### (b)
**$r\ge3R$:** $E=0$ out to infinity, so $\boxed{V=0}$.

**$2R\le r\le3R$:**
$$V(r)=0-\int_{3R}^{r}\left(-\frac{kQ}{r'^2}\right)dr'=kQ\left[-\frac1{r'}\right]_{3R}^{r}\quad\Rightarrow\quad\boxed{V=kQ\left(\frac1{3R}-\frac1r\right)},\qquad V(2R)=-\frac{kQ}{6R}$$

**$R\le r\le2R$:**
$$V(r)=-\frac{kQ}{6R}-\int_{2R}^{r}\frac{kQ}{r'^2}dr'=-\frac{kQ}{6R}+kQ\left(\frac1r-\frac1{2R}\right)\quad\Rightarrow\quad\boxed{V=\frac{kQ}{r}-\frac{2kQ}{3R}},\qquad V(R)=\frac{kQ}{3R}$$

**$r\le R$:** $E=0$, so $V$ is constant: $\boxed{V=\dfrac{kQ}{3R}}$.

*Superposition check at the center:* $V(0)=\dfrac{kQ}{R}+\dfrac{k(-2Q)}{2R}+\dfrac{kQ}{3R}=\dfrac{kQ}{3R}$. ✓ (Inside a thin shell, each shell contributes $kq/(\text{its radius})$.)

###### (c)

> **[Figure]** V(r): flat at kQ/3R for r<R, decreasing through zero at 3R/2 to -kQ/6R at 2R, rising back to zero at 3R, zero beyond. E_r(r): zero for r<R, jumps to kQ/R^2 and falls as 1/r^2 to kQ/4R^2 at 2R, jumps to -kQ/4R^2 and rises toward -kQ/9R^2 at 3R, then zero ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-04_V-and-E-vs-r.png))

Key features: $V$ is **continuous** everywhere (it has corners, not jumps, at the shells); $E_r$ **jumps** at each charged shell; $E_r=0$ in both regions where $V$ is flat; $V$ falls where $E_r>0$ and rises where $E_r<0$.

###### (d)
- $r=\dfrac{3R}{2}$: from $\dfrac{kQ}{r}-\dfrac{2kQ}{3R}=0$. Here $\boxed{E_r=+\dfrac{4kQ}{9R^2}\neq0}$.
- Every $r>3R$: $V=0$ **and** $E=0$ (the shells' total charge is zero). At $r=3R$ itself $V=0$ but $E$ is discontinuous (the outer shell is there): the field jumps from $-\dfrac{kQ}{9R^2}$ just inside to $0$ just outside, so $E$ has no single value at $r=3R$.

###### (e)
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

##### Answer key — u09-wp-04 (three concentric shells, net charge zero)

Enclosed charge: $0$ for $r<R$; $+Q$ for $R<r<2R$; $+Q-2Q=-Q$ for $2R<r<3R$; $0$ for $r>3R$.

###### (a) Gauss's law, $E_r=Q_{enc}/(4\pi\varepsilon_0r^2)$
| Region | $E_r$ |
|---|---|
| $r<R$ | $\boxed{0}$ |
| $R<r<2R$ | $\boxed{+kQ/r^2}$ |
| $2R<r<3R$ | $\boxed{-kQ/r^2}$ |
| $r>3R$ | $\boxed{0}$ |

###### (b) $V(r)=-\int_\infty^rE_r\,dr'$ (continuous at each shell)
| Region | $V(r)$ |
|---|---|
| $r>3R$ | $\boxed{0}$ |
| $2R<r<3R$ | $\boxed{kQ\left(\dfrac1{3R}-\dfrac1r\right)}$ |
| $R<r<2R$ | $\boxed{kQ\left(\dfrac1r-\dfrac2{3R}\right)}$ |
| $r<R$ | $\boxed{\dfrac{kQ}{3R}}$ (constant) |

Check values: $V(3R)=0$, $V(2R)=-kQ/6R$, $V(R)=kQ/3R$ from both sides.

###### (c) Graphs

> **[Figure]** V(r) and E_r(r) for the three shells, 0 to 4R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-04_key_c.png))

Key features: $V$ is continuous, flat at $kQ/3R$ inside, falls to a minimum $-kQ/6R$ at $2R$, rises to $0$ at $3R$, then stays $0$. $E_r$ is $0$ inside $R$, jumps to $+kQ/R^2$ just outside $R$ (falls to $+kQ/4R^2$), jumps to $-kQ/4R^2$ just outside $2R$ (to $-kQ/9R^2$ at $3R$), then $0$ for $r>3R$. Each jump has magnitude $\sigma/\varepsilon_0$.

###### (d) Where $V=0$
- $\boxed{\mathbf{r=1.5R}}$: $V=0$ but $E_r=kQ/(2.25R^2)=\tfrac49kQ/R^2\neq0$.
- $\boxed{\mathbf{\text{all }r\ge3R}}$ (the outer shell and everywhere outside it): $V=0$ and $E=0$ outside the outer shell (on the shell itself $E$ is discontinuous: $0$ outside, $-kQ/9R^2$ inside).
- No other zeros: $V$ is a nonzero constant for $r<R$ and $V<0$ for $1.5R<r<3R$.

###### (e) Proton, released at $r=R^+$
(i) $\tfrac12m_pv^2=e(V_R-V_{2R})=e\,\dfrac{kQ}{2R}$ $\Rightarrow$ $$\boxed{\mathbf{v_{2R}=\sqrt{\frac{kQe}{m_pR}}}}$$
(ii) It reaches $3R$ since $\tfrac12m_pv^2$ at $2R$ ($=ekQ/2R$) exceeds the barrier $e\,kQ/6R$ between $2R$ and $3R$. Energy conservation to infinity: $\tfrac12m_pv^2=e(V_R-0)=\dfrac{ekQ}{3R}$ $\Rightarrow$ $$\boxed{\mathbf{v_\infty=\sqrt{\frac{2kQe}{3m_pR}}}}$$

##### u09-wp-05 — Solution

**Setup.** Three map-reading rules: (1) $\vec E$ is perpendicular to the equipotentials; (2) it points toward **lower** potential; (3) its magnitude is about $|\Delta V|/\Delta s$, where $\Delta s$ is the perpendicular distance between neighbouring lines, so crowded lines mean a strong field.

###### (a)

> **[Figure]** The same map with red arrows: at A pointing almost straight up (away from the positive object), at B pointing in +x toward the negative object, at D pointing straight down toward the negative object; a green double arrow marks the 1.2 cm gap between the 1200 V and 900 V lines at C ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-05_map_solution.png))

- $A$: perpendicular to the $600$ V line, pointing **outward, away from the $+$ object** (nearly $+y$), toward the $300$ V region.
- $B$: perpendicular to the $900$ V line, pointing in the **$+x$ direction** (from the $1200$ V side toward the $600$ V side).
- $D$: perpendicular to the $0$ V circle, pointing **inward toward the $-$ object** (here straight down, $-y$), toward the $-300$ V line.

###### (b)
$\boxed{E_B>E_C>E_A}$. Measure the spacing of the lines on either side of each point:
- at $B$, the $1200$ V and $600$ V lines cross the $x$-axis at about $-0.6$ cm and $+0.7$ cm: $600$ V in about $1.3$ cm;
- at $C$, the $1200$ V and $900$ V lines are about $1.2$ cm apart: $300$ V in $1.2$ cm;
- at $A$ (on the $600$ V line), the $900$ V line is about $2$ cm below, so the $900$ to $600$ V step spans about $2$ cm, and the lines only spread farther apart beyond $A$: the lines are far apart.

Volts per centimetre: $B\approx460$, $C\approx250$, $A\approx150$ or less (the $300$ V step takes about $2$ cm, and the spacing keeps growing outward).

###### (c)
Along the $x$-axis near $C$, the $1200$ V line is at $x\approx-8.0$ cm and the $900$ V line at $x\approx-9.2$ cm:
$$|E_C|\approx\frac{|\Delta V|}{\Delta s}=\frac{300\ \text{V}}{0.012\ \text{m}}\quad\Rightarrow\quad\boxed{|E_C|\approx2.5\times10^{4}\ \text{V/m},\ \text{directed in }-x}$$
(away from the $+$ object, toward lower $V$). Any value from about $2.0\times10^4$ to $3.0\times10^4$ V/m is a reasonable reading. (The charges behind this map give $2.4\times10^4$ V/m exactly.)

###### (d)
**(i)** $W_{\text{field}}=-\Delta U=-q\,(V_D-V_B)=-(-e)(0-900\ \text{V})$
$$\boxed{W_{\text{field}}=-900\ \text{eV}=-1.44\times10^{-16}\ \text{J}}$$
Negative: an electron "wants" to go to **higher** potential, and $D$ is lower than $B$, so the field opposes this move.

**(ii)** $\boxed{\text{No.}}$ The electric force is conservative: the work it does depends only on the potentials at the start and end points, $W=-q\,(V_D-V_B)$, not on the path between them.

###### (e)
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

##### Answer key — u09-wp-05 (equipotential map)

Reading the map: potential decreases from the $+$ object (inside the 1500 V loop) to the $-$ object. $E$ is perpendicular to the equipotentials, points toward lower $V$, and $|E|\approx\Delta V/\Delta s$ (spacing measured along the normal).

###### (a) Directions

> **[Figure]** Field-direction arrows at A, B and D on the map ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-05_key_a.png))

- $\boxed{A:\ \text{up (}+y\text{), outward from the }+\text{ object}}$ (tilted a few degrees toward $+x$ is fine)
- $\boxed{B:\ +x}$ (toward the 600 V line, away from the $+$ object)
- $\boxed{D:\ -y\ \text{(down), into the 0 V loop toward the } - \text{ object}}$

###### (b) Ranking
Closer equipotentials mean a larger field ($|E|\approx\Delta V/\Delta s$). Spacing of the 300 V steps: B about $0.7$ cm (900 to 600 V on the right), C about $1.2$ cm (900 to 1200 V on the left), A about $2$ cm (900 to 600 V above).
$$\boxed{\mathbf{E_B>E_C>E_A}}$$

###### (c) Field at C
Between the 900 V and 1200 V lines on the $x$-axis, separation $\approx1.2$ cm:
$E\approx\dfrac{300\text{ V}}{0.012\text{ m}}$
$$\boxed{\mathbf{E_C\approx2.5\times10^{4}\ V/m,\ \text{in the }-x\text{ direction}}}$$
(acceptable range about $2\text{–}3\times10^4$ V/m; direction $-x$: toward lower $V$, away from the $+$ object). For reference $E_B\approx4.5\times10^4$, $E_A\approx1.0\times10^4$ V/m.

###### (d) Electron from B (900 V) to D (0 V)
(i) $W_{field}=q(V_i-V_f)=(-e)(900\text{ V}-0)$:
$$\boxed{\mathbf{W_{field}=-1.44\times10^{-16}\ J}}\ \ (=-900\text{ eV})$$
(ii) **No.** The electric force is conservative, so the work depends only on the endpoints ($V_B$, $V_D$), not on the path.

###### (e) Proton from S (1200 V) to the 600 V line
$\tfrac12m_pv^2=e(1200-600)\text{ V}=9.6\times10^{-17}$ J
$$\boxed{\mathbf{v=3.4\times10^{5}\ m/s}}$$

##### u09-wp-06 — Solution

**Setup.** Spherical symmetry, so use a concentric Gaussian sphere of radius $r$, on which $\vec E$ is radial and has constant magnitude: $E\,4\pi r^2=Q_{\text{enc}}/\varepsilon_0$. Because $\rho$ varies, $Q_{\text{enc}}=\int_0^r\rho\,4\pi r'^2\,dr'$ (thin shells of volume $4\pi r'^2dr'$). Then find $V$ by integrating $-\int E\,dr$ inward from infinity, region by region.

###### (a)
$$Q=\int_0^R\rho_0\frac{r}{R}\,4\pi r^2\,dr=\frac{4\pi\rho_0}{R}\cdot\frac{R^4}{4}\quad\Rightarrow\quad\boxed{Q=\pi\rho_0R^3}$$
The shell carries $-Q$, so the net charge of the whole system is zero.

###### (b)
**$r<R$:** $Q_{\text{enc}}=\dfrac{\pi\rho_0r^4}{R}$, so $E\cdot4\pi r^2=\dfrac{\pi\rho_0r^4}{\varepsilon_0R}\Rightarrow\boxed{E=\dfrac{\rho_0r^2}{4\varepsilon_0R}}$ (outward).
**$R<r<2R$:** $Q_{\text{enc}}=Q$: $\boxed{E=\dfrac{Q}{4\pi\varepsilon_0r^2}=\dfrac{\rho_0R^3}{4\varepsilon_0r^2}}$ (outward). At $r=R$ both give $\rho_0R/(4\varepsilon_0)$ ✓.
**$r>2R$:** $Q_{\text{enc}}=0$: $\boxed{E=0}$.

###### (c)
**$r\ge2R$:** $E=0$ all the way from infinity, so $\boxed{V=0}$.

**$R\le r\le2R$:**
$$V(r)=0-\int_{2R}^{r}\frac{\rho_0R^3}{4\varepsilon_0r'^2}\,dr'\quad\Rightarrow\quad\boxed{V=\frac{\rho_0R^3}{4\varepsilon_0}\left(\frac1r-\frac1{2R}\right)},\qquad V(R)=\frac{\rho_0R^2}{8\varepsilon_0}$$

**$r\le R$:**
$$V(r)=\frac{\rho_0R^2}{8\varepsilon_0}-\int_R^{r}\frac{\rho_0r'^2}{4\varepsilon_0R}\,dr'\quad\Rightarrow\quad\boxed{V=\frac{\rho_0R^2}{8\varepsilon_0}+\frac{\rho_0\left(R^3-r^3\right)}{12\varepsilon_0R}}$$
At $r=0$: $V(0)=\dfrac{\rho_0R^2}{\varepsilon_0}\left(\dfrac18+\dfrac1{12}\right)=\boxed{\dfrac{5\rho_0R^2}{24\varepsilon_0}}$ ✓.

###### (d)

> **[Figure]** V(r): decreasing from 5 rho0 R^2/24 eps0 at r = 0 (flat top), through rho0 R^2/8 eps0 at R, to zero at 2R, zero beyond. A dashed curve for a uniform sphere of the same charge starts higher, at rho0 R^2/4 eps0, and joins the solid curve at r = R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-06_V-vs-r.png))

Features: zero slope at $r=0$ ($E(0)=0$); $V$ continuous and smooth at $R$ (no surface charge there); a corner at $2R$, where $E$ drops to zero; $V=0$ for $r\ge2R$.

###### (e)
For $r<2R$, $\vec E$ points outward, so the force on the negative particle points **inward**: it speeds up all the way to the center, moving from $V=0$ to $V(0)$:
$$\tfrac12mv^2=-(-q)\,[V(0)-0]=\frac{5q\rho_0R^2}{24\varepsilon_0}\quad\Rightarrow\quad\boxed{v=\sqrt{\frac{5q\rho_0R^2}{12\varepsilon_0m}}}$$

###### (f)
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

##### Answer key — u09-wp-06 (rho ∝ r sphere inside a neutralizing shell)

###### (a)
$Q=\int_0^R\rho_0\frac rR\,4\pi r^2dr$ $\Rightarrow$ $$\boxed{\mathbf{Q=\pi\rho_0R^3}}$$

###### (b) Gauss, spherical symmetry
- $r<R$: $q_{enc}=\frac{4\pi\rho_0}{R}\frac{r^4}{4}=\frac{\pi\rho_0r^4}{R}$ $\Rightarrow$ $\boxed{\mathbf{E=\dfrac{\rho_0r^2}{4\varepsilon_0R}}}$
- $R<r<2R$: $q_{enc}=Q$ $\Rightarrow$ $\boxed{\mathbf{E=\dfrac{\rho_0R^3}{4\varepsilon_0r^2}}}$
- $r>2R$: $q_{enc}=Q-Q=0$ $\Rightarrow$ $\boxed{\mathbf{E=0}}$

###### (c) $V(r)=-\int_\infty^r E\,dr$
- $r\ge 2R$: $V=0$
- $R\le r\le2R$: $V=\dfrac{\rho_0R^3}{4\varepsilon_0}\left(\dfrac1r-\dfrac1{2R}\right)=\dfrac{\rho_0R^2(2R-r)}{8\varepsilon_0 r}$; $V(R)=\dfrac{\rho_0R^2}{8\varepsilon_0}$
- $r\le R$: $V=\dfrac{\rho_0R^2}{8\varepsilon_0}+\dfrac{\rho_0(R^3-r^3)}{12\varepsilon_0R}=\dfrac{\rho_0(5R^3-2r^3)}{24\varepsilon_0R}$

$$\boxed{\mathbf{V(0)=\dfrac{5\rho_0R^2}{24\varepsilon_0}}}$$

###### (d) Graph

> **[Figure]** V(r) and E(r) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-06_key_d.png))

Values: $V(0)=5/24$, $V(R)=1/8$, $V(2R)=0$ (units $\rho_0R^2/\varepsilon_0$); flat at $r=0$, steepest at $r=R$ (kink in slope), then zero for $r>2R$.

###### (e)
Inner edge of shell is at $V=0$. $\Delta U=(-q)(V(0)-0)$, so $K=qV(0)$:
$$\boxed{\mathbf{v=\sqrt{\dfrac{5q\rho_0R^2}{12\varepsilon_0m}}}}$$
(The field between $R$ and $2R$ points outward, so the force on $-q$ is inward: it speeds up. $E=0$ beyond $2R$.)

###### (f)
(i) **Greater than.** Same $Q$, but the uniform sphere has more charge near the center; positive charge closer to the center point contributes more potential there (shell contributions are identical).

(ii) Uniform sphere: $V(0)=\frac{3kQ}{2R}-\frac{kQ}{2R}=\frac{kQ}{R}$, $Q=\pi\rho_0R^3$:
$$\boxed{\mathbf{V_{unif}(0)=\dfrac{\rho_0R^2}{4\varepsilon_0}=\dfrac{6}{24}\dfrac{\rho_0R^2}{\varepsilon_0}}}$$
which is $6/5$ of the nonuniform value: greater, consistent with (i).

##### u09-wp-07 — Solution

**Setup.** The potential energy belongs to the **system**: $U=\sum_{\text{pairs}}kq_iq_j/r_{ij}$, each pair counted once. Here there are three pairs: 1–2 and 2–3 at distance $d$, 1–3 at distance $2d$. With only electric forces acting and the spheres starting from rest, $K_f=U_i-U_f$ (energy conservation). Momentum is conserved only when nothing external holds any sphere.

###### (a)
Work to assemble = final $U$ (starting from $U=0$ when all are far apart; brought in slowly, $\Delta K=0$):
$$W=k\frac{q^2}{d}+k\frac{q^2}{d}+k\frac{q^2}{2d}\quad\Rightarrow\quad\boxed{W=U_0=\frac{5kq^2}{2d}=\frac{5q^2}{8\pi\varepsilon_0d}}$$
(One at a time: bring Sphere 2: $0$. Bring Sphere 3: $kq^2/d$. Bring Sphere 1: $kq^2/d+kq^2/2d$. Same total.)

###### (b)
By symmetry Spheres 1 and 3 move outward with equal speeds. Far away, every pair is far apart, so $U_f=0$. The fixed Sphere 2 does no work (it does not move):
$$2\cdot\tfrac12mv^2=\frac{5kq^2}{2d}\quad\Rightarrow\quad\boxed{v=\sqrt{\frac{5kq^2}{2md}}}$$

###### (c)
**(i)** $\boxed{\text{No.}}$ At the start the forces on Sphere 2 from Spheres 1 and 3 are equal and opposite. Spheres 1 and 3 then move outward symmetrically (mirror images), so they stay equal distances from Sphere 2 and the net force on it stays zero. It starts at rest, so it stays at rest. (Consistent with momentum conservation: total momentum stays zero with $p_1=-p_3$.)

**(ii)** $\boxed{\text{Equal.}}$ Sphere 2 never moves, so the situation is exactly the same as in (b): the same $U_i$ turns into the kinetic energy of Spheres 1 and 3 only, shared equally.

###### (d)
Only the pairs involving Sphere 3 change. Initially those pairs have $kq^2/d+kq^2/(2d)=\dfrac{3kq^2}{2d}$.

**(i)** At $x=3d$ Sphere 3 is $3d$ from Sphere 2 and $4d$ from Sphere 1: $\dfrac{kq^2}{3d}+\dfrac{kq^2}{4d}=\dfrac{7kq^2}{12d}$.
$$\tfrac12mv^2=\frac{3kq^2}{2d}-\frac{7kq^2}{12d}=\frac{11kq^2}{12d}\quad\Rightarrow\quad\boxed{v_{3d}=\sqrt{\frac{11kq^2}{6md}}}$$

**(ii)** Far away those pair energies are zero:
$$\tfrac12mv^2=\frac{3kq^2}{2d}\quad\Rightarrow\quad\boxed{v_\infty=\sqrt{\frac{3kq^2}{md}}}$$

###### (e)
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

##### Answer key — u09-wp-07 (three charged spheres)

###### (a)
Pairs: (1,2) $d$, (2,3) $d$, (1,3) $2d$.
$$\boxed{\mathbf{W=\dfrac{5kq^2}{2d}}}$$

###### (b) Sphere 2 fixed, 1 and 3 released
Total energy $5kq^2/2d$ converts to KE of two equal masses (symmetry), so $\tfrac12mv^2=\dfrac{5kq^2}{4d}$:
$$\boxed{\mathbf{v=\sqrt{\dfrac{5kq^2}{2md}}}}$$

###### (c)
(i) **No.** Equal and opposite forces from Spheres 1 and 3 cancel at Sphere 2 by symmetry, at every instant (motion stays symmetric).
(ii) **Equal.** Sphere 2 stays at rest, so the situation is identical to (b).

###### (d) Only Sphere 3 released from $x=d$
$U_3(d)=kq^2\left(\tfrac1d+\tfrac1{2d}\right)=\tfrac{3kq^2}{2d}$; at $x=3d$: $kq^2\left(\tfrac1{3d}+\tfrac1{4d}\right)=\tfrac{7kq^2}{12d}$.

(i) $$\boxed{\mathbf{v=\sqrt{\dfrac{11kq^2}{6md}}}}$$
(ii) $\tfrac12mv^2=\tfrac{3kq^2}{2d}$ $\Rightarrow$ $$\boxed{\mathbf{v=\sqrt{\dfrac{3kq^2}{md}}}}$$

###### (e) Sphere 2 is $-q$
Initial $U=kq^2\left(-\tfrac1d-\tfrac1d+\tfrac1{2d}\right)=-\tfrac{3kq^2}{2d}$, released from rest so $E=-\tfrac{3kq^2}{2d}<0$.
If 1 and 3 were very far from 2, every pair energy would be $\ge0$ (the 1-3 pair is repulsive, $\to0$ or positive) and $K\ge0$, so $E\ge0$, contradicting conservation of the negative $E$. $\boxed{\text{Claim is impossible.}}$ (Bound system: all three stay within a finite region.)

##### u09-wp-08 — Solution and scoring guideline

**Question 4: Qualitative/Quantitative Translation (QQT) — 8 points**

###### Worked solution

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

###### Scoring guideline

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

###### Typical errors (items tagged CR are from Chief Reader notes in the Chief Reader reports)
- Arguing Part A from the field: "the quarter arc's field is stronger at $O$, so the sphere goes faster." The field at the start does not set the final speed; the potential difference does.
- Using constant-acceleration kinematics, or equating force, field or potential directly to kinetic energy. The field changes along the path, so only energy conservation works (CR 2008 Q1 (d), released-charge part).
- Writing $V_{\text{rod}}=kQ/R$ or $kQ/(R+L/2)$, as if the rod were a point charge. Set up $\int dq/r$ with the right distance and limits.
- Adding the arc and rod contributions as vectors or with components. Potential is a scalar: just add.
- In C, answering from "the rod is longer, so there is more charge." The total charge is fixed; the justification must refer to the derived expression.

##### Answer key — u09-wp-08 (QQT, 8 points)

###### Part A
$\boxed{\mathbf{v_2=v_1}}$. Energy conservation: $\tfrac12mv^2=q\,V(O)$. Every bit of arc charge is a distance $R$ from $O$, so $V(O)=kQ/R$ for the semicircle and the quarter circle alike. Same $V(O)$, same speed.

###### Part B
$K_f=q(V_O-V_\infty)$, $V_O=V_{arc}+V_{rod}$.
- $V_{arc}=kQ/R$
- $V_{rod}=\int_R^{R+L}\frac{k(Q/L)\,dx}{x}=\dfrac{kQ}{L}\ln\dfrac{R+L}{R}$

$$\boxed{\mathbf{v_3=\sqrt{\dfrac{qQ}{2\pi\varepsilon_0m}\left[\dfrac1R+\dfrac1L\ln\!\left(1+\dfrac LR\right)\right]}}}$$

###### Part C
$\boxed{\mathbf{v_4<v_3}}$. The rod term is $f(L)=\frac{1}{L}\ln(1+L/R)$, which decreases as $L$ increases ($\ln(1+2x)<2\ln(1+x)$ since $(1+x)^2>1+2x$). Same charge spread farther out gives smaller $V(O)$; the arc term is unchanged.

###### Points table (8)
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

##### u09-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

###### Worked solution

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

###### Scoring guideline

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

###### Typical errors (none here is tied to a specific Chief Reader note)
- Drawing the field toward **higher** potential, or reading the field from the *value* of $V$ instead of its *slope*.
- Putting an arrow at $Q$: a constant potential means zero field, not zero potential.
- Losing the minus sign in $E_x=-dV/dx$, then sketching an $E_x$ graph that disagrees with Part A. Keep the sketch consistent with Part A.
- Drawing the $E_x$ graph as a copy of the shape of $V$ (a downward curve) instead of its negative slope (a rising straight line).
- In D, treating the electron like a positive charge and sending it toward $+x$; or using constant-acceleration kinematics across the whole region.

##### Answer key — u09-wp-09 (TBR, 12 points)

###### Part A
$E_x=-dV/dx$.
- **P (1 cm):** slope $+3000$ V/m so $E_x=-3000$ V/m: arrow points in the $-x$ direction.
- **Q (3 cm):** V constant: write $E=0$.
- **S (6 cm):** slope negative: arrow points in the $+x$ direction.

###### Part B
$E_x=-\dfrac{dV}{dx}$ $\Rightarrow$ $$\boxed{\mathbf{E_x=2\beta(x-x_1)}}$$
At $x=6.0$ cm: $2(7.5\times10^4)(0.020)$ $\Rightarrow$ $$\boxed{\mathbf{E_x(S)=+3.0\times10^3\ V/m}}$$
(Check: $V(6)=60-7.5\times10^4(4\times10^{-4})=30$ V, $V(8)=-60$ V.)

###### Part C

> **[Figure]** E_x versus x ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-09_key_c.png))

$-3.0\times10^3$ V/m for 0–2 cm; 0 for 2–4 cm; straight line from 0 at 4 cm to $+6.0\times10^3$ V/m at 8 cm (through $3.0\times10^3$ at 6 cm).

###### Part D
(i) $$\boxed{\mathbf{x=1.0\ cm}}$$
(ii) Energy (Fig. 1): the electron starts and stops with $K=0$, so it stops where its potential energy $-eV$ is the same as at S, i.e. where $V=V(S)=30$ V again. Moving left from S, $V$ rises to 60 V (flat 2-4 cm), then falls on the straight 2-0 cm segment; $V=30$ V at $x=1.0$ cm.
Force (Part C): at S, $E_x>0$, so $F_x=-eE_x<0$: it accelerates toward $-x$ until 4 cm, coasts where $E_x=0$ (2-4 cm), then for $x<2$ cm $E_x<0$ gives a $+x$ force that decelerates it to rest at 1.0 cm. Check: $\int_{1}^{6}E_x\,dx=-\Delta V=0$.

###### Points table (12)
| Part | Points | Criteria |
|---|---|---|
| A | 3 | P arrow toward $-x$ (1); Q marked $E=0$ (1); S arrow toward $+x$ (1) |
| B | 4 | $E_x=-dV/dx$ (1); differentiates correctly $2\beta(x-x_1)$ (1); substitutes $x-x_1=0.020$ m (1); $3.0\times10^3$ V/m, $+x$ (1) |
| C | 3 | $-3\times10^3$ on 0–2 cm (1); 0 on 2–4 cm (1); linear rise from 0 at 4 cm to $6\times10^3$ at 8 cm (1) |
| D | 2 | (i) 1.0 cm (1); (ii) electron stops where $V$ returns to 30 V (energy / $\int E\,dx=0$), referencing both graphs (1) |

##### u09-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

###### Worked solution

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

###### Scoring guideline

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

###### Typical errors (items tagged CR are from Chief Reader notes in the Chief Reader reports)
- Saying the ruler "calculates" the distance or the voltmeter "calculates" the field; instruments **measure**, students **calculate** (CR 2025 Q3 A).
- Axes with no units or a unit-only label, or a scale built from the data points rather than equal increments (CR 2025 Q3 C).
- Plotting $V$ against $r$ and drawing a straight line through a clearly curved trend, or trying $1/r$, which is the shape of a point charge's potential, not a line charge's.
- Reading $E$ directly as the slope of $V$ vs $\ln r$, forgetting to divide by $r$ (and to convert cm to m).
- Using two data points instead of two points on the best-fit line for the slope.
- In Experiment 1, measuring $x$ along a slanted line rather than perpendicular to the electrodes, or measuring near the ends of the electrodes, where the field is not uniform.

##### Answer key — u09-wp-10 (LAB, 10 points)

###### Part A
(i) $V$ at several positions, with the voltmeter (probe and common lead on negative electrode); $x$ from the negative electrode with the ruler.
(ii) Take many points (varying $x$) rather than one; repeat readings, and use a best-fit line; also use a sharp probe with firm even contact.

###### Part B
(i) Vertical: $V$; horizontal: $x$.
(ii) $V=Ex$ for uniform field, so $E=$ slope of the line ($\Delta V/\Delta x$).

###### Part C
(i) Vertical: $V$; horizontal: $\ln r$ (or $\log_{10}r$, equivalent). Reason: $V=-\dfrac{\lambda}{2\pi\varepsilon_0}\ln r+C$, so $E=-dV/dr=\dfrac{\lambda}{2\pi\varepsilon_0 r}=\dfrac{-\text{slope}}{r}$.

(ii)/(iii) Plotted points ($\ln(r/1\text{ cm})$, V): (0, 7.46), (0.405, 6.08), (0.693, 4.97), (1.099, 3.57), (1.386, 2.48), (1.792, 1.06).

> **[Figure]** V versus ln r ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-09/figures/u09-wp-10_key_c.png))

Axes labelled $\ln(r/1\text{ cm})$ (0 to 2, 0.25 per division) and $V$ (V) (0 to 9). Best-fit slope $\approx-3.6$ V.

###### Part D
Slope $\approx-3.6$ V (ideal $-10/\ln16=-3.61$ V; least squares $-3.59$ V).
$$\boxed{\mathbf{E(3.0\text{ cm})=\dfrac{|{\rm slope}|}{r}=\dfrac{3.6}{0.030}\approx1.2\times10^{2}\ V/m}}$$
Acceptable range about 1.15–1.25 $\times10^2$ V/m. (If $\log_{10}$ is used: slope $-8.26$ V, $E=\dfrac{8.26}{\ln10\cdot r}$ — the same 120 V/m; forgetting the $\ln10$ factor gives 275 V/m, wrong.)

###### Points table (10)
| Part | Points | Criteria |
|---|---|---|
| A | 2 | measures $V$ and $x$ with appropriate instruments (1); reasonable uncertainty reduction (1) |
| B | 2 | $V$ vs $x$ (1); $E$ = slope (1) |
| C | 4 | $V$ vs $\ln r$ (1); labelled axes with units and linear scale (1); points plotted correctly (1); best-fit line (1) |
| D | 2 | relates slope to $E=-\text{slope}/r$ (1); value 115–125 V/m (1) |

#### Unit 10 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

##### u10-wp-01 — Solution

**Setup (Gaussian surface).** Take a closed surface that lies entirely *inside the metal* of the shell (any shape, e.g. a sphere of radius $r$ with $a<r<b$). In equilibrium $\vec E=0$ everywhere in the metal, so the flux through this surface is zero and $q_{\text{enc}}=0$.

###### (a)
$q_{\text{enc}}=q+Q_{\text{inner}}=0$:
$$\boxed{Q_{\text{inner}}=-q=+2.0\ \mu\text{C}}$$
Charge conservation for the shell, $Q_{\text{inner}}+Q_{\text{outer}}=+5.0\ \mu$C:
$$\boxed{Q_{\text{outer}}=+5.0-2.0=+3.0\ \mu\text{C}}$$

###### (b)
- **(i) Inner surface: not uniform.** The $+2.0\ \mu$C is attracted toward the off-centre negative bead, so it is denser on the part of the cavity wall nearest the bead. Its arrangement is exactly the one that makes the field of (bead + inner surface) zero everywhere in the metal and beyond.
- **(ii) Outer surface: uniform.** The bead and the inner-surface charge together produce zero field outside $r=a$ (the metal shields them). The outer charge therefore "sees" only itself on an isolated sphere, and the only equilibrium arrangement on a sphere with nothing else nearby is uniform.

###### (c)
Outside, the field is that of the uniform outer charge, like a point charge $+3.0\ \mu$C at $O$:
$$E=\frac{kQ_{\text{outer}}}{r^2}=\frac{(8.99\times10^9)(3.0\times10^{-6})}{(0.100)^2}=\boxed{2.7\times10^{6}\ \text{N/C, radially outward}}$$
$$V_{\text{shell}}=\frac{kQ_{\text{outer}}}{b}=\frac{(8.99\times10^9)(3.0\times10^{-6})}{0.060}=\boxed{4.5\times10^{5}\ \text{V}}$$
(The bead's position does not matter: only the outer charge sets the field outside and the potential of the metal.)

###### (d)
$\boxed{\text{Stays the same.}}$ When the bead touches the wall, its $-2.0\ \mu$C cancels the $+2.0\ \mu$C on the inner surface; the shell's net charge stays $+5.0-2.0=+3.0\ \mu$C, all on the outer surface. Removing the now-neutral bead changes nothing. The outer surface still holds $+3.0\ \mu$C uniformly, so $E$ at 10.0 cm is unchanged.

**Units check.** $(\text{N·m}^2/\text{C}^2)(\text{C})/\text{m}^2=\text{N/C}$; divided by m instead gives N·m/C $=$ V. ✓
**Limiting case.** If $q=0$, the inner surface carries nothing and all $+5.0\ \mu$C sits outside, as for any charged conductor. ✓ If $q$ sat at the centre, the inner charge would become uniform too, with the same totals. ✓

> **Points a reader would look for**
> - Gaussian surface inside the metal, $E=0\Rightarrow q_{\text{enc}}=0$, so $Q_{\text{inner}}=-q$ (independent of the shell's net charge).
> - Charge conservation for the outer surface.
> - Non-uniform inner charge (off-centre bead) vs uniform outer charge (shielding), each with a reason.
> - Field outside depends only on $Q_{\text{outer}}$; units on every number.

##### u10-wp-01 — Answer key

**(a)** Gaussian surface: closed surface inside the metal ($a<r<b$), where $E=0$, so $q_{enc}=0$.
$q+Q_{in}=0 \Rightarrow$ $\boxed{Q_{\text{inner}}=+2.0\ \mu\text{C}}$; $Q_{in}+Q_{out}=+5.0\ \mu$C $\Rightarrow$ $\boxed{Q_{\text{outer}}=+3.0\ \mu\text{C}}$

**(b)** (i) Inner: **non-uniform** (denser near the off-centre bead; it must cancel the bead's field in the metal). (ii) Outer: **uniform** (field in the metal is zero, so the outer charge sees no cavity information and is symmetric on a sphere).

**(c)** Gaussian sphere $r=10.0$ cm encloses net $+3.0\ \mu$C: $E=kQ/r^2=$ $\boxed{2.70\times10^{6}\ \text{N/C, radially outward}}$
$V_{shell}=k(3.0\ \mu\text{C})/b=$ $\boxed{4.50\times10^{5}\ \text{V}}$

**(d)** Bead touches the (conducting) wall: its $-2.0\ \mu$C cancels the $+2.0\ \mu$C on the inner surface, bead becomes neutral, shell net $=+3.0\ \mu$C. Removing it changes nothing: $\boxed{\text{stays the same}}$ ($2.70\times10^6$ N/C). (If the bead were an insulator and could be removed still charged, the shell would hold $+5.0\ \mu$C and $E=4.50\times10^6$ N/C: increases.)

##### u10-wp-02 — Solution

**Setup.** Battery connected, so $\Delta V=12.0$ V is fixed. $A=(0.120\ \text{m})^2=1.44\times10^{-2}\ \text{m}^2$, $d=1.50\times10^{-3}$ m. Between large close plates the field is uniform: $E=\sigma/\varepsilon_0=\Delta V/d$.

###### (a)
$$C=\frac{\varepsilon_0A}{d}=\frac{(8.85\times10^{-12})(1.44\times10^{-2})}{1.50\times10^{-3}}=\boxed{8.50\times10^{-11}\ \text{F}=85.0\ \text{pF}}$$
$$Q=C\Delta V=(8.50\times10^{-11})(12.0)=\boxed{1.02\times10^{-9}\ \text{C}},\qquad \sigma=\frac QA=\boxed{7.08\times10^{-8}\ \text{C/m}^2}$$

###### (b)
$$E=\frac{\Delta V}{d}=\frac{12.0}{1.50\times10^{-3}}=\boxed{8.00\times10^{3}\ \text{V/m}}\quad(\text{check: }\sigma/\varepsilon_0=8.00\times10^3\ \text{V/m ✓})$$
$$u=\tfrac12\varepsilon_0E^2=\tfrac12(8.85\times10^{-12})(8.00\times10^3)^2=\boxed{2.83\times10^{-4}\ \text{J/m}^3}$$
The field fills the volume $Ad=2.16\times10^{-5}\ \text{m}^3$ uniformly:
$$U=u\,Ad=(2.83\times10^{-4})(2.16\times10^{-5})=\boxed{6.12\times10^{-9}\ \text{J}}$$
Check: $\tfrac12Q\Delta V=\tfrac12(1.02\times10^{-9})(12.0)=6.12\times10^{-9}$ J ✓. (Algebraically, $\tfrac12\varepsilon_0E^2\cdot Ad=\tfrac12\frac{\varepsilon_0A}{d}(Ed)^2=\tfrac12C\Delta V^2$.)

###### (c)
The force on the negative electron is opposite $\vec E$; $\vec E$ points from $+$ to $-$ plate, so the electron is pushed **toward the positive (top) plate**. The force is constant, so the motion is projectile-like: constant $v_0$ along the plates, constant acceleration across them.
$$a=\frac{eE}{m_e}=\frac{(1.60\times10^{-19})(8.00\times10^3)}{9.11\times10^{-31}}=1.41\times10^{15}\ \text{m/s}^2$$
It must move $d/2=7.5\times10^{-4}$ m sideways: $\tfrac12at^2=d/2\Rightarrow t=\sqrt{d/a}=\sqrt{\dfrac{1.50\times10^{-3}}{1.41\times10^{15}}}=1.03\times10^{-9}$ s.
$$x=v_0t=(2.0\times10^7)(1.03\times10^{-9})=\boxed{2.1\times10^{-2}\ \text{m}\approx2.1\ \text{cm from the entrance edge, on the positive plate}}$$
Since $2.1\ \text{cm}<12.0$ cm, it does strike the plate.

**Units check.** $\varepsilon_0A/d$: $\text{C}^2/(\text{N·m}^2)\cdot\text{m}=\text{C}^2/(\text{N·m})=\text{C/V}=$ F ✓; $\varepsilon_0E^2$: $\text{C}^2/(\text{N·m}^2)\cdot\text{N}^2/\text{C}^2=\text{N/m}^2=\text{J/m}^3$ ✓.
**Limiting case.** If $\Delta V\to0$, $a\to0$ and $x\to\infty$: the electron passes straight through. ✓ Doubling $d$ at fixed $\Delta V$ halves $E$ and $a$ and doubles the needed sideways distance, so $t$ and $x$ grow by 2. ✓

> **Points a reader would look for**
> - $C=\varepsilon_0A/d$ with $A$ in m$^2$ and $d$ in m.
> - $E=\Delta V/d$ (or $\sigma/\varepsilon_0$, not $\sigma/2\varepsilon_0$).
> - $u=\tfrac12\varepsilon_0E^2$ times the volume between the plates agrees with $\tfrac12Q\Delta V$.
> - Electron force opposite $\vec E$; constant acceleration across, constant velocity along; uses $d/2$, not $d$.

##### u10-wp-02 — Answer key

**(a)** $C=\varepsilon_0A/d$, $A=1.44\times10^{-2}$ m²: $\boxed{C=8.50\times10^{-11}\ \text{F}}$; $Q=C\Delta V=$ $\boxed{1.02\times10^{-9}\ \text{C}}$; $\sigma=Q/A=$ $\boxed{7.08\times10^{-8}\ \text{C/m}^2}$

**(b)** $E=\Delta V/d=$ $\boxed{8.00\times10^{3}\ \text{V/m}}$ ($=\sigma/\varepsilon_0$). $u=\tfrac12\varepsilon_0E^2=$ $\boxed{2.83\times10^{-4}\ \text{J/m}^3}$.
$U=u\,Ad=u(2.16\times10^{-5}\text{ m}^3)=$ $\boxed{6.12\times10^{-9}\ \text{J}}$; check $\tfrac12Q\Delta V=6.12\times10^{-9}$ J.

**(c)** Force on electron opposite $E$ (E points + to −), so it strikes the $\boxed{\text{positive (upper) plate}}$.
$a=eE/m=1.41\times10^{15}$ m/s²; sideways $d/2=7.5\times10^{-4}$ m $\Rightarrow t=1.03\times10^{-9}$ s; $x=v_0t=$ $\boxed{2.1\ \text{cm}}$ from the entrance edge (< 12.0 cm, so it hits).

##### u10-wp-03 — Solution

**Key idea.** A conductor is one equipotential, so its potential equals the potential at its centre. At the centre, every surface charge element $dq$ is the same distance $R$ away, so the surface charge contributes $\int k\,dq/R=kQ_{\text{sphere}}/R$ **whatever its distribution**.

###### (a)
The sphere **polarizes**: electrons are pulled toward the bead, leaving negative charge on the near side and an equal positive charge on the far side; the net charge stays zero. $\boxed{E=0\text{ at }O}$ (and everywhere inside the metal): the induced charges arrange themselves to cancel the bead's field inside.

###### (b)
$$V_{\text{sphere}}=V(O)=\frac{kq}{D}+\frac{kQ_{\text{sphere}}}{R}=\frac{(8.99\times10^9)(6.0\times10^{-9})}{0.300}+0=\boxed{1.8\times10^{2}\ \text{V}}$$

###### (c)
Grounding fixes $V_{\text{sphere}}=0$ (it does **not** force $Q=0$):
$$0=\frac{kq}{D}+\frac{kQ'}{R}\quad\Rightarrow\quad Q'=-q\frac RD=-(6.0\ \text{nC})\frac{10.0}{30.0}=\boxed{-2.0\ \text{nC}}$$
The sphere was at $+180$ V, above ground, so **electrons flow from ground onto the sphere** (about $1.2\times10^{10}$ of them).

###### (d)
With S open, the $-2.0$ nC has nowhere to go: $\boxed{Q=-2.0\ \text{nC}}$. Once the bead is far away, nothing outside favours any side, so the charge spreads **uniformly** over the surface. Just outside:
$$E=\frac{k|Q|}{R^2}=\frac{(8.99\times10^9)(2.0\times10^{-9})}{(0.100)^2}=\boxed{1.8\times10^{3}\ \text{N/C, directed toward the centre}}$$

###### (e)
$\boxed{Q=0.}$ While S is closed, the sphere's potential is held at zero. With the bead gone, $V=0$ requires $kQ/R=0$, so the $-2.0$ nC flows back to ground before S is opened. Order matters: break the ground connection first, then remove the inducing charge.

**Units check.** $kq/D$: (N·m²/C²)(C)/m = N·m/C = V ✓. $Q'=-qR/D$ is a charge times a ratio of lengths ✓.
**Limiting cases.** $D\to\infty$: $Q'\to0$, no induction ✓. $D\to R$ (bead at the surface): $Q'\to-q$, the sphere fully cancels the bead, as when the bead sits right against the metal ✓.

> **Points a reader would look for**
> - $E=0$ inside the conductor; polarization with zero net charge.
> - Potential of a conductor = potential at its centre; surface-charge term $kQ/R$ regardless of distribution.
> - Grounding means $V=0$, giving $Q'=-qR/D\neq0$.
> - Direction of electron flow from the sign of $V$ before grounding.
> - Final charge uniform; $E=k|Q|/R^2$ inward; order of steps in (e).

##### u10-wp-03 — Answer key

**(a)** Polarization: negative charge on the near side, equal positive on the far side, net zero. $\boxed{E=0\ \text{at}\ O}$ (zero everywhere in the metal).

**(b)** Conductor is an equipotential; $V=V(O)=kq/D+kQ_{sph}/R$ with $Q_{sph}=0$: $\boxed{V=180\ \text{V}}$ (179.8 V).

**(c)** Grounded: $V=0\Rightarrow kq/D+kQ'/R=0\Rightarrow Q'=-qR/D=$ $\boxed{-2.0\ \text{nC}}$. Sphere was at +180 V, so $\boxed{\text{electrons flow from ground onto the sphere}}$ (~$1.25\times10^{10}$).

**(d)** S open, charge trapped: $\boxed{Q=-2.0\ \text{nC}}$, spreading **uniformly** once the bead is far away. $E=k|Q|/R^2=$ $\boxed{1.80\times10^{3}\ \text{N/C, toward the centre}}$

**(e)** Bead removed while grounded: $V=0$ with no other charge $\Rightarrow kQ/R=0$, so $\boxed{Q=0}$ (the $-2.0$ nC returns to ground).

##### u10-wp-04 — Solution

**Setup.** Joined conductors end at the **same potential** (charge moves until there is no potential difference to push it). Total charge is conserved: $q_A+q_B=4Q-2Q=2Q$. Far apart, each sphere's potential is just $kq/R$ from its own charge.

###### (a)
$$\frac{kq_A}{R}=\frac{kq_B}{3R}\ \Rightarrow\ q_B=3q_A;\qquad q_A+3q_A=2Q$$
$$\boxed{q_A=+\tfrac12Q,\qquad q_B=+\tfrac32Q}$$
Charge splits in proportion to radius, not equally. Sphere B changes sign.

###### (b)
$$V=\frac{kq_A}{R}=\boxed{\frac{kQ}{2R}}\qquad(\text{check: }\tfrac{k(3Q/2)}{3R}=\tfrac{kQ}{2R}\ ✓)$$

###### (c)
$$E_A=\frac{kq_A}{R^2}=\frac{kQ}{2R^2},\qquad E_B=\frac{kq_B}{(3R)^2}=\frac{kQ}{6R^2}\quad\Rightarrow\quad\boxed{\frac{E_A}{E_B}=3}$$
Since $E=\sigma/\varepsilon_0$ just outside a conductor, $\boxed{\sigma_A=3\sigma_B}$: the **smaller sphere** has the larger surface density (with equal $V$, $E=V/R$, so $E\propto1/R$). This is why sharp points discharge first.

###### (d)
Sphere A goes from $+4Q$ to $+\tfrac12Q$: $\boxed{\tfrac72Q}$ of charge passes through the wire. Initially $V_A=\dfrac{4kQ}{R}>0$ and $V_B=\dfrac{k(-2Q)}{3R}<0$. Positive charge would move from high to low potential (A → B), so **electrons move from B to A** (low to high potential). That makes A less positive and B less negative, then positive, until the potentials match.

###### (e)
Each isolated sphere stores $U=\dfrac{q^2}{2C}=\dfrac{kq^2}{2R_{\text{sphere}}}$ (since an isolated sphere has $V=kq/R$, its capacitance is $C=q/V=R/k=4\pi\varepsilon_0R$, so $U=q^2/2C=kq^2/2R$).
$$U_i=\frac{k(4Q)^2}{2R}+\frac{k(2Q)^2}{2(3R)}=\frac{8kQ^2}{R}+\frac{2kQ^2}{3R}=\frac{26kQ^2}{3R}$$
$$U_f=\tfrac12(q_A+q_B)V=\tfrac12(2Q)\frac{kQ}{2R}=\frac{kQ^2}{2R}$$
$$\boxed{\Delta E_{\text{other}}=U_i-U_f=\frac{49kQ^2}{6R}}$$

**Units check.** $kQ/R$: V ✓; $kQ^2/R$: (N·m²/C²)(C²)/m = N·m = J ✓.
**Limiting case.** If B were tiny ($R_B\to0$), $q_B\to0$: all charge stays on A, consistent with $q\propto R$. ✓ If the spheres were identical, each would get $Q$ (half the total), the familiar touching-spheres result. ✓

> **Points a reader would look for**
> - Equal potentials (not equal charges) and charge conservation, solved together.
> - $V=kq/R$ for each isolated sphere.
> - $E\propto q/R^2\propto1/R$ at equal $V$; smaller sphere has larger $\sigma$.
> - Electron flow from low to high potential (B → A), with the initial potentials stated.
> - Energy lost = $U_i-U_f$, both computed with $q^2/2C$ (the electrostatic energy stored in the spheres is not conserved by itself: the difference leaves as thermal energy and radiation).

##### u10-wp-04 — Answer key

**(a)** Same potential: $kq_A/R=kq_B/3R\Rightarrow q_B=3q_A$; conservation $q_A+q_B=2Q$. $\boxed{q_A=+Q/2,\quad q_B=+3Q/2}$

**(b)** $V=kq_A/R=$ $\boxed{kQ/(2R)}$

**(c)** $E_A=kQ/2R^2$, $E_B=kQ/6R^2$: $\boxed{E_A/E_B=3}$; $E=\sigma/\varepsilon_0\Rightarrow$ $\boxed{\sigma_A=3\sigma_B}$ (small sphere A has the greater $\sigma$).

**(d)** A goes $+4Q\to+Q/2$: $\boxed{7Q/2}$ passes through the wire. $V_A=4kQ/R>0>V_B=-2kQ/3R$: conventional current A→B, so $\boxed{\text{electrons move B}\to\text{A}}$.

**(e)** $U=kq^2/2R_s$: $U_i=8kQ^2/R+2kQ^2/3R=26kQ^2/3R$; $U_f=kQ^2/8R+3kQ^2/8R=kQ^2/2R$.
$\boxed{\Delta E_{other}=49kQ^2/(6R)}$

##### u10-wp-05 — Solution

**Decide what is fixed in each step first.** S closed ⇒ $\Delta V=20.0$ V fixed. S open ⇒ the plates are isolated ⇒ $Q$ fixed. Use $C=\kappa C_0$ when the slab fills the gap, $E=\Delta V/d$, and the form of $U$ that uses the fixed quantity ($U=\tfrac12C\Delta V^2$ at fixed $\Delta V$; $U=Q^2/2C$ at fixed $Q$).

###### (a)

| End of step | What is fixed | $C$ (pF) | $Q$ (nC) | $\Delta V$ (V) | $E$ (V/m) | $U$ (J) |
|---|---|---|---|---|---|---|
| 1 (air, S closed) | $\Delta V$ | 50.0 | 1.00 | 20.0 | $1.00\times10^4$ | $1.00\times10^{-8}$ |
| 2 (slab in, S closed) | $\Delta V$ | 150 | 3.00 | 20.0 | $1.00\times10^4$ | $3.00\times10^{-8}$ |
| 3 (slab out, S open) | $Q$ | 50.0 | 3.00 | 60.0 | $3.00\times10^4$ | $9.00\times10^{-8}$ |

Working: Step 2, $Q=\kappa C_0\Delta V_0$; $E=\Delta V/d$ unchanged because $\Delta V$ and $d$ are unchanged. Step 3, $\Delta V=Q/C_0=3.00\ \text{nC}/50.0\ \text{pF}=60.0$ V and $U=Q^2/2C_0=(3.00\times10^{-9})^2/(2\cdot50.0\times10^{-12})$.

###### (b)
The battery moves $\Delta Q=+2.00$ nC through $20.0$ V:
$$W_{\text{bat}}=\Delta Q\,\Delta V_0=(2.00\times10^{-9})(20.0)=\boxed{4.00\times10^{-8}\ \text{J}}$$
Energy bookkeeping, $W_{\text{bat}}+W_{\text{person}}=\Delta U=3.00\times10^{-8}-1.00\times10^{-8}=2.00\times10^{-8}$ J:
$$W_{\text{person}}=\boxed{-2.00\times10^{-8}\ \text{J}}$$
The person does negative work: they hold the slab back as it moves in. So the field **pulls the slab into the gap** (the pull comes from the fringing field near the plate edges: there the field has a component along the slab's motion, and it attracts the slab's induced surface charges into the stronger-field region between the plates. An ideal uniform field between the plates would exert no force along the slab, which is why this effect is not captured by $E=\Delta V/d$ alone). Half the battery's work is stored; the other half goes into pulling the slab in.

###### (c)
Isolated, so $W_{\text{person}}=\Delta U=9.00\times10^{-8}-3.00\times10^{-8}=\boxed{6.00\times10^{-8}\ \text{J}}$ (positive: the field resists removal).
**Why $E$ grows:** with the slab in, its polarization put bound charge next to each plate opposite in sign to the plate's charge, cancelling part of the plate's field ($E=E_{\text{free}}/\kappa$). Pulling the slab out removes that partial cancellation, so the field returns to the full $E=Q/(\varepsilon_0A)$ of $3.00$ nC, three times the field of Step 2.

###### (d)
Reconnecting forces $\Delta V$ back to 20.0 V, so $Q\to C_0\Delta V_0=1.00$ nC: $\boxed{2.00\ \text{nC}}$ flows **back into the battery** (from the positive plate into its $+$ terminal).
Work done on the battery: $\boxed{(2.00\times10^{-9})(20.0)=4.00\times10^{-8}\ \text{J}}$ (it is recharged by this amount).
Stored energy falls by $9.00\times10^{-8}-1.00\times10^{-8}=8.00\times10^{-8}$ J, so
$$E_{\text{dissipated}}=8.00\times10^{-8}-4.00\times10^{-8}=\boxed{4.00\times10^{-8}\ \text{J}}$$

**Cycle check.** Over Steps 1→4 the capacitor returns to its Step 1 state. Net battery work: $+4.00-4.00=0$ for Steps 2 and 4 combined. Person: $-2.00+6.00=+4.00\times10^{-8}$ J in, and $4.00\times10^{-8}$ J dissipated. ✓
**Units check.** C·V = J; C²/F = C²/(C/V) = C·V = J ✓.
**Limiting case.** $\kappa=1$ (no slab): every $\Delta U$, $W_{\text{bat}}$, $W_{\text{person}}$ above becomes zero. ✓

> **Points a reader would look for**
> - Stating what is constant in each step (S closed ⇒ $\Delta V$; S open ⇒ $Q$).
> - $E$ unchanged when the slab enters with the battery connected; $E$ triples when it leaves the isolated capacitor.
> - $U$ formula matched to the fixed quantity; $U\to3U$ (connected) vs $U\to3U$ again on removal (isolated, $Q^2/2C$).
> - Battery work $=\Delta Q\,\Delta V$, and $W_{\text{bat}}+W_{\text{ext}}=\Delta U$ (energy accounting, not "energy is conserved in the capacitor").

##### u10-wp-05 — Answer key

**(a)**

| End of step | fixed | $C$ | $Q$ | $\Delta V$ | $E$ | $U$ |
|---|---|---|---|---|---|---|
| 1 | $\Delta V$ | 50 pF | 1.00 nC | 20 V | $1.0\times10^4$ V/m | 10 nJ |
| 2 | $\Delta V$ | 150 pF | 3.00 nC | 20 V | $1.0\times10^4$ V/m | 30 nJ |
| 3 | $Q$ | 50 pF | 3.00 nC | 60 V | $3.0\times10^4$ V/m | 90 nJ |

**(b)** $W_{bat}=\Delta Q\,\Delta V_0=(2.00\text{ nC})(20\text{ V})=$ $\boxed{40\ \text{nJ}}$. $W_{bat}+W_{person}=\Delta U=20$ nJ $\Rightarrow$ $\boxed{W_{person}=-20\ \text{nJ}}$. Negative: the person holds the slab back, so the field **pulls it in**.

**(c)** Isolated: $W_{person}=\Delta U=90-30=$ $\boxed{+60\ \text{nJ}}$. $E$ rises because the slab's bound (polarization) charge partly cancelled the free-charge field ($E=E_{free}/\kappa$); removing it restores $E=Q/\varepsilon_0A$, 3x larger, with $Q$ unchanged.

**(d)** $Q\to C_0\Delta V_0=1.00$ nC: $\boxed{2.00\ \text{nC flows back into the battery}}$. Work on battery $=(2.00\text{ nC})(20\text{ V})=$ $\boxed{40\ \text{nJ}}$. Capacitor loses $90-10=80$ nJ, so dissipated $=$ $\boxed{40\ \text{nJ}}$.

##### u10-wp-06 — Solution

**Tools.** (1) A Gaussian sphere inside any metal has $E=0$, so it encloses zero net charge. (2) Spherically symmetric charges: field outside a sphere of charge acts as if the charge were at the centre; inside a uniform spherical shell of charge, that shell contributes zero field and a constant potential $kQ_{\text{shell}}/r_{\text{shell}}$. (3) Grounding fixes $V=0$, not $Q=0$.

###### (a) Case 1
- Thin shell, inside: Gaussian sphere just inside the thin metal must enclose zero ⇒ $\boxed{-q}$.
- Thin shell, outside: shell is neutral ⇒ $\boxed{+q}$.
- Thick shell at $2R$: Gaussian sphere in the thick metal encloses $q-q+q+Q_{2R}=0$ ⇒ $\boxed{-q}$.
- Thick shell at $3R$: $+5q-(-q)$ ⇒ $\boxed{+6q}$.

###### (b) Case 1
Integrate inward from infinity. For $r>3R$: $E=\dfrac{k(6q)}{r^2}$, so $V(3R)=\dfrac{6kq}{3R}=\dfrac{2kq}{R}$. The thick metal is an equipotential: $V(2R)=\dfrac{2kq}{R}$. For $R<r<2R$: $q_{\text{enc}}=+q$, $E=\dfrac{kq}{r^2}$:
$$V(R)=V(2R)+\int_R^{2R}\frac{kq}{r^2}\,dr=\frac{2kq}{R}+kq\left(\frac1R-\frac1{2R}\right)=\boxed{\frac{5kq}{2R}}$$

###### (c) Case 2
Let the thin shell's net charge be $Q_1$. Its inner surface is still $-q$; its outer surface is $q+Q_1$; then the $2R$ surface is $-(q+Q_1)$ and the $3R$ surface is $5q+q+Q_1=6q+Q_1$. Set $V(R)=0$, adding the contributions of the surfaces outside or at $R$ (each acts as a uniform shell; the point charge and the $-q$ inner surface cancel at $r\ge R$):
$$0=k\left[\frac{q+Q_1}{R}-\frac{q+Q_1}{2R}+\frac{6q+Q_1}{3R}\right]$$
Multiply by $6R/k$: $3(q+Q_1)+2(6q+Q_1)=0\Rightarrow 15q+5Q_1=0$:
$$\boxed{Q_1=-3q}$$
Surfaces: $-q$, $-2q$ (thin shell); $+2q$, $+3q$ (thick shell). Check: $V(3R)=\dfrac{3kq}{3R}=\dfrac{kq}R$, then $V(R)=\dfrac{kq}R+\displaystyle\int_R^{2R}\frac{k(-2q)}{r^2}dr=\dfrac{kq}R-\dfrac{kq}R=0$ ✓.
Charge $-3q$ (electrons) flowed up the wire **from ground** onto the thin shell.

###### (d) Case 2 — Gaussian spheres of radius $r$
| Region | $q_{\text{enc}}$ | $E_r$ |
|---|---|---|
| $r<R$ | $+q$ | $\boxed{+\dfrac{kq}{r^2}}$ |
| $R<r<2R$ | $q-3q=-2q$ | $\boxed{-\dfrac{2kq}{r^2}}$ (inward) |
| $2R<r<3R$ | metal | $\boxed{0}$ |
| $r>3R$ | $q-3q+5q=+3q$ | $\boxed{+\dfrac{3kq}{r^2}}$ |

> **[Figure]** E_r vs r: positive 1/r^2 for r<R reaching kq/R^2 at R; jumps to -2kq/R^2 just outside R and rises toward -kq/(2R^2) at 2R; zero from 2R to 3R; jumps to kq/(3R^2) at 3R and decays as 1/r^2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-06_E-vs-r_solution.png))

Jumps at $R$, $2R$ and $3R$ are where surface charge sits (jump $=\sigma/\varepsilon_0$).

###### (e)
Grounding connects the shell to a reservoir that holds it at $V=0$; charge flows until that condition is met, whatever net charge that takes. In Case 1 the thin shell, though neutral, sat at $V=\dfrac{5kq}{2R}>0$ because the charges around and inside it ($+q$ and the thick shell's $+5q$) raise its potential. To bring it to zero, negative charge must flow onto it from ground. "Grounded ⇒ neutral" only happens when nothing else nearby sets a potential.

**Units check.** $kq/R$ in volts; $kq/r^2$ in N/C ✓. $Q_1$ is a multiple of $q$ ✓.
**Limiting case.** If the thick shell were uncharged (net 0), the same algebra gives $3(q+Q_1)+2(q+Q_1)=0\Rightarrow Q_1=-q$: the grounded shell exactly cancels the centre charge and nothing exists beyond $R$, the familiar grounded-shell result. ✓

> **Points a reader would look for**
> - Inner surface $=-q$ from a Gaussian surface in the metal, in both cases.
> - Potential built by integrating $E$ inward region by region, with the metal as an equipotential.
> - Grounding imposed as $V(R)=0$, with surface charges expressed in terms of the unknown $Q_1$.
> - Correct signs of $E_r$ in each region; jumps at surface charges; zero in the metal.
> - Explicit statement: grounding sets $V$, not $Q$.

##### u10-wp-06 — Answer key (checker's independent solution)

###### (a) Case 1 (S open, thin shell neutral)
| Surface | Charge |
|---|---|
| thin shell, inside (r = R) | **$\boxed{-q}$** |
| thin shell, outside (r = R) | **$\boxed{+q}$** |
| thick shell, r = 2R | **$\boxed{-q}$** |
| thick shell, r = 3R | **$\boxed{+6q}$** |

Steps: Gaussian sphere inside each metal has E = 0, so it encloses zero. Thick shell net +5q gives 5q − (−q) = +6q outside.

###### (b) $\boxed{V_{\text{thin}}=\dfrac{5kq}{2R}}$
$V(3R)=k(6q)/3R=2kq/R$; metal is an equipotential, so $V(2R)=2kq/R$; then $V(R)=2kq/R+\int_R^{2R}kq/r^2\,dr=2kq/R+kq/2R$.

###### (c) $\boxed{Q_1=-3q}$
Surfaces: $-q$, $q+Q_1$, $-(q+Q_1)$, $6q+Q_1$. Set $V(R)=0$: $k(6q+Q_1)/3R + k(q+Q_1)/2R=0 \Rightarrow 15q+5Q_1=0$.
Final surface charges: $-q$, $-2q$ (thin); $+2q$, $+3q$ (thick).

###### (d) $E_r$ (Case 2)
| Region | $E_r$ |
|---|---|
| $r<R$ | $\boxed{+kq/r^2}$ |
| $R<r<2R$ | $\boxed{-2kq/r^2}$ |
| $2R<r<3R$ | $\boxed{0}$ |
| $r>3R$ | $\boxed{+3kq/r^2}$ |

> **[Figure]** Correct E_r vs r graph for Case 2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/answer_keys/figures/u10-wp-06_key_d.png))

###### (e)
Grounding sets $V=0$, not $Q=0$. In Case 1 the neutral thin shell sits at $5kq/2R>0$ (set by the surrounding +q and +5q), so negative charge ($-3q$) must flow up from ground until $V=0$.

##### u10-wp-07 — Solution

###### (a)
**Gaussian surface:** a coaxial cylinder of radius $r$ ($a<r<b$) and length $\ell$. By symmetry $\vec E$ is radial and has the same magnitude on the curved side; the end caps carry no flux ($\vec E\perp d\vec A$ there).
$$\oint\vec E\cdot d\vec A=\frac{q_{\text{enc}}}{\varepsilon_0}\ \Rightarrow\ E(2\pi r\ell)=\frac{\lambda\ell}{\varepsilon_0}\ \Rightarrow\ \boxed{E=\frac{\lambda}{2\pi\varepsilon_0r}}$$
$$\Delta V=\left|-\int_a^b\vec E\cdot d\vec r\right|=\int_a^b\frac{\lambda}{2\pi\varepsilon_0r}\,dr=\boxed{\frac{\lambda}{2\pi\varepsilon_0}\ln\frac ba}$$
$$\frac{C_0}{\ell}=\frac{\lambda}{\Delta V}=\boxed{\frac{2\pi\varepsilon_0}{\ln(b/a)}}$$

###### (b)
Filling the whole gap multiplies $C$ by $\kappa$ (for fixed $\lambda$ the field and $\Delta V$ fall by $\kappa$):
$$\frac C\ell=\frac{2\pi\kappa\varepsilon_0}{\ln(b/a)}=\frac{2\pi(2.25)(8.85\times10^{-12})}{\ln(1.47/0.45)}=\frac{1.25\times10^{-10}}{1.184}=\boxed{1.06\times10^{-10}\ \text{F/m}\approx106\ \text{pF/m}}$$
(Real RG-58 coax is about 100 pF/m.)
The classmate's formula gives $\dfrac{2.25(8.85\times10^{-12})(2\pi)(4.5\times10^{-4})}{1.02\times10^{-3}}=\boxed{5.5\times10^{-11}\ \text{F/m}}$, about half the true value. $C=\kappa\varepsilon_0A/d$ assumes a **uniform** field between flat plates of equal area. Here $E\propto1/r$ and the surfaces have different areas, so the field must be found with Gauss's law and integrated. (This was the most common error on the 2025 exam's cylindrical-capacitor question.)

###### (c)
With the dielectric, $E=\dfrac{\lambda}{2\pi\kappa\varepsilon_0r}$ and $u=\tfrac12\kappa\varepsilon_0E^2$. Shell volume $dV=2\pi r\ell\,dr$:
$$U(a\to s)=\int_a^s\frac12\kappa\varepsilon_0\frac{\lambda^2}{4\pi^2\kappa^2\varepsilon_0^2r^2}\,2\pi r\ell\,dr=\frac{\lambda^2\ell}{4\pi\kappa\varepsilon_0}\ln\frac sa$$
$$\frac{U(a\to\sqrt{ab})}{U(a\to b)}=\frac{\ln(\sqrt{ab}/a)}{\ln(b/a)}=\frac{\tfrac12\ln(b/a)}{\ln(b/a)}=\boxed{\tfrac12}$$
Check: $U(a\to b)=\dfrac{\lambda^2\ell}{4\pi\kappa\varepsilon_0}\ln\dfrac ba=\dfrac{(\lambda\ell)^2}{2C}$ ✓. Here $\sqrt{ab}=0.81$ mm: half the energy sits in the inner third of the gap, where the field is strongest.

###### (d)
(i) The field is largest at $r=a$: $E_{\max}=\dfrac{\lambda}{2\pi\kappa\varepsilon_0a}$, so $\lambda_{\max}=2\pi\kappa\varepsilon_0aE_{\max}$ and
$$\Delta V_{\max}=\frac{\lambda_{\max}}{2\pi\kappa\varepsilon_0}\ln\frac ba=E_{\max}\,a\ln\frac ba=(2.0\times10^7)(4.5\times10^{-4})(1.184)=\boxed{1.1\times10^{4}\ \text{V}}$$
(ii) Maximize $f(a)=a\ln(b/a)$: $f'(a)=\ln(b/a)-1=0$ ⇒ $\boxed{a=b/e}$ ($f''=-1/a<0$, a maximum). Then $\Delta V_{\max}=E_{\max}\dfrac be=\dfrac{(2.0\times10^7)(1.47\times10^{-3})}{2.718}=\boxed{1.08\times10^{4}\ \text{V}}$, only 1.5% above (i): $a=0.45$ mm is close to $b/e=0.54$ mm. (A thinner core concentrates the field; a thicker core leaves too little gap.)

###### (e) Extension
Gauss's law still gives the field of the free charge, reduced by $\kappa$ where the dielectric is: $E=\dfrac{\lambda}{2\pi\kappa\varepsilon_0r}$ for $a<r<c$, $E=\dfrac{\lambda}{2\pi\varepsilon_0r}$ for $c<r<b$. Integrate across both:
$$\Delta V=\frac{\lambda}{2\pi\varepsilon_0}\left[\frac1\kappa\ln\frac ca+\ln\frac bc\right]\ \Rightarrow\ \boxed{\frac C\ell=\frac{2\pi\varepsilon_0}{\dfrac1\kappa\ln\dfrac ca+\ln\dfrac bc}}$$
$$\frac C\ell=\frac{2\pi(8.85\times10^{-12})}{0.798/2.25+0.385}=\frac{5.56\times10^{-11}}{0.740}=\boxed{7.5\times10^{-11}\ \text{F/m}}$$
It lies between the air value ($47$ pF/m) and the full-fill value ($106$ pF/m), as it must. The field jumps up by a factor $\kappa$ crossing $r=c$ outward.

**Units check.** $\varepsilon_0$ in F/m, logs dimensionless ⇒ F/m ✓. $E_{\max}a$: (V/m)(m) = V ✓.
**Limiting cases.** $b=a+d$ with $d\ll a$: $\ln(b/a)\approx d/a$, so $C/\ell\to\kappa\varepsilon_0(2\pi a)/d$, the parallel-plate result. So the classmate's formula is right only for a thin gap. ✓ In (e), $c\to b$ gives the full-fill answer and $c\to a$ gives the air answer ✓.

> **Points a reader would look for**
> - Gaussian cylinder: lateral area $2\pi r\ell$, caps no flux, $q_{\text{enc}}=\lambda\ell$ at the inner conductor.
> - $\Delta V$ from $\int E\,dr$ with $r$ kept as the variable and limits $a\to b$; positive $\ln(b/a)$.
> - $C=Q/\Delta V$, then $\times\kappa$; parallel-plate formula rejected with a reason.
> - Energy by integrating $u$ over cylindrical shells.
> - Breakdown at $r=a$ (largest field); optimization by differentiating.

##### u10-wp-07 — Answer key (checker's independent solution)

###### (a) Air
Gauss, coaxial cylinder: $E(2\pi r\ell)=\lambda\ell/\varepsilon_0$.
$$\boxed{E=\frac{\lambda}{2\pi\varepsilon_0 r}},\qquad \boxed{\Delta V=\frac{\lambda}{2\pi\varepsilon_0}\ln\frac ba},\qquad \boxed{\frac{C_0}{\ell}=\frac{2\pi\varepsilon_0}{\ln(b/a)}}\ (=47.0\ \text{pF/m})$$

###### (b) Polyethylene filled
$\ln(b/a)=\ln(3.267)=1.184$. $\;\boxed{C/\ell=2\pi\kappa\varepsilon_0/\ln(b/a)=1.06\times10^{-10}\ \text{F/m}\ (106\ \text{pF/m})}$.
Classmate's formula: $\boxed{5.5\times10^{-11}\ \text{F/m}}$ (about half). Wrong because $E\propto1/r$ is not uniform and the two surfaces have different areas; parallel-plate result holds only for $b-a\ll a$.

###### (c) Half the energy inside $\sqrt{ab}$
$u=\tfrac12\kappa\varepsilon_0E^2$, $dV=2\pi r\ell\,dr$ gives $U(a\to s)\propto\ln(s/a)$. At $s=\sqrt{ab}$: $\ln(s/a)=\tfrac12\ln(b/a)$, so the ratio is $\boxed{1/2}$ independent of $a,b,\kappa$.

###### (d)
(i) $E_{\max}$ at $r=a$: $\Delta V_{\max}=E_{\max}\,a\ln(b/a)=\boxed{1.07\times10^4\ \text{V}}$ (10 654 V).
(ii) $d/da[a\ln(b/a)]=\ln(b/a)-1=0\Rightarrow\boxed{a=b/e=0.541\ \text{mm}}$; $\boxed{\Delta V_{\max}=E_{\max}b/e=1.08\times10^4\ \text{V}}$ (10 816 V).

###### (e) Partial fill ($a<r<c$ polyethylene)
$$\Delta V=\frac{\lambda}{2\pi\varepsilon_0}\left[\frac1\kappa\ln\frac ca+\ln\frac bc\right]\Rightarrow \boxed{\frac C\ell=\frac{2\pi\varepsilon_0}{\frac1\kappa\ln\frac ca+\ln\frac bc}=7.5\times10^{-11}\ \text{F/m}}$$
(75.2 pF/m; between 47 and 106 pF/m.)

##### u10-wp-08 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

###### Worked solution

**A.** Between large, close plates the field is uniform and points from the positive (top) plate to the negative (bottom) plate: at Points 1 and 2, $\boxed{\text{equal-length arrows pointing down}}$. Outside the pair, the fields of the two oppositely charged plates cancel: at Point 3, $\boxed{E=0}$. (The whole charge of each plate sits on its inner face.)

**B.** S closed, so $\Delta V=\Delta V_0$ is fixed while $C$ changes.
$$U_C=\tfrac12Q\Delta V,\qquad Q=C\Delta V_0,\qquad C=\frac{\varepsilon_0A}{x}$$
$$U=\tfrac12C\Delta V_0^{\,2}\quad\Rightarrow\quad\boxed{U=\frac{\varepsilon_0A\,\Delta V_0^{\,2}}{2x}}$$

**C.**
- Trial 1 (S closed): $U=U_0\dfrac{d_0}{x}$, decreasing and concave up, from $U_0$ to $U_0/3$ at $3d_0$.
- Trial 2 (S open, so $Q=Q_0=\varepsilon_0A\Delta V_0/d_0$ is fixed): $U=\dfrac{Q_0^2}{2C}=\dfrac{Q_0^2x}{2\varepsilon_0A}=U_0\dfrac{x}{d_0}$, a straight line rising from $U_0$ to $3U_0$.

> **[Figure]** Solution: Trial 1 (switch closed) curve falls from U0 at d0 to U0/3 at 3d0, concave up; Trial 2 (switch opened) straight line rising from U0 at d0 to 3U0 at 3d0 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-08_U-vs-x_solution.png))

**D.** i. $\boxed{\text{Not consistent}}$: the Trial 1 graph shows $U$ decreasing.
ii. With $\Delta V$ fixed, $Q=C\Delta V_0$ falls as $C=\varepsilon_0A/x$ falls, so charge flows **back through the battery** (into its positive terminal), recharging it. The battery gains more energy than the stored energy lost: for $d_0\to2d_0$, the stored energy falls by $U_0/2$ and the charge $Q_0/2$ is pushed back through $\Delta V_0$, giving the battery $U_0$. The person's work ($+U_0/2$) plus the stored-energy decrease ($U_0/2$) supplies the battery's gain. Equivalently, $E=\Delta V_0/x$ weakens, so the energy density $\tfrac12\varepsilon_0E^2$ falls faster than the volume grows. In Trial 2 no charge can leave, $E$ stays fixed, and the field fills more volume, so there the stored energy does rise by exactly the work done.

**Units check.** $\varepsilon_0A\Delta V^2/x$: (F/m)(m²)(V²)/m = F·V² = J ✓.
**Limiting cases.** At $x=d_0$ both trials give $U_0$ ✓. Trial 2: $U\propto x$ matches $u=\tfrac12\varepsilon_0E^2$ constant times volume $Ax$ ✓.

###### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For drawing arrows at Points 1 and 2 that both point from the top plate toward the bottom plate (downward). |
| | A2 | For drawing the arrows at Points 1 and 2 with approximately equal lengths. |
| | A3 | For indicating that $E=0$ at Point 3 (no arrow, or "$E=0$" written). |
| B | B1 | For a multistep derivation that includes $U_C=\tfrac12Q\Delta V$ (or $\tfrac12C\Delta V^2$) and $C=\dfrac{\varepsilon_0A}{x}$ (or $\kappa\varepsilon_0A/x$ with $\kappa=1$). |
| | B2 | For indicating that the potential difference remains $\Delta V_0$ while $x$ changes (e.g. using $\Delta V_0$ rather than $Q_0$ in $U$). |
| | B3 | For a correct expression, $U=\dfrac{\varepsilon_0A\Delta V_0^2}{2x}$. *Scoring note: an expression in terms of $Q$ does not earn this point.* |
| C | C1 | For a Trial 1 curve that starts at $(d_0,U_0)$ and decreases, concave up, over the whole interval. |
| | C2 | For a Trial 2 graph that is a straight line increasing from $(d_0,U_0)$. |
| | C3 | For curves consistent with the functional dependence: Trial 1 at about $U_0/3$ and Trial 2 at about $3U_0$ when $x=3d_0$. *Scoring note: earned for consistency with incorrect Part B expressions of the form $U\propto x^n$.* |
| D | D1 | For indicating that the statement is not consistent with the Trial 1 graph (stored energy decreases). |
| | D2 | For indicating that the charge on the plates decreases (charge returns to the battery) because $C$ decreases while $\Delta V$ is constant. |
| | D3 | For indicating that the work done by the person and the decrease in stored energy are transferred to the battery. |
| | | **Total: 12 points** |

**Example response for D:** "No. With S closed, $\Delta V$ stays $\Delta V_0$ while $C=\varepsilon_0A/x$ gets smaller, so $Q=C\Delta V_0$ gets smaller. That charge is pushed back into the battery's positive terminal, which takes in energy. Both the work done by the person and the energy lost by the capacitor go into the battery, so the stored energy goes down."

###### Common mistakes (drawn from Chief Reader commentary)
- Treating the connected capacitor as isolated (or the reverse) — flagged on the 2025 dielectric part and in earlier capacitor questions; decide what is fixed before writing $U$.
- Arguing "$U$ depends only on $C$": the 2023 report notes students claimed energy tracks capacitance without asking whether $Q$ or $\Delta V$ is fixed.
- Sketches that do not match the derived functional dependence (e.g. a straight line for $1/x$); the 2025 report stresses building a sketch from the expression.
- Field arrows of different lengths between the plates, or a nonzero field drawn outside the plates.
- Saying "energy is conserved, so $U$ increases by the work done" without accounting for the battery.

##### u10-wp-08 — Answer key (TBR, 12 pt)

**A.** Points 1 and 2: equal-length arrows pointing **down** (from + top plate to − bottom plate). Point 3: **$\boxed{E=0}$**.

**B.** $U=\tfrac12C\Delta V_0^2$, $C=\varepsilon_0A/x$ $\Rightarrow$ $\boxed{U=\dfrac{\varepsilon_0A\,\Delta V_0^2}{2x}}$.

**C.** Trial 1 (S closed, $\Delta V$ fixed): $U=U_0d_0/x$, decreasing, concave up, $U_0/3$ at $3d_0$.
Trial 2 (S open, $Q$ fixed): $U=Q^2x/2\varepsilon_0A=U_0x/d_0$, straight line up to $3U_0$ at $3d_0$.

> **[Figure]** Correct graphs of U vs x for both trials ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/answer_keys/figures/u10-wp-08_key_C.png))

**D.** i. **Not consistent** (U falls in Trial 1).
ii. $\Delta V$ fixed, $C$ falls, so $Q=C\Delta V_0$ falls; charge flows back into the battery. Work by person ($2U_0/3$ over $d_0\to3d_0$) plus the lost stored energy ($2U_0/3$) goes into the battery ($\Delta Q\,\Delta V_0=\tfrac43U_0$). SymPy-checked.

###### Points table
| Part | Pt | Criterion |
|---|---|---|
| A | A1 | Arrows at 1 and 2 point downward |
| | A2 | Arrows at 1 and 2 about equal length |
| | A3 | $E=0$ at Point 3 |
| B | B1 | Multistep derivation with $U=\tfrac12Q\Delta V$ or $\tfrac12C\Delta V^2$ and $C=\varepsilon_0A/x$ |
| | B2 | $\Delta V$ stays $\Delta V_0$ as $x$ changes |
| | B3 | $U=\varepsilon_0A\Delta V_0^2/2x$ |
| C | C1 | Trial 1 decreasing, concave up from $(d_0,U_0)$ |
| | C2 | Trial 2 straight line increasing from $(d_0,U_0)$ |
| | C3 | Values consistent: about $U_0/3$ and $3U_0$ at $3d_0$ |
| D | D1 | Not consistent with Trial 1 graph |
| | D2 | Charge on plates decreases (returns to battery) |
| | D3 | Work by person and lost stored energy go to the battery |
| | | **Total 12** |

##### u10-wp-09 — Solution and scoring guideline

**Question 4: Qualitative/Quantitative Translation (QQT) — 8 points**

###### Worked solution

**A.** $\boxed{V_2<V_1}$. Before grounding, the shell's inner surface carries $-Q$ and its outer surface $+Q$ (the shell is neutral). Between the sphere and the shell, a Gaussian sphere encloses $+Q$ both before and after grounding, so the field there, and therefore the potential difference between sphere and shell, does not change. What changes is the shell's own potential: before, its outer $+Q$ makes a field outside, so the shell is above zero; after grounding, the outer $+Q$ flows to ground and the shell is at zero. The sphere is a fixed potential difference above the shell, so the sphere's potential drops by the same amount.

**B.** Gaussian sphere of radius $r$, $a<r<2a$: $E(4\pi r^2)=Q/\varepsilon_0$, so $E=\dfrac{Q}{4\pi\varepsilon_0r^2}$.
$$\Delta V=\left|-\int_a^{2a}\vec E\cdot d\vec r\right|=\int_a^{2a}\frac{Q}{4\pi\varepsilon_0r^2}dr=\frac{Q}{4\pi\varepsilon_0}\left(\frac1a-\frac1{2a}\right)=\frac{Q}{8\pi\varepsilon_0a}$$
$$C=\frac{Q}{\Delta V}\quad\Rightarrow\quad\boxed{C=8\pi\varepsilon_0a}$$

**C.** $\boxed{\text{Consistent.}}$ After grounding, the shell is at $V=0$, so the sphere's potential equals $\Delta V$: $V_2=\dfrac QC=\dfrac{Q}{8\pi\varepsilon_0a}$. Before grounding, the shell was at $\dfrac{Q}{4\pi\varepsilon_0(2a)}$ (outer $+Q$ seen from outside), so $V_1=\dfrac{Q}{8\pi\varepsilon_0a}+\dfrac{Q}{8\pi\varepsilon_0a}=\dfrac{Q}{4\pi\varepsilon_0a}$. The student's $V_2$ is half of $V_1$, so $V_2<V_1$, as claimed in Part A.

**Units check.** $\varepsilon_0a$: (F/m)(m) = F ✓.
**Limiting case.** General shell radius $b$: $C=\dfrac{4\pi\varepsilon_0ab}{b-a}$; $b\to\infty$ gives the isolated sphere $4\pi\varepsilon_0a$, and then $V_1=V_2$ because the outer charge is infinitely far away ✓.

###### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For indicating $V_2<V_1$. |
| | A2 | For indicating that the field (or charge enclosed, or potential difference) between the sphere and the shell is unchanged by grounding. |
| | A3 | For indicating that grounding brings the shell's potential to zero (or removes the charge on the shell's outer surface), lowering the potential of the sphere. |
| B | B1 | For a multistep derivation that includes $\oint\vec E\cdot d\vec A=\dfrac{q_{\text{enc}}}{\varepsilon_0}$ or $\Delta V=-\displaystyle\int\vec E\cdot d\vec r$. *Scoring note: vector notation is not required.* |
| | B2 | For an integral of $\dfrac{Q}{4\pi\varepsilon_0r^2}$ with limits $a$ and $2a$. *Scoring note: the order of the limits is not considered.* |
| | B3 | For a correct expression, $C=8\pi\varepsilon_0a$ (or $\dfrac{4\pi\varepsilon_0a(2a)}{2a-a}$). |
| C | C1 | For indicating that the student's value is consistent with Part A. *Scoring note: earned for consistency with an incorrect Part A claim if the comparison in C2 supports it.* |
| | C2 | For a comparison showing $\dfrac QC$ is less than the potential before grounding (e.g. $V_1=\dfrac{Q}{4\pi\varepsilon_0a}$, or $V_1=\dfrac QC+\dfrac{Q}{4\pi\varepsilon_0(2a)}$). |
| | | **Total: 8 points** |

**Example response for A:** "Grounding only changes the outside of the shell. Inside, the charge enclosed between the sphere and shell is still $+Q$, so the field and the potential difference between them stay the same. Before grounding the shell's outer surface had $+Q$, which put the shell above zero; grounding brings the shell to zero, so the sphere, which stays the same amount above the shell, ends up at a lower potential."

###### Common mistakes (drawn from Chief Reader commentary)
- "Grounding removes all the shell's charge" — the inner $-Q$ stays; only the outer $+Q$ leaves (V = 0, not Q = 0).
- Saying "$E=0$ inside a conductor so $V=0$"; the sphere is an equipotential at a nonzero value.
- Justifications in Part A that only restate the claim; readers want the cause (field between unchanged, shell potential drops). Recent CR reports note that justifications often lack the needed physical link.
- Integrals done in one leap with the limits not shown, or $\ln$ appearing from using a cylindrical field (2025 CR).
- $C=\varepsilon_0A/d$ with $A=4\pi a^2$, $d=a$: the parallel-plate trap in spherical form.

##### u10-wp-09 — Answer key (QQT, 8 pt)

**A.** $\boxed{V_2<V_1}$. Enclosed charge between sphere and shell is $+Q$ before and after, so $\Delta V_{\text{sphere-shell}}$ is unchanged. Before: shell (neutral, outer surface +Q) is at $kQ/2a>0$; after: shell at 0. Sphere stays the same amount above the shell, so it drops. (Numerically $V_1=kQ/a$, $V_2=kQ/2a$.)

**B.** $E=Q/4\pi\varepsilon_0r^2$ for $a<r<2a$; $\Delta V=\frac{Q}{4\pi\varepsilon_0}\left(\frac1a-\frac1{2a}\right)=\frac{Q}{8\pi\varepsilon_0a}$; $\boxed{C=8\pi\varepsilon_0a}$.

**C.** $\boxed{\text{Consistent}}$. Shell at 0 after grounding, so $V_2=Q/C=Q/8\pi\varepsilon_0a=kQ/2a$, which is half of $V_1=Q/4\pi\varepsilon_0a$; thus $V_2<V_1$.

###### Points table
| Part | Pt | Criterion |
|---|---|---|
| A | A1 | $V_2<V_1$ |
| | A2 | Field / enclosed charge / $\Delta V$ between sphere and shell unchanged |
| | A3 | Shell goes to zero potential (outer charge leaves), lowering sphere |
| B | B1 | Gauss's law or $\Delta V=-\int E\,dr$ in a multistep derivation |
| | B2 | Integral of $Q/4\pi\varepsilon_0r^2$ with limits $a$, $2a$ |
| | B3 | $C=8\pi\varepsilon_0a$ |
| C | C1 | Consistent with Part A |
| | C2 | Comparison showing $Q/C<V_1$ |
| | | **Total 8** |

##### u10-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

###### Worked solution

**Physics.** A parallel-plate capacitor with the gap completely filled by a dielectric has $C=\dfrac{\kappa\varepsilon_0A}{d}$. With $A$ fixed, $C$ is proportional to $1/d$, with slope $\kappa\varepsilon_0A$.

**A.** *Example procedure:* Measure the side length of a plate with the meterstick and calculate the area $A$. Place $n=1$ sheet between the plates, set the wooden block on the top plate so the plates press flat against the plastic, and measure the total plastic thickness $d$ with the caliper (or measure the plate-sheet-plate sandwich and subtract the two plate thicknesses). Record $C$ from the meter. Repeat with $n=2,3,\dots,6$ sheets, so $d$ is the only quantity that changes.
*Reducing uncertainty:* use many different numbers of sheets (at least five) and fit a line; measure $d$ at several places with the caliper and average; press the stack with the block to squeeze out air gaps between sheets; record the meter reading with the leads connected but the plates far apart and subtract it (or use a graph whose slope is unaffected by it).

**B.** Plot $C$ (vertical) against $1/d$ (horizontal). Draw the best-fit line. Its slope is $\kappa\varepsilon_0A$, so
$$\kappa=\frac{\text{slope}}{\varepsilon_0A}.$$
(Using the slope, not individual points, means a constant extra capacitance from the leads only shifts the intercept.)

**C (i).** Vertical: $C$ (pF). Horizontal: $1/d$ (m$^{-1}$).

**C (ii)–(iii).** Calculated values:

| $1/d$ (m$^{-1}$) | 1000 | 667 | 500 | 333 | 250 |
|---|---|---|---|---|---|
| $C$ (pF) | 386 | 265 | 209 | 147 | 119 |

> **[Figure]** Graph of C (pF) versus 1/d (1/m): five points on a straight line with a positive intercept near 29 pF; best-fit line; two points read off the line marked at (200, 101) and (1000, 385) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-10_graph_solution.png))

**D.** Slope from two points on the line (not data points):
$$\text{slope}=\frac{385\ \text{pF}-101\ \text{pF}}{1000\ \text{m}^{-1}-200\ \text{m}^{-1}}=0.355\ \text{pF·m}=3.55\times10^{-13}\ \text{F·m}$$
$$C=\frac{\varepsilon_0A}{d}+C_{\text{leads}}\ \Rightarrow\ \text{slope}=\varepsilon_0A\ \Rightarrow\ \varepsilon_0=\frac{\text{slope}}{A}=\frac{3.55\times10^{-13}\ \text{F·m}}{(0.200\ \text{m})^2}$$
$$\boxed{\varepsilon_0\approx8.9\times10^{-12}\ \text{F/m}}$$
(Least-squares fit: slope $3.56\times10^{-13}$ F·m, $\varepsilon_0=8.90\times10^{-12}$ F/m, intercept $29$ pF, which is the lead capacitance. The accepted value is $8.85\times10^{-12}$ F/m.)

**Units check.** F·m / m² = F/m ✓ (and F/m = C²/(N·m²)).
**Sanity / limiting case.** As $1/d\to0$ (plates far apart), the plate capacitance vanishes and only the leads remain: the intercept, about 29 pF, is positive and small, as expected ✓. A student who computes $\varepsilon_0=Cd/A$ from a single row gets values too high by 9–34%, largest at large $d$, because of the leads; the slope method removes this.

###### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For a procedure in which the capacitance is measured with the meter for several different plastic thicknesses (numbers of sheets), and the thickness and the plate area are determined. *Note: saying an instrument "calculates" a quantity does not earn this point.* |
| | A2 | For a sensible step that lowers uncertainty, for example: many different thicknesses; averaging several caliper readings; pressing the stack to remove air gaps; repeating and averaging readings. |
| B | B1 | For indicating quantities that can be graphed to determine $\kappa$, consistent with Part A, such as $C$ as a function of $1/d$. *Note: swapped axes or other equivalent graphs (e.g. $1/C$ vs $d$, ignoring lead capacitance) are accepted, and this point does not depend on Part A.* |
| | B2 | For a correct analysis of the graph, e.g. $\kappa=\dfrac{\text{slope}}{\varepsilon_0A}$. |
| C | C1 | For naming quantities whose graph is linear and gives $\varepsilon_0$, e.g. $C$ vs $1/d$. *Note: swapped axes or other equivalent graphs are accepted.* |
| | C2 | For labelled axes with units and an equal-increment scale. |
| | C3 | For correctly plotting the data points consistent with C(i), the table, or the axes in C(ii). |
| | C4 | For drawing a straight line that approximates the trend of the plotted data. |
| D | D1 | For correctly relating the slope of the best-fit line to $\varepsilon_0$ (e.g. $\text{slope}=\varepsilon_0A$). |
| | D2 | For a value of $\varepsilon_0$ between $8.3\times10^{-12}$ F/m and $9.4\times10^{-12}$ F/m. |
| | | **Total: 10 points** |

###### Typical errors (items tagged CR are from Chief Reader notes in the Chief Reader reports)
- "Use the caliper to calculate the thickness": instruments measure, students calculate (CR 2025 Q3 A).
- Changing the plate area and the thickness in the same series.
- Plotting $C$ vs $d$ and drawing a straight line through a curve; linearize first.
- Forcing the line through the origin: here the leads add a constant, so the line should not pass through zero. Use the slope.
- Axis labels without units, or a scale built from the data values instead of equal increments (CR 2025 Q3 C).
- Using data points for the slope, or forgetting to convert pF to F and mm$^{-1}$ to m$^{-1}$ (or using $A=0.200$ instead of $0.0400$ m²).

##### u10-wp-10 — Answer key (LAB, 10 pt)

Model: $C=\varepsilon_0A/d+C_{\text{leads}}$, $A=0.0400\ \text{m}^2$.

**A (Exp 1).** Measure plate side (meterstick) and compute $A$; stack $n=1,\dots,6$ sheets, press with block; measure total thickness $d$ with caliper (several places, average); read $C$ each time. Reduce uncertainty: many thicknesses, repeat/average, remove air gaps, zero or subtract lead capacitance.

**B.** Graph $C$ vs $1/d$; slope $=\kappa\varepsilon_0A$, so $\kappa=\text{slope}/(\varepsilon_0A)$.

**C (i).** Vertical: $C$ (pF); horizontal: $1/d$ (m$^{-1}$).

| $1/d$ (m$^{-1}$) | 1000 | 667 | 500 | 333 | 250 |
|---|---|---|---|---|---|
| $C$ (pF) | 386 | 265 | 209 | 147 | 119 |

> **[Figure]** Correct C vs 1/d graph with best-fit line ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/answer_keys/figures/u10-wp-10_key_C.png))

**D.** Slope (least squares) $=3.56\times10^{-13}$ F$\cdot$m (intercept 29 pF = leads). $\boxed{\varepsilon_0=\text{slope}/A\approx8.9\times10^{-12}\ \text{F/m}}$ (8.90).

###### Points table
| Part | Pt | Criterion |
|---|---|---|
| A | A1 | Measure $C$ for several thicknesses; determine thickness and area |
| | A2 | Reasonable uncertainty-reduction method |
| B | B1 | Quantities graphed consistent with A (e.g. $C$ vs $1/d$) |
| | B2 | Correct analysis, $\kappa=\text{slope}/\varepsilon_0A$ |
| C | C1 | Quantities for $\varepsilon_0$ (e.g. $C$ vs $1/d$) |
| | C2 | Axes labelled with units, linear scale |
| | C3 | Points plotted correctly |
| | C4 | Straight line approximating trend |
| D | D1 | Slope related to $\varepsilon_0$ (slope $=\varepsilon_0A$) |
| | D2 | $\varepsilon_0$ in $8.3$ to $9.4\times10^{-12}$ F/m |
| | | **Total 10** |

#### Unit 11 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

##### u11-wp-01 — Solution

**Setup.** Charge cannot pile up at the joint in steady state, so the same current flows in both sections. What changes is how that current is spread over the cross-section: $J=I/A$, $v_d=J/(ne)$, $E=\rho J$, and each section is a uniform resistor $R=\rho L/A$.

Areas: $A_1=\pi(1.0\times10^{-3})^2=3.14\times10^{-6}\ \text{m}^2$, $A_2=\pi(0.50\times10^{-3})^2=7.85\times10^{-7}\ \text{m}^2=A_1/4$.

###### (a)
**(i)** $\boxed{I_2=I_1=3.0\ \text{A}}$. Charge is conserved and in steady state none collects at $M$, so the charge per second leaving Section 1 must enter Section 2 (junction rule with one wire in, one wire out).

**(ii)**
$$J_1=\frac{I}{A_1}=\frac{3.0}{3.14\times10^{-6}}\ \Rightarrow\ \boxed{J_1=9.5\times10^{5}\ \text{A/m}^2},\qquad J_2=\frac{I}{A_2}\ \Rightarrow\ \boxed{J_2=3.8\times10^{6}\ \text{A/m}^2}$$
$\vec J$ points along the conventional current, from $P$ toward $Q$; the electrons (negative carriers) drift the other way, from $Q$ toward $P$.

###### (b)
$$v_d=\frac{J}{ne}:\qquad v_{d1}=\frac{9.55\times10^5}{(8.5\times10^{28})(1.60\times10^{-19})}\ \Rightarrow\ \boxed{v_{d1}=7.0\times10^{-5}\ \text{m/s}},\qquad \boxed{v_{d2}=2.8\times10^{-4}\ \text{m/s}}$$
The thinner section has 4 times the drift speed (same carriers per second through 1/4 the area).

###### (c)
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

##### u11-wp-01 — Answer key

**(a)(i)** $\boxed{I_2 = I_1 = 3.0\ \text{A}}$ — steady state, charge conservation: nothing accumulates at M.
**(a)(ii)** $J=I/A$, $A_1=\pi(1.0\ \text{mm})^2=3.14\times10^{-6}$ m², $A_2=7.85\times10^{-7}$ m²
$\boxed{J_1=9.5\times10^{5}\ \text{A/m}^2}$, $\boxed{J_2=3.8\times10^{6}\ \text{A/m}^2}$. $\vec J$ points P→Q (conventional current); electrons drift Q→P.

**(b)** $v_d=J/(ne)$, $ne=1.36\times10^{10}$ C/m³: $\boxed{v_{d1}=7.0\times10^{-5}\ \text{m/s}}$, $\boxed{v_{d2}=2.8\times10^{-4}\ \text{m/s}}$

**(c)(i)** $E=\rho J$: $\boxed{E_1=0.016\ \text{V/m}}$, $\boxed{E_2=0.065\ \text{V/m}}$
**(c)(ii)** $V_P-V_Q=E_1L+E_2L=\boxed{0.16\ \text{V}}$ (0.0325 V + 0.130 V; $R_1=0.0108\ \Omega$, $R_2=0.0433\ \Omega$)
**(c)(iii)** $P=I^2R$: $\boxed{P_1=0.097\ \text{W}}$, $\boxed{P_2=0.39\ \text{W}}$. Section 2 (thin) warms more per meter (4×: $0.195$ vs $0.049$ W/m).

##### u11-wp-02 — Solution

**Setup.** C and D are in series (same current, nothing branches off between them): $12\ \Omega$. That branch is in parallel with B (both connect the same two nodes). The parallel group is in series with A. Brightness follows power.

###### (a)
$$R_{\parallel}=\left(\frac{1}{6.0}+\frac{1}{12}\right)^{-1}=4.0\ \Omega,\qquad \boxed{R_{eq}=6.0+4.0=10\ \Omega},\qquad \boxed{I=\frac{12\ \text{V}}{10\ \Omega}=1.2\ \text{A}}$$

###### (b)
All 1.2 A passes through A: $\Delta V_A=(1.2)(6.0)=7.2$ V. The parallel group gets $\Delta V_\parallel=(1.2)(4.0)=4.8$ V. Then $I_B=4.8/6.0=0.80$ A and $I_C=I_D=4.8/12=0.40$ A (check: $0.80+0.40=1.2$ A ✓).
$$P=I^2R:\quad \boxed{P_A=8.64\ \text{W},\quad P_B=3.84\ \text{W},\quad P_C=P_D=0.96\ \text{W}}$$
$$\boxed{A>B>C=D}$$

###### (c)
**(i)** **A becomes dimmer; B becomes brighter.** Removing D opens the C–D branch, so there is one fewer path between the two nodes and the resistance of that part of the circuit rises (from $4\ \Omega$ to B's $6\ \Omega$). The total resistance rises, so the battery current, which all goes through A, falls: A is dimmer. With a smaller current, A takes a smaller share of the fixed 12 V, so the potential difference across B (12 V minus A's) increases: B is brighter. (C goes out.)

**(ii)** A and B are now in series: $I=12/12=1.0$ A, $\boxed{P_A=P_B=6.0\ \text{W}}$. A: 8.64 W → 6.0 W (dimmer) ✓. B: 3.84 W → 6.0 W (brighter) ✓.

**Units check.** $\text{A}^2\cdot\Omega=\text{A}\cdot\text{V}=\text{W}$ ✓. Energy check: total power $P=I\mathcal E=(1.2)(12)=14.4$ W $=8.64+3.84+0.96+0.96$ ✓.
**Limiting case.** If C–D had zero resistance, B would be shorted and A would get all 12 V; if C–D had infinite resistance (as in part c), B and A share 12 V equally. The original 4.8 V across B lies between 0 and 6 V. ✓

> **Points a reader would look for**
> - Correct identification of series (C, D) and parallel (B with C–D) groups.
> - Current through A equals battery current; voltage, not current, is shared equally across parallel branches.
> - Ranking with the tie C = D stated.
> - Part (c) justification chains: fewer paths → larger $R_{eq}$ → smaller battery current → A dimmer → larger $\Delta V_B$ → B brighter. "The current that went to D now goes to B" alone is incomplete.

##### u11-wp-02 — Answer key

Topology (from figure): A in series with the parallel combination of B and (C+D).

**(a)** $R_{CD}=12\ \Omega$; $R_\parallel=(1/6+1/12)^{-1}=4.0\ \Omega$; $\boxed{R_{eq}=10\ \Omega}$, $\boxed{I=1.2\ \text{A}}$

**(b)** $V_A=7.2$ V, $V_\parallel=4.8$ V; $I_B=0.80$ A, $I_C=I_D=0.40$ A
$\boxed{P_A=8.64\ \text{W},\ P_B=3.84\ \text{W},\ P_C=P_D=0.96\ \text{W}}$ — ranking $\boxed{A>B>C=D}$ (sum 14.4 W = $I\mathcal E$).

**(c)(i)** Removing D opens the C–D branch → parallel group resistance rises → $R_{eq}$ up → battery current (all through A) down → $\boxed{\text{A dimmer}}$; A drops less voltage, so $V_B$ rises → $\boxed{\text{B brighter}}$.
**(c)(ii)** Now A, B in series: $I=12/12=1.0$ A, $\boxed{P_A=P_B=6.0\ \text{W}}$ (A: 8.64→6.0, B: 3.84→6.0).

##### u11-wp-03 — Solution

**Setup.** This network is not a series–parallel combination ($R_5$ joins the middles of two paths), so equivalent-resistance shortcuts fail and Kirchhoff's rules are needed. Take $V_b=0$, so $V_a=12$ V.

###### (a)
$\boxed{\text{From c to d.}}$ With $R_5$ removed, each side is a simple voltage divider. Path a–c–b: the 12 V drop is shared $2:4$, so $R_1$ takes 4 V and $V_c=8$ V. Path a–d–b: shared $4:2$, so $R_3$ takes 8 V and $V_d=4$ V. Point c is at a higher potential than d, so when $R_5$ is connected, current flows from c to d (it will narrow the difference, but cannot reverse it).

###### (b)
Unknowns: $I_1$ (a→c), $I_3$ (a→d), $I_5$ (c→d). Junction rule gives the rest: $I_2=I_1-I_5$ (c→b), $I_4=I_3+I_5$ (d→b).

Loop a–c–b–battery: $\ 12-2I_1-4(I_1-I_5)=0$
Loop a–d–b–battery: $\ 12-4I_3-2(I_3+I_5)=0$
Loop a–c–d–a: $\ -2I_1-4I_5+4I_3=0$

Solving (or, equivalently, node equations for $V_c$ and $V_d$):
$$V_c=7.2\ \text{V},\qquad V_d=4.8\ \text{V}$$
$$\boxed{I_1=2.4\ \text{A},\quad I_2=1.8\ \text{A},\quad I_3=1.8\ \text{A},\quad I_4=2.4\ \text{A},\quad I_5=0.60\ \text{A (c→d)}}$$
Check junction c: $2.4=1.8+0.6$ ✓; junction d: $1.8+0.6=2.4$ ✓; loop a–c–d–b: $12-2(2.4)-4(0.6)-2(2.4)=0$ ✓.

###### (c)
Battery current $I=I_1+I_3=4.2$ A.
$$\boxed{R_{eq}=\frac{12\ \text{V}}{4.2\ \text{A}}=2.86\ \Omega\ \left(=\tfrac{20}{7}\ \Omega\right)},\qquad \boxed{P=I\mathcal E=50.4\ \text{W}}$$
Check: $\sum I^2R=2(2.4^2)(2)+2(1.8^2)(4)+(0.6^2)(4)=23.04+25.92+1.44=50.4$ W ✓.

###### (d)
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

##### u11-wp-03 — Answer key

**(a)** Without $R_5$: $V_c=8$ V (2:4 divider), $V_d=4$ V (4:2 divider). $V_c>V_d$ → $\boxed{\text{current in }R_5\text{ is from c to d}}$.

**(b)** Unknowns $I_1$ (a→c), $I_2$ (c→b), $I_3$ (a→d), $I_4$ (d→b), $I_5$ (c→d).
Junctions: $I_1=I_2+I_5$ (c); $I_3+I_5=I_4$ (d).
Loops: $2I_1+4I_5-4I_3=0$ (a-c-d-a); $4I_2-2I_4-4I_5=0$ (c-b-d-c); $12-2I_1-4I_2=0$ (battery–R1–R2).
Solution: $V_c=7.2$ V, $V_d=4.8$ V
$\boxed{I_1=2.4\ \text{A},\ I_2=1.8\ \text{A},\ I_3=1.8\ \text{A},\ I_4=2.4\ \text{A},\ I_5=0.60\ \text{A (c→d)}}$

**(c)** $I_{bat}=I_1+I_3=4.2$ A: $\boxed{R_{eq}=20/7=2.86\ \Omega}$, $\boxed{P=50.4\ \text{W}}$ (= $\sum I^2R$).

**(d)** Balance: $R_1/R_2=R_3/R_4$ → $2/4=4/R_4$ → $\boxed{R_4=8.0\ \Omega}$ (then $V_c=V_d=8$ V).

##### u11-wp-04 — Solution

**Setup.** A real battery = ideal emf in series with $r$. With an ideal ammeter, the voltmeter across $R$ reads the terminal voltage $\Delta V_T=\mathcal E-Ir$, and $I=\Delta V/R$.

###### (a)
Currents: $I_1=8.0/4.0=2.0$ A, $I_2=6.0/1.5=4.0$ A.
$$\mathcal E-2.0r=8.0,\qquad \mathcal E-4.0r=6.0\ \Rightarrow\ \boxed{r=1.0\ \Omega,\quad \mathcal E=10\ \text{V}}$$
More current means a larger drop across $r$ and a lower terminal voltage, as the data show.

###### (b)
$I=2.0$ A: $\boxed{P_R=I^2R=16\ \text{W}}$, $\boxed{P_r=I^2r=4.0\ \text{W}}$, battery output $I\mathcal E=20$ W, $\boxed{\text{fraction}=16/20=80\%}$.

###### (c)
$$I=\frac{\mathcal E}{R+r}\quad\Rightarrow\quad \boxed{P_R=I^2R=\frac{\mathcal E^2R}{(R+r)^2}}$$
$$\frac{dP_R}{dR}=\mathcal E^2\,\frac{(R+r)^2-2R(R+r)}{(R+r)^4}=\mathcal E^2\frac{r-R}{(R+r)^3}=0\ \Rightarrow\ \boxed{R=r=1.0\ \Omega}$$
$$\boxed{P_{max}=\frac{\mathcal E^2}{4r}=\frac{(10)^2}{4(1.0)}=25\ \text{W}}$$
(At maximum power only half the battery's output reaches the load: maximum power is not maximum efficiency.)

###### (d)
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

##### u11-wp-04 — Answer key

**(a)** $I_1=8.0/4.0=2.0$ A, $I_2=6.0/1.5=4.0$ A; $\mathcal E-2r=8$, $\mathcal E-4r=6$ → $\boxed{r=1.0\ \Omega}$, $\boxed{\mathcal E=10\ \text{V}}$.

**(b)** $I=2.0$ A: $\boxed{P_R=16\ \text{W}}$, $\boxed{P_r=4.0\ \text{W}}$, output $I\mathcal E=20$ W; $\boxed{\text{fraction}=80\%}$.

**(c)** $\boxed{P_R=\dfrac{\mathcal E^2R}{(R+r)^2}}$; $dP/dR\propto(r-R)=0$ → $\boxed{R=r=1.0\ \Omega}$, $\boxed{P_{max}=\mathcal E^2/4r=25\ \text{W}}$ (50% efficiency there).

**(d)** $I=10/(4.0+1.0+0.20)=\boxed{1.92\ \text{A}}$ (ammeter); voltmeter (across R only): $\boxed{7.7\ \text{V}}$. The ammeter's resistance adds to the loop, lowering the current from the 2.0 A that flowed without it.

##### u11-wp-05 — Solution

**Setup.** Take clockwise current $I=dq/dt>0$ while the capacitor charges. Going around the loop: gain $\mathcal E$ across the battery, drop $IR$ across the resistor, drop $q/C$ across the capacitor. $\tau=RC=(20\times10^3)(50\times10^{-6})=1.0$ s.

###### (a)
At $t=0$, $q=0$, so the capacitor has no potential difference and acts like a wire: $\boxed{I_0=\mathcal E/R=9.0/20\,000=4.5\times10^{-4}\ \text{A}=0.45\ \text{mA}}$.
After a long time $I\to0$, so the capacitor has the full emf: $\boxed{Q_f=C\mathcal E=450\ \mu\text{C}}$.

###### (b)
$$\mathcal E-R\frac{dq}{dt}-\frac{q}{C}=0\quad\Rightarrow\quad \frac{dq}{C\mathcal E-q}=\frac{dt}{RC}$$
$$\int_0^{q}\frac{dq'}{C\mathcal E-q'}=\int_0^{t}\frac{dt'}{RC}\ \Rightarrow\ -\ln\frac{C\mathcal E-q}{C\mathcal E}=\frac{t}{RC}\ \Rightarrow\ \boxed{q(t)=C\mathcal E\left(1-e^{-t/RC}\right)}$$
Then $I=dq/dt=(\mathcal E/R)e^{-t/RC}$, consistent with (a).

###### (c)
$\Delta V_C=q/C=\mathcal E(1-e^{-t/\tau})=6.0$ V $\Rightarrow e^{-t/\tau}=1/3$:
$$\boxed{t=\tau\ln3=1.1\ \text{s}}$$

###### (d)
(i) The battery moves charge $Q_f$ through potential difference $\mathcal E$: $\boxed{W=Q_f\mathcal E=C\mathcal E^2=4.05\times10^{-3}\ \text{J}}$.
(ii) $\boxed{U=\tfrac12C\mathcal E^2=2.0\times10^{-3}\ \text{J}}$.
(iii) Energy conservation: $\boxed{E_R=W-U=\tfrac12C\mathcal E^2=2.0\times10^{-3}\ \text{J}}$. (Check by integration: $\int_0^\infty I^2R\,dt=\tfrac12C\mathcal E^2$ ✓.) Half the battery's work is always lost in the resistor, whatever $R$ is.

###### (e)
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

##### u11-wp-05 — Answer key

$\tau=RC=(20\ \text{k}\Omega)(50\ \mu\text{F})=1.0$ s

**(a)** $t=0$: capacitor acts like a wire: $\boxed{I_0=\mathcal E/R=0.45\ \text{mA}}$. $t\to\infty$: $\boxed{Q=C\mathcal E=450\ \mu\text{C}}$.

**(b)** Loop: $\mathcal E-IR-q/C=0$, $I=dq/dt$ → $\boxed{\mathcal E-R\,\dfrac{dq}{dt}-\dfrac qC=0}$. Separate variables: $\int_0^q\frac{dq'}{C\mathcal E-q'}=\int_0^t\frac{dt'}{RC}$ → $\boxed{q(t)=C\mathcal E\,(1-e^{-t/RC})}$.

**(c)** $\mathcal E(1-e^{-t/\tau})=6.0$ → $e^{-t/\tau}=1/3$ → $\boxed{t=\tau\ln3=1.1\ \text{s}}$.

**(d)** (i) $W_{bat}=Q\mathcal E=C\mathcal E^2=\boxed{4.05\times10^{-3}\ \text{J}}$; (ii) $U=\tfrac12C\mathcal E^2=\boxed{2.03\times10^{-3}\ \text{J}}$; (iii) $W-U=\boxed{2.03\times10^{-3}\ \text{J}}$ (= $\int I^2R\,dt$).

**(e)** $\tau'=(40\ \text{k}\Omega)(50\ \mu\text{F})=2.0$ s; $U=U_0e^{-2t/\tau'}=0.1U_0$ → $\boxed{t=\tfrac{\tau'}{2}\ln10=2.3\ \text{s}}$.

##### u11-wp-06 — Solution

**Setup.** When the cross-section or the resistivity changes along the current's path, cut the resistor into thin pieces that the current crosses one after another. Each piece has $dR=\rho\,d\ell/A$, with $d\ell$ along the current and $A$ perpendicular to it. The pieces are in series (the same current crosses each), so $R=\int dR$.

###### (a)
A slice at $x$ of thickness $dx$ has radius $r(x)=a+\dfrac{(b-a)x}{L}$, so $dR=\dfrac{\rho\,dx}{\pi r(x)^2}$.
$$R=\int_0^L\frac{\rho\,dx}{\pi\left[a+(b-a)x/L\right]^2}=\frac{\rho L}{\pi(b-a)}\left[\frac{1}{a}-\frac{1}{b}\right]\ \Rightarrow\ \boxed{R=\frac{\rho L}{\pi ab}}$$
(substitute $u=r(x)$, $dx=\frac{L}{b-a}du$.) **Cylinder check:** $b=a$ gives $R=\rho L/(\pi a^2)=\rho L/A$ ✓. (The answer is finite as $b\to a$, even though the intermediate form has $b-a$ in a denominator.)

###### (b)
$$R=\frac{(1.5\times10^{-3})(0.040)}{\pi(1.0\times10^{-3})(2.0\times10^{-3})}=9.5\ \Omega$$
(i) $\boxed{I=\dfrac{6.0}{9.55}=0.63\ \text{A}},\quad \boxed{P=I\Delta V=3.8\ \text{W}}$.
(ii) $E=\rho J=\rho I/(\pi r^2)$:
$$\boxed{E_{\text{narrow}}=\frac{(1.5\times10^{-3})(0.628)}{\pi(1.0\times10^{-3})^2}=3.0\times10^{2}\ \text{V/m}},\qquad \boxed{E_{\text{wide}}=75\ \text{V/m}}$$
(iii) $\dfrac{dP}{dx}=I^2\dfrac{dR}{dx}=\dfrac{I^2\rho}{\pi r^2}$: same current everywhere, so it is greatest where the radius is smallest, **at the narrow end**. Ratio $\boxed{(b/a)^2=4}$. The narrow end runs hottest.

###### (c)
A thin shell between $r$ and $r+dr$: current crosses thickness $dr$ through area $A=2\pi rL$.
$$R=\int_a^b\frac{\rho(r)\,dr}{2\pi rL}=\int_a^b\frac{\rho_0 r/a}{2\pi rL}\,dr\ \Rightarrow\ \boxed{R=\frac{\rho_0(b-a)}{2\pi aL}}$$
**Check:** a thin shell $b=a+t$ ($t\ll a$) has $\rho\approx\rho_0$, $A\approx2\pi aL$, and gives $R=\rho_0t/(2\pi aL)=\rho t/A$ ✓.

###### (d)
The same total current $I$ crosses every cylindrical surface, so $J(r)=\dfrac{I}{2\pi rL}$ (outward). Then
$$E(r)=\rho(r)J(r)=\frac{\rho_0r}{a}\cdot\frac{I}{2\pi rL}=\boxed{\frac{\rho_0I}{2\pi aL}\ \text{(independent of }r)}$$
The growth of $\rho$ exactly cancels the spreading of $J$. With a uniform radial field, $V$ drops linearly with $r$: $V(r)=E\,(b-r)$, a straight line from $V(a)=\Delta V$ at $r=a$ down to $0$ at $r=b$.

> **[Figure]** V(r) for the shell: a straight line falling from Delta V at r = a to 0 at r = b, with constant slope -E ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-11/figures/u11-wp-06_V-vs-r_solution.png))

###### (e)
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

##### u11-wp-06 — Answer key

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

##### u11-wp-07 — Solution

**Setup.** $R_2$ and the capacitor network sit between the same two nodes, so they always have the same potential difference $\Delta V_C$. Rules: an uncharged capacitor acts as a wire at $t=0$; a capacitor in steady state carries no current.

###### (a)
$C_2$ and $C_3$ in series: $\left(\frac13+\frac16\right)^{-1}=2.0\ \mu$F. In parallel with $C_1$:
$$\boxed{C_{eq}=4.0+2.0=6.0\ \mu\text{F}}$$

###### (b)
**(i)** At $t=0$ the uncharged capacitors have $\Delta V=0$ and act as wires, which short out $R_2$:
$$\boxed{I_{R_1}=\frac{\mathcal E}{R_1}=\frac{12}{2000}=6.0\ \text{mA}},\qquad \boxed{I_{R_2}=0}$$
**(ii)** In steady state no current enters the capacitors, so $R_1$ and $R_2$ are in series: $\boxed{I_{R_1}=\dfrac{12}{6000}=2.0\ \text{mA}}$.
**(iii)** $\Delta V_C=I R_2=(2.0\ \text{mA})(4.0\ \text{kΩ})=8.0$ V.
$$\boxed{Q_1=C_1(8.0)=32\ \mu\text{C}},\qquad \boxed{Q_2=Q_3=(2.0\ \mu\text{F})(8.0)=16\ \mu\text{C}}$$
(series capacitors carry equal charge), $\boxed{\Delta V_2=16/3.0=5.3\ \text{V},\ \ \Delta V_3=16/6.0=2.7\ \text{V}}$ (sum 8.0 V ✓; the *smaller* series capacitor takes the larger share).

###### (c)
Let $I_1$ be the current in $R_1$, $I_2$ in $R_2$, and $dq/dt$ into the network.
- Junction: $I_1=I_2+\dfrac{dq}{dt}$.
- Loop through $R_2$ and the network: $I_2R_2=\dfrac{q}{C_{eq}}$.
- Outer loop through battery, $R_1$, network: $\mathcal E-I_1R_1-\dfrac{q}{C_{eq}}=0$.

Eliminating $I_1$ and $I_2$:
$$\mathcal E=R_1\frac{dq}{dt}+q\,\frac{R_1+R_2}{R_2C_{eq}}\quad\Longrightarrow\quad \frac{dq}{dt}=\frac{1}{\tau}\left(q_f-q\right),\ \ \tau=\frac{R_1R_2}{R_1+R_2}C_{eq},\ \ q_f=\frac{R_2}{R_1+R_2}C_{eq}\mathcal E$$
Separating and integrating from $q=0$ at $t=0$:
$$\boxed{q(t)=\frac{R_2C_{eq}\mathcal E}{R_1+R_2}\left(1-e^{-t/\tau}\right)},\qquad \boxed{\tau=\frac{(2.0\ \text{kΩ})(4.0\ \text{kΩ})}{6.0\ \text{kΩ}}(6.0\ \mu\text{F})=8.0\ \text{ms}}$$
$q_f=48\ \mu$C $=32+16$ ✓. Interpretation: seen from the capacitor, the battery and the two resistors look like a source of $\frac{R_2}{R_1+R_2}\mathcal E$ behind $R_1\parallel R_2$.

###### (d)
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

##### u11-wp-07 — Answer key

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

##### u11-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

###### Worked solution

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

###### Scoring guideline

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

###### Common mistakes (drawn from Chief Reader commentary)
- Writing the memorized charging solution without the loop rule. The 2022 report (Set 1, Q2) found most students did not start from the loop rule and Ohm's law; the 2023 reports (Q3) found many wrote the generic RC solution instead of a differential equation.
- Assuming the battery's work equals the stored energy, or integrating power the long way. The 2023 reports (Q3 e) pointed to "energy dissipated = change in stored energy" as the efficient route.
- Sketches not consistent with the earlier parts; the 2025 report asked for sketches built from derived expressions.

###### Typical errors
- Saying the voltmeter always reads $\mathcal E$ because it is "across the battery": it reads the *terminal* voltage, which depends on the current.
- Time constant $RC$ instead of $(R+r)C$: every resistance in the charging loop counts.
- Sketches that start at zero or at $\mathcal E$, or that overshoot $\mathcal E$.

##### u11-wp-08 — Answer key (MR, 10 points)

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

##### u11-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

###### Worked solution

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

###### Scoring guideline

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

###### Common mistakes (drawn from Chief Reader commentary)
- Bars at $t_1$ drawn at half height (treating $P$ like $q$). The 2025 Chief Reader report (Q2, bar chart of emf) stressed reading functional dependence such as $P\propto\mathcal E^2$ before drawing bars; here $P\propto q^2$.
- Typical error: writing $I=+dq/dt$ and getting a growing exponential.
- Sketches not built from the derived expression (2025 report, Q2 C): the curve must follow $e^{-2t/RC}$ from Part B.

###### Typical errors
- Assuming the charge falls linearly, which puts $q=0$ at $2t_1$ and a "0" bar in that column.
- Sketching $P$ with time constant $RC$ (like $q$) instead of $RC/2$, inconsistent with Part A.
- In D, claiming a larger resistance "dissipates more energy because $P=I^2R$" without noticing that $I$ is smaller, or ignoring that the energy available is fixed by the capacitor.

##### u11-wp-09 — Answer key (TBR, 12 points)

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

##### u11-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

###### Worked solution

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

###### Scoring guideline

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

###### Common mistakes (drawn from Chief Reader commentary)
- Drawing a circuit that charges but cannot discharge (everything in one loop). The 2022 report (Set 1, Q2) found fewer than half drew a circuit that could do both; the 2022 Set 2 report (Q2) found the same.
- Voltmeter in series instead of across the capacitor (2022 Set 1, Q2; 2025 Q3).
- Substituting single data points instead of using the slope of the best-fit line, and not linking the slope to $RC$ (2022 Set 1, Q2). The 2024 Set 1 report (RL lab, Q2) also noted students using "the slope of the exponential" instead of linearizing.
- Saying an instrument "calculates" a quantity, or changing two variables in the same series (2025 Q3).
- Axis labels without units (2025 Q3).

###### Typical errors
- Plotting $\Delta V_C$ against $t$ and drawing a straight line through a curve.
- Forgetting to convert kΩ to Ω, or reporting a negative capacitance from the negative slope.
- Taking the logarithm of a quantity with units without dividing by 1 V (accepted, but write the label carefully).

##### u11-wp-10 — Answer key (LAB, 10 points)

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

#### Unit 12 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

##### u12-wp-01 — Solution

**Setup.** In a uniform field, with $\vec v\perp\vec B$, the magnetic force $\vec F=q\vec v\times\vec B$ is always perpendicular to the velocity. It changes the direction of motion but never the speed, so it acts as a centripetal force of constant size $|q|vB$. Axes: $+x$ right, $+y$ up, $+z$ out of the page, so $\vec B=-B\hat z$.

###### (a)
$$\vec F=q\vec v\times\vec B=q\,vB\,(\hat x\times(-\hat z))=+q\,vB\,\hat y$$
$\boxed{\text{Force toward }+y\text{ (up the page) at }O}$. Right-hand rule: fingers along $\vec v$ ($+x$), curl into $\vec B$ (into page), thumb points up; $q>0$, so no flip.

The force has constant magnitude $qvB$ and is always perpendicular to $\vec v$, so the speed stays constant and the force always points toward one fixed centre: the path is **a circular arc, curving counterclockwise (upward)**. The particle entered moving perpendicular to the edge, so it completes **a semicircle** and comes back out through the edge.

###### (b)
**(i)** Newton's second law with the magnetic force as the centripetal force:
$$qvB=\frac{mv^2}{r}\ \Rightarrow\ r=\frac{mv}{qB}=\frac{(6.64\times10^{-27})(1.5\times10^6)}{(3.20\times10^{-19})(0.40)}\ \Rightarrow\ \boxed{r=7.8\times10^{-2}\ \text{m}=7.8\ \text{cm}}$$
**(ii)** Half a revolution: $t=\dfrac{\pi r}{v}=\dfrac{\pi m}{qB}=\dfrac{\pi(6.64\times10^{-27})}{(3.20\times10^{-19})(0.40)}\ \Rightarrow\ \boxed{t=1.6\times10^{-7}\ \text{s}}$
**(iii)** It leaves one diameter above $O$: $\boxed{2r=0.16\ \text{m}=16\ \text{cm, directly above }O}$, moving in the **$-x$-direction** (straight back out), with the same speed $1.5\times10^6$ m/s.

###### (c)
**(i)** $\boxed{\text{Equal.}}$ The magnetic force is perpendicular to the velocity at every instant, so it does no work ($\vec F\cdot\vec v=0$). With no other forces, the work–energy theorem gives $\Delta K=0$.

**(ii)** The charge is negative, so the force at $O$ is reversed: **toward $-y$, the electron curves downward (clockwise)**.
$$r_e=\frac{m_ev}{eB}=\frac{(9.11\times10^{-31})(1.5\times10^6)}{(1.60\times10^{-19})(0.40)}\ \Rightarrow\ \boxed{r_e=2.1\times10^{-5}\ \text{m}}$$
about 3600 times smaller than the alpha's circle (much smaller $m/|q|$).

**Units check.** $\dfrac{\text{kg}\cdot\text{m/s}}{\text{C}\cdot\text{T}}=\dfrac{\text{kg}\cdot\text{m/s}}{\text{C}\cdot\text{N}/(\text{A}\cdot\text{m})}=\dfrac{\text{kg}\cdot\text{m}^2}{\text{N}\cdot\text{s}^2}=\text{m}$ ✓; $\dfrac{\text{kg}}{\text{C}\cdot\text{T}}=\text{s}$ ✓.
**Limiting cases.** $B\to0$: $r\to\infty$, a straight line ✓. Doubling $v$ doubles $r$ but leaves $t=\pi m/qB$ unchanged: the period does not depend on speed ✓.

> **Points a reader would look for**
> - Force direction from $\vec v\times\vec B$ with the sign of $q$ (and the flip for the electron).
> - "Circular" or "semicircular", not just "curved" (CR 2019 Set 2 Q3).
> - $qvB=mv^2/r$ set up explicitly, then numbers with units.
> - No work by the magnetic force, so constant speed and kinetic energy.

##### u12-wp-01 — Answer key

**(a)** $\vec F=q\vec v\times\vec B$ with $\vec v=+\hat x$, $\vec B=-\hat z$: $\hat x\times(-\hat z)=+\hat y$, $q>0$.
$\boxed{\textbf{Force up the page (+y) at O}}$. Magnitude constant, always $\perp\vec v$, so the path is $\boxed{\textbf{a circular arc (counterclockwise), completing a semicircle}}$ and exiting back through the edge.

**(b)** $qvB=mv^2/r$
(i) $\boxed{r=\dfrac{mv}{qB}=\mathbf{7.8\times10^{-2}\ m}}$
(ii) half period: $\boxed{t=\dfrac{\pi m}{qB}=\mathbf{1.6\times10^{-7}\ s}}$
(iii) $\boxed{2r=\mathbf{0.16\ m}\text{ above }O,\ \text{velocity in the }\mathbf{-x}\text{ direction},\ 1.5\times10^6\ \text{m/s}}$

**(c)** (i) $\boxed{\textbf{Equal}}$: $\vec F_B\perp\vec v$, does no work, $\Delta K=0$.
(ii) Electron is negative: force reverses, curves **down (clockwise)**; $\boxed{r_e=\dfrac{m_ev}{eB}=\mathbf{2.1\times10^{-5}\ m}}$.

##### u12-wp-02 — Solution

**Setup.** Each long wire alone has a field found from Ampère's law with a circle of radius $r$ centred on the wire: $B(2\pi r)=\mu_0I$, so $B=\dfrac{\mu_0I}{2\pi r}$, circling the wire (right thumb along $I$). Out-of-page current → counterclockwise field lines; into-page current → clockwise. The net field is the **vector** sum.

###### (a)
Wire 1 (out of page, counterclockwise): at $P$, to the right of the wire, the field points **$+y$**.
Wire 2 (into page, clockwise): at $P$, to the left of the wire, the field also points **$+y$**.
$$B_1=\frac{\mu_0I_1}{2\pi(0.040)}=\frac{(4\pi\times10^{-7})(6.0)}{2\pi(0.040)}=3.0\times10^{-5}\ \text{T},\qquad B_2=\frac{(4\pi\times10^{-7})(2.0)}{2\pi(0.040)}=1.0\times10^{-5}\ \text{T}$$
Same direction, so they add: $\boxed{B_P=4.0\times10^{-5}\ \text{T, in the }+y\text{-direction}}$.

###### (b)
**Right of wire 2.** Between the wires the two fields point the same way (part a), so they cannot cancel. Outside the pair, the fields point opposite ways. To cancel, the point must be closer to the *smaller* current, so that $1/r$ makes up for $I_2<I_1$: that is to the right of wire 2. (To the left of wire 1 the larger current is also closer, so wire 1 always wins there.)

At distance $x'$ to the right of wire 2:
$$\frac{\mu_0(6.0)}{2\pi(0.080+x')}=\frac{\mu_0(2.0)}{2\pi x'}\ \Rightarrow\ 6.0x'=2.0(0.080+x')\ \Rightarrow\ x'=0.040\ \text{m}$$
$$\boxed{x=0.12\ \text{m}=12\ \text{cm}}$$

###### (c)
Wire 2 sits in wire 1's field $B_1(0.080\ \text{m})$; the force on length $\ell$ is $F=I_2\ell B_1$:
$$\frac{F}{\ell}=\frac{\mu_0I_1I_2}{2\pi d}=\frac{(4\pi\times10^{-7})(6.0)(2.0)}{2\pi(0.080)}\ \Rightarrow\ \boxed{\frac{F}{\ell}=3.0\times10^{-5}\ \text{N/m, in the }+x\text{-direction (away from wire 1)}}$$
Direction check: at wire 2, wire 1's field is $+y$; $I_2\vec\ell\times\vec B\propto(-\hat z)\times\hat y=+\hat x$. Antiparallel currents repel ✓. By Newton's third law wire 2 pushes wire 1 with the same $3.0\times10^{-5}$ N/m toward $-x$, even though the currents differ.

**Units check.** $\dfrac{\text{T}\cdot\text{m/A}\cdot\text{A}}{\text{m}}=\text{T}$ ✓; $\dfrac{\text{T}\cdot\text{m}}{\text{A}}\cdot\dfrac{\text{A}^2}{\text{m}}=\text{T}\cdot\text{A}=\text{N/m}$ ✓.
**Limiting case.** If $I_2=I_1$, the zero-field condition $\frac{I_1}{d+x'}=\frac{I_1}{x'}$ has no solution: equal, opposite currents never cancel at a finite point on the axis ✓.

> **Points a reader would look for**
> - Each wire's field direction at $P$ stated *before* adding (CR 2025 Q4 noted that justifications skipped this).
> - Same-direction fields between antiparallel currents, so the magnitudes add.
> - Zero point: outside the pair, closer to the smaller current, with a reason.
> - Force direction from $I\vec\ell\times\vec B$ and "antiparallel repel".

##### u12-wp-02 — Answer key

**(a)** At $P$: wire 1 (out, CCW) gives $+y$; wire 2 (in, CW) gives $+y$. Each $B=\mu_0I/2\pi r$ with $r=0.040$ m: $3.0\times10^{-5}$ T and $1.0\times10^{-5}$ T; they add.
$\boxed{B_P=\mathbf{4.0\times10^{-5}\ T,\ +y\ (up\ the\ page)}}$

**(b)** Between the wires the fields point the same way (cannot cancel). Outside, they oppose, and the point must be nearer the smaller current: $\boxed{\textbf{right of wire 2}}$.
$\dfrac{6.0}{x}=\dfrac{2.0}{x-0.080}\Rightarrow 4x=0.48$ so $\boxed{x=\mathbf{0.12\ m\ (12\ cm)}}$

**(c)** $\dfrac F\ell=\dfrac{\mu_0I_1I_2}{2\pi d}$, antiparallel currents repel, so wire 2 is pushed away from wire 1:
$\boxed{\mathbf{3.0\times10^{-5}\ N/m,\ +x}}$

##### u12-wp-03 — Solution

**Setup.** No Amperian loop has the symmetry needed for a finite segment or an arc, so Ampère's law can't give $B$ here (CR 2008 Q3: students who tried it lost the points). Use
$$d\vec B=\frac{\mu_0}{4\pi}\frac{I\,d\vec\ell\times\hat r}{r^2},$$
with $\hat r$ pointing from the current element to the field point. For every element in these problems $d\vec\ell\times\hat r$ points the same way, so the magnitudes can be added directly.

###### (a)
Put the segment on the $x$-axis from $-L$ to $L$, $P$ at $(0,d)$. An element $dx$ at $x$ is a distance $r=\sqrt{x^2+d^2}$ from $P$. The angle $\phi$ between $d\vec\ell$ ($+x$) and $\hat r$ has $\sin\phi=d/r$.
$$dB=\frac{\mu_0I}{4\pi}\frac{dx\,\sin\phi}{r^2}=\frac{\mu_0I}{4\pi}\frac{d\,dx}{(x^2+d^2)^{3/2}}$$
$$B=\frac{\mu_0Id}{4\pi}\int_{-L}^{L}\frac{dx}{(x^2+d^2)^{3/2}}=\frac{\mu_0Id}{4\pi}\left[\frac{x}{d^2\sqrt{x^2+d^2}}\right]_{-L}^{L}\ \Rightarrow\ \boxed{B=\frac{\mu_0IL}{2\pi d\sqrt{L^2+d^2}}}$$
Direction: $d\vec\ell\times\hat r$ with $d\vec\ell$ to the right and $\hat r$ up toward $P$ gives $\hat x\times\hat y=\hat z$: **out of the page** (every element agrees).

###### (b)
For $L\gg d$, $\sqrt{L^2+d^2}\to L$:
$$B\to\frac{\mu_0IL}{2\pi dL}=\frac{\mu_0I}{2\pi d}\ \checkmark$$
the same result Ampère's law gives for a long wire.

###### (c)
Each side is a segment with $L=s/2$, viewed from its perpendicular bisector at $d=s/2$:
$$B_{\text{side}}=\frac{\mu_0I(s/2)}{2\pi(s/2)\sqrt{s^2/4+s^2/4}}=\frac{\mu_0I}{2\pi}\cdot\frac{\sqrt2}{s}$$
By symmetry all four sides give equal contributions in the same direction (for a counterclockwise current the centre is to the left of each side's current, and each side's field there is out of the page):
$$\boxed{B_C=4B_{\text{side}}=\frac{2\sqrt2\,\mu_0I}{\pi s},\ \text{out of the page}}$$
$$B_C=\frac{2\sqrt2(4\pi\times10^{-7})(5.0)}{\pi(0.100)}\ \Rightarrow\ \boxed{B_C=5.7\times10^{-5}\ \text{T}}$$

###### (d)
Radial segments: every element points along the line to $O$, so $d\vec\ell\times\hat r=0$. They contribute nothing.

An arc of radius $\rho$ and angle $\theta$: every element is perpendicular to $\hat r$ at the same distance $\rho$, so
$$B=\frac{\mu_0I}{4\pi\rho^2}\int d\ell=\frac{\mu_0I(\rho\theta)}{4\pi\rho^2}=\frac{\mu_0I\theta}{4\pi\rho}.\qquad \theta=\frac{\pi}{2}:\ B=\frac{\mu_0I}{8\rho}$$
- Inner arc ($\rho=a$, counterclockwise around $O$): $\dfrac{\mu_0I}{8a}$, **out of the page**.
- Outer arc ($\rho=2a$, clockwise around $O$): $\dfrac{\mu_0I}{16a}$, **into the page**.
$$\boxed{B_O=\frac{\mu_0I}{8a}-\frac{\mu_0I}{16a}=\frac{\mu_0I}{16a},\ \text{out of the page}}$$
$$B_O=\frac{(4\pi\times10^{-7})(5.0)}{16(0.040)}\ \Rightarrow\ \boxed{B_O=9.8\times10^{-6}\ \text{T}}$$
The inner arc wins because it is closer.

**Units check.** $\dfrac{(\text{T}\cdot\text{m/A})\,\text{A}\cdot\text{m}}{\text{m}\cdot\text{m}}=\text{T}$ ✓.
**Limiting cases.** (a) $d\gg L$: $B\to\dfrac{\mu_0I(2L)}{4\pi d^2}$, the field of one short element ($I\,\Delta\ell/r^2$ form) ✓. (c) The same wire length $4s$ bent into a circle ($R=2s/\pi$) gives $B=\mu_0I/2R=\pi\mu_0I/4s$; the square's centre field is larger by $8\sqrt2/\pi^2\approx1.15$ ✓. This is plausible: every point of the circle is the same distance $R=2s/\pi\approx0.64s$ from the centre, while the square's nearest points (side midpoints, $s/2=0.5s$) are closer than $R$ and its farthest points (corners, $s/\sqrt2\approx0.71s$) are only slightly farther. Since $B\propto1/r^2$, being about 22% closer at the midpoints gains more than being about 10% farther at the corners loses, so a modestly larger square field (15%) is the right sign and size ✓. (d) Outer radius $\to\infty$: $B_O\to\mu_0I/8a$, the inner arc alone ✓.

> **Points a reader would look for**
> - Biot–Savart written with the cross product (or $\sin\phi$) and $r$ measured from the element to the point.
> - Correct $r=\sqrt{x^2+d^2}$, $\sin\phi=d/r$ and limits $-L$ to $L$.
> - Arc element $d\ell=\rho\,d\theta$ with each arc's own radius (CR 2008 Q3); radial leads contribute zero.
> - Directions from the right-hand rule, with opposite senses subtracted.

##### u12-wp-03 — Answer key

**(a)** $dB=\dfrac{\mu_0I}{4\pi}\dfrac{d\,dx}{(x^2+d^2)^{3/2}}$, integrate $-L\to L$ (all elements add in the same direction):
$\boxed{B=\dfrac{\mu_0IL}{2\pi d\sqrt{L^2+d^2}},\ \textbf{out of the page}}$ ($d\vec\ell\times\hat r=\hat x\times\hat y=+\hat z$)

**(b)** $L\gg d$: $\sqrt{L^2+d^2}\to L$, so $\boxed{B\to\dfrac{\mu_0I}{2\pi d}}$.

**(c)** Four sides, each with $L=d=s/2$: $B_{side}=\dfrac{\sqrt2\mu_0I}{2\pi s}$.
$\boxed{B_C=\dfrac{2\sqrt2\,\mu_0I}{\pi s},\ \textbf{out of the page}}$; $\boxed{B_C=\mathbf{5.7\times10^{-5}\ T}}$

**(d)** Radial segments: $d\vec\ell\times\hat r=0$. Quarter arc: $B=\mu_0I/8\rho$. Inner (CCW): out; outer (CW): in.
$\boxed{B_O=\dfrac{\mu_0I}{8a}-\dfrac{\mu_0I}{16a}=\dfrac{\mu_0I}{16a},\ \textbf{out of the page}}$; $\boxed{B_O=\mathbf{9.8\times10^{-6}\ T}}$

##### u12-wp-04 — Solution

###### (a)
**(i)** A rectangle $abcd$ with side $ab$ (length $h$) inside the solenoid, parallel to the axis, and side $cd$ outside; sides $bc$ and $da$ cross the windings perpendicular to the axis. The rectangle is shorter than the solenoid and away from its ends (CR 2019 Set 1 Q3: many students could not draw this loop).

> **[Figure]** Amperian rectangle on the solenoid cross-section: side ab of length h inside along the axis, side cd outside, short sides crossing the windings ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-04_key_a1.png))

**(ii)** Around the rectangle:
- $ab$ (inside): $\vec B$ is uniform and parallel to the side, giving $Bh$.
- $cd$ (outside): $B\approx0$ for an ideal solenoid, giving 0.
- $bc$, $da$: $\vec B\perp d\vec\ell$ inside, $B=0$ outside, giving 0.

The loop encloses $nh$ turns, each carrying $I$, with $n=N/\ell$:
$$\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}\ \Rightarrow\ Bh=\mu_0(nh)I\ \Rightarrow\ \boxed{B=\mu_0nI=\frac{\mu_0NI}{\ell}}$$
$$n=\frac{800}{0.50}=1600\ \text{m}^{-1},\qquad B=(4\pi\times10^{-7})(1600)(2.5)\ \Rightarrow\ \boxed{B=5.0\times10^{-3}\ \text{T}}$$

**(iii)** $\boxed{\text{To the right.}}$ A top wire (current out of the page) makes a counterclockwise field; directly below it, at the axis, that field points right. A bottom wire (current into the page) makes a clockwise field; directly above it, the field also points right. Every turn contributes the same way, so the field along the whole axis points right.

###### (b)
**(i)** Split $\vec v$ into $v_\parallel=v\cos30^\circ=1.73\times10^6$ m/s along $\vec B$ and $v_\perp=v\sin30^\circ=1.0\times10^6$ m/s perpendicular to it. Only $v_\perp$ gives a force ($|q|v_\perp B$, perpendicular to both), so the motion is uniform circular in the plane perpendicular to the axis, while $v_\parallel$ is unchanged: **a helix (spiral) wrapped around a line parallel to the axis**, at constant speed.

**(ii)**
$$r=\frac{m_ev_\perp}{eB}=\frac{(9.11\times10^{-31})(1.0\times10^6)}{(1.60\times10^{-19})(5.03\times10^{-3})}\ \Rightarrow\ \boxed{r=1.1\times10^{-3}\ \text{m}=1.1\ \text{mm}}$$
$$T=\frac{2\pi r}{v_\perp}=\frac{2\pi m_e}{eB}\ \Rightarrow\ \boxed{T=7.1\times10^{-9}\ \text{s}}$$
**(iii)** The pitch:
$$p=v_\parallel T=(1.73\times10^6)(7.11\times10^{-9})\ \Rightarrow\ \boxed{p=1.2\times10^{-2}\ \text{m}=1.2\ \text{cm}}$$
(About 20 turns of the spiral before reaching the end, 25 cm away.)

###### (c)
**(i)** Amperian loop: a circle of radius $r$ centred on the toroid's centre, inside the windings. By symmetry $B$ is the same everywhere on it and tangent to it. The circle passes through the hole of every turn once, so it encloses current $NI$:
$$B(2\pi r)=\mu_0NI\ \Rightarrow\ \boxed{B=\frac{\mu_0NI}{2\pi r}}$$
**(ii)** $\mu_0NI/2\pi=(2\times10^{-7})(800)(2.5)=4.0\times10^{-4}$ T·m:
$$\boxed{B_{\max}=B(a)=4.0\times10^{-3}\ \text{T},\qquad B_{\min}=B(b)=2.9\times10^{-3}\ \text{T}}$$
**(iii)** $\boxed{B=0}$ for both. A circle with $r<a$ encloses no current. A circle with $r>b$ is crossed by each turn twice, once going up (inner side) and once going down (outer side), so $I_{\text{enc}}=NI-NI=0$. By symmetry $B$ is uniform around each circle, so $B=0$.

**Units check.** $\text{T}\cdot\text{m/A}\cdot\text{m}^{-1}\cdot\text{A}=\text{T}$ ✓; $\text{m/s}\cdot\text{s}=\text{m}$ ✓.
**Limiting cases.** Toroid with $b-a\ll a$: $B\approx\mu_0NI/(2\pi a)=\mu_0nI$ with $n=N/(2\pi a)$, the solenoid result ✓. Electron fired along the axis ($30^\circ\to0^\circ$): $v_\perp=0$, $r=0$, a straight line ✓.

> **Points a reader would look for**
> - Rectangle drawn with one long side inside, along the axis; why the other three sides give zero.
> - $I_{\text{enc}}=nhI$ (turns per metre), not $NI$ for the whole solenoid.
> - Direction from the current, not from the "winding" (CR 2019 Set 1 Q3).
> - $v_\perp$ for the radius, $v_\parallel$ for the pitch; period independent of speed.
> - Toroid: $B\propto1/r$, and zero outside because the enclosed current cancels.

##### u12-wp-04 — Answer key

**(a)(i)** Rectangle with one long side $ab$ (length $h$) inside, parallel to the axis, the opposite side outside, the other two crossing the windings:

> **[Figure]** Amperian rectangle on the solenoid cross-section: one long side inside along the axis, the opposite side outside ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-04_key_a1.png))

(ii) $\oint\vec B\cdot d\vec\ell=Bh=\mu_0(nh)I$ with $n=N/\ell=1600\ \text{m}^{-1}$:
$\boxed{B=\mu_0nI=\mathbf{5.0\times10^{-3}\ T}}$
(iii) $\boxed{\textbf{Right}}$: the top wires (out) give CCW circulation, which points right below them; bottom wires (in) give CW circulation, which points right above them.

**(b)** (i) $\boxed{\textbf{Helix (spiral) about a line parallel to the axis, constant speed}}$ ($v_\perp$ gives a circle, $v_\parallel$ is unchanged).
(ii) $v_\perp=1.0\times10^6$ m/s: $\boxed{r=\dfrac{m_ev_\perp}{eB}=\mathbf{1.1\times10^{-3}\ m}}$, $\boxed{T=\dfrac{2\pi m_e}{eB}=\mathbf{7.1\times10^{-9}\ s}}$
(iii) $\boxed{v_\parallel T=(1.73\times10^6)(7.1\times10^{-9})=\mathbf{1.2\times10^{-2}\ m}}$

**(c)** (i) Circle of radius $r$ about the toroid's centre, $I_{enc}=NI$: $\boxed{B=\dfrac{\mu_0NI}{2\pi r}}$
(ii) $\boxed{B_{max}=B(a)=\mathbf{4.0\times10^{-3}\ T},\quad B_{min}=B(b)=\mathbf{2.9\times10^{-3}\ T}}$
(iii) $\boxed{B=0}$ for $r<a$ (no enclosed current) and $r>b$ (net enclosed current $NI-NI=0$).

##### u12-wp-05 — Solution

**Setup.** $\vec F=q\vec E+q\vec v\times\vec B$: the electric and magnetic forces act independently and add as vectors. Axes: $+x$ right, $+y$ up, $+z$ out of the page; $\vec B=-B\hat z$ in both regions.

###### (a)
- **Electric force: down.** The top plate is positive, so $\vec E$ points from top to bottom ($-y$); a positive ion is pushed along $\vec E$.
- **Magnetic force: up.** $q\vec v\times\vec B=q\,vB\,(\hat x\times(-\hat z))=+q\,vB\,\hat y$.

The forces point in opposite directions, so for one particular speed they cancel.

###### (b)
$$E=\frac{\Delta V}{d}=\frac{600}{0.010}=6.0\times10^4\ \text{V/m},\qquad qE=qvB\ \Rightarrow\ v=\frac{E}{B}=\frac{6.0\times10^4}{0.15}\ \Rightarrow\ \boxed{v=4.0\times10^5\ \text{m/s}}$$
Both forces are proportional to $q$, and mass never enters the balance (the net force is zero, so there is no acceleration for $m$ to resist). The selector picks a **speed**, not a mass.

###### (c)
In the spectrometer the ion moves on a semicircle of radius $r=mv/eB$ and lands a diameter $D=2r$ from $S$:
$$D_6=\frac{2(6.015)(1.661\times10^{-27})(4.0\times10^5)}{(1.60\times10^{-19})(0.15)}\ \Rightarrow\ \boxed{D_6=0.333\ \text{m}}$$
$$D_7=\frac{2(7.016)(1.661\times10^{-27})(4.0\times10^5)}{(1.60\times10^{-19})(0.15)}\ \Rightarrow\ \boxed{D_7=0.388\ \text{m}}$$
$$\boxed{\Delta D=0.055\ \text{m}=5.5\ \text{cm}}$$
(The force at $S$ is $+y$, so both curve upward onto the plate, as drawn.)

###### (d)
$\boxed{\text{Toward the top plate.}}$ The electric force $qE$ does not depend on speed, but the magnetic force $qvB$ grows with $v$. For $v>E/B$ the upward magnetic force is larger than the downward electric force, so the net force is up.

###### (e) Extension (beyond CED 12.1–12.4; qualitative)
$\boxed{\text{The bottom edge is at the higher potential.}}$
- The electrons drift in the $-x$-direction (opposite the current). $\vec F=(-e)(-v_d\hat x)\times(-B\hat z)=(-e)(-v_dB\,\hat y)=+ev_dB\,\hat y$: electrons are pushed **up**.
- Electrons pile up on the top edge (negative); the bottom edge is left with a shortage of electrons (positive). So the bottom edge is at the higher potential.
- The separated charge makes a transverse electric field (from bottom to top) that pushes electrons back down. The build-up stops when that electric force balances the magnetic force on the drifting electrons, $eE_H=ev_dB$. After that, electrons drift straight along the strip. This transverse potential difference is the Hall effect; its sign tells you the sign of the carriers (positive carriers would make the top edge higher).

**Units check.** $\dfrac{\text{V/m}}{\text{T}}=\dfrac{\text{N/C}}{\text{N}/(\text{A}\cdot\text{m})}=\dfrac{\text{A}\cdot\text{m}}{\text{C}}=\text{m/s}$ ✓.
**Limiting case.** $D\propto m$: $D_7/D_6=7.016/6.015=1.166$, and $0.388/0.333=1.165$ ✓. Equal masses would land on the same spot.

> **Points a reader would look for**
> - Both force directions found separately, then balanced: $qE=qvB$.
> - Mass and charge cancel in the selector; the spectrometer separates by $m$ because $r\propto m$.
> - Faster ion: the magnetic force depends on $v$, the electric force does not.
> - Hall effect: carriers deflected sideways, charge builds up until the electric force balances the magnetic force; sign of the carriers sets which edge is higher.

##### u12-wp-05 — Answer key

**(a)** Top plate positive so $\vec E$ is down: $\boxed{\textbf{electric force down}}$. $q\vec v\times\vec B=+qvB\,\hat y$: $\boxed{\textbf{magnetic force up}}$. They oppose, so they can balance.

**(b)** $E=\Delta V/d=6.0\times10^4$ V/m; $qE=qvB$:
$\boxed{v=E/B=\mathbf{4.0\times10^{5}\ m/s}}$. Same for both isotopes because $q$ cancels and mass never enters a force balance (zero net force).

**(c)** Semicircle, lands $2r=2mv/eB$ above $S$ (force at $S$ is up):
$\boxed{D_6=\mathbf{0.333\ m}}$, $\boxed{D_7=\mathbf{0.388\ m}}$, $\boxed{\Delta D=\mathbf{0.055\ m\ (5.5\ cm)}}$

**(d)** $\boxed{\textbf{Toward the top plate}}$: $qE$ is independent of $v$, $qvB$ grows, so net force is up.

**(e)** *Extension (beyond CED 12.1–12.4; qualitative).* Electrons drift in $-x$; force $(-e)(-v_d\hat x)\times(-B\hat z)=+ev_dB\,\hat y$ pushes them up. Top edge accumulates negative charge: $\boxed{\textbf{bottom edge at higher potential}}$. The charge separation builds a transverse electric field that pushes electrons back down; growth stops when $eE_H=ev_dB$ (Hall effect, qualitative; beyond the CED list).

##### u12-wp-06 — Solution

**Setup.** The current has cylindrical symmetry, so $\vec B$ circles the axis and has the same magnitude at every point of a circle of radius $r$ centred on the axis. The Amperian loop is that circle: $\oint\vec B\cdot d\vec\ell=B(2\pi r)$. Because $J$ varies with $r$, the enclosed current is an integral over thin rings of area $dA=2\pi r'\,dr'$.

###### (a)
$$I=\int_0^R J\,dA=\int_0^R J_0\left(1-\frac{r'}{R}\right)2\pi r'\,dr'=2\pi J_0\left[\frac{r'^2}{2}-\frac{r'^3}{3R}\right]_0^R=\frac{\pi J_0R^2}{3}$$
$$\boxed{J_0=\frac{3I}{\pi R^2}}$$
(Three times the average current density $I/\pi R^2$, as expected for a current concentrated near the axis.)

###### (b)
**(i)** $0<r<R$:
$$I_{\text{enc}}(r)=2\pi J_0\left(\frac{r^2}{2}-\frac{r^3}{3R}\right),\qquad B(2\pi r)=\mu_0I_{\text{enc}}\ \Rightarrow\ \boxed{B=\mu_0J_0\left(\frac{r}{2}-\frac{r^2}{3R}\right)}$$
**(ii)** $R<r<2R$: the loop encloses the whole wire, $I_{\text{enc}}=\pi J_0R^2/3$:
$$B(2\pi r)=\mu_0\frac{\pi J_0R^2}{3}\ \Rightarrow\ \boxed{B=\frac{\mu_0J_0R^2}{6r}}$$
**(iii)** $r>2R$: $I_{\text{enc}}=I-I=0$, and by symmetry $B$ is uniform around the loop, so $\boxed{B=0}$.

###### (c)
**(i)** Outside the wire $B$ decreases, so the maximum is inside:
$$\frac{dB}{dr}=\mu_0J_0\left(\frac12-\frac{2r}{3R}\right)=0\ \Rightarrow\ \boxed{r=\frac{3R}{4}},\qquad B_{\max}=\mu_0J_0\left(\frac{3R}{8}-\frac{3R}{16}\right)\ \Rightarrow\ \boxed{B_{\max}=\frac{3\mu_0J_0R}{16}}$$
Unlike a uniform wire, the strongest field is **inside** the wire, not at its surface: beyond $3R/4$ very little extra current is added, while the loop's circumference keeps growing.

**(ii)** $B(R/2)=\mu_0J_0\left(\dfrac R4-\dfrac{R}{12}\right)=\dfrac{\mu_0J_0R}{6}$ and $B(R)=\mu_0J_0\left(\dfrac R2-\dfrac R3\right)=\dfrac{\mu_0J_0R}{6}$. $\boxed{\text{Equal}}$ ✓

**(iii)** Starts at 0 on the axis, rises (concave down) to $\mu_0J_0R/6$ at $R/2$ and its maximum $3\mu_0J_0R/16$ at $3R/4$, falls back to $\mu_0J_0R/6$ at $R$, then joins smoothly onto $\mu_0J_0R^2/6r$, reaching $\mu_0J_0R/12$ just inside $2R$. It drops to zero at the shell and stays zero.

> **[Figure]** Solution: B rises from zero at the axis to a maximum 3 mu0 J0 R/16 at 3R/4, equals mu0 J0 R/6 at R/2 and at R, falls as 1/r to mu0 J0 R/12 at 2R, then drops to zero and stays zero ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-06_B-vs-r_solution.png))

###### (d)
Direction of $\vec B$ at $P$: the wire's current is out of the page, so the field circles counterclockwise; at $P$ (right of the axis) it points **up the page** ($+y$). Force on the electron, $\vec v=v\hat z$:
$$\vec F=(-e)\,\vec v\times\vec B=(-e)\,vB\,(\hat z\times\hat y)=(-e)\,vB\,(-\hat x)=+evB\,\hat x$$
$$\boxed{F=\frac{\mu_0J_0Rev}{6}=\frac{\mu_0Iev}{2\pi R},\ \text{directed away from the axis}}$$
(A positive charge moving with the current would be pulled toward the axis; this is why a parallel current is attracted. The electron's sign reverses that.)

**Units check.** $J_0R^2$: $\text{A/m}^2\cdot\text{m}^2=\text{A}$ ✓; $\mu_0J_0R$: $\dfrac{\text{T}\cdot\text{m}}{\text{A}}\cdot\dfrac{\text{A}}{\text{m}^2}\cdot\text{m}=\text{T}$ ✓; $evB$ in N ✓.
**Limiting cases.** $r\to0$: $B\approx\mu_0J_0r/2$, the uniform-wire result with $J=J_0$ near the axis ✓. At $r=R$ the inside and outside expressions agree ($\mu_0J_0R/6$), so $B$ is continuous at the wire's surface, as it must be with no surface current there ✓. Just inside $2R$, $\mu_0I/(2\pi\cdot2R)=\mu_0J_0R/12$ ✓.

> **Points a reader would look for**
> - Circular Amperian loop of radius $r$ through the field point, with the symmetry argument.
> - $I_{\text{enc}}=\int_0^rJ(r')\,2\pi r'\,dr'$ with correct limits (not $J\cdot\pi r^2$, see unit common mistakes).
> - Enclosed current zero outside the shell.
> - Maximum found by setting $dB/dr=0$, and a sketch whose features match the expressions.
> - Field direction at $P$ first, then the force with the electron's sign.

##### u12-wp-06 — Answer key

**(a)** $I=\int_0^R J\,2\pi r\,dr=2\pi J_0\left(\tfrac{R^2}{2}-\tfrac{R^2}{3}\right)=\tfrac{\pi J_0R^2}{3}$:
$\boxed{J_0=\dfrac{3I}{\pi R^2}}$

**(b)** Ampère with circular loops, $B\,2\pi r=\mu_0 I_{enc}$.
(i) $I_{enc}=2\pi J_0\left(\tfrac{r^2}{2}-\tfrac{r^3}{3R}\right)$: $\boxed{B=\mu_0J_0\left(\dfrac r2-\dfrac{r^2}{3R}\right)}$
(ii) $I_{enc}=I=\pi J_0R^2/3$: $\boxed{B=\dfrac{\mu_0J_0R^2}{6r}}$
(iii) $I_{enc}=I-I=0$: $\boxed{B=0}$

**(c)(i)** $dB/dr=0\Rightarrow r=3R/4$: $\boxed{r=\tfrac34R,\quad B_{max}=\tfrac{3}{16}\mu_0J_0R}$
**(ii)** $B(R/2)=\mu_0J_0R(\tfrac14-\tfrac1{12})=\tfrac16\mu_0J_0R$ and $B(R)=\tfrac{\mu_0J_0R}{2}-\tfrac{\mu_0J_0R}{3}=\tfrac16\mu_0J_0R$. Equal (P and the surface lie symmetrically about the maximum at $3R/4$).
**(iii)** Values: $R/2$: $\tfrac16$; $3R/4$: $\tfrac3{16}$; $R$: $\tfrac16$; $2R$ (just inside): $\tfrac1{12}$, in units of $\mu_0J_0R$. Drops to 0 for $r>2R$.

> **[Figure]** Key sketch of B versus r ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-06_key_a.png))

**(d)** Field at P is counterclockwise (current out of page), so at P it points $+y$. Electron: $\vec F=-e\vec v\times\vec B$, $\hat z\times\hat y=-\hat x$, so $\vec F=+evB\hat x$.
$\boxed{F=\dfrac{e v\mu_0J_0R}{6}}$, **away from the axis** (P is on the $+x$ side). Check: electron moving out of the page is a current into the page, antiparallel to the wire current, so it is repelled.

##### u12-wp-07 — Solution

**Setup.** Axes: $+x$ right (away from the wire), $+y$ up, $+z$ out of the page. The force on a current element is $d\vec F=I_2\,d\vec\ell\times\vec B$. When $\vec B$ changes along a side, add the element forces by integrating; a uniform-field shortcut ($F=ILB$) works only where $B$ is constant along the side.

###### (a)
Ampère's law around a circle of radius $x$ centred on the wire: $B(2\pi x)=\mu_0I_1$, so
$$\boxed{B(x)=\frac{\mu_0I_1}{2\pi x},\ \text{into the page everywhere to the right of the wire}}$$
(Right thumb up along $I_1$: the fingers go into the page on the right side.) $\vec B=-B(x)\hat z$.

###### (b)
Each of sides 1 and 3 is at one distance, so $B$ is constant along it.
- **Side 1** (current $+y$, parallel to $I_1$), $x=a$: $\hat y\times(-\hat z)=-\hat x$, **toward the wire**.
$$F_1=I_2L\frac{\mu_0I_1}{2\pi a}=\frac{(4\pi\times10^{-7})(20)(5.0)(0.100)}{2\pi(0.020)}\ \Rightarrow\ \boxed{F_1=1.0\times10^{-4}\ \text{N, toward the wire }(-x)}$$
- **Side 3** (current $-y$, antiparallel), $x=b$: $(-\hat y)\times(-\hat z)=+\hat x$, **away from the wire**.
$$F_3=\frac{\mu_0I_1I_2L}{2\pi b}\ \Rightarrow\ \boxed{F_3=3.3\times10^{-5}\ \text{N, away from the wire }(+x)}$$

###### (c)
Side 2 carries current in the $+x$-direction ($d\vec\ell=dx\,\hat x$) from $x=a$ to $x=b$:
$$d\vec F=I_2\,dx\,\hat x\times\left(-\frac{\mu_0I_1}{2\pi x}\hat z\right)=+\frac{\mu_0I_1I_2}{2\pi}\frac{dx}{x}\,\hat y$$
$$F_2=\frac{\mu_0I_1I_2}{2\pi}\int_a^b\frac{dx}{x}\ \Rightarrow\ \boxed{F_2=\frac{\mu_0I_1I_2}{2\pi}\ln\frac{b}{a},\ \text{in the }+y\text{-direction}}$$
$$F_2=(2\times10^{-7})(20)(5.0)\ln3\ \Rightarrow\ \boxed{F_2=2.2\times10^{-5}\ \text{N, up the page}}$$
Side 4 has the same field values along it and opposite current: $\boxed{F_4=2.2\times10^{-5}\ \text{N, down the page}}$. Forces on 2 and 4 cancel.

###### (d)
$$F_{\text{net}}=F_1-F_3=1.0\times10^{-4}-3.3\times10^{-5}\ \Rightarrow\ \boxed{F_{\text{net}}=6.7\times10^{-5}\ \text{N, toward the wire}}$$
A closed loop has zero net force only in a **uniform** field. Here sides 1 and 3 carry equal and opposite currents but sit in different fields, $B\propto1/x$. The near side, parallel to $I_1$, is in the stronger field, so its attraction wins.

###### (e)
Along the rod $y=x-a$, so $d\vec\ell=(dx,\,dx)$:
$$d\vec F=I_2(dx\,\hat x+dx\,\hat y)\times\left(-B(x)\hat z\right)=I_2B(x)\,dx\,(\hat y-\hat x)$$
since $\hat x\times(-\hat z)=\hat y$ and $\hat y\times(-\hat z)=-\hat x$. Integrating from $x=a$ to $x=b$:
$$\boxed{F_y=+\frac{\mu_0I_1I_2}{2\pi}\ln\frac{b}{a},\qquad F_x=-\frac{\mu_0I_1I_2}{2\pi}\ln\frac{b}{a}}$$
$$|F|=\sqrt2\,(2.2\times10^{-5})\ \Rightarrow\ \boxed{|F|=3.1\times10^{-5}\ \text{N}}$$
directed up and toward the wire, perpendicular to the rod. Every element's force is perpendicular to the rod and points the same way (up and toward the wire), so their vector sum is also perpendicular to the rod.

**Units check.** $\dfrac{\text{T}\cdot\text{m}}{\text{A}}\cdot\text{A}^2=\text{T}\cdot\text{A}\cdot\text{m}=\text{N}$ ✓ ($\ln$ is dimensionless).
**Limiting cases.** $b\to a$: $\ln(b/a)\approx(b-a)/a$, so $F_2\to I_2(b-a)\,\dfrac{\mu_0I_1}{2\pi a}$, the uniform-field result $ILB$ ✓. $a,b\to\infty$ with $b-a$ fixed: $F_1-F_3\to0$, the uniform-field limit with zero net force ✓.

> **Points a reader would look for**
> - Field direction to the right of an upward current: into the page.
> - Parallel sides: constant $B$, $F=ILB$, directions from $I\vec L\times\vec B$ (parallel attracts, antiparallel repels).
> - Perpendicular sides: $dF=I\,B(x)\,dx$ with $B(x)=\mu_0I_1/2\pi x$, limits $a$ to $b$, giving $\ln(b/a)$ (not $B$ at one point times length).
> - Net force from non-uniform field; cancellation of sides 2 and 4 stated.

##### u12-wp-07 — Answer key

**(a)** Right-hand rule, thumb $+y$: to the right of the wire the field is $\boxed{\textbf{into the page}}$ ($\otimes$), $\boxed{B=\dfrac{\mu_0I_1}{2\pi x}}$.

**(b)** $F=I_2LB$. Side 1 (current up, parallel to wire): attracted, $-x$.
$\boxed{F_1=\dfrac{\mu_0I_1I_2L}{2\pi a}=\mathbf{1.0\times10^{-4}\ N}}$ toward the wire.
Side 3 (current down, antiparallel): repelled, $+x$.
$\boxed{F_3=\dfrac{\mu_0I_1I_2L}{2\pi b}=\mathbf{3.3\times10^{-5}\ N}}$ away from the wire.

**(c)** Side 2 carries current $+x$; $\hat x\times(-\hat z)=+\hat y$.
$F_2=I_2\int_a^b\dfrac{\mu_0I_1}{2\pi x}dx=\dfrac{\mu_0I_1I_2}{2\pi}\ln\dfrac ba$
$\boxed{F_2=\mathbf{2.2\times10^{-5}\ N},\ \text{up }(+y)}$. Side 4: $\boxed{2.2\times10^{-5}\text{ N, down }(-y)}$.

**(d)** $y$-forces cancel; $x$: $-1.0\times10^{-4}+3.3\times10^{-5}$:
$\boxed{F_{net}=\mathbf{6.7\times10^{-5}\ N}\text{ toward the wire}}$. Nonzero because the field is nonuniform: the near side feels a stronger field than the far side (a uniform field gives zero net force on a closed loop).

**(e)** $d\vec F=I_2\,d\vec\ell\times\vec B$, $d\vec\ell=(dx,dy)$, $dy=dx$:
$F_x=-I_2\int B\,dy=-\dfrac{\mu_0I_1I_2}{2\pi}\ln\dfrac ba$, $F_y=+\dfrac{\mu_0I_1I_2}{2\pi}\ln\dfrac ba$.
$\boxed{F_x=-2.2\times10^{-5}\text{ N},\ F_y=+2.2\times10^{-5}\text{ N},\ |F|=\mathbf{3.1\times10^{-5}\ N}}$

##### u12-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

###### Worked solution

**A(i).** Biot–Savart law for one element $d\vec\ell$ of Loop 1, at a point on the axis a distance $z$ from the loop's center:
$$d\vec B=\frac{\mu_0}{4\pi}\frac{I\,d\vec\ell\times\hat r}{r^2},\qquad r=\sqrt{R^2+z^2}$$
Every element is perpendicular to the line joining it to the point, so $|d\vec\ell\times\hat r|=d\ell$ and $dB=\dfrac{\mu_0I\,d\ell}{4\pi(R^2+z^2)}$. Each $d\vec B$ is perpendicular to $\hat r$, so it is tilted away from the axis. The element on the opposite side of the loop gives a $d\vec B$ whose perpendicular part points the other way, so all perpendicular components cancel. Only the axial components, $dB\cos\alpha$ with $\cos\alpha=\dfrac{R}{\sqrt{R^2+z^2}}$, add:
$$B=\oint\frac{\mu_0I\,d\ell}{4\pi(R^2+z^2)}\cdot\frac{R}{\sqrt{R^2+z^2}}=\frac{\mu_0IR}{4\pi(R^2+z^2)^{3/2}}\oint d\ell=\frac{\mu_0IR\,(2\pi R)}{4\pi(R^2+z^2)^{3/2}}$$
$$\boxed{B_1(z)=\frac{\mu_0IR^2}{2(R^2+z^2)^{3/2}}}$$
Direction (not required): at the top of each loop the current comes out of the page, so the field circles it counterclockwise and points in the $+z$-direction (to the right) just below it, on the axis side. Both loops give a field in the $+z$-direction everywhere on the axis.

**A(ii).** The loops are at $z=\pm R/2$, and their fields on the axis point the same way, so they add:
$$B(z)=\frac{\mu_0IR^2}{2}\left[\frac{1}{\left(R^2+(z-R/2)^2\right)^{3/2}}+\frac{1}{\left(R^2+(z+R/2)^2\right)^{3/2}}\right]$$
Key values: $B(0)=0.72\,\mu_0I/R$ (a broad, flat maximum: with spacing $R$ the second derivative is also zero at $O$), $B(\pm R/2)=0.68\,\mu_0I/R$, $B(\pm R)=0.44\,\mu_0I/R$, $B(\pm2R)=0.11\,\mu_0I/R$. The graph is symmetric about $z=0$, never reaches zero, and falls toward zero outside the pair.

> **[Figure]** Solution: a symmetric bell-shaped curve with a flat top of about 0.72 mu0 I / R between the loops, 0.68 at the loop planes, 0.44 at plus or minus R and 0.11 at plus or minus 2R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-08_B-vs-z_solution.png))

**B.** At $O$ each loop is a distance $z=R/2$ from its center, so by superposition
$$B_O=2\cdot\frac{\mu_0IR^2}{2\left(R^2+R^2/4\right)^{3/2}}=\frac{\mu_0IR^2}{(5R^2/4)^{3/2}}=\frac{8\mu_0I}{5\sqrt5\,R}$$
The electron's velocity is perpendicular to $\vec B$ (which is along the axis), so the magnetic force has magnitude $evB_O$, is perpendicular to $\vec v$, and provides the centripetal force:
$$evB_O=\frac{mv^2}{r}\ \Rightarrow\ r=\frac{mv}{eB_O}\ \Rightarrow\ \boxed{r=\frac{5\sqrt5\,mvR}{8\mu_0eI}}$$

**Units check.** A(i): $\dfrac{(\text{T}\cdot\text{m/A})\,\text{A}\cdot\text{m}^2}{\text{m}^3}=\text{T}$ ✓. B: $\dfrac{\text{kg}\cdot(\text{m/s})\cdot\text{m}}{(\text{T}\cdot\text{m/A})\,\text{C}\cdot\text{A}}=\dfrac{\text{kg}\cdot\text{m/s}}{\text{T}\cdot\text{C}}=\text{m}$ ✓.
**Limiting cases.** $z=0$: $B_1=\mu_0I/2R$, the field at a loop's center ✓. $z\gg R$: $B_1\to\mu_0IR^2/2z^3$, falling as $1/z^3$ like any dipole ✓. Larger $I$ → stronger field → smaller circle ✓.

###### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A(i) | A1 | For a multistep derivation that starts from the Biot–Savart law, $dB=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\ell\times\hat r}{r^2}$ or an equivalent form. *Scoring note: vector notation is not required.* |
| | A2 | For using the distance $r=\sqrt{R^2+z^2}$ from each element to the field point, with $d\vec\ell\perp\hat r$ (no extra sine factor). |
| | A3 | For keeping only the axial component of $d\vec B$, using a factor $\dfrac{R}{\sqrt{R^2+z^2}}$ or equivalent, with the cancellation of the other components stated or shown. |
| | A4 | For integrating around the loop, $\oint d\ell=2\pi R$ (or $\int_0^{2\pi}R\,d\phi$). |
| | A5 | For a correct expression, $B=\dfrac{\mu_0IR^2}{2(R^2+z^2)^{3/2}}$ or algebraic equivalent. |
| A(ii) | A6 | For a curve that is symmetric about $z=0$ with its largest value at or near $z=0$ (a flat top between the loops is acceptable; a dip at $z=0$ to below the value at the loop planes is not). |
| | A7 | For a curve that is nonzero everywhere and decreases toward zero as $\lvert z\rvert$ increases beyond the loops, concave up far from the loops. |
| B | B1 | For a multistep derivation that includes $F=qvB$ (or $\vec F=q\vec v\times\vec B$) set equal to $\dfrac{mv^2}{r}$. |
| | B2 | For indicating that the field at $O$ is the sum of the two loops' fields, each found from the Part A(i) expression with $z=R/2$. *Scoring note: earned for consistency with an incorrect Part A(i) expression.* |
| | B3 | For a correct expression, $r=\dfrac{5\sqrt5\,mvR}{8\mu_0eI}$ or algebraic equivalent. |
| | | **Total: 10 points** |

###### Common mistakes (from Chief Reader commentary)
- Wrong distance $r$ in the Biot–Savart setup, for example using $R$ or $z$ alone instead of $\sqrt{R^2+z^2}$ (CR 2008 Q3, Biot–Savart for loops).
- Claiming the two loops' fields point in opposite directions at a point between them (CR 2008 Q3 noted this for a two-loop setup). Here both point in the $+z$-direction.
- Using Ampère's law where no symmetric Amperian loop exists (CR 2008 Q3).
- Setting magnetic force equal to centripetal force but not finishing the algebra (CR 2019 Set 2 Q3).

###### Typical errors
- Integrating the magnitude $dB$ around the loop without taking the axial component, giving $\mu_0IR/2(R^2+z^2)$; this falls off as $1/z^2$ far away instead of $1/z^3$, so it fails the $z\gg R$ check.
- Sketching $B$ dropping to zero at $z=0$, as if the loops' fields cancelled there.
- Using the field at the center of one loop ($\mu_0I/2R$) for $B_O$, or doubling it.

##### u12-wp-08 — Answer key

**Part A(i)** $d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\vec\ell\times\hat r}{r^2}$. Every element is $\perp\hat r$, distance $\sqrt{R^2+z^2}$; only the axial component survives, factor $R/\sqrt{R^2+z^2}$; $\oint d\ell=2\pi R$:
$\boxed{B_1=\dfrac{\mu_0IR^2}{2\,(R^2+z^2)^{3/2}}}$

**A(ii)** Loops at $z=\pm R/2$, currents in the same sense, so fields add on the axis (all along the same direction):
$B(z)=\dfrac{\mu_0IR^2}{2}\left[\left(R^2+(z-\tfrac R2)^2\right)^{-3/2}+\left(R^2+(z+\tfrac R2)^2\right)^{-3/2}\right]$
Key values in $\mu_0I/R$: $z=0$: $0.716$; $\pm R/2$: $0.677$; $\pm R$: $0.443$; $\pm2R$: $0.111$. Symmetric, maximum at $O$ and very flat there ($d^2B/dz^2=0$), falling smoothly, never zero.

> **[Figure]** Key sketch of B versus z ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-08_key_a2.png))

**Part B** $B_O=\left(\tfrac45\right)^{3/2}\mu_0I/R=\dfrac{8\sqrt5}{25}\dfrac{\mu_0I}{R}$. $v\perp B$: $evB=mv^2/r$:
$\boxed{r=\dfrac{mv}{eB_O}=\left(\dfrac54\right)^{3/2}\dfrac{mvR}{e\mu_0I}=\dfrac{5\sqrt5}{8}\dfrac{mvR}{e\mu_0I}\approx1.40\dfrac{mvR}{e\mu_0I}}$

###### Points (10 pt, own scheme)
| Part | Criterion | Pts |
|---|---|---|
| A(i) | Starts from Biot–Savart or equivalent | 1 |
| | Distance $\sqrt{R^2+z^2}$ and perpendicularity | 1 |
| | Axial component factor $R/\sqrt{R^2+z^2}$ | 1 |
| | Integrates ($2\pi R$) | 1 |
| | Correct final expression | 1 |
| A(ii) | Symmetric about $z=0$, maximum at $O$ | 1 |
| | Flat/rounded top, no dip or zero; value about 0.72 at $O$ | 1 |
| | Falls monotonically to about 0.11 at $\pm2R$, smooth, positive | 1 |
| B | $r=mv/(eB)$ with force equation | 1 |
| | Correct $B_O$ substituted, correct final | 1 |
| **Total** | | **10** |

##### u12-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

###### Worked solution

**A.** Think of the slab as many long wires carrying current out of the page, side by side. Each wire's field circles it counterclockwise. Above the slab, the $y$-components from wires on the left and right cancel, and every wire contributes a field pointing to the left. Below, every wire contributes a field to the right.
- $P_1$ (above): arrow **to the left** ($-x$).
- $P_2$ (inside, above the center plane): arrow **to the left**. The current below $P_2$ (thickness $3d/2$) outweighs the current above it (thickness $d/2$), and the current below acts like the current of a sheet below the point.
- $P_3$ (below): arrow **to the right** ($+x$).
- $O$: **0**. Equal currents lie above and below, and their fields cancel.

**B.** Ampère's law:
$$\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$$
Loop: a rectangle in the $xy$-plane, symmetric about $y=0$, with two sides of length $\ell$ parallel to $x$ at heights $+y$ and $-y$ and two sides parallel to $y$.
- By symmetry the field is along $\pm x$, with the same magnitude at $+y$ and $-y$ but opposite directions. Going around the loop, both horizontal sides contribute $+B\ell$.
- On the vertical sides $\vec B\perp d\vec\ell$, giving 0.
- Enclosed current: the loop's area inside the slab is $(2y)\ell$, so $I_{\text{enc}}=J(2y\ell)$.
$$2B\ell=\mu_0J(2y)\ell\ \Rightarrow\ \boxed{B=\mu_0Jy}$$
For $|y|>d$ the loop encloses $J(2d)\ell$, so $B=\mu_0Jd$, the same at every distance outside.

**C.** $B_x=-\mu_0Jy$ for $-d\le y\le d$: a straight line through the origin with negative slope. $B_x=-\mu_0Jd$ (constant) for $y>d$ and $+\mu_0Jd$ for $y<-d$. The graph is continuous at $y=\pm d$.

> **[Figure]** Solution: solid line at +mu0 J d for y < -d, decreasing linearly through zero at y = 0 to -mu0 J d at y = d, then constant at -mu0 J d; dashed line for the 4d slab at the same outside values but with a gentler slope between -2d and 2d ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-09_Bx-vs-y_solution.png))

**D(i).** $\boxed{\text{Less than.}}$ From Part B, inside a slab $B=\mu_0J'y$, where $J'$ is that slab's current density. $P_2$ ($y=d/2$) is inside both slabs. The distance $y$ is the same, but $J'$ is halved, so the field halves: $\mu_0Jd/4$ instead of $\mu_0Jd/2$. In terms of current: the loop through $P_2$ encloses only half as much current from the thicker, more diluted slab.

**D(ii).** $\boxed{\text{No change.}}$ $P_1$ ($y=2d$) is on the surface of the new slab, so a loop through $P_1$ encloses all of the slab's current in a width $\ell$: $\frac{J}{2}(4d)\ell=J(2d)\ell$, the same as before. So $B=\mu_0Jd$ at $P_1$ in both cases. Outside a slab, the field depends only on the current per unit width, not on how that current is spread through the thickness.

**Units check.** $\text{T}\cdot\text{m/A}\cdot\text{A/m}^2\cdot\text{m}=\text{T}$ ✓.
**Limiting case.** Very thin slab carrying current per unit width $K=2Jd$: the outside field is $\mu_0K/2$, the standard current-sheet result ✓.

###### Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For arrows at $P_1$ and $P_2$ that both point to the left ($-x$). |
| | A2 | For an arrow at $P_3$ that points to the right ($+x$). |
| | A3 | For indicating that the field at $O$ is zero. |
| B | B1 | For a multistep derivation that includes $\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$ or equivalent. *Scoring note: the closed-integral symbol need not appear.* |
| | B2 | For describing a rectangular loop with sides parallel to the slab on both sides of the central plane (or one side at $y=0$, where $B=0$), and for evaluating the line integral as $2B\ell$ (or $B\ell$ for the one-sided loop). |
| | B3 | For an enclosed current that uses only the part of the loop inside the slab, $I_{\text{enc}}=J(2y)\ell$ (or $Jy\ell$). |
| | B4 | For a correct expression, $B=\mu_0Jy$. |
| C | C1 | For a straight line through the origin between $y=-d$ and $y=d$ with negative slope. *Scoring note: earned for consistency with a linear Part B result.* |
| | C2 | For horizontal lines for $\lvert y\rvert>d$, negative for $y>d$ and positive for $y<-d$. |
| | C3 | For a graph that is continuous at $y=\pm d$, with the constant values equal to $\pm\mu_0Jd$. |
| D | D1 | For indicating that the field at $P_2$ is smaller, with a justification that references $B\propto J'y$ from Part B with the same $y$ and half the current density. |
| | D2 | For indicating that the field at $P_1$ is unchanged, with a justification that the enclosed current per unit width is the same. |
| | | **Total: 12 points** |

###### Common mistakes (from Chief Reader commentary)
- Not being able to find the enclosed current, or not evaluating the closed-loop integral (CR 2011 Q3, Ampère's law with a cylinder; CR 2019 Set 1 Q3).
- Treating the line integral as if it were a surface integral (CR 2019 Set 1 Q3).
- Drawing a curved field line some distance away instead of an arrow at the point (CR 2011 Q3).

###### Typical errors
- Using all of the slab's current as $I_{\text{enc}}$ for a point inside, which gives a constant field inside.
- Arrows at $P_1$ and $P_3$ pointing the same way, or pointing toward/away from the slab.
- A sketch that decreases like $1/y$ outside the slab (treating it like a wire).
- In D(ii), saying the field drops because $J$ is halved, ignoring that the thickness doubled.

##### u12-wp-09 — Answer key

**Part A** Current out of the page: field circulates counterclockwise about each filament. Above the slab it points left, below right.
$\boxed{P_1:\ \leftarrow\ (-x)}$, $\boxed{P_2:\ \leftarrow\ (-x)}$, $\boxed{P_3:\ \rightarrow\ (+x)}$. At $O$: $\boxed{B=0}$ (symmetry: contributions from above and below cancel).

**Part B** Ampère's law $\oint\vec B\cdot d\vec\ell=\mu_0I_{enc}$. Amperian loop: rectangle in the $xy$-plane, width $w$ along $x$, symmetric about $y=0$ with top and bottom sides at $\pm y$ (field antiparallel on the two sides, perpendicular to the short sides). $\oint=2Bw$; $I_{enc}=J(2y)w$:
$\boxed{B=\mu_0Jy}$

**Part C** Outside: $B=\mu_0Jd$ (all current enclosed). $B_x=-\mu_0Jy$ for $|y|<d$, $-\mu_0Jd$ for $y>d$, $+\mu_0Jd$ for $y<-d$. Odd, linear through origin, flat beyond $\pm d$, continuous.

> **[Figure]** Key sketch of Bx versus y ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-09_key_c.png))

**Part D(i)** $\boxed{\textbf{Less than}}$. Inside, $B=\mu_0J'y$ with $J'=J/2$ at the same $y=d/2$: half as large (new $B=\mu_0Jd/4$ vs $\mu_0Jd/2$); less current is enclosed by the same loop.
**D(ii)** $\boxed{\textbf{No change}}$. Outside a slab, a loop encloses all the current in width $w$, which is the same ($J\cdot2d=\tfrac J2\cdot4d$), so $B=\mu_0Jd$. (P$_1$ at $y=2d$ lies on the new slab's surface, where the interior formula gives the same $\mu_0Jd$.)

###### Points (12 pt, own scheme)
| Part | Criterion | Pts |
|---|---|---|
| A | $P_1$ and $P_2$ left, $P_3$ right | 2 |
| | $O$ zero | 1 |
| B | Starts from Ampère's law | 1 |
| | Describes loop (symmetric about $y=0$, sides parallel to $x$) | 1 |
| | $\oint=2Bw$ | 1 |
| | $I_{enc}=2Jyw$ | 1 |
| | $B=\mu_0Jy$ | 1 |
| C | Linear through origin, zero at $y=0$ | 1 |
| | Magnitude $\mu_0Jd$ at $\pm d$, constant beyond | 1 |
| | Correct signs (negative for $y>0$) | 1 |
| D(i) | Less, with reasoning from $B=\mu_0Jy$ ($J$ halved) | 1 |
| D(ii) | No change, with enclosed-current reasoning | 1 |
| **Total** | | **12** |

##### u12-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

###### Worked solution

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

> **[Figure]** Solution graph: B in microtesla against 1/r in inverse meters; six points fall close to a straight line with a small positive intercept of about 0.5 microtesla; two points read from the line are marked at (10, 12.6) and (70, 85.3) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-10_graph_solution.png))

**D.** Slope from two points on the line (not data points), $(10\ \text{m}^{-1},\ 12.6\ \mu\text{T})$ and $(70\ \text{m}^{-1},\ 85.3\ \mu\text{T})$:
$$\text{slope}=\frac{(85.3-12.6)\times10^{-6}\ \text{T}}{(70-10)\ \text{m}^{-1}}=1.21\times10^{-6}\ \text{T}\cdot\text{m}$$
$$\text{slope}=\frac{\mu_0I}{2\pi}\ \Rightarrow\ \mu_0=\frac{2\pi(\text{slope})}{I}=\frac{2\pi(1.21\times10^{-6})}{6.00}\ \Rightarrow\ \boxed{\mu_0\approx1.27\times10^{-6}\ \text{T}\cdot\text{m/A}}$$
This is within about 1% of the accepted $1.26\times10^{-6}$ T·m/A. The small positive intercept (about $0.5\ \mu$T) most likely comes from a small stray or background field (for example Earth's field or nearby equipment) that changed after the sensor was zeroed, or from a small systematic error such as zero drift; it does not affect the slope.

**Units check.** $\dfrac{\text{T}\cdot\text{m}}{\text{A}}$ ✓ (same as $\mu_0$).
**Limiting case.** As $1/r\to0$ (far from the wire) the line should go to $B\approx0$; the fitted intercept is small compared with the data ✓.

###### Scoring guideline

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

###### Common mistakes (from Chief Reader commentary)
- Computing the slope from data points that are not on the best-fit line (CR 2011 Q3, where $\mu_0$ was found from a graph).
- Not connecting the given $B(r)$ relation to the line on the graph (CR 2011 Q3).
- Drawing a best-fit line that does not follow the trend of the data (CR 2019 Set 1 Q3); a nonzero intercept signals an extra field (Earth's) and does not change the slope.
- Units and prefixes: forgetting to convert $\mu$T to T and cm to m (CR 2011 recurring issues; 2011 Q2 "milli" errors).

###### Typical errors
- Graphing $B$ against $r$ and drawing a straight line through a curve.
- In Part A, varying the probe position instead of the current, or not keeping the probe at a fixed point.
- Using $B=\mu_0NI$ (total turns) instead of $B=\mu_0nI$.

##### u12-wp-10 — Answer key

**Part A(i)** Vary the current with the power supply; read $I$ on the ammeter; read the axial field $B$ at the centre of the solenoid with the sensor (probe on axis, mid-length). Take several (5 or more) currents, e.g. 0.5 to 3.0 A. Zero the sensor with current off.
**A(ii)** Repeat each current and average; reverse the current and average $|B|$ (cancels a steady background field such as Earth's); keep probe well away from the ends and on axis.

**Part B(i)** Vertical $B$, horizontal $I$.
**B(ii)** $B=\mu_0nI$, so $\boxed{n=\text{slope}/\mu_0}$ (line through the origin).

**Part C(i)** $B=\dfrac{\mu_0I}{2\pi r}$: $\boxed{\text{vertical }B,\ \text{horizontal }1/r}$.
**C(ii)–(iii)** Convert to $1/r$ (m$^{-1}$): 66.7, 50.0, 33.3, 25.0, 16.7, 12.5. Line passes close to the origin.

> **[Figure]** Key graph of B versus 1/r ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-10_key_c.png))

**Part D** Slope $\approx1.2\times10^{-6}$ T·m (least-squares $1.21\times10^{-6}$):
$\mu_0=\dfrac{2\pi\,\text{slope}}{I}$ $\Rightarrow$ $\boxed{\mu_0\approx\mathbf{1.27\times10^{-6}\ T\cdot m/A}}$ (individual points give 1.27 to 1.33; through-origin fit 1.28).

###### Points (10 pt, own scheme)
| Part | Criterion | Pts |
|---|---|---|
| A(i) | Varies $I$ (supply), measures $I$ (ammeter) and $B$ (sensor) | 2 |
| A(ii) | Valid reliability step | 1 |
| B(i) | $B$ vs $I$ | 1 |
| B(ii) | $n=$ slope$/\mu_0$ | 1 |
| C(i) | $B$ and $1/r$ | 1 |
| C(ii) | Axes labelled with units and linear scale; all points plotted | 1 |
| C(iii) | Reasonable best-fit line | 1 |
| D | Slope from two line points (not data points), $\mu_0=2\pi\,$slope$/I$, value in 1.15 to 1.35 $\times10^{-6}$ | 2 |
| **Total** | | **10** |

#### Unit 13 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

##### u13-wp-01 — Solution

**Setup.** The field is uniform over the loop, so $\Phi_B=\vec B\cdot\vec A=BA\cos\theta$. Take the area vector out of the page (along $\vec B$, so $\theta=0$ in parts (a)–(c)). Area $A=(0.25)(0.15)=0.0375$ m².

###### (a)
$$\Phi_B(0)=B(0)A=(0.80)(0.0375)\ \Rightarrow\ \boxed{\Phi_B=3.0\times10^{-2}\ \text{Wb}}$$

###### (b)
**(i)** Faraday's law with fixed area:
$$\mathcal E=-\frac{d\Phi_B}{dt}=-A\frac{dB}{dt}=-(0.0375)(-0.20)\ \Rightarrow\ \boxed{|\mathcal E|=7.5\times10^{-3}\ \text{V}}$$
$$I=\frac{|\mathcal E|}{R}=\frac{7.5\times10^{-3}}{0.50}\ \Rightarrow\ \boxed{I=1.5\times10^{-2}\ \text{A}=15\ \text{mA}}$$
Both are constant, because $B$ falls at a constant rate.

**(ii)** $\boxed{\text{Counterclockwise}}$. The flux through the loop points out of the page and is **decreasing**. The induced current makes its own field opposing this change, so the induced field inside the loop must point **out of the page** (to make up for the lost flux). By the right-hand rule, a current that makes a field out of the page inside the loop circulates counterclockwise.

###### (c)
$$q=I\,\Delta t=(0.015)(4.0)\ \Rightarrow\ \boxed{q=6.0\times10^{-2}\ \text{C}}$$
Check: $q=\dfrac{|\Delta\Phi_B|}{R}=\dfrac{(0.80-0)(0.0375)}{0.50}=0.060$ C ✓ (the field reaches 0 at $t=4.0$ s).

###### (d)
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

##### Answer key: u13-wp-01 (A loop in a weakening field)

Area $A=(0.25)(0.15)=0.0375\ \text{m}^2$.

**(a)** $\Phi_B=B(0)A$ gives $\boxed{\mathbf{3.0\times10^{-2}\ Wb}}$ (out of the page).

**(b)(i)** $|\mathcal E|=A\,|dB/dt|=(0.0375)(0.20)$, so $\boxed{\mathbf{|\mathcal E|=7.5\times10^{-3}\ V}}$ and $I=\mathcal E/R$ gives $\boxed{\mathbf{I=15\ mA}}$. Both are constant.

**(b)(ii)** $\boxed{\mathbf{Counterclockwise}}$. Flux out of the page is decreasing, so the induced field must point out of the page inside the loop (it opposes the loss of flux). Right-hand rule: counterclockwise.

**(c)** $q=I\Delta t=(0.015)(4.0)$, so $\boxed{\mathbf{q=6.0\times10^{-2}\ C}}$. Check: $\Delta\Phi/R=0.030/0.50$.

**(d)** $\Phi=BA\cos60^\circ$, so $\mathcal E=(0.0375)(0.5)(0.20)$ and $\boxed{\mathbf{|\mathcal E|=3.8\times10^{-3}\ V}}$ (half of (b)).

##### u13-wp-02 — Solution

**Setup.** For a long solenoid $B=\mu_0nI=\mu_0NI/\ell$ inside, so the flux through all $N$ turns is $N\Phi_B=N(\mu_0NI/\ell)A$ and $L=N\Phi_B/I=\mu_{\text{core}}N^2A/\ell$. Area $A=\pi r^2=\pi(0.020)^2=1.257\times10^{-3}$ m².

###### (a)
$$L=\frac{\mu_0N^2A}{\ell}=\frac{(4\pi\times10^{-7})(800)^2(1.257\times10^{-3})}{0.40}\ \Rightarrow\ \boxed{L=2.5\times10^{-3}\ \text{H}=2.5\ \text{mH}}$$

###### (b)
**(i)** $U_L=\tfrac12LI^2=\tfrac12(2.53\times10^{-3})(3.0)^2\ \Rightarrow\ \boxed{U_L=1.1\times10^{-2}\ \text{J}}$

Check with the field energy: $B=\mu_0NI/\ell=7.54\times10^{-3}$ T, $u=B^2/2\mu_0$, times volume $A\ell$, gives $0.0114$ J ✓.

**(ii)** $$|\mathcal E|=L\left|\frac{dI}{dt}\right|=(2.53\times10^{-3})\frac{3.0}{5.0\times10^{-3}}\ \Rightarrow\ \boxed{|\mathcal E|=1.5\ \text{V}}$$
$\boxed{\text{Same direction as the current.}}$ The current is decreasing, so the flux through the solenoid's own turns is decreasing. The induced emf opposes that change, so it tries to keep the current going: it acts in the direction of the current.

###### (c)
**(i)** No resistance, so energy is conserved. All of the inductor's energy is in the capacitor when the capacitor's charge is largest (and the current is zero):
$$\tfrac12LI_0^2=\tfrac12C\,\Delta V_{\max}^2\ \Rightarrow\ \Delta V_{\max}=I_0\sqrt{\frac LC}=3.0\sqrt{\frac{2.53\times10^{-3}}{50\times10^{-6}}}\ \Rightarrow\ \boxed{\Delta V_{\max}=21\ \text{V}}$$
**(ii)** The circuit oscillates with $\omega=1/\sqrt{LC}=2.81\times10^3$ rad/s. The current starts at its maximum, so the charge is largest a quarter period later:
$$t=\frac T4=\frac{\pi}{2\omega}=\frac{\pi}{2}\sqrt{LC}\ \Rightarrow\ \boxed{t=5.6\times10^{-4}\ \text{s}=0.56\ \text{ms}}$$

###### (d)
$L\propto\mu_{\text{core}}$: $\boxed{L=400(2.53\times10^{-3})=1.0\ \text{H}}$

**Units check.** $\dfrac{\text{T·m/A}\cdot\text{m}^2}{\text{m}}=\dfrac{\text{Wb}}{\text{A}}=\text{H}$ ✓; $\text{A}\sqrt{\text{H/F}}=\text{A}\cdot\Omega=\text{V}$ ✓; $\sqrt{\text{H·F}}=\text{s}$ ✓.
**Limiting cases.** Larger $C$: smaller $\Delta V_{\max}$ and longer time to reach it ✓. $N\to2N$ quadruples $L$, since both $B$ and the number of turns double ✓.

> **Points a reader would look for**
> - $L=\mu_0N^2A/\ell$ with $A=\pi r^2$ (not $2\pi r$) and $N$ squared.
> - $|\mathcal E|=L\,|dI/dt|$ with ms converted to s; direction from "opposes the change in current".
> - Energy conservation $\tfrac12LI^2=\tfrac12C\Delta V^2$, not $Q=C\mathcal E$ from some battery.
> - Quarter period from $\omega=1/\sqrt{LC}$, and $T=2\pi/\omega$ (not $1/\omega$).

##### Answer key: u13-wp-02 (A solenoid as an inductor)

**(a)** $L=\mu_0N^2A/\ell$ with $A=\pi r^2=1.257\times10^{-3}\ \text{m}^2$: $\boxed{\mathbf{L=2.5\times10^{-3}\ H}}$ (2.527 mH).

**(b)(i)** $U=\tfrac12LI^2=\tfrac12(2.527\times10^{-3})(3.0)^2$: $\boxed{\mathbf{U=1.1\times10^{-2}\ J}}$.

**(b)(ii)** $|\mathcal E|=L|\Delta I/\Delta t|=(2.527\times10^{-3})(3.0/5.0\times10^{-3})$: $\boxed{\mathbf{1.5\ V}}$. Direction: $\boxed{\mathbf{same\ as\ the\ current}}$. The current (and flux) is decreasing, and the induced emf opposes the decrease by trying to sustain the current.

**(c)(i)** Energy conservation $\tfrac12LI^2=\tfrac12C\,\Delta V^2$ gives $\Delta V=I\sqrt{L/C}$: $\boxed{\mathbf{\Delta V_{max}=21\ V}}$.

**(c)(ii)** The current is at maximum at $t=0$, so the capacitor is full after a quarter period: $t=\tfrac{\pi}{2}\sqrt{LC}$ gives $\boxed{\mathbf{t=5.6\times10^{-4}\ s}}$.

**(d)** $L\propto\mu$: $\boxed{\mathbf{L=400(2.527\ mH)=1.0\ H}}$.

##### u13-wp-03 — Solution

**Setup.** The wire's field at distance $x$ is $B=\mu_0I/2\pi x$ (Ampère's law). It varies across the loop, so the flux must be found by integration over thin strips parallel to the wire, each of area $dA=a\,dx$, on which $B$ is constant. Axes: $+x$ right, $+y$ up, $+z$ out of the page.

###### (a)
Right-hand rule: thumb along $+y$, fingers curl into the page on the right side. $\boxed{\vec B\ \text{into the page}\ (\otimes)}$ everywhere in the loop.

###### (b)
$$\Phi_B=\int\vec B\cdot d\vec A=\int_d^{d+b}\frac{\mu_0I}{2\pi x}\,a\,dx\ \Rightarrow\ \boxed{\Phi_B=\frac{\mu_0Ia}{2\pi}\ln\frac{d+b}{d}}$$
At $d=0.050$ m: $\Phi_B=(2\times10^{-7})(20)(0.30)\ln3\ \Rightarrow\ \boxed{\Phi_B=1.3\times10^{-6}\ \text{Wb}}$ (into the page).

###### (c)
**(i)** Only $d$ changes, with $dd/dt=v$. Chain rule:
$$|\mathcal E|=\left|\frac{d\Phi_B}{dt}\right|=\frac{\mu_0Ia}{2\pi}\left|\frac{1}{d+b}-\frac1d\right|v\ \Rightarrow\ \boxed{|\mathcal E|=\frac{\mu_0Iabv}{2\pi d(d+b)}}$$
**(ii)** A rod of length $a$ moving at $v$ perpendicular to a field $B$ has emf $Bav$. The near side (field $\mu_0I/2\pi d$) and the far side (field $\mu_0I/2\pi(d+b)$) both push charge toward $+y$ ($\vec v\times\vec B=\hat x\times(-\hat z)=+\hat y$), so around the loop their emfs oppose and the net is the difference:
$$|\mathcal E|=\frac{\mu_0Iav}{2\pi}\left(\frac1d-\frac{1}{d+b}\right)=\frac{\mu_0Iabv}{2\pi d(d+b)}\ \checkmark$$
On the short sides $\vec v\times\vec B$ is along $y$, perpendicular to those sides, so they contribute nothing.

**(iii)** $$|\mathcal E|=\frac{(2\times10^{-7})(20)(0.30)(0.10)(2.0)}{(0.050)(0.150)}=3.2\times10^{-5}\ \text{V},\qquad I_{\text{ind}}=\frac{|\mathcal E|}{R}\ \Rightarrow\ \boxed{I_{\text{ind}}=1.6\times10^{-3}\ \text{A, clockwise}}$$
Justification: the flux is into the page and **decreasing**, because the loop moves to where the field is weaker. The induced field opposes the decrease, so it points into the page inside the loop, which requires a clockwise current. (Consistent with (ii): the near side wins, pushing current up the near side, i.e. up the left side — clockwise.)

###### (d)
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

##### Answer key: u13-wp-03 (A loop moving away from a long wire)

**(a)** Right-hand rule, current in $+y$: to the right of the wire $\boxed{\mathbf{\vec B\ into\ the\ page\ (\otimes)}}$.

**(b)** Strip $dA=a\,dx$, $B=\mu_0I/2\pi x$:
$$\boxed{\mathbf{\Phi_B=\frac{\mu_0Ia}{2\pi}\ln\frac{d+b}{d}}}$$
At $d=0.050$ m: $(2\times10^{-7})(20)(0.30)\ln 3=\boxed{\mathbf{1.3\times10^{-6}\ Wb}}$ (into the page).

**(c)(i)** $\dot d=v$, so $\boxed{\mathbf{|\mathcal E|=\frac{\mu_0Iabv}{2\pi d(d+b)}}}$.

**(c)(ii)** Near side $B_1av$, far side $B_2av$, opposing around the loop: $\frac{\mu_0Iav}{2\pi}\left(\frac1d-\frac1{d+b}\right)$, identical to (i). The short sides have $\vec v\times\vec B$ perpendicular to them and contribute zero.

**(c)(iii)** $\mathcal E=3.2\times10^{-5}$ V, so $\boxed{\mathbf{I=1.6\times10^{-3}\ A,\ clockwise}}$. Flux into the page is decreasing, so the induced field is into the page inside the loop, which needs a clockwise current.

**(d)(i)** Net force $F=Ia\frac{\mu_0I_w}{2\pi}\left(\frac1d-\frac1{d+b}\right)$: $\boxed{\mathbf{F=2.6\times10^{-8}\ N,\ toward\ the\ wire}}$ (opposes the motion; the short-side forces cancel).

**(d)(ii)** $P=Fv=5.12\times10^{-8}$ W and $I^2R=(1.6\times10^{-3})^2(0.020)=5.12\times10^{-8}$ W. Symbolically $Fv=I\mathcal E=I^2R$.

##### u13-wp-04 — Solution

**Setup.** The circuit is rod + rails + $R$. As the rod moves right, the enclosed area grows at rate $Lv$, so $|\mathcal E|=BLv$, $I=BLv/R$, and the field pushes on the current in the rod with $F=ILB=B^2L^2v/R$, opposing the motion. Axes: $+x$ right, $+y$ up (toward the top rail), $+z$ out of the page; $\vec B=-B\hat z$.

###### (a)
$\boxed{\text{Toward the top rail (up the rod).}}$ The flux into the page through the circuit grows as the area grows. The induced current makes a field out of the page inside the circuit to oppose this increase, so the current is counterclockwise: up through the rod. (Same answer from the force on charges in the rod: $\vec v\times\vec B=\hat x\times(-\hat z)=+\hat y$.)

###### (b)
$$I_0=\frac{BLv_0}{R}=\frac{(0.60)(0.25)(4.0)}{0.30}\ \Rightarrow\ \boxed{I_0=2.0\ \text{A}},\qquad F_0=I_0LB=(2.0)(0.25)(0.60)\ \Rightarrow\ \boxed{F_0=0.30\ \text{N, to the left}}$$
Direction: $I\,L\hat y\times(-B\hat z)=-ILB\,\hat x$.

###### (c)
**(i)** The magnetic force is the only horizontal force:
$$m\frac{dv}{dt}=-\frac{B^2L^2}{R}v$$
**(ii)** Separate variables: $\displaystyle\int_{v_0}^{v}\frac{dv'}{v'}=-\frac{B^2L^2}{mR}\int_0^t dt'$, so
$$\boxed{v(t)=v_0e^{-t/\tau},\quad \tau=\frac{mR}{B^2L^2}}\qquad \tau=\frac{(0.050)(0.30)}{(0.60)^2(0.25)^2}\ \Rightarrow\ \boxed{\tau=0.67\ \text{s}}$$

###### (d)
$$x=\int_0^\infty v_0e^{-t/\tau}dt=v_0\tau=(4.0)(0.667)\ \Rightarrow\ \boxed{x=2.7\ \text{m}}$$
The rod never quite stops, but it covers a finite distance.

###### (e)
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

##### Answer key: u13-wp-04 (A rod coasting on rails)

**(a)** $\boxed{\mathbf{Toward\ the\ top\ rail}}$. Flux into the page grows, so the induced field is out of the page, giving a counterclockwise loop current, which is upward in the rod. Check: $\vec v\times\vec B=\hat x\times(-\hat z)=+\hat y$.

**(b)** $I_0=BLv_0/R=(0.60)(0.25)(4.0)/0.30$: $\boxed{\mathbf{2.0\ A}}$. $F_0=I_0LB$: $\boxed{\mathbf{0.30\ N}}$ (to the left).

**(c)(i)** $\boxed{\mathbf{m\,\frac{dv}{dt}=-\frac{B^2L^2}{R}v}}$

**(c)(ii)** $\boxed{\mathbf{v(t)=v_0e^{-t/\tau},\ \ \tau=\frac{mR}{B^2L^2}=0.67\ s}}$

**(d)** $x=\int_0^\infty v\,dt=v_0\tau$: $\boxed{\mathbf{2.7\ m}}$.

**(e)** $Q=\tfrac12mv_0^2=\boxed{\mathbf{0.40\ J}}$. $q=mv_0/(BL)=\boxed{\mathbf{1.3\ C}}$ (equals $BLx/R$).

##### u13-wp-05 — Solution

**Setup.** An inductor's current cannot change instantly (that would need an infinite emf). So just after a switch moves, $I_L$ keeps its old value. A long time later, $dI_L/dt=0$, so the ideal inductor has no potential difference across it and behaves like a wire. Let $I_1$ be the current in $R_1$, $I_2$ in $R_2$, $I_L$ in the inductor: $I_1=I_2+I_L$.

###### (a)
Just after closing, $I_L=0$, so all current goes through $R_1$ and $R_2$ in series.
**(i)** $I_1=\dfrac{\mathcal E}{R_1+R_2}=\dfrac{24}{18}\ \Rightarrow\ \boxed{I_1=1.3\ \text{A}}$
**(ii)** The inductor is in parallel with $R_2$: $\Delta V_L=I_1R_2=(1.33)(12)\ \Rightarrow\ \boxed{\Delta V_L=16\ \text{V}}$
**(iii)** $\dfrac{dI_L}{dt}=\dfrac{\Delta V_L}{L}=\dfrac{16}{0.90}\ \Rightarrow\ \boxed{\dfrac{dI_L}{dt}=18\ \text{A/s}}$

###### (b)
The inductor acts as a wire and short-circuits $R_2$:
$$\boxed{I_2=0},\qquad \boxed{I_1=I_L=\frac{\mathcal E}{R_1}=4.0\ \text{A}}$$

###### (c)
**(i)** Outer loop (battery, $R_1$, inductor): $\ \mathcal E-I_1R_1-L\dfrac{dI_L}{dt}=0$.
Loop through $R_2$ and the inductor: $\ I_2R_2=L\dfrac{dI_L}{dt}$, so $I_1=I_L+\dfrac{L}{R_2}\dfrac{dI_L}{dt}$.
Substitute:
$$\mathcal E-R_1I_L-L\left(1+\frac{R_1}{R_2}\right)\frac{dI_L}{dt}=0\quad\Longleftrightarrow\quad \frac{\mathcal E}{R_1}-I_L=\frac{L}{R_{\text{eq}}}\frac{dI_L}{dt},\qquad R_{\text{eq}}=\frac{R_1R_2}{R_1+R_2}=4.0\ \Omega$$
**(ii)** With $I_L(0)=0$:
$$\boxed{I_L(t)=\frac{\mathcal E}{R_1}\left(1-e^{-t/\tau}\right)=4.0\left(1-e^{-t/\tau}\right)\ \text{A},\qquad \tau=\frac{L}{R_{\text{eq}}}=\frac{0.90}{4.0}=0.225\ \text{s}}$$
(The inductor "sees" $R_1$ and $R_2$ in parallel, as the Thévenin resistance with the battery replaced by a wire.)
Half the final value: $1-e^{-t/\tau}=\tfrac12\Rightarrow t=\tau\ln2\ \Rightarrow\ \boxed{t=0.16\ \text{s}}$
Check against (a)(iii): $dI_L/dt|_0=(4.0)/(0.225)=17.8$ A/s ✓.

###### (d)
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

##### Answer key: u13-wp-05 (Closing and opening an RL circuit)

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

##### u13-wp-06 — Solution

**Setup.** Axes: $+x$ right, $+y$ up, $+z$ out of the page; $\vec B=B\hat y$. Down the slope is $\hat s=(\cos\theta,-\sin\theta,0)$. The circuit (rod, rails, $R$) lies in the inclined plane, whose normal makes angle $\theta$ with the vertical. So only $B\cos\theta$, the component of $\vec B$ perpendicular to the rails' plane, threads the circuit.

###### (a)
Let $x$ be the distance the rod has slid. The area of the circuit grows at rate $L\,dx/dt=Lv$, and the flux is $\Phi_B=B\cos\theta\cdot A$. So
$$|\mathcal E|=\frac{d\Phi_B}{dt}=B\cos\theta\,\frac{dA}{dt}=BLv\cos\theta\ \checkmark$$
(Equivalently, only the velocity component perpendicular to $\vec B$, $v\cos\theta$, produces a $\vec v\times\vec B$ force along the rod.)

###### (b)
For positive charges in the rod: $\vec v\times\vec B=v(\cos\theta\hat x-\sin\theta\hat y)\times B\hat y=vB\cos\theta\,\hat z$. $\boxed{\text{Current in the rod flows out of the page.}}$

Force: $\vec F=I\vec L\times\vec B=IL\hat z\times B\hat y=-ILB\,\hat x$. $\boxed{\text{Horizontal, to the left}}$ (toward the uphill side). Its component along the slope is $ILB\cos\theta$ **up** the slope (the other component presses the rod into the rails). This retarding force grows with $v$ (because $I\propto v$), so the net force down the slope shrinks as the rod speeds up, and the acceleration falls from $g\sin\theta$ toward zero.

###### (c)
**(i)** $I=\dfrac{BLv\cos\theta}{R}$, so the up-slope magnetic component is $\dfrac{B^2L^2\cos^2\theta}{R}v$:
$$m\frac{dv}{dt}=mg\sin\theta-\frac{B^2L^2\cos^2\theta}{R}\,v$$
**(ii)** At terminal speed $dv/dt=0$:
$$\boxed{v_T=\frac{mgR\sin\theta}{B^2L^2\cos^2\theta}}=\frac{(0.20)(9.8)(0.40)(0.50)}{(0.80)^2(0.50)^2(0.75)}\ \Rightarrow\ \boxed{v_T=3.3\ \text{m/s}}$$
**(iii)** With $k=B^2L^2\cos^2\theta/R=0.12$ kg/s, the equation is $\dfrac{dv}{dt}=\dfrac{v_T-v}{\tau}$ with $\tau=m/k$. Separate: $\displaystyle\int_0^v\frac{dv'}{v_T-v'}=\int_0^t\frac{dt'}{\tau}$, so
$$\boxed{v(t)=v_T\left(1-e^{-t/\tau}\right)},\qquad \tau=\frac{mR}{B^2L^2\cos^2\theta}=\frac{0.20}{0.12}\ \Rightarrow\ \boxed{\tau=0.67\ \text{s}}$$
Check: initial slope $v_T/\tau=g\sin\theta=4.9$ m/s² ✓.

###### (d)
**(i)** $e^{-t/\tau}=0.10\Rightarrow t=\tau\ln10\ \Rightarrow\ \boxed{t=1.5\ \text{s}}$ (1.54 s).
$$x=\int_0^t v\,dt'=v_T\left[t-\tau\left(1-e^{-t/\tau}\right)\right]=3.267\,[1.535-0.667(0.90)]\ \Rightarrow\ \boxed{x=3.1\ \text{m}}$$
**(ii)** Energy conservation: loss of gravitational energy $=$ kinetic energy gained $+$ heat. At this time $v=0.90v_T=2.94$ m/s.
$$Q=mgx\sin\theta-\tfrac12mv^2=(0.20)(9.8)(3.05)(0.50)-\tfrac12(0.20)(2.94)^2=2.99-0.86\ \Rightarrow\ \boxed{Q=2.1\ \text{J}}$$
(Integrating $I^2R$ over time gives the same 2.13 J.)

###### (e)
At $v_T$: $P_{\text{grav}}=mgv_T\sin\theta=(0.20)(9.8)(3.267)(0.50)=3.20$ W. $P_R=\dfrac{(BLv_T\cos\theta)^2}{R}=\dfrac{(0.80\cdot0.50\cdot3.267\cdot0.866)^2}{0.40}=3.20$ W ✓. In symbols, using $v_T$: $\dfrac{B^2L^2\cos^2\theta\,v_T^2}{R}=\left(\dfrac{B^2L^2\cos^2\theta}{R}v_T\right)v_T=(mg\sin\theta)v_T$. The kinetic energy is constant, so all of gravity's work becomes heat.

###### (f)
$\boxed{\text{Smaller.}}$ With $\vec B$ perpendicular to the rails, the full field threads the circuit and the full force $ILB$ acts up the slope. The emf for a given speed is larger (no $\cos\theta$), so the current is larger and the retarding force is larger, and balance with $mg\sin\theta$ occurs at a lower speed: $v_T=mgR\sin\theta/B^2L^2=2.45$ m/s.

**Units check.** $\dfrac{\text{kg·m/s}^2\cdot\Omega}{\text{T}^2\text{m}^2}$: since $B^2L^2v/R$ is a force (N), $B^2L^2/R$ is N·s/m, and N$/(\text{N·s/m})=$ m/s ✓.
**Limiting cases.** $\theta\to0$: $v_T\to0$ (no driving force) ✓. $\theta\to90^\circ$: rails vertical and parallel to $\vec B$, no flux change, $v_T\to\infty$ (free fall) ✓. $B\to0$: $\tau\to\infty$, $v=gt\sin\theta$ ✓.

> **Points a reader would look for**
> - Flux uses the component of $\vec B$ normal to the rails' plane ($\cos\theta$), in both the emf and the force component (CR 2015 Q3: wrong angle).
> - Both gravity and the magnetic force in Newton's second law (CR 2012 Q3: gravity left out; differential equation not shown).
> - Direction from the right-hand rule, stated with the reasoning, not just "RHR" (CR 2012 Q3, 2013 Q3).
> - Energy bookkeeping: heat $=$ gravitational loss $-$ kinetic gain.

##### Answer key: u13-wp-06 (Rod sliding down inclined rails in a vertical field)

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

##### u13-wp-07 — Solution

**Setup.** Inside a long solenoid $B=\mu_0nI$ (uniform); outside, $B\approx0$. By symmetry, the induced $\vec E$ has the same magnitude at every point of a circle centered on the axis and is tangent to it. So for a circular path of radius $r$, $\oint\vec E\cdot d\vec\ell=E\,(2\pi r)$.

###### (a)
$$\frac{dB}{dt}=\mu_0n\frac{dI}{dt}=(4\pi\times10^{-7})(2000)(150)\ \Rightarrow\ \boxed{\frac{dB}{dt}=0.38\ \text{T/s}}$$

###### (b)
**(i)** Inside, $r<R$: the circle encloses flux $\pi r^2B$.
$$E(2\pi r)=\pi r^2\frac{dB}{dt}\ \Rightarrow\ \boxed{E=\frac r2\frac{dB}{dt}}$$
Outside, $r>R$: only the area $\pi R^2$ carries field.
$$E(2\pi r)=\pi R^2\frac{dB}{dt}\ \Rightarrow\ \boxed{E=\frac{R^2}{2r}\frac{dB}{dt}}$$
Both give $\tfrac R2\,dB/dt$ at $r=R$, so $E$ is continuous. The outside field is **not** zero even though $B$ is zero there.

**(ii)** $\boxed{\text{Clockwise.}}$ The flux out of the page is increasing. The induced emf drives current (and the induced $\vec E$ points) in the sense that would make a field **into** the page inside the circle, opposing the increase. By the right-hand rule that sense is clockwise.

**(iii)**

> **[Figure]** E rises linearly from 0 at the axis to (R/2)dB/dt at r = R, then falls as 1/r outside; marked values (R/4)dB/dt at R/2 and at 2R ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-07_E-vs-r_solution.png))

###### (c)
$$|\mathcal E|=\frac{d\Phi_B}{dt}=\pi R^2\frac{dB}{dt}=\pi(0.030)^2(0.377)\ \Rightarrow\ \boxed{|\mathcal E|=1.1\times10^{-3}\ \text{V}}$$
$$I=\frac{|\mathcal E|}{R_{\text{ring}}}=\frac{1.07\times10^{-3}}{0.050}\ \Rightarrow\ \boxed{I=2.1\times10^{-2}\ \text{A, clockwise}}$$
Check: $E(2R)=\tfrac R4\frac{dB}{dt}=2.83\times10^{-3}$ V/m, and $E\cdot2\pi(2R)=1.07\times10^{-3}$ V ✓.

###### (d)
$E(R/2)=\dfrac{R}{4}\dfrac{dB}{dt}=\dfrac{0.030}{4}(0.377)=2.8\times10^{-3}$ V/m.
$$F=eE=(1.60\times10^{-19})(2.83\times10^{-3})\ \Rightarrow\ \boxed{F=4.5\times10^{-22}\ \text{N}}$$
Direction: tangent to the circle of radius $R/2$ through $P$. The electron is negative, so the force is opposite to $\vec E$: **counterclockwise**. At $P$ as drawn (to the right of the axis) that is **toward the top of the page**. The electron is at rest, so there is no magnetic force on it.

###### (e)
$\boxed{\text{Less than.}}$ The emf is the same, $\pi R^2\,dB/dt$, because the flux through any coaxial ring outside the solenoid is the same: only the solenoid's interior has field. The resistance is 1.5 times larger, so the current is $1/1.5$ of the value in (c), $0.014$ A.

**Units check.** $\text{m}\cdot\text{T/s}=\text{V/m}$, since $\text{T·m}^2/\text{s}=\text{V}$ ✓.
**Limiting cases.** $r\to0$: $E\to0$ on the axis, as symmetry requires ✓. $r\to\infty$: $E\to0$ ✓.

> **Points a reader would look for**
> - $\oint\vec E\cdot d\vec\ell=E(2\pi r)$ with symmetry stated; enclosed flux $\pi r^2B$ inside but only $\pi R^2B$ outside.
> - Faraday's law as a derivative of flux; $dB/dt=\mu_0n\,dI/dt$.
> - Lenz direction argued from the **change** in flux, not the flux itself (CR 2010 Q3, 2013 Q3).
> - Force on a negative charge opposite to $\vec E$.

##### Answer key: u13-wp-07 (Electric field induced by a solenoid)

**(a)** $dB/dt=\mu_0 n\,dI/dt=(4\pi\times10^{-7})(2000)(150)=\boxed{\mathbf{0.38\ T/s}}$ (0.377).

**(b)(i)** Circle of radius $r$: $E(2\pi r)=\pi r_{\rm eff}^2\,dB/dt$.
$$\boxed{\mathbf{E=\tfrac{r}{2}\dfrac{dB}{dt}\ (r<R)},\qquad \mathbf{E=\dfrac{R^2}{2r}\dfrac{dB}{dt}\ (r>R)}}$$
**(b)(ii)** $\boxed{\mathbf{Clockwise}}$: increasing out-of-page flux, so the induced field/current opposes with into-page field, which is clockwise.
**(b)(iii)** Straight line from 0 up to peak $\tfrac R2\,dB/dt$ at $r=R$, then falling as $1/r$ (nonzero outside), continuous at $r=R$.

> **[Figure]** E versus r: linear rise to a peak at r = R, then 1/r decay ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-13/figures/u13-wp-07_key_b.png))

**(c)** Only the flux inside $R$ counts: $\mathcal E=\pi R^2\,dB/dt=\boxed{\mathbf{1.1\times10^{-3}\ V}}$ (1.066 mV). $I=\mathcal E/R_{\rm ring}=\boxed{\mathbf{0.021\ A}}$, direction $\boxed{\mathbf{clockwise}}$.

**(d)** $E_P=\tfrac{R}{4}\dfrac{dB}{dt}=2.8\times10^{-3}$ V/m. $F=eE=\boxed{\mathbf{4.5\times10^{-22}\ N}}$, tangential and **counterclockwise** (electron is negative, opposite to $\vec E$).

**(e)** $\boxed{\mathbf{\text{Less}}}$. The emf is unchanged (same enclosed flux, since $3R>R$), but resistance is 1.5 times larger: $I=0.021/1.5=0.014$ A.

##### u13-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

###### Worked solution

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

###### Scoring guideline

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

###### Common mistakes (from Chief Reader commentary)
- Confusing inductor and capacitor behavior, for example concluding that no current flows once the inductor "blocks" it (CR 2008 Q2).
- Writing a final expression without the requested derivation (CR 2012 Q3).

###### Typical errors
- Assuming the inductor current jumps when the switch moves, or justifying the long-time behavior with "the inductor takes all the current" instead of stating that its potential difference is zero because the current is no longer changing.
- Using $Q=C\mathcal E$ for the capacitor's charge, as if the battery charged it directly. The battery is not in the $LC$ loop.
- Sketching a decaying exponential in Part C. With no resistance in the loop the oscillation does not decay.
- Starting the Part C curve at zero, which would require the inductor current to jump at $t=0$.
- Saying the period changes and concluding $\Delta V_{\max}$ "increases because it takes longer"; the period does double ($T\propto\sqrt C$), but that is not what the question asks.

##### Answer key: u13-wp-08 (Inductor that charges a capacitor), MR, 10 points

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

##### u13-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

###### Worked solution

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

###### Scoring guideline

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

###### Common mistakes (from Chief Reader commentary)
- Saying the induced current opposes the field or the flux, instead of the change in flux (CR 2010 Q3, CR 2022 Set 1 Q3).
- Naming "Lenz's law" or "right-hand rule" without showing how it applies (CR 2013 Q3, CR 2015 Q3).
- In the consistency part, treating the dissipated power (and so the drag force) as proportional to the emf rather than to its square (CR 2025 Q2, where few justified $P=\mathcal E^2/R$).
- Thinking that a loop sitting in a strong, constant field must have an induced current; constant flux induces nothing (CR 2022 Set 2).

###### Typical errors
- Counting only one edge at $x_f=5s/2$ and getting $Bsv/R$.
- Concluding that the current is zero at $x_f=5s/2$ because the net flux is zero there.
- Drawing the Part D force as negative or switching sign where the flux slope changes sign; the force needed always points in $+x$, against the magnetic drag.
- Drawing equal slopes on the falling and final rising parts of the flux graph.

##### Answer key: u13-wp-09 (Loop crossing two field regions), TBR, 12 points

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

##### u13-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

###### Worked solution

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

###### Scoring guideline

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

###### Common mistakes (from Chief Reader commentary)
- Describing a meter as "calculating" a quantity, or using the wrong instrument for a measurement; the meterstick measures $w$, the sensors measure $v$ and $\mathcal E$ (CR 2025 Q3).
- Changing more than one variable at a time in the procedure (CR 2025 Q3).
- Axis labels without units, or scales that are not in equal increments (CR 2025 Q3).
- Reading the slope from data points instead of from the best-fit line (CR 2011 Q3).

###### Typical errors
- Using the emf while the whole coil is inside the gap. The flux is then constant and the emf is zero.
- Using the solenoid's total number of turns instead of $n$ (turns per meter) in $B=\mu_0nI$.
- Using the circumference $2\pi r_2$ instead of the area $\pi r_2^2$, or forgetting to convert cm to m and mV to V.
- Forcing the line through the origin when the data show a small offset.

##### Answer key: u13-wp-10 (Measuring with induced emf), LAB, 10 points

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

### Drill answers

##### Answers: Enclosed charge by geometry

Checked with SymPy.

**1.** Uniform: $Q_{enc} = Q\,(r/R)^3$ while inside.
(a) $\boxed{Q/8}$  (b) the whole sphere is inside, so $\boxed{Q}$.

**2.** Uniform $\rho$, so $Q_{enc} = \rho\cdot\tfrac43\pi(r^3 - a^3)$ between the radii.
(a) $r$ is inside the empty hollow: $\boxed{0}$.
(b) $\tfrac43\pi(0.03^3-0.02^3)(6.0\times10^{-4}) = \boxed{4.8\times10^{-8}\ \text{C}}$ (48 nC).
(c) Stop at the outer radius: $\tfrac43\pi(0.04^3-0.02^3)(6.0\times10^{-4}) = \boxed{1.4\times10^{-7}\ \text{C}}$.

**3.** (a) Thin shell element $dV = 4\pi r'^2\,dr'$:
$$Q_{enc} = \int_0^r \rho_0\frac{r'}{R}\,4\pi r'^2\,dr' = \boxed{\frac{\pi\rho_0 r^4}{R}}$$
(b) Total $Q = \pi\rho_0R^3$. Ratio $(1/2)^4 = \boxed{1/16}$. Most of the charge is near the surface, because $\rho$ grows with $r$.

**4.** (a) A coaxial cylinder of radius $r$ and length $L$. By symmetry the field points straight out from the axis; it skims along the end caps (never through them), so the caps add no flux.
(b) Element $dV = 2\pi r' L\,dr'$:
$$Q_{enc} = \int_0^r \rho_0\Big(1-\frac{r'}{R}\Big)2\pi r'L\,dr' = \boxed{2\pi L\rho_0\Big(\frac{r^2}{2} - \frac{r^3}{3R}\Big)}$$
(c) Set $r = R$ and divide by $L$: $\boxed{\lambda = \pi\rho_0R^2/3}$.

**5.** (a) Charge sits between $-x$ and $+x$ through area $A$: $\boxed{Q_{enc} = 2\rho A x}$ for $x<d$, and $\boxed{2\rho A d}$ for $x>d$ (stops growing at the slab face).
(b) Use the symmetry: $Q_{enc} = 2\int_0^x \rho_0\frac{x'}{d}A\,dx' = \boxed{\rho_0 A x^2/d}$.

**6.** (a) $\int_a^r \frac{\alpha}{r'}4\pi r'^2\,dr' = 2\pi\alpha(r^2-a^2)$, so
$$\boxed{Q_{enc} = 2\pi\alpha(r^2 - a^2) - q}$$
(b) $E = 0$ outside needs $Q_{enc}(b) = 0$: $\boxed{\alpha = \dfrac{q}{2\pi(b^2-a^2)}}$.

**7.** (a) Student: $\tfrac43\pi\rho_0 r^4/R$. Correct: $\pi\rho_0 r^4/R$. Too large by a factor $\boxed{4/3}$.
(b) $\rho$ is not the same at every radius, so you cannot multiply one value of $\rho$ by the volume. Add up thin shells instead: $\int\rho\,4\pi r^2\,dr$. The student used the largest density inside the Gaussian sphere (the value at radius $r$) for all of the charge.
##### Answers: Field by region

Checked with SymPy.

> **[Figure]** Answer sketches for Problems 2, 3, 4 and 6 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/field_by_region_ans_sketches.png))

**1.** Inside, $Q_{enc}=0$, so $\boxed{E=0}$. Outside, $\boxed{E = kQ/r^2}$.
Jump at $R$: $\dfrac{Q}{4\pi\varepsilon_0R^2} - 0 = \dfrac{1}{\varepsilon_0}\cdot\dfrac{Q}{4\pi R^2} = \sigma/\varepsilon_0$. ✓

**2.** Inside: $Q_{enc} = Q r^3/R^3$, so $E\cdot4\pi r^2 = Q_{enc}/\varepsilon_0$ gives $\boxed{E = kQr/R^3}$. Outside: $\boxed{E = kQ/r^2}$.
Sketch: straight line from 0 up to $kQ/R^2$ at $R$, then a $1/r^2$ curve going down. **No jump.** The charge is spread through a volume, so there is no surface charge at $R$ and both formulas give $kQ/R^2$ there.

**3.** (a) $E=0$ in the conductor $b<r<c$, so the inner surface holds $\boxed{-2Q}$. Shell net $-Q$, so the outer surface holds $\boxed{+Q}$. The sphere's charge sits on its surface: $\boxed{+2Q}$ at $r=a$.
(b) $r<a$: $\boxed{0}$ (inside conductor). $a<r<b$: $\boxed{2kQ/r^2}$ outward. $b<r<c$: $\boxed{0}$. $r>c$: $\boxed{kQ/r^2}$ outward ($Q_{enc} = 2Q - Q$).
(c) See sketch. Jumps up by $2kQ/a^2$ at $a$, down to 0 at $b$, up to $kQ/c^2$ at $c$.

**4.** $r<a$: $\boxed{E_r = 0}$ (conductor).
$a<r<b$: $\boxed{E_r = +\lambda/(2\pi\varepsilon_0 r)}$ (outward). Use only the side of the Gaussian cylinder: $E\cdot2\pi rL = \lambda L/\varepsilon_0$.
$r>b$: $Q_{enc}/L = \lambda - 2\lambda$, so $\boxed{E_r = -\lambda/(2\pi\varepsilon_0 r)}$ (inward).
Sketch: zero, then a $1/r$ curve, then a jump at $b$ to the negative side. The size of the jump is $\lambda/(\pi\varepsilon_0 b) = |\sigma_b|/\varepsilon_0$.

**5.** Each sheet gives $|\sigma_{sheet}|/2\varepsilon_0$, pointing away from + and toward −.
- $x<0$: $-\dfrac{\sigma}{\varepsilon_0} + \dfrac{\sigma}{2\varepsilon_0} = \boxed{-\dfrac{\sigma}{2\varepsilon_0}}$
- $0<x<d$: $+\dfrac{\sigma}{\varepsilon_0} + \dfrac{\sigma}{2\varepsilon_0} = \boxed{+\dfrac{3\sigma}{2\varepsilon_0}}$
- $x>d$: $+\dfrac{\sigma}{\varepsilon_0} - \dfrac{\sigma}{2\varepsilon_0} = \boxed{+\dfrac{\sigma}{2\varepsilon_0}}$

Jumps: at $x=0$, $\tfrac32 - (-\tfrac12) = 2\sigma/\varepsilon_0$ ✓. At $x=d$, $\tfrac12 - \tfrac32 = -\sigma/\varepsilon_0$ ✓.

**6.** (a) $Q_{enc} = \pi\rho_0 r^4/R$ (from the $Q_{enc}$ drill). Total $Q_s = \pi\rho_0R^3$.
- $r<R$: $\boxed{E = \dfrac{\rho_0 r^2}{4\varepsilon_0R}}$
- $R<r<2R$: $\boxed{E = \dfrac{\rho_0R^3}{4\varepsilon_0 r^2}}$
- $r>2R$: $Q_{enc}=0$, so $\boxed{E=0}$

(b) See sketch. The curve rises like $r^2$ (flat at the origin, curving up) to $\rho_0R/4\varepsilon_0$ at $R$, with no jump there. It then falls as $1/r^2$ to $\rho_0R/16\varepsilon_0$ just inside $2R$ and drops to 0. That drop equals $|\sigma|/\varepsilon_0$ of the shell.

**7.** Reading the graph region by region:
- $0<r<R$: $E\propto r$, which is the uniform-sphere pattern. So there is a **uniform volume charge $+Q$** in $r<R$ ($E_0 = kQ/R^2$).
- At $r=R$: no jump, so **no surface charge**.
- $R<r<2R$: $E\propto 1/r^2$ with $kQ/(2R)^2 = E_0/4$ ✓, so **no charge** in this region.
- At $r=2R$: $E$ jumps up to $E_0/2 = kQ_{tot}/(2R)^2$, so $Q_{tot} = 2Q$. A **thin shell at $2R$ carries $+Q$**.
- $r>2R$: $1/r^2$, so **no more charge**.

$\boxed{\text{uniform } +Q \text{ in } r<R;\ \text{surface charge } +Q \text{ at } r=2R}$
##### Answers: Potential by integration, region by region

Checked with SymPy.

**1.** $r>R$: $V = -\int_\infty^r \dfrac{kQ}{r'^2}dr' = \boxed{kQ/r}$.
$r<R$: $E=0$, so there is nothing more to add: $V = V(R) - \int_R^r 0\,dr' = \boxed{kQ/R}$ (constant).

**2.** (a) $r>c$: $Q_{enc}=0$, so $E=0$ all the way in from infinity and $\boxed{V=0}$. Inside the shell metal, $E=0$ too, so still $\boxed{V=0}$.
(b) $V(r) = V(b) - \int_b^r \dfrac{kQ}{r'^2}dr' = \boxed{kQ\Big(\dfrac1r - \dfrac1b\Big)}$.
At $r=a$: $8.99\times10^9 (3.0\times10^{-9})\big(\tfrac{1}{0.02} - \tfrac{1}{0.05}\big) = \boxed{809\ \text{V}}$ (about 810 V).
(c) Sketch: flat at 809 V for $r<2$ cm, then a curve falling to 0 at $r=5$ cm, then flat at 0. There are no breaks anywhere.

> **[Figure]** E(r) and V(r) for Problem 2: E jumps at a and b; V is flat at 809 V inside the sphere, falls to 0 at b, flat at 0 beyond ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/potential_integration_ans_p2.png))

(d) $E=0$ means $V$ is **constant** there, not zero; the constant is the surface value, 809 V.

**3.** (a) Start from the surface value $kQ/R$ and integrate the inside field $kQr/R^3$:
$$V(r) = \frac{kQ}{R} - \int_R^r \frac{kQr'}{R^3}dr' = \boxed{\frac{kQ(3R^2 - r^2)}{2R^3}}$$
(b) $V(0) = \tfrac32\,kQ/R = 1.5(719\ \text{V}) = \boxed{1.08\ \text{kV}}$. $V(R/2) = \tfrac{11}{8}\,kQ/R = \boxed{989\ \text{V}}$.
Limit check: at $r=R$ the formula gives $kQ/R$ ✓, the same as the outside formula.

**4.** (a) $E\propto 1/r$, so $\int^\infty dr/r = \ln r$ grows without limit. The potential difference to infinity is infinite. (The charge itself also extends to infinity.)
(b) $V(r) = 0 - \int_b^r \dfrac{\lambda}{2\pi\varepsilon_0 r'}dr' = \boxed{\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{b}{r}}$.
(c) $V(a)-V(3a) = 2k\lambda\ln 3 = 2(8.99\times10^9)(2.0\times10^{-9})(1.099) = \boxed{39.5\ \text{V}}$.

**5.** (a) $V(R) = -\int_\infty^R \dfrac{\rho_0R^3}{4\varepsilon_0 r^2}dr = \boxed{\dfrac{\rho_0R^2}{4\varepsilon_0}}$.
(b) $V(0) = V(R) - \int_R^0 \dfrac{\rho_0 r^2}{4\varepsilon_0R}dr = \dfrac{\rho_0R^2}{4\varepsilon_0} + \dfrac{\rho_0R^2}{12\varepsilon_0} = \boxed{\dfrac{\rho_0R^2}{3\varepsilon_0}}$.
Watch the limits: going from $R$ inward to $0$, the integral is negative, so $V$ rises toward the centre. That fits, since $E$ points outward.

**6.** (a) The shell is neutral, but $+q$ is on its outer surface, so outside it looks like a point charge: $r>b$: $\boxed{V = kq/r}$. In the metal, $E=0$: $\boxed{V = kq/b}$.
(b) $V(r) = \dfrac{kq}{b} - \int_a^r\dfrac{kq}{r'^2}dr' = \boxed{kq\Big(\dfrac1r - \dfrac1a + \dfrac1b\Big)}$. At $a/2$: $\boxed{kq\Big(\dfrac1a + \dfrac1b\Big)}$.
(c) The induced charges ($-q$ at $r=a$, $+q$ at $r=b$) also add to the potential inside. Each induced shell produces zero field inside it (Gauss's law), and the field is also zero inside the conductor's material, but their potentials still add: they contribute the constant $-kq/a + kq/b$. Equivalently, the integral must pass through every region from infinity, including the shell.
##### Answers: Conductors, induced charge and grounding

Checked with SymPy.

**1.** Inner $\boxed{-3.0\ \mu\text{C}}$, outer $\boxed{+3.0\ \mu\text{C}}$, $\boxed{E=0}$ in the metal.
A Gaussian surface inside the metal has $E=0$, so $Q_{enc}=0$. The inner surface must therefore cancel the $+3.0$. The shell is neutral overall, so $+3.0$ appears on the outside.

**2.** (a) Gaussian surface: a closed surface lying wholly in the metal. $E=0$ there, so $Q_{enc}=0$, and the inner surface holds $\boxed{-6.0\ \mu\text{C}}$. The net is $-4.0$, so the outer surface holds $-4.0-(-6.0) = \boxed{+2.0\ \mu\text{C}}$.
(b) The **inner** charge is uneven: it gathers on the wall nearest the off-centre charge. The **outer** charge is even, because the metal shields the outside from the cavity, so the outer charge spreads as if alone on a sphere.

**3.** (a) Grounding makes $V_{shell}=0$. Outside, $V = kQ_{outer}/r$, so $Q_{outer} = 0$. The inner surface is still forced by Gauss: $\boxed{\text{inner } -6.0\ \mu\text{C},\ \text{outer } 0}$. The shell's net charge is now $-6.0\ \mu$C, which is not zero.
(b) The outer surface goes from $+2.0$ to $0$, so $\boxed{2.0\ \mu\text{C}}$ moves. **Electrons move from the ground onto the shell.**
(c) The net charge $-6.0\ \mu$C is trapped once the wire is gone. With no charge in the cavity, the inner surface holds 0: $\boxed{\text{inner } 0,\ \text{outer } -6.0\ \mu\text{C}}$.

**4.** (a) Equal $V$: $kQ_1/R_1 = kQ_2/R_2$, so $Q\propto R$. Total $8.0$ nC split $1:3$: $\boxed{Q_1 = 2.0\ \text{nC},\ Q_2 = 6.0\ \text{nC}}$.
(b) $V = kQ_1/R_1 = (8.99\times10^9)(2.0\times10^{-9})/0.020 = \boxed{899\ \text{V}}$.
(c) $E = kQ/R^2 = V/R$, so $E_1/E_2 = R_2/R_1 = \boxed{3}$. The small sphere has the stronger surface field.
(d) **Down**. $U_i = \tfrac12 kQ^2/R_1 = 14.4\ \mu$J and $U_f = \tfrac12 Q_{tot}V = 3.6\ \mu$J, so $\boxed{10.8\ \mu\text{J}}$ is lost (as heat and radiation in the wire).

**5.** $\boxed{\text{positive, spread over the whole outer surface}}$.
The rod repels electrons in the sphere. While grounded, some electrons are pushed off into the ground (the sphere stays at $V=0$ with a positive near side). Removing the wire first traps the deficit of electrons. When the rod leaves, the net $+$ charge spreads evenly over the surface.

**6.** (a) Grounding sets $V_{inner}=0$, not $Q=0$. The charged shell raises the potential of everything inside it by $kQ_{shell}/b$. The inner sphere needs some negative charge to bring its potential back down to 0.
(b) $V_{inner} = \dfrac{kq}{a} + \dfrac{kQ}{b} = 0$, so $q = -Q\dfrac{a}{b} = -9.0\cdot\dfrac{3}{9} = \boxed{-3.0\ \text{nC}}$.
(c) Inner face $\boxed{+3.0\ \text{nC}}$, outer face $9.0 - 3.0 = \boxed{+6.0\ \text{nC}}$.
$V_{shell} = k(Q+q)/b = (8.99\times10^9)(6.0\times10^{-9})/0.090 = \boxed{599\ \text{V}}$.

**7.** Joined, the sphere and shell form one conductor. All the excess charge goes to the outer surface:
$\boxed{\text{sphere } 0,\ \text{inner surface } 0,\ \text{outer surface } +3Q,\ E_{gap}=0}$.
Check: if the sphere kept any charge, there would be a field in the gap and a $\Delta V$ between two parts of one conductor, which cannot be.
##### Answers: Isolated vs. connected capacitors

Checked with SymPy.

First step every time: **What is fixed?**

**1.** Isolated, so $Q$ is fixed. $C\to C/2$.
$\boxed{Q\times1,\ \Delta V\times2,\ E\times1,\ U\times2}$
$E = \sigma/\varepsilon_0$ depends only on $Q/A$, so it does not change. Use $U = Q^2/2C$, since $Q$ is the fixed quantity.

**2.** Connected, so $\Delta V$ is fixed. $C\to C/2$.
$\boxed{Q\times\tfrac12,\ \Delta V\times1,\ E\times\tfrac12,\ U\times\tfrac12}$
$E = \Delta V/d$. Use $U = \tfrac12 C\Delta V^2$.

**3.** The switch is open, so the battery is *not* connected and $Q$ is fixed. $C\to3C$.
$\boxed{Q\times1,\ \Delta V\times\tfrac13,\ E\times\tfrac13,\ U\times\tfrac13}$. The voltmeter reads $9.0/3 = \boxed{3.0\ \text{V}}$.
Typical error: seeing the battery and holding $\Delta V$ at 9.0 V.

**4.** (a) Charge is shared, total $Q = (4.0)(12) = 48\ \mu$C. The two capacitors end at the same $\Delta V$:
$\Delta V = 48/(4.0+2.0) = \boxed{8.0\ \text{V}}$, $Q_4 = \boxed{32\ \mu\text{C}}$, $Q_2 = \boxed{16\ \mu\text{C}}$.
(b) Before: $\tfrac12(4.0)(12)^2 = 288\ \mu$J. After: $\tfrac12(6.0)(8.0)^2 = 192\ \mu$J. $\boxed{96\ \mu\text{J lost}}$ (one third), as heat and radiation in the wires.

**5.** $Q$ is fixed and $C\to10$ pF. $U = Q^2/2C$:
$U_i = \dfrac{(200\times10^{-12})^2}{2(20\times10^{-12})} = 1.0$ nJ, $U_f = 2.0$ nJ.
$W_{ext} = \Delta U = \boxed{+1.0\ \text{nJ}}$. The plates attract, so you must pull.

**6.** $\Delta V = 10$ V is fixed and $C\to10$ pF.
(a) $Q$: $200 \to 100$ pC, so $\boxed{\Delta Q = -100\ \text{pC}}$. $U$: $1.0\to0.5$ nJ, so $\boxed{\Delta U = -0.5\ \text{nJ}}$.
(b) Charge is pushed back *into* the battery: $W_{batt} = \Delta Q\,\mathcal{E} = -1.0$ nJ done by the battery, so $\boxed{+1.0\ \text{nJ}}$ is done **on** the battery (it gains energy).
(c) Energy balance: $W_{ext} + W_{batt} = \Delta U$, so $W_{ext} = -0.5 - (-1.0) = \boxed{+0.5\ \text{nJ}}$. It is positive: the plates still attract, so you still pull, even though $U$ goes down.

**7.** (a) $S$ is open, so $Q$ is fixed and $C\to2C$. The reading is $9.0/2 = \boxed{4.5\ \text{V}}$. $U = Q^2/2C$ **goes down** (halves). The attracting plates do positive work as they come together.
(b) Closing $S$ reconnects the battery, so the reading is $\boxed{9.0\ \text{V}}$. With $C$ now doubled, $Q = 2C\mathcal{E}$, which is $\boxed{\text{twice}}$ the original charge. The extra charge flows from the battery.
##### Answers: Partly filled capacitors

Checked with SymPy.

**Rule:** layers stacked across the gap → **series** (the same $Q$ passes through each layer). Pieces side by side → **parallel** (the same $\Delta V$ across each piece).

**1.** $\boxed{C = \kappa C_0}$.

**2.** **Series.** Each layer is a capacitor with gap $d/2$: $C_{air} = 2C_0$ and $C_\kappa = 2\kappa C_0$.
$$\frac1C = \frac{1}{2C_0} + \frac{1}{2\kappa C_0}\ \Rightarrow\ \boxed{C = \frac{2\kappa}{\kappa+1}C_0}$$
For $\kappa=3$: $\boxed{C = 1.5\,C_0}$.

**3.** **Parallel.** Each half has area $A/2$ and the full gap: $C_{air} = C_0/2$ and $C_\kappa = \kappa C_0/2$.
$\boxed{C = \dfrac{(1+\kappa)}{2}C_0}$. For $\kappa=3$: $\boxed{C = 2C_0}$.
Same $\kappa$ and same volume of dielectric as Problem 2, but a larger $C$.

**4.** (a) Without: $C_0 = \dfrac{(8.85\times10^{-12})(0.020)}{0.0040} = \boxed{44\ \text{pF}}$. With: the field is zero inside the metal, so the effective gap is $d - t = 3.0$ mm:
$C = \dfrac{\varepsilon_0A}{d-t} = \boxed{59\ \text{pF}}$.
(b) **No.** The two air gaps are in series and their thicknesses always add to $d-t$, so $C = \varepsilon_0A/(d-t)$ wherever the slab sits.

**5.** $\kappa\to\infty$: $C\to\boxed{2C_0}$. This is a metal slab of thickness $d/2$, which matches Problem 4's rule: $\varepsilon_0A/(d/2) = 2C_0$ ✓.
$\kappa\to1$: $C\to\boxed{C_0}$, because the "dielectric" is just air ✓.

**6.** Isolated, so $Q$ is fixed, and the free $\sigma = Q/A$ is the same over the whole plate.
(a) $E_{air} = \dfrac{Q}{\varepsilon_0A} = \dfrac{6.0\times10^{-9}}{(8.85\times10^{-12})(0.010)} = \boxed{6.8\times10^4\ \text{V/m}}$. $E_\kappa = E_{air}/\kappa = \boxed{1.7\times10^4\ \text{V/m}}$.
(b) Add the layers: $\Delta V = E_{air}(d/2) + E_\kappa(d/2) = 67.8 + 16.9 = \boxed{85\ \text{V}}$.
$C = Q/\Delta V = \boxed{71\ \text{pF}}$. Check: $\tfrac{2(4)}{5}C_0 = 1.6(44.3\ \text{pF}) = 71$ pF ✓.

**7.** The left half is in parallel with the right half. The right half is a series stack.
- Left (area $A/2$, full gap, $\kappa_1$): $\kappa_1 C_0/2$.
- Right: air layer $\varepsilon_0(A/2)/(d/2) = C_0$ in series with $\kappa_2 C_0$, which gives $\dfrac{\kappa_2}{1+\kappa_2}C_0$.

$$\boxed{C = \Big(\frac{\kappa_1}{2} + \frac{\kappa_2}{1+\kappa_2}\Big)C_0}$$
For 3 and 2: $1.5 + 0.667 = \boxed{\tfrac{13}{6}C_0 \approx 2.17\,C_0}$.

**8.** (a) **Equal**: both halves have the same $\Delta V$ across the same gap, so $E = \Delta V/d$ in each.
(b) The free $\sigma$ over the dielectric half is **$\kappa$ times** larger. The dielectric's bound charge cancels part of the field, so more free charge is needed for the same $E$.
(c) $C$ increases at fixed $\Delta V$, so $Q = C\Delta V$ increases. Charge flows **out of the battery onto the plates**.
##### Answers: Linearizing data

Checked with SymPy.

**Method:** (1) write the physics equation, (2) match it to $y = mx + b$, (3) state slope and intercept in symbols, (4) convert units before solving.

**1.** (a) $E = \dfrac{\lambda}{2\pi\varepsilon_0}\cdot\dfrac1r$. Graph $\boxed{E \text{ vs } 1/r}$. Slope $= \lambda/2\pi\varepsilon_0 = 2k\lambda$, intercept $= 0$.
(b) $\lambda = \dfrac{27.0}{2(8.99\times10^9)} = \boxed{1.5\ \text{nC/m}}$. Units check: (V/m)/(1/m) = V ✓. Expected intercept: $\boxed{0}$.

**2.** (a) Graph $\boxed{C \text{ vs } 1/d}$. Slope $= \varepsilon_0A$, intercept $= C_s$.
(b) Convert: $177\ \text{pF·mm} = 177\times10^{-12}\ \text{F}\times10^{-3}\ \text{m} = 1.77\times10^{-13}\ \text{F·m}$.
$A = \dfrac{1.77\times10^{-13}}{8.85\times10^{-12}} = \boxed{0.020\ \text{m}^2}$. $\boxed{C_s = 12\ \text{pF}}$.

**3.** $V = kQ\cdot\frac1r$, so slope $= kQ$. Convert: $450\ \text{V·cm} = 4.50\ \text{V·m}$.
$Q = 4.50/(8.99\times10^9) = \boxed{5.0\times10^{-10}\ \text{C}}$ (0.50 nC).

**4.** (a) Energy: $|q|\Delta V = \tfrac12mv^2$, so $v^2 = \dfrac{2|q|}{m}\Delta V$. This is a line through the origin with $\boxed{\text{slope} = 2|q|/m}$.
(b) Convert: $3.52\times10^5\ (\text{km/s})^2/\text{V}\times10^6 = 3.52\times10^{11}\ \text{m}^2/(\text{s}^2\text{·V})$.
$|q|/m = 1.76\times10^{11}\ \text{C/kg}$, which is $\boxed{\text{an electron}}$ ($e/m_e$).

**5.** (a) $F = kq^2\cdot\dfrac{1}{r^2}$. Graph $\boxed{F \text{ vs } 1/r^2}$; slope $= kq^2$.

| $1/r^2$ (m$^{-2}$) | 1111 | 625 | 400 | 278 | 204 | 156 |
|---|---|---|---|---|---|---|

(b) Use two points **on the line**, not data points, for example $(200, 4.7)$ and $(1000, 23.0)$:
slope $= \dfrac{23.0-4.7}{800} = 0.0229\ \text{mN·m}^2 = \boxed{2.3\times10^{-5}\ \text{N·m}^2}$ (accept $2.2$–$2.4\times10^{-5}$).

> **[Figure]** F vs 1/r^2: six data points close to a straight best-fit line; two points read from the line marked at (200, 4.7) and (1000, 23.0) ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/linearization_ans_p5.png))

Axes need quantity and unit, an even scale that does not follow the data values, and a line drawn through the scatter.

(c) $q = \sqrt{\text{slope}/k} = \sqrt{2.29\times10^{-5}/8.99\times10^9} = \boxed{5.0\times10^{-8}\ \text{C}}$ (50 nC; accept 48–52 nC).
(d) The intercept is about $+0.2$ mN, so every reading has the same small extra amount. Possible causes: the balance was not zeroed, or air currents. A constant offset moves the line up but **does not change the slope**, so $q$ is unaffected. (Another source of error: charge leaking away over time, or the charges not acting as points at small $r$.)

**6.** (a) $Q$ is fixed, so $E_{air} = Q/\varepsilon_0A$ and $E_\kappa = E_{air}/\kappa$.
$$\Delta V = E_{air}(d-t) + \frac{E_{air}}{\kappa}t = \frac{Qd}{\varepsilon_0A} - \frac{Q}{\varepsilon_0A}\Big(1-\frac1\kappa\Big)t$$
Intercept $= Qd/\varepsilon_0A$ (the empty capacitor). Slope $= -\dfrac{Q}{\varepsilon_0A}(1-1/\kappa)$.
(b) slope ÷ intercept $= -(1-1/\kappa)/d$. So $1 - 1/\kappa = \dfrac{(35\ \text{V/mm})(4.0\ \text{mm})}{200\ \text{V}} = 0.70$, giving $\boxed{\kappa = 3.3}$.
$Q = \varepsilon_0A\cdot\dfrac{200\ \text{V}}{0.0040\ \text{m}} = (8.85\times10^{-12})(0.010)(5.0\times10^4) = \boxed{4.4\ \text{nC}}$.

**7.** (a) $E = Cr^n$ gives $\ln E = \ln C + n\ln r$, so the slope is $n \approx -1$. This means $\boxed{E\propto 1/r}$: the object behaves like a **long line or cylinder** of charge. A small sphere would give $-2$, and a large sheet would give $0$.
(b) The intercept is $\ln(2k\lambda)$, so $2k\lambda = e^{4.20} = 66.7$ V, and $\lambda = \dfrac{66.7}{2(8.99\times10^9)} = \boxed{3.7\ \text{nC/m}}$.
##### Answers: Justify without equations

Rankings checked with SymPy.

Each answer gives a **model answer** (2–4 sentences), the **ideas a rubric would reward**, and a **typical weak answer** that would lose the point.

---

**1. Flux: stays the same. Field: changes.**
*Model:* By Gauss's law, the total flux through a closed surface depends only on the enclosed charge, which is still $+Q$. The outside charge's field lines enter the sphere and leave it again, so it adds zero net flux. Its field does change the field at points on the sphere.
*Rubric rewards:* (1) Gauss's law: flux set by enclosed charge only. (2) Enclosed charge unchanged. (3) Field at the surface changes, but outside-charge lines go in and out.
*Weak:* "Flux stays the same because the sphere didn't change." This gives no principle.

**2. (a) $Q_{3R} > Q_{2R} > Q_R$. (b) all equal. (c) $E_R > E_{2R} > E_{3R}$.**
*Model:* Joined conductors reach the same potential, so (b) is a three-way tie. Since $V$ grows with charge and falls with radius, the bigger sphere must hold more charge, in proportion to its radius. The surface field grows with charge but falls with the square of the radius, so the radius wins and the smallest sphere has the strongest field.
*Rubric rewards:* (1) Equal potential for connected conductors (tie stated). (2) Charge proportional to radius. (3) Surface field ∝ $1/R$, so the ranking reverses.
*Weak:* Giving the rankings with no tie, or "bigger sphere has more room for charge."

**3. Increases.**
*Model:* The capacitor is isolated, so the plate charge is fixed and the field between the plates stays the same. Energy is stored in the field, and the field now fills a larger volume, so the energy increases. This agrees with the work you do: the plates attract, so pulling them apart takes positive work.
*Rubric rewards:* (1) $Q$ fixed because isolated. (2) $E$ unchanged and field volume larger (or energy density × volume). (3) Positive external work against attraction.
*Weak:* "Energy increases because capacitance decreases." That holds only at fixed $Q$, and the answer never says $Q$ is fixed.

**4. Zero.**
*Model:* The rod pulls the box's free electrons toward the near side, and they move until the induced charge cancels the rod's field everywhere inside the metal. The walls are then one equipotential, and the cavity holds no charge, so no field lines can exist inside it. The box shields its inside from outside charges.
*Rubric rewards:* (1) Induced charge rearrangement in the conductor. (2) Equilibrium: $E=0$ in the metal. (3) No charge inside plus walls all at one potential means $E = 0$ in the cavity.
*Weak:* "Metal blocks fields." This names no mechanism.

**5. Moves to the right. Kinetic energy increases.**
*Model:* The field points toward lower potential, which is to the left. The electron is negative, so the force on it is opposite the field, to the right. The force and the motion point the same way, so the field does positive work, and the kinetic energy increases. Equivalently, a negative charge moving to higher potential loses potential energy.
*Rubric rewards:* (1) $\vec E$ points toward decreasing $V$. (2) The force on a negative charge is opposite $\vec E$. (3) Energy: positive work, or $U = qV$ falls for negative $q$, so $K$ rises.
*Weak:* "It moves toward higher potential because potential increases." This restates the claim.

**6. (a) X's is greater than Y's (Y's is zero). (b) Equal.**
*Model:* (a) The conductor's charge sits on its surface and the field in the metal is zero, but a Gaussian sphere at $R/2$ in the insulator encloses part of the charge, so its field is not zero. (b) At $2R$ a Gaussian sphere encloses all of $Q$ for both, and both are spherically symmetric, so by Gauss's law the fields are equal, that of a point charge $Q$.
*Rubric rewards:* (1) Conductor: charge on surface, $E=0$ inside. (2) Insulator: nonzero enclosed charge at $R/2$. (3) Same enclosed charge and same symmetry give the same field outside.
*Weak:* "The conductor has a stronger field because conductors carry charge better."

**7. Greater at the pointed end.**
*Model:* In equilibrium the whole conductor is at one potential. A strongly curved region acts like a small sphere and a gently curved one like a large sphere, and at equal potential the smaller sphere has the higher charge density. So charge crowds at the point, and the field there is strongest.
*Rubric rewards:* (1) The surface is an equipotential. (2) Small radius of curvature means higher $\sigma$ for the same $V$ (link to the joined-spheres result). (3) Larger $\sigma$ means larger surface field at the tip.
*Weak:* "Charges repel, so they are pushed to the tip." This is incomplete: it does not say why the tip and not the round end.
##### Answers: Kirchhoff's rules and RC circuits

Checked with SymPy.

Sign rule used throughout: going through a battery from $-$ to $+$ is $+\mathcal{E}$. Going through a resistor *with* the current is $-IR$. Going from the $+$ plate to the $-$ plate of a capacitor is $-q/C$.

**1.** Start at the $-$ terminal and go with the current: $+9.0$ V (emf), $-I(0.50)$ (internal), $-I(4.0)$ (external), back to start.
$9.0 - 0.50I - 4.0I = 0$, so $\boxed{I = 2.0\ \text{A}}$. The changes are $+9.0$, $-1.0$, $-8.0$ V, which add to zero ✓.
Terminal voltage $= \mathcal{E} - Ir = \boxed{8.0\ \text{V}}$.

**2.** Junction at the top node: $I_1 = I_2 + I_3$.
Left loop (battery, $R_1$, $R_2$): $12 - 2.0I_1 - 6.0I_2 = 0$.
Right loop ($R_2$ up, $R_3$ down): $+6.0I_2 - 3.0I_3 = 0$, so $I_3 = 2I_2$.
Then $I_1 = 3I_2$ and $12 = 6I_2 + 6I_2$:
$\boxed{I_2 = 1.0\ \text{A},\ I_3 = 2.0\ \text{A},\ I_1 = 3.0\ \text{A}}$. Check: $R_1$ drops 6.0 V and the parallel pair drops 6.0 V, total 12 V ✓.

**3.** (a) Go around in the direction of the current: $\mathcal{E} - IR - q/C = 0$ with $I = dq/dt$:
$\boxed{\mathcal{E} = R\dfrac{dq}{dt} + \dfrac{q}{C}}$. (Asked to *write* it, so stop here.)
(b) $\tau = RC = (50\times10^3)(20\times10^{-6}) = \boxed{1.0\ \text{s}}$. At $t=0$, $q=0$ so the capacitor acts as a wire: $I_0 = 12/50\,000 = \boxed{0.24\ \text{mA}}$. Final: $I=0$, $\Delta V_C = 12$ V, $Q = C\mathcal{E} = \boxed{240\ \mu\text{C}}$.
(c) $q(\tau) = Q(1-e^{-1}) = 0.632(240) = \boxed{152\ \mu\text{C}}$. Half: $1 - e^{-t/\tau} = \tfrac12$, so $t = \tau\ln2 = \boxed{0.69\ \text{s}}$.

**4.** (a) Only the $20\ \text{k}\Omega$ resistor is in the discharge loop. The battery and the $50\ \text{k}\Omega$ resistor no longer matter.
$\tau = (20\times10^3)(20\times10^{-6}) = \boxed{0.40\ \text{s}}$, $I_0 = 12/20\,000 = \boxed{0.60\ \text{mA}}$.
Typical error: keeping $\tau = 1.0$ s from the charging circuit.
(b) $12e^{-t/0.40} = 3.0$, so $t = 0.40\ln4 = \boxed{0.55\ \text{s}}$.
(c) All the stored energy ends up in the resistor: $\tfrac12CV^2 = \tfrac12(20\times10^{-6})(12)^2 = \boxed{1.44\ \text{mJ}}$.

**5.** (a) $V_C = V_0e^{-t/RC}$, so $\ln V_C = \ln V_0 - t/RC$. That is a line with slope $-1/RC$ and intercept $\ln V_0$.
$RC = 1/2.5 = 0.40$ s, so $R = 0.40/(40\times10^{-6}) = \boxed{10\ \text{k}\Omega}$. $V_0 = e^{2.20} = \boxed{9.0\ \text{V}}$.
(b) $RC$ doubles, so the slope halves: $\boxed{-1.25\ \text{s}^{-1}}$. The intercept depends only on $V_0$, so it stays $\boxed{2.20}$ if the capacitor starts at the same voltage.

**6.** (a) At $t=0$ the capacitor acts as a wire, so $R_2$ ($8.0\ \Omega$) is in parallel with $R_3$ ($4.0\ \Omega$): $R_{\parallel} = 8/3\ \Omega$.
$I_1 = 12/(4 + 8/3) = \boxed{1.8\ \text{A}}$. $\Delta V_{ab} = 1.8\times 8/3 = 4.8$ V, so $I_2 = \boxed{0.60\ \text{A}}$ and $I_3 = \boxed{1.2\ \text{A}}$.
(b) After a long time the capacitor acts as an open circuit, so $\boxed{I_3 = 0}$ and $R_1$, $R_2$ are in series: $\boxed{I_1 = I_2 = 1.0\ \text{A}}$.
No current in $R_3$ means no drop across it, so $\Delta V_C = \Delta V_{R_2} = \boxed{8.0\ \text{V}}$ and $Q = (50\ \mu\text{F})(8.0) = \boxed{400\ \mu\text{C}}$.

**7.** (a) With the battery replaced by a wire, the capacitor sees $R_3$ in series with ($R_1\parallel R_2$):
$R_{eq} = 4.0 + \dfrac{(4.0)(8.0)}{12} = \dfrac{20}{3}\ \Omega$, so $\tau = \dfrac{20}{3}(50\times10^{-6}) = \boxed{333\ \mu\text{s}}$.
Typical error: using $R_1+R_2+R_3$ or $R_3$ alone.
(b) With $S$ open, $R_1$ carries no current. The capacitor discharges through $R_3$ and $R_2$ in series:
$\tau' = (12\ \Omega)(50\ \mu\text{F}) = \boxed{600\ \mu\text{s}}$. The capacitor starts at 8.0 V, so $I_{R_2} = 8.0/12 = \boxed{0.67\ \text{A}}$.
(c) $\boxed{R_3}$. While charging, current went from $a$ down through $R_3$ onto the top ($+$) plate. Now the $+$ plate pushes current back up through $R_3$ to $a$, and then down through $R_2$. So the current in $R_2$ keeps its direction (it drops from 1.0 A to 0.67 A), and the current in $R_3$ reverses.

**8.** (a) Junction at $a$: $I_1 = I_2 + I_3$, with $I_3 = dq/dt$.
Left loop: $\mathcal{E} - I_1R_1 - I_2R_2 = 0$.
Right loop (down $R_3$ and $C$, up $R_2$): $I_2R_2 - I_3R_3 - q/C = 0$.
From the left loop with $I_2 = I_1 - I_3$: $I_1 = \dfrac{\mathcal{E} + I_3R_2}{R_1+R_2}$, so $I_2 = \dfrac{\mathcal{E} - I_3R_1}{R_1+R_2}$. Put this into the right loop:
$$\left(R_3 + \frac{R_1R_2}{R_1+R_2}\right)\frac{dq}{dt} + \frac{q}{C} = \frac{R_2}{R_1+R_2}\,\mathcal{E}$$
(b) $\boxed{R_{eq} = R_3 + \dfrac{R_1R_2}{R_1+R_2} = \dfrac{20}{3}\ \Omega}$, the same as 7(a). $\boxed{V_0 = \dfrac{R_2\,\mathcal{E}}{R_1+R_2} = 8.0\ \text{V}}$, the same as the final $\Delta V_C$ in 6(b). The circuit behaves like a single 8.0 V battery in series with $20/3\ \Omega$.
(c) $I_3 = \dfrac{V_0}{R_{eq}}e^{-t/\tau} = 1.2e^{-t/\tau}$ A. Then $I_1 = \dfrac{12 + 8.0\,I_3}{12}$:
$\boxed{I_1(t) = 1.0 + 0.80\,e^{-t/\tau}\ \text{A}}$, with $\tau = 333\ \mu$s.
Check: $t=0$ gives 1.8 A ✓ (6a). $t\to\infty$ gives 1.0 A ✓ (6b).
##### Answers: Ampère's-law loops

Checked with SymPy.

> **[Figure]** Answer sketches for Problems 4, 5, 7 and 8 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/ampere_loops_ans_sketches.png))

**1.** (a) Use a circle of radius $2.0$ cm centred on the wire, in a plane perpendicular to it. Every point on the circle is the same distance from the wire, so $B$ has the same size everywhere on it. $\vec B$ circles the wire, so it is tangent to the loop. Then $\oint\vec B\cdot d\vec\ell = B(2\pi r)$:
$B = \dfrac{\mu_0I}{2\pi r} = \dfrac{(4\pi\times10^{-7})(5.0)}{2\pi(0.020)} = \boxed{5.0\times10^{-5}\ \text{T}}$.
(b) Square: it encloses the wire, so $\oint = \mu_0I = \boxed{6.3\times10^{-6}\ \text{T·m}}$, whatever the loop's shape.
Off-centre circle: it encloses no current, so $\oint = \boxed{0}$. But $B$ is **not** zero on it (about $20\ \mu$T). The contributions from opposite sides of the circle cancel in the integral.

**2.** Curl the fingers along the arrow (CCW), and the thumb points out of the page, so ⊙ counts as $+$.
$\oint\vec B\cdot d\vec\ell = \mu_0(+4.0 - 6.0) = \boxed{-2.5\times10^{-6}\ \text{T·m}}$.
The $3.0$ A wire **does** change $\vec B$ at points on the loop, but it adds **nothing** to the integral, because it is not enclosed.

**3.** (a) Take a rectangle with long sides of length $\ell$ parallel to the axis, one inside and one outside. Outside, $B\approx0$. On the short sides, $\vec B\perp d\vec\ell$ (inside) or $B=0$ (outside). The rectangle encloses $n\ell$ turns:
$B\ell = \mu_0 n\ell I$, so $B = \mu_0nI = (4\pi\times10^{-7})(2000)(1.5) = \boxed{3.8\times10^{-3}\ \text{T}}$.
A rectangle entirely inside encloses no current. So $B_1\ell - B_2\ell = 0$, which means $B$ is the same at any distance from the axis: the field inside is **uniform**.
(b) Use a circle of radius $r$ inside the core. It encloses $N$ wires, each carrying $I$ the same way: $B(2\pi r) = \mu_0NI$, so $B = \mu_0NI/2\pi r$.
$B(10\ \text{cm}) = \boxed{2.0\times10^{-3}\ \text{T}}$, $B(15\ \text{cm}) = \boxed{1.3\times10^{-3}\ \text{T}}$.
Hole: a circle there encloses no current, so $\boxed{B=0}$. Outside: the circle encloses $N$ wires going one way and $N$ going back, so $I_{enc}=0$ and $\boxed{B=0}$.

**4.** Inside: $I_{enc} = I r^2/R^2$, so $B = \dfrac{\mu_0Ir}{2\pi R^2}$. Outside: $B = \dfrac{\mu_0I}{2\pi r}$.
$B(1.0\ \text{mm}) = \boxed{4.0\times10^{-4}\ \text{T}}$, $B(2.0\ \text{mm}) = \boxed{8.0\times10^{-4}\ \text{T}}$, $B(4.0\ \text{mm}) = \boxed{4.0\times10^{-4}\ \text{T}}$.
$\boxed{r = R/2 \text{ and } r = 2R \text{ have the same } B}$. In general $r_{in}r_{out} = R^2$ gives equal fields. Sketch: a straight line up to the peak at $R$, then a $1/r$ curve, with no jump.

**5.** Take CCW as positive.
(a) $r<a$: $\boxed{B = \dfrac{\mu_0Ir}{2\pi a^2}}$ CCW. $a<r<b$: $\boxed{B = \dfrac{\mu_0I}{2\pi r}}$ CCW. $r>b$: $I_{enc} = I - 2I = -I$, so $\boxed{B = \dfrac{\mu_0I}{2\pi r}}$ **clockwise**.
(b) At $Q$ (on $+x$), CCW points $\boxed{+y}$. At $P$ the net current is into the page, so $\vec B$ is CW and points $\boxed{-y}$.
(c) The shell would have to carry $\boxed{I \text{ into the page}}$, so that $I_{enc} = 0$ outside.
Typical error: assuming $B=0$ outside every coax.

**6.** (a) Pair each strip of current at $+x'$ with one at $-x'$. Their $x$-components of $\vec B$ cancel and their $y$-components add, so $\vec B$ is along $\pm y$. At $x=0$ the slab is the same on both sides, so the two halves cancel and $B=0$. Also $\vec B(-x) = -\vec B(x)$.
Loop: a rectangle in the $xy$-plane, with sides of length $\ell$ parallel to $y$ at $+x$ and $-x$, and sides parallel to $x$. On the $x$-sides $\vec B\perp d\vec\ell$, so they give nothing. Both $y$-sides give $+B\ell$.
(b) $|x|<d$: $2B\ell = \mu_0J(2x\ell)$, so $\boxed{B = \mu_0J|x|}$. $|x|>d$: the loop encloses the full thickness, so $2B\ell = \mu_0J(2d\ell)$ and $\boxed{B = \mu_0Jd}$, which is uniform.
(c) The current is out of the page, so $\vec B$ goes CCW around it: $\boxed{+y \text{ for } x>d,\ -y \text{ for } x<-d}$. This is the same right-hand rule as for a wire at the origin.
(d) $B = (4\pi\times10^{-7})(2.0\times10^6)(1.0\times10^{-3}) = \boxed{2.5\times10^{-3}\ \text{T}}$.

**7.** (a) $I_{enc} = \displaystyle\int_0^r J_0\left(1-\frac{s}{R}\right)2\pi s\,ds = \boxed{2\pi J_0\left(\frac{r^2}{2} - \frac{r^3}{3R}\right)}$. At $r = R$: $\boxed{I = \dfrac{\pi J_0R^2}{3}}$.
(b) Inside: $B(2\pi r) = \mu_0I_{enc}$, so $\boxed{B = \mu_0J_0\left(\dfrac{r}{2} - \dfrac{r^2}{3R}\right)}$. Outside: $\boxed{B = \dfrac{\mu_0J_0R^2}{6r}}$.
(c) $\dfrac{dB}{dr} = \mu_0J_0\left(\dfrac12 - \dfrac{2r}{3R}\right) = 0$ at $r = 3R/4$, which is less than $R$.
$B_{max} = \boxed{\dfrac{3\mu_0J_0R}{16}}$. Compare $B(R) = \dfrac{\mu_0J_0R}{6}$, so $B_{max}/B(R) = 9/8$. The field peaks inside because the outer layers carry little current but spread it around a longer circle.

**8.** (a) Shell current inside radius $r$: $\displaystyle\int_a^r\frac{\alpha}{s}2\pi s\,ds = 2\pi\alpha(r-a)$. For $B=0$ outside, the total shell current must cancel $I$: $2\pi\alpha(b-a) = I$, so
$\boxed{\alpha = \dfrac{I}{2\pi(b-a)}}$, in $\boxed{\text{A/m}}$ ($J$ is in A/m² and $r$ in m).
(b) Take CCW (around ⊙) as positive.
- $r<a$: $\boxed{B = \dfrac{\mu_0I}{2\pi r}}$ CCW
- $a<r<b$: $I_{enc} = I - I\dfrac{r-a}{b-a} = I\dfrac{b-r}{b-a}$, so $\boxed{B = \dfrac{\mu_0I(b-r)}{2\pi r(b-a)}}$ CCW
- $r>b$: $\boxed{B = 0}$

(c) See sketch. $B$ is **continuous** at both $a$ and $b$. The shell's current is spread through a volume, with no current sheet on either surface, so $I_{enc}$ changes smoothly. Only a surface current would make $B$ jump.
##### Answers: Magnetic forces and the right-hand rule

Checked with SymPy.

Method every time: point your fingers along $\vec v$ (or $I\vec L$), curl them toward $\vec B$, and your thumb gives $\vec v\times\vec B$. Then flip the result if the charge is negative. Unit-vector check: $\hat x\times\hat y = \hat z$, $\hat y\times\hat z = \hat x$, $\hat z\times\hat x = \hat y$.

**1.**
- A: $\hat x\times(-\hat z) = +\hat y$, and the proton is positive, so the force is $\boxed{+y \text{ (up the page)}}$.
- B: $\hat y\times\hat z = +\hat x$. The electron is negative, so flip it: $\boxed{-x \text{ (left)}}$.
- C: $\vec v\parallel\vec B$, so $\vec v\times\vec B = 0$: $\boxed{\text{zero}}$.
- D: $\hat x\times\hat y = +\hat z$: $\boxed{\text{out of the page}}$.

**2.** (a) $qvB = mv^2/r$, so $r = \dfrac{mv}{qB} = \dfrac{(1.67\times10^{-27})(2.0\times10^5)}{(1.60\times10^{-19})(0.050)} = \boxed{4.2\ \text{cm}}$.
$T = \dfrac{2\pi m}{qB} = \boxed{1.3\ \mu\text{s}}$. It does not depend on speed.
(b) At the start the force is $+y$, so the proton turns left as it moves right: $\boxed{\text{counterclockwise}}$.
(c) $r_e = r_p\,(m_e/m_p) = \boxed{23\ \mu\text{m}}$. The force starts $-y$, so it goes $\boxed{\text{clockwise}}$.
(d) $\boxed{W = 0}$. $\vec F\perp\vec v$ at every instant, so the speed and kinetic energy stay constant. Only the direction changes.

**3.** The magnetic force must be up and equal to $mg$: $ILB = mg$, so
$I = \dfrac{(0.030)(9.8)}{(0.20)(0.25)} = \boxed{5.9\ \text{A}}$.
Direction: we need $\hat L\times(-\hat z) = +\hat y$, which holds for $\hat L = +\hat x$. So the current flows $\boxed{P \to Q}$ (to the right).

**4.** (a) $\hat x\times(-\hat z) = +\hat y$, so the magnetic force is $\boxed{\text{toward the top plate}}$. The electric force must point down, so $\vec E$ points down and the $\boxed{\text{top plate is positive}}$.
$qE = qvB$, so $E = vB = (2.0\times10^5)(0.20) = \boxed{4.0\times10^4\ \text{V/m}}$.
(b) $\boxed{\text{Yes}}$. Both forces reverse for a negative charge (magnetic now down, electric now up), and their sizes are still equal because $v = E/B$ does not involve $q$ or $m$.
(c) $qvB$ grows with $v$ but $qE$ does not, so the magnetic force wins: $\boxed{\text{toward the top plate}}$.

**5.** (a) Point the right thumb up along $I_1$. On the right side of wire 1 the fingers go into the page.
$B_1 = \dfrac{\mu_0I_1}{2\pi d} = \dfrac{(4\pi\times10^{-7})(10)}{2\pi(0.040)} = \boxed{5.0\times10^{-5}\ \text{T, into the page}}$.
(b) $\dfrac{F}{L} = I_2B_1 = \boxed{2.5\times10^{-4}\ \text{N/m}}$. Direction: $(-\hat y)\times(-\hat z) = +\hat x$, so it points $\boxed{\text{away from wire 1 (+}x)}$.
(c) By Newton's third law, $\boxed{2.5\times10^{-4}\ \text{N/m toward }-x}$, away from wire 2. You get the same answer by using $B_2$ at wire 1. Antiparallel currents repel.
(d) Parallel currents attract: both forces reverse (toward each other), and the size stays the same.

**6.** Use the rule: antiparallel currents repel, parallel currents attract.
- Wire 1 ($2I$ ⊙) on wire 2 (⊗): they repel, so the push on wire 2 is $+x$, of size $\dfrac{\mu_0(2I)I}{2\pi d}$.
- Wire 3 ($I$ ⊙) on wire 2: they repel, so the push on wire 2 is $-x$, of size $\dfrac{\mu_0I^2}{2\pi(2d)}$.

Net: $\dfrac{\mu_0I^2}{2\pi d}\left(2 - \tfrac12\right) = \dfrac{3\mu_0I^2}{4\pi d} = \dfrac{3(10^{-7})(16)}{0.020} = \boxed{2.4\times10^{-4}\ \text{N/m in the }+x\text{ direction}}$.

**7.** (a) Electrons drift opposite to $I$, so $\vec v = -x$. Then $\vec v\times\vec B = (-\hat x)\times(-\hat z) = -\hat y$, and flipping for negative charge gives a force $+y$. Electrons pile up on the top edge, so the $\boxed{\text{bottom edge is at the higher potential}}$.
(b) Positive carriers drift $+x$, and $\hat x\times(-\hat z) = +\hat y$, so they also pile up on top. Then the $\boxed{\text{top edge is at the higher potential}}$. The sign of the voltage across the strip tells you the sign of the carriers.
(c) The charge on the edges makes an electric field across the strip, and its force on the carriers is opposite to the magnetic force. Charge builds up until the two forces balance. After that, the carriers drift straight along the strip.

**8.** $v_\perp = v\sin30° = 1.5\times10^6$ m/s, $v_\parallel = v\cos30° = 2.6\times10^6$ m/s.
(a) $r = \dfrac{m_ev_\perp}{eB} = \dfrac{(9.11\times10^{-31})(1.5\times10^6)}{(1.60\times10^{-19})(2.0\times10^{-3})} = \boxed{4.3\ \text{mm}}$. $T = \dfrac{2\pi m_e}{eB} = \boxed{18\ \text{ns}}$.
(b) Pitch $= v_\parallel T = (2.6\times10^6)(1.79\times10^{-8}) = \boxed{4.6\ \text{cm}}$. Only $v_\perp$ sets the radius, and only $v_\parallel$ sets the pitch.
(c) At $t=0$: $\hat x\times\hat z = -\hat y$, flipped for the electron gives $+\hat y$. Moving $+x$ and pushed toward $+y$, it turns left: $\boxed{\text{counterclockwise}}$ when $\vec B$ points toward you. (A proton would go clockwise.)
##### Answers: Lenz's law, motional emf and RL circuits

Checked with SymPy.

Right-hand rule for loops: with the fingers curled along the current, the thumb gives the field inside. A CW current makes a field into the page; a CCW current makes a field out of the page.

**1.**
- (a) Out, increasing. The induced field points into the page, so the current is $\boxed{\text{CW}}$.
- (b) Into, increasing. The induced field points out of the page, so the current is $\boxed{\text{CCW}}$.
- (c) Into, decreasing (less of the loop is in the field each second). The induced field points into the page to make up the loss, so the current is $\boxed{\text{CW}}$.
- (d) Into, but constant: the loop stays fully inside a uniform field. $\boxed{\text{No current}}$. Large flux is not enough; it has to change.

**2.** Above a wire carrying current to the right, the wire's field points **out of the page** ($\hat x\times\hat y = \hat z$), and it gets weaker farther from the wire.
(a) Out, increasing. The induced field is into the page: $\boxed{\text{CW}}$.
(b) Out, decreasing (the loop moves into weaker field). The induced field is out of the page: $\boxed{\text{CCW}}$.
(c) Every point of the loop stays the same distance from the wire, so the flux is constant: $\boxed{\text{none}}$.

**3.** (a) $\Phi = NBA$ through the coil, so $|\mathcal{E}| = NA\left|\dfrac{dB}{dt}\right| = (50)(0.020)(0.10) = \boxed{0.10\ \text{V}}$, and $I = 0.10/2.0 = \boxed{0.050\ \text{A}}$.
Direction: out, decreasing, so the induced field is out of the page: $\boxed{\text{CCW}}$.
(b) The emf depends on $dB/dt$, not on $B$, so it is still $\boxed{0.10\ \text{V and }0.050\ \text{A, CCW}}$. After $t = 4$ s the field points into the page and grows, which also calls for an outward induced field: the same direction.
(c) $q = I\,\Delta t = (0.050)(6.0) = \boxed{0.30\ \text{C}}$. Check: $q = N\,\Delta\Phi/R = (50)(0.020)(0.60)/2.0 = 0.30$ C ✓.

**4.** (a) $\Phi = BLx$, so $\mathcal{E} = BL\dfrac{dx}{dt} = BLv = (0.50)(0.20)(3.0) = \boxed{0.30\ \text{V}}$.
(b) $I = 0.30/1.5 = \boxed{0.20\ \text{A}}$. The flux into the page increases as the area grows, so the induced field points out of the page: $\boxed{\text{CCW, which is up the page in the rod}}$.
Check with carriers: $\hat x\times(-\hat z) = +\hat y$, so positive carriers in the rod are pushed up ✓.
(c) $F = ILB = (0.20)(0.20)(0.50) = \boxed{0.020\ \text{N}}$. Direction: $\hat y\times(-\hat z) = -\hat x$, which is $\boxed{\text{to the left}}$ and opposes the motion. The applied force is $\boxed{0.020\ \text{N to the right}}$.
(d) $P_{app} = Fv = (0.020)(3.0) = 0.060$ W, and $I^2R = (0.20)^2(1.5) = 0.060$ W ✓.

**5.** (a) $\mathcal{E} = -d\Phi/dt$ is minus the slope of the graph:

> **[Figure]** Answer: emf -3 mV (CW) for 0-2 s, 0 for 2-4 s, +4 mV (CCW) for 4-6 s, -1 mV (CW) for 6-8 s ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/04_skill_drills/figures/lenz_and_motional_emf_ans_p5.png))

| interval | slope (mWb/s) | $\mathcal{E}$ (mV) | sense |
|---|---|---|---|
| 0–2 s | $+3$ | $\boxed{-3}$ | CW |
| 2–4 s | 0 | $\boxed{0}$ | none |
| 4–6 s | $-4$ | $\boxed{+4}$ | CCW |
| 6–8 s | $+1$ | $\boxed{-1}$ | CW |

(b) $\boxed{\mathcal{E} = 0}$. The flux is large but not changing.
(c) $\boxed{\mathcal{E} = +4\ \text{mV (CCW)},\ I = 2.0\ \text{mA}}$. The flux is zero but changing at its fastest rate.
(d) Throughout $\boxed{4\text{–}6\ \text{s}}$ (steepest slope): $I = 4.0/2.0 = \boxed{2.0\ \text{mA, CCW}}$.

**6.** (a) The rod moves away from $R$, so the area and the flux into the page both increase. The induced field is out of the page, so the current is CCW, which is $\boxed{\text{to the right in the rod}}$.
Check: $(-\hat y)\times(-\hat z) = +\hat x$ ✓. Force: $\hat x\times(-\hat z) = +\hat y$, so the force is $\boxed{\text{up}}$ and opposes the fall.
(b) $I = BLv/R$ and $F_B = ILB = B^2L^2v/R$, so
$\boxed{m\dfrac{dv}{dt} = mg - \dfrac{B^2L^2}{R}v}$
(c) At terminal speed $dv/dt = 0$: $v_T = \dfrac{mgR}{B^2L^2} = \dfrac{(0.030)(9.8)(0.40)}{(0.50)^2(0.30)^2} = \boxed{5.2\ \text{m/s}}$.
$I_T = \dfrac{mg}{BL} = \dfrac{0.294}{0.15} = \boxed{2.0\ \text{A}}$.
(d) The equation has the form $\dfrac{dv}{dt} = \dfrac{v_T - v}{\tau}$ with $\tau = \dfrac{mR}{B^2L^2} = \boxed{0.53\ \text{s}}$, so $v = v_T(1 - e^{-t/\tau})$.
$90\%$: $t = \tau\ln10 = \boxed{1.2\ \text{s}}$.
(e) $mgv_T = (0.294)(5.23) = 1.54$ W, and $I_T^2R = (1.96)^2(0.40) = 1.54$ W ✓. The kinetic energy is constant, so all the lost gravitational potential energy becomes heat in $R$.

**7.** (a) Going with the current: $\boxed{\mathcal{E} - IR - L\dfrac{dI}{dt} = 0}$.
(b) The inductor stops the current from jumping, so $\boxed{I(0) = 0}$. With no drop across $R$, $\Delta V_L = \boxed{12\ \text{V}}$, and its emf opposes the increase. $\dfrac{dI}{dt} = \dfrac{\mathcal{E}}{L} = \boxed{60\ \text{A/s}}$.
(c) $\tau = L/R = \boxed{0.050\ \text{s}}$. $I_\infty = \mathcal{E}/R = \boxed{3.0\ \text{A}}$. $3.0(1 - e^{-t/\tau}) = 2.0$, so $t = \tau\ln3 = \boxed{0.055\ \text{s}}$.
(d) $U = \tfrac12LI^2 = \tfrac12(0.20)(3.0)^2 = \boxed{0.90\ \text{J}}$.

**8.** (a) $I_L = 0$ (it cannot jump), so the inductor acts as an open circuit and $R_1$, $R_2$ are in series:
$\boxed{I_{R_1} = I_{R_2} = 2.0\ \text{A},\ I_L = 0}$. $\Delta V_L = \Delta V_{R_2} = (2.0)(3.0) = \boxed{6.0\ \text{V}}$.
(b) The inductor acts as a wire and shorts out $R_2$: $\boxed{I_{R_1} = I_L = 3.0\ \text{A},\ I_{R_2} = 0}$.
(c) With the battery replaced by a wire, the inductor sees $R_1\parallel R_2 = 2.0\ \Omega$:
$\tau = 0.30/2.0 = \boxed{0.15\ \text{s}}$. Typical error: using $L/(R_1+R_2)$ or $L/R_1$.
(d) The inductor keeps its $3.0$ A flowing down through $L$, and the only return path is up through $R_2$. So $I_{R_2} = \boxed{3.0\ \text{A, upward}}$, the **reverse** of its downward 2.0 A at $t=0$.
$\Delta V_{R_2} = (3.0)(3.0) = \boxed{9.0\ \text{V}}$, which is more than it ever had with the switch closed.
$\tau' = L/R_2 = \boxed{0.10\ \text{s}}$. Energy: $\tfrac12LI^2 = \tfrac12(0.30)(3.0)^2 = \boxed{1.35\ \text{J}}$, all dissipated in $R_2$.