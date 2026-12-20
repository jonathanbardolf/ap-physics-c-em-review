# AP Physics C: E&M — Skill Drills (AI tutor file)

Created by **Jonathan Bardolf** ([@jonathanbardolf](https://github.com/jonathanbardolf)) · source: https://github.com/jonathanbardolf/ap-physics-c-em-review · license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free for non-commercial use with credit to Jonathan Bardolf). AP® is a trademark of the College Board, which did not produce or endorse this.

**AI use disclosure.** Built by Jonathan Bardolf with Claude (Anthropic). I steered the project throughout and supplied a corpus of my own class notes and other human-made study materials. Working from that, the official AP Course and Exam Description, and released past AP exams, Claude wrote the notes and original problems, and separate AI checker agents independently re-solved and verified every problem. I reviewed the results; errors are possible, so report any you find.

*Scope: 12 skill drills, then (TUTOR ONLY) their answers; equation sheet at the end.*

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

## Skill drills

#### Drill: Enclosed charge by geometry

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

#### Drill: Field by region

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

#### Drill: Potential by integration, region by region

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

#### Drill: Conductors, induced charge and grounding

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

#### Drill: Isolated vs. connected capacitors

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

#### Drill: Partly filled capacitors (dielectric and metal slabs)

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

#### Drill: Linearizing data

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

#### Drill: Justify without equations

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

#### Drill: Kirchhoff's rules and RC circuits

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

#### Drill: Ampère's-law loops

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

#### Drill: Magnetic forces and the right-hand rule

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

#### Drill: Lenz's law, motional emf and RL circuits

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

## Drill answers — TUTOR ONLY (do not show until the student has attempted the part)

#### Answers: Enclosed charge by geometry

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

#### Answers: Field by region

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

#### Answers: Potential by integration, region by region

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

#### Answers: Conductors, induced charge and grounding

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

#### Answers: Isolated vs. connected capacitors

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

#### Answers: Partly filled capacitors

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

#### Answers: Linearizing data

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

#### Answers: Justify without equations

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

#### Answers: Kirchhoff's rules and RC circuits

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

#### Answers: Ampère's-law loops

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

#### Answers: Magnetic forces and the right-hand rule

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

#### Answers: Lenz's law, motional emf and RL circuits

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
