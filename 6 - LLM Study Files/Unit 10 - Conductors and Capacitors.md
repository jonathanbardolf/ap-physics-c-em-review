# AP Physics C: E&M — Unit 10: Conductors and Capacitors (AI tutor file)

Created by **Jonathan Bardolf** ([@jonathanbardolf](https://github.com/jonathanbardolf)) · source: https://github.com/jonathanbardolf/ap-physics-c-em-review · license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free for non-commercial use with credit to Jonathan Bardolf). AP® is a trademark of the College Board, which did not produce or endorse this.

**AI use disclosure.** Built by Jonathan Bardolf with Claude (Anthropic). I steered the project throughout and supplied a corpus of my own class notes and other human-made study materials. Working from that, the official AP Course and Exam Description, and released past AP exams, Claude wrote the notes and original problems, and separate AI checker agents independently re-solved and verified every problem. I reviewed the results; errors are possible, so report any you find.

*Scope: Unit 10 notes, 10 problems, then (TUTOR ONLY) solutions and keys; equation sheet at the end.*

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

## Unit 10 — Conductors and Capacitors

### Unit 10 notes

#### Unit 10: Conductors and Capacitors (concepts)

MCQ weight 10–15%. Full derivations: the derivations section. Traps: the common mistakes section.

##### 10.1 Electrostatics with Conductors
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

##### 10.2 Redistribution of Charge Between Conductors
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

##### 10.3 Capacitors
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

##### 10.4 Dielectrics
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

#### Unit 10: Derivations

Recipe for every capacitor: **assume $\pm Q$ → Gauss's law for $E$ in the gap → $\Delta V=\int_{\text{inner}}^{\text{outer}}E\,dr$ (magnitude) → $C=Q/\Delta V$.** Readers reward starting from $C=Q/\Delta V$ and Gauss's law, not a memorized result (CR 2025 Q1). Checked with SymPy. Series/parallel **combinations** of capacitors are CED Topic 11.8 (see Unit 11), not derived here.

> **[Figure]** Three capacitor geometries with their Gaussian surfaces: pillbox with one cap inside the positive plate; Gaussian sphere of radius r between concentric spheres a and b; Gaussian cylinder of radius r between coaxial cylinders a and b ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-10/figures/u10-deriv-capacitor_geometries.png))

##### u10-deriv-parallel-plate — parallel-plate capacitor
1. Charge sits on the inner faces, $\sigma=Q/A$. Pillbox: flux only through the gap cap, $EA_{\text{cap}}=\sigma A_{\text{cap}}/\varepsilon_0$, so $E=\sigma/\varepsilon_0=Q/(\varepsilon_0A)$. (Or superpose two sheets: $\sigma/2\varepsilon_0+\sigma/2\varepsilon_0$ between, $0$ outside.)
2. $E$ uniform: $\Delta V=Ed=Qd/(\varepsilon_0A)$.
3. $$\boxed{C=\dfrac{\varepsilon_0A}{d}}$$
- Units: $\mathrm{C^2/(N\,m^2)}\cdot\mathrm{m^2/m}=\mathrm{C^2/(N\,m)}=\mathrm{C/V}=\mathrm F$. ✓
- Limit: $d\to0$ gives $C\to\infty$ (no voltage needed to hold charge); $C\propto A$ like adding capacitors in parallel. ✓

##### u10-deriv-spherical-cap — concentric spherical capacitor
Inner sphere radius $a$ ($+Q$), outer shell radius $b$ ($-Q$).
1. Gaussian sphere, $a<r<b$ (spherical symmetry: $E$ radial, constant on the sphere): $E\,4\pi r^2=Q/\varepsilon_0\Rightarrow E=\dfrac{Q}{4\pi\varepsilon_0r^2}$.
2. $\Delta V=V_a-V_b=\displaystyle\int_a^b\frac{Q\,dr}{4\pi\varepsilon_0r^2}=\frac{Q}{4\pi\varepsilon_0}\left(\frac1a-\frac1b\right)=\frac{Q}{4\pi\varepsilon_0}\frac{b-a}{ab}>0$.
3. $$\boxed{C=4\pi\varepsilon_0\dfrac{ab}{b-a}}$$
- Units: $\varepsilon_0\times$ length → F. ✓
- Limit $b\to\infty$: $C\to4\pi\varepsilon_0a$ (isolated sphere, $V=kQ/a$). ✓
- Limit thin gap $b=a+d$, $d\ll a$: $C\approx4\pi\varepsilon_0a^2/d=\varepsilon_0A/d$ with $A=4\pi a^2$ (parallel plate). ✓

##### u10-deriv-cylindrical-cap — coaxial cylindrical capacitor
Inner conductor radius $a$ ($+Q$), outer shell radius $b$ ($-Q$), length $L\gg b$, $\lambda=Q/L$.
1. Gaussian cylinder radius $r$, length $L$, $a<r<b$; flux only through the curved side (no end-cap flux): $E\,2\pi rL=Q/\varepsilon_0\Rightarrow E=\dfrac{Q}{2\pi\varepsilon_0Lr}$.
2. $\Delta V=V_a-V_b=\displaystyle\int_a^b\frac{Q\,dr}{2\pi\varepsilon_0Lr}=\frac{Q}{2\pi\varepsilon_0L}\ln\frac ba$. Since $b>a$, $\ln(b/a)>0$. ✓
3. $$\boxed{C=\dfrac{2\pi\varepsilon_0L}{\ln(b/a)}}\qquad\text{with dielectric filling the gap: }C=\dfrac{2\pi\kappa\varepsilon_0L}{\ln(b/a)}$$
- Units: $\varepsilon_0\times$ length → F. ✓
- Limit thin gap $b=a+d$: $\ln(1+d/a)\approx d/a$, so $C\approx\varepsilon_0(2\pi aL)/d=\varepsilon_0A/d$. ✓
- Sign check: writing $\ln(a/b)$ gives $C<0$, impossible → you integrated in the wrong direction.
- Dielectric fills the gap (2025 Q1B): $E\to E/\kappa$ everywhere in the gap, so $\Delta V\to\Delta V/\kappa$ and $C=\kappa C_0$. Do **not** plug $A=2\pi rL$, $d=b-a$ into $\kappa\varepsilon_0A/d$.

> **[Figure]** E versus r for a charged coaxial capacitor: zero inside the inner conductor, Q/(2 pi eps0 L r) between a and b, zero outside, with jumps at both surfaces ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-10/figures/u10-deriv-coax_E-vs-r.png))

##### u10-deriv-energy — energy stored, $U=\tfrac12Q\Delta V$, $u=\tfrac12\varepsilon_0E^2$
1. Move $dq$ from the $-$ plate to the $+$ plate when the capacitor already holds $q$: $dW=\Delta V(q)\,dq=(q/C)\,dq$.
2. $U=\displaystyle\int_0^Q\frac qC\,dq=\frac{Q^2}{2C}$. With $Q=C\Delta V$:
$$\boxed{U_C=\tfrac12Q\Delta V=\tfrac12C\Delta V^2=\dfrac{Q^2}{2C}}$$
   Factor $\tfrac12$: the average voltage during charging is half the final one.
3. Energy density (parallel plate): $U=\tfrac12\dfrac{\varepsilon_0A}{d}(Ed)^2=\tfrac12\varepsilon_0E^2(Ad)$, volume $Ad$:
$$\boxed{u_E=\tfrac12\varepsilon_0E^2}$$
- Units: $\mathrm{C^2/(N\,m^2)}\cdot\mathrm{N^2/C^2}=\mathrm{N/m^2}=\mathrm{J/m^3}$. ✓
- Check: $\int\tfrac12\varepsilon_0E^2\,dV$ over the gap of the spherical ($dV=4\pi r^2dr$) and cylindrical ($dV=2\pi rL\,dr$) capacitors gives exactly $Q^2/2C$ (SymPy). ✓

##### u10-deriv-dielectric-partial — slab in series, slab in parallel, metal slab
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

##### u10-deriv-concentric-shells — induced charges on conducting shells
Point charge $q$ at centre; conducting shell $a<r<b$ with net charge $Q_s$.
1. Gaussian sphere inside the metal: $E=0\Rightarrow q_{\text{enc}}=0\Rightarrow Q_{\text{inner}}=-q$.
2. Charge conservation: $Q_{\text{outer}}=Q_s-Q_{\text{inner}}=Q_s+q$.
3. Fields: $r<a$: $kq/r^2$; $a<r<b$: $0$; $r>b$: $k(q+Q_s)/r^2$.
$$\boxed{Q_{\text{inner}}=-q,\qquad Q_{\text{outer}}=Q_s+q}$$
4. **Grounded** shell: grounding sets $V(b)=0$. Let the shell's *new* net charge be $Q_s'$; then $V(b)=k(q+Q_s')/b=0\Rightarrow Q_s'=-q$ (charge flows up from ground; the original $Q_s$ no longer matters). So $Q_{\text{outer}}=Q_s'+q=0$ and $Q_{\text{inner}}=-q$ is unchanged.
- Limit: $q=0$ gives no inner charge and $Q_s$ all on the outer surface (excess charge on the outside). ✓
- Units: all terms are charges. ✓

##### u10-deriv-spheres-wire — two spheres connected by a wire
Spheres radii $R_1$, $R_2$, far apart (each acts like an isolated sphere), joined by a thin wire, total charge $Q$.
1. Equal potential: $\dfrac{kq_1}{R_1}=\dfrac{kq_2}{R_2}$. Conservation: $q_1+q_2=Q$.
2. $$\boxed{q_1=\dfrac{R_1Q}{R_1+R_2},\quad q_2=\dfrac{R_2Q}{R_1+R_2},\quad\dfrac{\sigma_1}{\sigma_2}=\dfrac{R_2}{R_1}}$$
3. Common potential $V=kQ/(R_1+R_2)$; surface field $E=\sigma/\varepsilon_0$ is larger on the smaller sphere.
- Limit: $R_1=R_2\Rightarrow q_1=q_2=Q/2$. ✓ $R_2\to\infty$ (Earth/ground) $\Rightarrow q_1\to0$. ✓

**Same idea for two capacitors joined plate-to-plate (CR 2023 Q3):** charged $C$ (charge $Q_0$) connected to uncharged $2C$ (like-polarity plates joined: positive to positive, negative to negative): equal $\Delta V$ plus conservation gives $Q_0/3$ and $2Q_0/3$; stored energy falls to $U_i/3$ (the rest is dissipated in the wires/resistors).

#### Unit 10: Formula sheet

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

#### Unit 10: Common mistakes (wrong → right)

##### Isolated vs connected
- **Using $\tfrac12C\Delta V^2$ when $\Delta V$ isn't fixed.** Wrong: isolated capacitor, $d$ doubled, "$C$ halves so $U=\tfrac12C V^2$ halves." → Right: $Q$ is fixed, so use $U=Q^2/2C$: $U$ **doubles**.
- **Not deciding what is held constant.** Wrong: treating an isolated capacitor as battery-connected (CR 2025 Q1). → Right: battery removed ⇒ $Q$ const; battery attached ⇒ $\Delta V$ const. A circuit diagram with an open switch is still isolated.
- **"$U$ depends only on $C$."** Wrong: "$C$ doubles so $U$ doubles." → Right: $U$ also depends on $Q$ or $\Delta V$; pick the form with the constant quantity (CR 2023 Q3).

##### Dielectrics
- **Claiming $E$ changes when a dielectric is inserted with the battery connected.** Wrong: "$E=E_0/\kappa$." → Right: $\Delta V$ and $d$ are fixed, so $E=\Delta V/d$ is **unchanged**; $Q$ rises by $\kappa$ to keep it so. $E=E_0/\kappa$ is the **isolated** case.
- **"Field doesn't change" for an isolated capacitor.** Wrong: $E$ same (CR 2025 Q1). → Right: isolated ⇒ $E=E_0/\kappa$.
- **Applying $C=\kappa C_0$ to a partial fill.** Wrong: slab of thickness $d/2$ ⇒ $C=\kappa C_0$. → Right: series: $C=\dfrac{2\kappa}{\kappa+1}C_0$.
- **Mixing up series and parallel fills.** Slab over full area, part of gap → series. Slab across full gap, part of area → parallel ($C=\tfrac{\kappa+1}{2}C_0$ for half).
- **Metal slab treated as a dielectric of some finite $\kappa$ or as "no effect."** → Right: $E=0$ inside metal; $C=\varepsilon_0A/(d-t)$, independent of position.
- **Energy with dielectric, isolated.** Wrong: $U\to\kappa U_0$. → Right: $U\to U_0/\kappa$ (battery case is $\kappa U_0$).

##### Geometry and integration
- **Parallel-plate formula on a cylinder** (the most common 2025 error, CR 2025 Q1). Wrong: $C=\kappa\varepsilon_0(2\pi rL)/(b-a)$. → Right: Gauss → $E\propto1/r$ → integrate → $C=2\pi\kappa\varepsilon_0L/\ln(b/a)$.
- **Sign of $\ln(b/a)$ ⇒ negative $C$.** Wrong: $C=2\pi\varepsilon_0L/\ln(a/b)<0$. → Right: $\Delta V$ is a magnitude, integrate inner→outer of $E\,dr$: $\ln(\text{outer}/\text{inner})>0$. Negative $C$ is always a sign error.
- **Spherical: $1/a-1/b$ flipped.** Wrong: $\Delta V\propto(1/b-1/a)<0$. → Right: $(1/a-1/b)=(b-a)/ab>0$ for $a<b$.
- **Gaussian surface errors** (CR 2025 Q1). Wrong: cross-section $\pi r^2$, counting end caps, using $R_1$ as the radius, or $Q_{\text{enc}}$ filling out to $r$. → Right: lateral area $2\pi rL$, caps carry no flux, $Q_{\text{enc}}=\sigma_1(2\pi R_1L)$ sits at $R_1$.
- **Integral shortcuts** (CR 2025 Q1). Wrong: substituting limits in one leap or replacing $r$ by $R_1$ in the integrand. → Right: write $\int E\,dr$, keep $r$ variable, show limits.
- **$E(r)$ sketch for coax** (CR 2025 Q1). Wrong: linear/parabolic curve, nonzero inside or outside. → Right: $0$ for $r<R_1$, $\propto1/r$ between, $0$ outside (net $Q_{\text{enc}}=0$); mark jumps.

##### Conductors and grounding
- **$\sigma/2\varepsilon_0$ vs $\sigma/\varepsilon_0$.** Wrong: field just outside a conductor $=\sigma/2\varepsilon_0$. → Right: $\sigma/\varepsilon_0$ (field is zero on the metal side). $\sigma/2\varepsilon_0$ is a lone thin sheet. Between plates: $\sigma/2\varepsilon_0+\sigma/2\varepsilon_0=\sigma/\varepsilon_0$.
- **Grounding makes net charge zero.** Wrong: grounded shell around $+q$ has $Q=0$. → Right: grounding sets $V=0$; shell holds $-q$ (inner surface $-q$, outer $0$).
- **Inner-surface charge depends on the shell's net charge.** Wrong: $Q_{\text{inner}}=Q_s$. → Right: $Q_{\text{inner}}=-q_{\text{inside}}$ always; $Q_{\text{outer}}=Q_s+q$.
- **"Charge spreads uniformly on a sphere" with another charge nearby** (CR 2023 Q1). → Right: the conductor polarizes; opposite charge gathers on the near side.
- **Connected spheres get equal charge.** Wrong: $q_1=q_2$. → Right: equal **potential**, $q\propto R$; smaller sphere has larger $\sigma$.
- **$E=0$ inside ⇒ $V=0$ inside.** → Right: $V$ is constant (equal to the surface value), not zero.

##### Charge sharing and energy (CR 2023 Q3)
- **Ignoring charge conservation.** Wrong: each ends with $Q_0$, or $Q_0/2$ each (only true for equal $C$). → Right: $Q_1+Q_2=Q_0$ and equal $\Delta V$: $Q_0/3$ on $C$, $2Q_0/3$ on $2C$.
- **Integrating $I^2R$ to get dissipated energy.** → Right: $E_{\text{diss}}=U_i-U_f$ of the capacitors.
- **Assuming energy is conserved when capacitors share charge.** → Right: $U_f=U_i/3$ in the example above; the loss is real (resistance/radiation).

### Unit 10 problems (in increasing difficulty)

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

#### u10-wp-01 — A negative charge in the cavity of a charged shell

Tier 1 · CED 10.1 · conductor-shielding, gauss-law-setup, qualitative-justification · ~12 min

A thick spherical conducting shell has a cavity of radius $a=4.0$ cm and an outer radius $b=6.0$ cm. The shell carries net charge $+5.0\ \mu\text{C}$. A small metal bead with charge $q=-2.0\ \mu\text{C}$ is held fixed inside the empty cavity, $1.5$ cm from the centre $O$ (not at the centre). The system is in electrostatic equilibrium. Use $k=8.99\times10^{9}\ \text{N·m}^2/\text{C}^2$.

> **[Figure]** Cross-section: thick conducting shell (grey) with cavity radius a and outer radius b; a negative bead q = -2.0 microcoulombs sits off-centre in the cavity; shell net charge +5.0 microcoulombs ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-01_setup.png))

**(a)** Determine the charge on the inner surface ($r=a$) and on the outer surface ($r=b$) of the shell. Describe the Gaussian surface you use.

**(b)** Indicate whether the charge on (i) the inner surface and (ii) the outer surface is spread uniformly. Justify each answer.

**(c)** Calculate the magnitude and direction of the electric field at a point $10.0$ cm from $O$, and calculate the potential of the shell (zero at infinity).

**(d)** The bead is moved until it touches the cavity wall and is then removed through a tiny hole. Indicate whether the field at the point in (c) increases, decreases or stays the same. Justify your answer.

#### u10-wp-02 — A parallel-plate capacitor and an electron beam

Tier 1 · CED 10.3 · capacitor-energy · ~15 min

Two square metal plates, each $12.0$ cm on a side, are held parallel with an air gap $d=1.50$ mm. The plates are connected to a $12.0$ V battery. Ignore edge effects and gravity. Use $\varepsilon_0=8.85\times10^{-12}\ \text{C}^2/(\text{N·m}^2)$, $e=1.60\times10^{-19}$ C, $m_e=9.11\times10^{-31}$ kg.

> **[Figure]** Side view: + plate above, - plate below, separation d, length L = 12.0 cm; an electron enters midway between the plates moving parallel to them with speed v0; Delta V = 12.0 V ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-02_setup.png))

**(a)** Calculate the capacitance $C$, the charge $Q$ on the positive plate, and the surface charge density $\sigma$ on that plate.

**(b)** Calculate the magnitude of the electric field between the plates and the energy density $u$ there. Use $u$ to calculate the total stored energy, and check your answer with $U_C=\tfrac12Q\Delta V$.

**(c)** An electron enters the gap midway between the plates, moving parallel to them with speed $v_0=2.0\times10^{7}$ m/s. Determine which plate it strikes and how far from the entrance edge it strikes it.

#### u10-wp-03 — Charging a sphere by grounding it near a charge

Tier 2 · CED 10.1, 10.2 · grounding, conductor-shielding, qualitative-justification · ~18 min

An isolated, uncharged metal sphere of radius $R=10.0$ cm sits on an insulating stand. A small bead with charge $q=+6.0$ nC is held fixed a distance $D=30.0$ cm from the sphere's centre $O$. A wire with an open switch S connects the sphere to ground. Ignore the stand and the wire except as a path for charge. Use $k=8.99\times10^{9}\ \text{N·m}^2/\text{C}^2$.

> **[Figure]** A neutral conducting sphere of radius R with centre O; a +q bead a distance D from O; a wire from the sphere through open switch S to ground ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-03_setup.png))

**(a)** With S open, describe how charge is arranged on the sphere and indicate the electric field at $O$.

**(b)** With S still open, calculate the potential of the sphere (zero at infinity). *Hint: think about the potential at the centre $O$.*

**(c)** S is closed. Calculate the net charge on the sphere, and indicate whether electrons move from ground onto the sphere or from the sphere into ground.

**(d)** S is then opened, and after that the bead is carried far away. Determine the sphere's charge and how it is distributed, and calculate the magnitude and direction of the electric field just outside its surface.

**(e)** A student repeats the experiment but carries the bead away *before* opening S. Determine the sphere's final charge. Justify your answer.

#### u10-wp-04 — Two spheres joined by a long wire

Tier 2 · CED 10.2 · charge-redistribution, capacitor-energy, qualitative-justification · ~18 min

Two metal spheres sit very far apart on insulating stands, so each can be treated as isolated. Sphere A has radius $R$ and charge $+4Q$. Sphere B has radius $3R$ and charge $-2Q$. A very long, thin wire with an open switch S runs between them. The wire's own charge and capacitance are negligible. S is closed and the system reaches equilibrium. Give answers in terms of $Q$, $R$ and $k=\dfrac{1}{4\pi\varepsilon_0}$.

> **[Figure]** Small sphere A (radius R, +4Q) and large sphere B (radius 3R, -2Q) joined by a long thin wire through switch S ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-04_setup.png))

**(a)** Derive the final charge on each sphere.

**(b)** Determine the final potential of the spheres (zero at infinity).

**(c)** Determine the ratio $E_A/E_B$ of the field magnitudes just outside the surfaces of the two spheres. Indicate which sphere has the greater surface charge density.

**(d)** Determine how much charge passes through the wire, and indicate the direction in which electrons move through it. Justify the direction using the initial potentials.

**(e)** Derive the energy converted to other forms (thermal energy in the wire, radiation) while the charge redistributes.

#### u10-wp-05 — A dielectric slab, a battery, and where the energy goes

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

#### u10-wp-06 — Grounding the inner shell of a nested set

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

#### u10-wp-07 — Designing a coaxial cable

Tier 3 · CED 10.3, 10.4 · capacitance-derivation, gauss-law-setup, capacitor-energy, dielectric-partial-fill, limiting-case-check · ~30 min

A long coaxial cable has a solid inner conductor of radius $a=0.45$ mm and a thin outer conducting shell of radius $b=1.47$ mm. The inner conductor carries charge $+\lambda$ per unit length and the outer $-\lambda$ per unit length. Consider a length $\ell$ far from the ends.

> **[Figure]** Cross-section of a coaxial cable: inner conductor radius a with +lambda, polyethylene filling between a and b, outer conductor at b with -lambda ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-07_setup.png))

**(a)** With **air** between the conductors, use Gauss's law to derive $E(r)$ for $a<r<b$, then derive the potential difference $\Delta V$ between the conductors and the capacitance per unit length $C_0/\ell$, in terms of $a$, $b$ and physical constants.

**(b)** The space between the conductors is completely filled with polyethylene, $\kappa=2.25$. Calculate the capacitance per unit metre. A classmate instead writes $C=\dfrac{\kappa\varepsilon_0(2\pi a\ell)}{b-a}$. Calculate what that gives and explain why it is wrong.

**(c)** Show that exactly half of the stored energy lies within $r<\sqrt{ab}$, whatever the values of $a$, $b$ and $\kappa$.

**(d)** Polyethylene breaks down if the field anywhere exceeds $E_{\max}$; take $E_{\max}=2.0\times10^{7}$ V/m. (i) Calculate the largest potential difference this cable can hold. (ii) For a fixed outer radius $b$, derive the inner radius $a$ that gives the largest safe potential difference, and calculate that potential difference.

**(e) Extension (partial fill, beyond the CED's quantitative scope).** Suppose the polyethylene fills only $a<r<c$ with $c=1.00$ mm, and air fills $c<r<b$. Derive the capacitance per unit length and calculate it.

#### u10-wp-08 — Pulling the plates apart, with and without the battery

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

#### u10-wp-09 — Grounding the outer shell of a spherical capacitor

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

#### u10-wp-10 — Capacitance and plate separation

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

---

### Unit 10 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

#### u10-wp-01 — Solution

**Setup (Gaussian surface).** Take a closed surface that lies entirely *inside the metal* of the shell (any shape, e.g. a sphere of radius $r$ with $a<r<b$). In equilibrium $\vec E=0$ everywhere in the metal, so the flux through this surface is zero and $q_{\text{enc}}=0$.

##### (a)
$q_{\text{enc}}=q+Q_{\text{inner}}=0$:
$$\boxed{Q_{\text{inner}}=-q=+2.0\ \mu\text{C}}$$
Charge conservation for the shell, $Q_{\text{inner}}+Q_{\text{outer}}=+5.0\ \mu$C:
$$\boxed{Q_{\text{outer}}=+5.0-2.0=+3.0\ \mu\text{C}}$$

##### (b)
- **(i) Inner surface: not uniform.** The $+2.0\ \mu$C is attracted toward the off-centre negative bead, so it is denser on the part of the cavity wall nearest the bead. Its arrangement is exactly the one that makes the field of (bead + inner surface) zero everywhere in the metal and beyond.
- **(ii) Outer surface: uniform.** The bead and the inner-surface charge together produce zero field outside $r=a$ (the metal shields them). The outer charge therefore "sees" only itself on an isolated sphere, and the only equilibrium arrangement on a sphere with nothing else nearby is uniform.

##### (c)
Outside, the field is that of the uniform outer charge, like a point charge $+3.0\ \mu$C at $O$:
$$E=\frac{kQ_{\text{outer}}}{r^2}=\frac{(8.99\times10^9)(3.0\times10^{-6})}{(0.100)^2}=\boxed{2.7\times10^{6}\ \text{N/C, radially outward}}$$
$$V_{\text{shell}}=\frac{kQ_{\text{outer}}}{b}=\frac{(8.99\times10^9)(3.0\times10^{-6})}{0.060}=\boxed{4.5\times10^{5}\ \text{V}}$$
(The bead's position does not matter: only the outer charge sets the field outside and the potential of the metal.)

##### (d)
$\boxed{\text{Stays the same.}}$ When the bead touches the wall, its $-2.0\ \mu$C cancels the $+2.0\ \mu$C on the inner surface; the shell's net charge stays $+5.0-2.0=+3.0\ \mu$C, all on the outer surface. Removing the now-neutral bead changes nothing. The outer surface still holds $+3.0\ \mu$C uniformly, so $E$ at 10.0 cm is unchanged.

**Units check.** $(\text{N·m}^2/\text{C}^2)(\text{C})/\text{m}^2=\text{N/C}$; divided by m instead gives N·m/C $=$ V. ✓
**Limiting case.** If $q=0$, the inner surface carries nothing and all $+5.0\ \mu$C sits outside, as for any charged conductor. ✓ If $q$ sat at the centre, the inner charge would become uniform too, with the same totals. ✓

> **Points a reader would look for**
> - Gaussian surface inside the metal, $E=0\Rightarrow q_{\text{enc}}=0$, so $Q_{\text{inner}}=-q$ (independent of the shell's net charge).
> - Charge conservation for the outer surface.
> - Non-uniform inner charge (off-centre bead) vs uniform outer charge (shielding), each with a reason.
> - Field outside depends only on $Q_{\text{outer}}$; units on every number.

#### u10-wp-01 — Answer key

**(a)** Gaussian surface: closed surface inside the metal ($a<r<b$), where $E=0$, so $q_{enc}=0$.
$q+Q_{in}=0 \Rightarrow$ $\boxed{Q_{\text{inner}}=+2.0\ \mu\text{C}}$; $Q_{in}+Q_{out}=+5.0\ \mu$C $\Rightarrow$ $\boxed{Q_{\text{outer}}=+3.0\ \mu\text{C}}$

**(b)** (i) Inner: **non-uniform** (denser near the off-centre bead; it must cancel the bead's field in the metal). (ii) Outer: **uniform** (field in the metal is zero, so the outer charge sees no cavity information and is symmetric on a sphere).

**(c)** Gaussian sphere $r=10.0$ cm encloses net $+3.0\ \mu$C: $E=kQ/r^2=$ $\boxed{2.70\times10^{6}\ \text{N/C, radially outward}}$
$V_{shell}=k(3.0\ \mu\text{C})/b=$ $\boxed{4.50\times10^{5}\ \text{V}}$

**(d)** Bead touches the (conducting) wall: its $-2.0\ \mu$C cancels the $+2.0\ \mu$C on the inner surface, bead becomes neutral, shell net $=+3.0\ \mu$C. Removing it changes nothing: $\boxed{\text{stays the same}}$ ($2.70\times10^6$ N/C). (If the bead were an insulator and could be removed still charged, the shell would hold $+5.0\ \mu$C and $E=4.50\times10^6$ N/C: increases.)

#### u10-wp-02 — Solution

**Setup.** Battery connected, so $\Delta V=12.0$ V is fixed. $A=(0.120\ \text{m})^2=1.44\times10^{-2}\ \text{m}^2$, $d=1.50\times10^{-3}$ m. Between large close plates the field is uniform: $E=\sigma/\varepsilon_0=\Delta V/d$.

##### (a)
$$C=\frac{\varepsilon_0A}{d}=\frac{(8.85\times10^{-12})(1.44\times10^{-2})}{1.50\times10^{-3}}=\boxed{8.50\times10^{-11}\ \text{F}=85.0\ \text{pF}}$$
$$Q=C\Delta V=(8.50\times10^{-11})(12.0)=\boxed{1.02\times10^{-9}\ \text{C}},\qquad \sigma=\frac QA=\boxed{7.08\times10^{-8}\ \text{C/m}^2}$$

##### (b)
$$E=\frac{\Delta V}{d}=\frac{12.0}{1.50\times10^{-3}}=\boxed{8.00\times10^{3}\ \text{V/m}}\quad(\text{check: }\sigma/\varepsilon_0=8.00\times10^3\ \text{V/m ✓})$$
$$u=\tfrac12\varepsilon_0E^2=\tfrac12(8.85\times10^{-12})(8.00\times10^3)^2=\boxed{2.83\times10^{-4}\ \text{J/m}^3}$$
The field fills the volume $Ad=2.16\times10^{-5}\ \text{m}^3$ uniformly:
$$U=u\,Ad=(2.83\times10^{-4})(2.16\times10^{-5})=\boxed{6.12\times10^{-9}\ \text{J}}$$
Check: $\tfrac12Q\Delta V=\tfrac12(1.02\times10^{-9})(12.0)=6.12\times10^{-9}$ J ✓. (Algebraically, $\tfrac12\varepsilon_0E^2\cdot Ad=\tfrac12\frac{\varepsilon_0A}{d}(Ed)^2=\tfrac12C\Delta V^2$.)

##### (c)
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

#### u10-wp-02 — Answer key

**(a)** $C=\varepsilon_0A/d$, $A=1.44\times10^{-2}$ m²: $\boxed{C=8.50\times10^{-11}\ \text{F}}$; $Q=C\Delta V=$ $\boxed{1.02\times10^{-9}\ \text{C}}$; $\sigma=Q/A=$ $\boxed{7.08\times10^{-8}\ \text{C/m}^2}$

**(b)** $E=\Delta V/d=$ $\boxed{8.00\times10^{3}\ \text{V/m}}$ ($=\sigma/\varepsilon_0$). $u=\tfrac12\varepsilon_0E^2=$ $\boxed{2.83\times10^{-4}\ \text{J/m}^3}$.
$U=u\,Ad=u(2.16\times10^{-5}\text{ m}^3)=$ $\boxed{6.12\times10^{-9}\ \text{J}}$; check $\tfrac12Q\Delta V=6.12\times10^{-9}$ J.

**(c)** Force on electron opposite $E$ (E points + to −), so it strikes the $\boxed{\text{positive (upper) plate}}$.
$a=eE/m=1.41\times10^{15}$ m/s²; sideways $d/2=7.5\times10^{-4}$ m $\Rightarrow t=1.03\times10^{-9}$ s; $x=v_0t=$ $\boxed{2.1\ \text{cm}}$ from the entrance edge (< 12.0 cm, so it hits).

#### u10-wp-03 — Solution

**Key idea.** A conductor is one equipotential, so its potential equals the potential at its centre. At the centre, every surface charge element $dq$ is the same distance $R$ away, so the surface charge contributes $\int k\,dq/R=kQ_{\text{sphere}}/R$ **whatever its distribution**.

##### (a)
The sphere **polarizes**: electrons are pulled toward the bead, leaving negative charge on the near side and an equal positive charge on the far side; the net charge stays zero. $\boxed{E=0\text{ at }O}$ (and everywhere inside the metal): the induced charges arrange themselves to cancel the bead's field inside.

##### (b)
$$V_{\text{sphere}}=V(O)=\frac{kq}{D}+\frac{kQ_{\text{sphere}}}{R}=\frac{(8.99\times10^9)(6.0\times10^{-9})}{0.300}+0=\boxed{1.8\times10^{2}\ \text{V}}$$

##### (c)
Grounding fixes $V_{\text{sphere}}=0$ (it does **not** force $Q=0$):
$$0=\frac{kq}{D}+\frac{kQ'}{R}\quad\Rightarrow\quad Q'=-q\frac RD=-(6.0\ \text{nC})\frac{10.0}{30.0}=\boxed{-2.0\ \text{nC}}$$
The sphere was at $+180$ V, above ground, so **electrons flow from ground onto the sphere** (about $1.2\times10^{10}$ of them).

##### (d)
With S open, the $-2.0$ nC has nowhere to go: $\boxed{Q=-2.0\ \text{nC}}$. Once the bead is far away, nothing outside favours any side, so the charge spreads **uniformly** over the surface. Just outside:
$$E=\frac{k|Q|}{R^2}=\frac{(8.99\times10^9)(2.0\times10^{-9})}{(0.100)^2}=\boxed{1.8\times10^{3}\ \text{N/C, directed toward the centre}}$$

##### (e)
$\boxed{Q=0.}$ While S is closed, the sphere's potential is held at zero. With the bead gone, $V=0$ requires $kQ/R=0$, so the $-2.0$ nC flows back to ground before S is opened. Order matters: break the ground connection first, then remove the inducing charge.

**Units check.** $kq/D$: (N·m²/C²)(C)/m = N·m/C = V ✓. $Q'=-qR/D$ is a charge times a ratio of lengths ✓.
**Limiting cases.** $D\to\infty$: $Q'\to0$, no induction ✓. $D\to R$ (bead at the surface): $Q'\to-q$, the sphere fully cancels the bead, as when the bead sits right against the metal ✓.

> **Points a reader would look for**
> - $E=0$ inside the conductor; polarization with zero net charge.
> - Potential of a conductor = potential at its centre; surface-charge term $kQ/R$ regardless of distribution.
> - Grounding means $V=0$, giving $Q'=-qR/D\neq0$.
> - Direction of electron flow from the sign of $V$ before grounding.
> - Final charge uniform; $E=k|Q|/R^2$ inward; order of steps in (e).

#### u10-wp-03 — Answer key

**(a)** Polarization: negative charge on the near side, equal positive on the far side, net zero. $\boxed{E=0\ \text{at}\ O}$ (zero everywhere in the metal).

**(b)** Conductor is an equipotential; $V=V(O)=kq/D+kQ_{sph}/R$ with $Q_{sph}=0$: $\boxed{V=180\ \text{V}}$ (179.8 V).

**(c)** Grounded: $V=0\Rightarrow kq/D+kQ'/R=0\Rightarrow Q'=-qR/D=$ $\boxed{-2.0\ \text{nC}}$. Sphere was at +180 V, so $\boxed{\text{electrons flow from ground onto the sphere}}$ (~$1.25\times10^{10}$).

**(d)** S open, charge trapped: $\boxed{Q=-2.0\ \text{nC}}$, spreading **uniformly** once the bead is far away. $E=k|Q|/R^2=$ $\boxed{1.80\times10^{3}\ \text{N/C, toward the centre}}$

**(e)** Bead removed while grounded: $V=0$ with no other charge $\Rightarrow kQ/R=0$, so $\boxed{Q=0}$ (the $-2.0$ nC returns to ground).

#### u10-wp-04 — Solution

**Setup.** Joined conductors end at the **same potential** (charge moves until there is no potential difference to push it). Total charge is conserved: $q_A+q_B=4Q-2Q=2Q$. Far apart, each sphere's potential is just $kq/R$ from its own charge.

##### (a)
$$\frac{kq_A}{R}=\frac{kq_B}{3R}\ \Rightarrow\ q_B=3q_A;\qquad q_A+3q_A=2Q$$
$$\boxed{q_A=+\tfrac12Q,\qquad q_B=+\tfrac32Q}$$
Charge splits in proportion to radius, not equally. Sphere B changes sign.

##### (b)
$$V=\frac{kq_A}{R}=\boxed{\frac{kQ}{2R}}\qquad(\text{check: }\tfrac{k(3Q/2)}{3R}=\tfrac{kQ}{2R}\ ✓)$$

##### (c)
$$E_A=\frac{kq_A}{R^2}=\frac{kQ}{2R^2},\qquad E_B=\frac{kq_B}{(3R)^2}=\frac{kQ}{6R^2}\quad\Rightarrow\quad\boxed{\frac{E_A}{E_B}=3}$$
Since $E=\sigma/\varepsilon_0$ just outside a conductor, $\boxed{\sigma_A=3\sigma_B}$: the **smaller sphere** has the larger surface density (with equal $V$, $E=V/R$, so $E\propto1/R$). This is why sharp points discharge first.

##### (d)
Sphere A goes from $+4Q$ to $+\tfrac12Q$: $\boxed{\tfrac72Q}$ of charge passes through the wire. Initially $V_A=\dfrac{4kQ}{R}>0$ and $V_B=\dfrac{k(-2Q)}{3R}<0$. Positive charge would move from high to low potential (A → B), so **electrons move from B to A** (low to high potential). That makes A less positive and B less negative, then positive, until the potentials match.

##### (e)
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

#### u10-wp-04 — Answer key

**(a)** Same potential: $kq_A/R=kq_B/3R\Rightarrow q_B=3q_A$; conservation $q_A+q_B=2Q$. $\boxed{q_A=+Q/2,\quad q_B=+3Q/2}$

**(b)** $V=kq_A/R=$ $\boxed{kQ/(2R)}$

**(c)** $E_A=kQ/2R^2$, $E_B=kQ/6R^2$: $\boxed{E_A/E_B=3}$; $E=\sigma/\varepsilon_0\Rightarrow$ $\boxed{\sigma_A=3\sigma_B}$ (small sphere A has the greater $\sigma$).

**(d)** A goes $+4Q\to+Q/2$: $\boxed{7Q/2}$ passes through the wire. $V_A=4kQ/R>0>V_B=-2kQ/3R$: conventional current A→B, so $\boxed{\text{electrons move B}\to\text{A}}$.

**(e)** $U=kq^2/2R_s$: $U_i=8kQ^2/R+2kQ^2/3R=26kQ^2/3R$; $U_f=kQ^2/8R+3kQ^2/8R=kQ^2/2R$.
$\boxed{\Delta E_{other}=49kQ^2/(6R)}$

#### u10-wp-05 — Solution

**Decide what is fixed in each step first.** S closed ⇒ $\Delta V=20.0$ V fixed. S open ⇒ the plates are isolated ⇒ $Q$ fixed. Use $C=\kappa C_0$ when the slab fills the gap, $E=\Delta V/d$, and the form of $U$ that uses the fixed quantity ($U=\tfrac12C\Delta V^2$ at fixed $\Delta V$; $U=Q^2/2C$ at fixed $Q$).

##### (a)

| End of step | What is fixed | $C$ (pF) | $Q$ (nC) | $\Delta V$ (V) | $E$ (V/m) | $U$ (J) |
|---|---|---|---|---|---|---|
| 1 (air, S closed) | $\Delta V$ | 50.0 | 1.00 | 20.0 | $1.00\times10^4$ | $1.00\times10^{-8}$ |
| 2 (slab in, S closed) | $\Delta V$ | 150 | 3.00 | 20.0 | $1.00\times10^4$ | $3.00\times10^{-8}$ |
| 3 (slab out, S open) | $Q$ | 50.0 | 3.00 | 60.0 | $3.00\times10^4$ | $9.00\times10^{-8}$ |

Working: Step 2, $Q=\kappa C_0\Delta V_0$; $E=\Delta V/d$ unchanged because $\Delta V$ and $d$ are unchanged. Step 3, $\Delta V=Q/C_0=3.00\ \text{nC}/50.0\ \text{pF}=60.0$ V and $U=Q^2/2C_0=(3.00\times10^{-9})^2/(2\cdot50.0\times10^{-12})$.

##### (b)
The battery moves $\Delta Q=+2.00$ nC through $20.0$ V:
$$W_{\text{bat}}=\Delta Q\,\Delta V_0=(2.00\times10^{-9})(20.0)=\boxed{4.00\times10^{-8}\ \text{J}}$$
Energy bookkeeping, $W_{\text{bat}}+W_{\text{person}}=\Delta U=3.00\times10^{-8}-1.00\times10^{-8}=2.00\times10^{-8}$ J:
$$W_{\text{person}}=\boxed{-2.00\times10^{-8}\ \text{J}}$$
The person does negative work: they hold the slab back as it moves in. So the field **pulls the slab into the gap** (the pull comes from the fringing field near the plate edges: there the field has a component along the slab's motion, and it attracts the slab's induced surface charges into the stronger-field region between the plates. An ideal uniform field between the plates would exert no force along the slab, which is why this effect is not captured by $E=\Delta V/d$ alone). Half the battery's work is stored; the other half goes into pulling the slab in.

##### (c)
Isolated, so $W_{\text{person}}=\Delta U=9.00\times10^{-8}-3.00\times10^{-8}=\boxed{6.00\times10^{-8}\ \text{J}}$ (positive: the field resists removal).
**Why $E$ grows:** with the slab in, its polarization put bound charge next to each plate opposite in sign to the plate's charge, cancelling part of the plate's field ($E=E_{\text{free}}/\kappa$). Pulling the slab out removes that partial cancellation, so the field returns to the full $E=Q/(\varepsilon_0A)$ of $3.00$ nC, three times the field of Step 2.

##### (d)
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

#### u10-wp-05 — Answer key

**(a)**

| End of step | fixed | $C$ | $Q$ | $\Delta V$ | $E$ | $U$ |
|---|---|---|---|---|---|---|
| 1 | $\Delta V$ | 50 pF | 1.00 nC | 20 V | $1.0\times10^4$ V/m | 10 nJ |
| 2 | $\Delta V$ | 150 pF | 3.00 nC | 20 V | $1.0\times10^4$ V/m | 30 nJ |
| 3 | $Q$ | 50 pF | 3.00 nC | 60 V | $3.0\times10^4$ V/m | 90 nJ |

**(b)** $W_{bat}=\Delta Q\,\Delta V_0=(2.00\text{ nC})(20\text{ V})=$ $\boxed{40\ \text{nJ}}$. $W_{bat}+W_{person}=\Delta U=20$ nJ $\Rightarrow$ $\boxed{W_{person}=-20\ \text{nJ}}$. Negative: the person holds the slab back, so the field **pulls it in**.

**(c)** Isolated: $W_{person}=\Delta U=90-30=$ $\boxed{+60\ \text{nJ}}$. $E$ rises because the slab's bound (polarization) charge partly cancelled the free-charge field ($E=E_{free}/\kappa$); removing it restores $E=Q/\varepsilon_0A$, 3x larger, with $Q$ unchanged.

**(d)** $Q\to C_0\Delta V_0=1.00$ nC: $\boxed{2.00\ \text{nC flows back into the battery}}$. Work on battery $=(2.00\text{ nC})(20\text{ V})=$ $\boxed{40\ \text{nJ}}$. Capacitor loses $90-10=80$ nJ, so dissipated $=$ $\boxed{40\ \text{nJ}}$.

#### u10-wp-06 — Solution

**Tools.** (1) A Gaussian sphere inside any metal has $E=0$, so it encloses zero net charge. (2) Spherically symmetric charges: field outside a sphere of charge acts as if the charge were at the centre; inside a uniform spherical shell of charge, that shell contributes zero field and a constant potential $kQ_{\text{shell}}/r_{\text{shell}}$. (3) Grounding fixes $V=0$, not $Q=0$.

##### (a) Case 1
- Thin shell, inside: Gaussian sphere just inside the thin metal must enclose zero ⇒ $\boxed{-q}$.
- Thin shell, outside: shell is neutral ⇒ $\boxed{+q}$.
- Thick shell at $2R$: Gaussian sphere in the thick metal encloses $q-q+q+Q_{2R}=0$ ⇒ $\boxed{-q}$.
- Thick shell at $3R$: $+5q-(-q)$ ⇒ $\boxed{+6q}$.

##### (b) Case 1
Integrate inward from infinity. For $r>3R$: $E=\dfrac{k(6q)}{r^2}$, so $V(3R)=\dfrac{6kq}{3R}=\dfrac{2kq}{R}$. The thick metal is an equipotential: $V(2R)=\dfrac{2kq}{R}$. For $R<r<2R$: $q_{\text{enc}}=+q$, $E=\dfrac{kq}{r^2}$:
$$V(R)=V(2R)+\int_R^{2R}\frac{kq}{r^2}\,dr=\frac{2kq}{R}+kq\left(\frac1R-\frac1{2R}\right)=\boxed{\frac{5kq}{2R}}$$

##### (c) Case 2
Let the thin shell's net charge be $Q_1$. Its inner surface is still $-q$; its outer surface is $q+Q_1$; then the $2R$ surface is $-(q+Q_1)$ and the $3R$ surface is $5q+q+Q_1=6q+Q_1$. Set $V(R)=0$, adding the contributions of the surfaces outside or at $R$ (each acts as a uniform shell; the point charge and the $-q$ inner surface cancel at $r\ge R$):
$$0=k\left[\frac{q+Q_1}{R}-\frac{q+Q_1}{2R}+\frac{6q+Q_1}{3R}\right]$$
Multiply by $6R/k$: $3(q+Q_1)+2(6q+Q_1)=0\Rightarrow 15q+5Q_1=0$:
$$\boxed{Q_1=-3q}$$
Surfaces: $-q$, $-2q$ (thin shell); $+2q$, $+3q$ (thick shell). Check: $V(3R)=\dfrac{3kq}{3R}=\dfrac{kq}R$, then $V(R)=\dfrac{kq}R+\displaystyle\int_R^{2R}\frac{k(-2q)}{r^2}dr=\dfrac{kq}R-\dfrac{kq}R=0$ ✓.
Charge $-3q$ (electrons) flowed up the wire **from ground** onto the thin shell.

##### (d) Case 2 — Gaussian spheres of radius $r$
| Region | $q_{\text{enc}}$ | $E_r$ |
|---|---|---|
| $r<R$ | $+q$ | $\boxed{+\dfrac{kq}{r^2}}$ |
| $R<r<2R$ | $q-3q=-2q$ | $\boxed{-\dfrac{2kq}{r^2}}$ (inward) |
| $2R<r<3R$ | metal | $\boxed{0}$ |
| $r>3R$ | $q-3q+5q=+3q$ | $\boxed{+\dfrac{3kq}{r^2}}$ |

> **[Figure]** E_r vs r: positive 1/r^2 for r<R reaching kq/R^2 at R; jumps to -2kq/R^2 just outside R and rises toward -kq/(2R^2) at 2R; zero from 2R to 3R; jumps to kq/(3R^2) at 3R and decays as 1/r^2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/figures/u10-wp-06_E-vs-r_solution.png))

Jumps at $R$, $2R$ and $3R$ are where surface charge sits (jump $=\sigma/\varepsilon_0$).

##### (e)
Grounding connects the shell to a reservoir that holds it at $V=0$; charge flows until that condition is met, whatever net charge that takes. In Case 1 the thin shell, though neutral, sat at $V=\dfrac{5kq}{2R}>0$ because the charges around and inside it ($+q$ and the thick shell's $+5q$) raise its potential. To bring it to zero, negative charge must flow onto it from ground. "Grounded ⇒ neutral" only happens when nothing else nearby sets a potential.

**Units check.** $kq/R$ in volts; $kq/r^2$ in N/C ✓. $Q_1$ is a multiple of $q$ ✓.
**Limiting case.** If the thick shell were uncharged (net 0), the same algebra gives $3(q+Q_1)+2(q+Q_1)=0\Rightarrow Q_1=-q$: the grounded shell exactly cancels the centre charge and nothing exists beyond $R$, the familiar grounded-shell result. ✓

> **Points a reader would look for**
> - Inner surface $=-q$ from a Gaussian surface in the metal, in both cases.
> - Potential built by integrating $E$ inward region by region, with the metal as an equipotential.
> - Grounding imposed as $V(R)=0$, with surface charges expressed in terms of the unknown $Q_1$.
> - Correct signs of $E_r$ in each region; jumps at surface charges; zero in the metal.
> - Explicit statement: grounding sets $V$, not $Q$.

#### u10-wp-06 — Answer key (checker's independent solution)

##### (a) Case 1 (S open, thin shell neutral)
| Surface | Charge |
|---|---|
| thin shell, inside (r = R) | **$\boxed{-q}$** |
| thin shell, outside (r = R) | **$\boxed{+q}$** |
| thick shell, r = 2R | **$\boxed{-q}$** |
| thick shell, r = 3R | **$\boxed{+6q}$** |

Steps: Gaussian sphere inside each metal has E = 0, so it encloses zero. Thick shell net +5q gives 5q − (−q) = +6q outside.

##### (b) $\boxed{V_{\text{thin}}=\dfrac{5kq}{2R}}$
$V(3R)=k(6q)/3R=2kq/R$; metal is an equipotential, so $V(2R)=2kq/R$; then $V(R)=2kq/R+\int_R^{2R}kq/r^2\,dr=2kq/R+kq/2R$.

##### (c) $\boxed{Q_1=-3q}$
Surfaces: $-q$, $q+Q_1$, $-(q+Q_1)$, $6q+Q_1$. Set $V(R)=0$: $k(6q+Q_1)/3R + k(q+Q_1)/2R=0 \Rightarrow 15q+5Q_1=0$.
Final surface charges: $-q$, $-2q$ (thin); $+2q$, $+3q$ (thick).

##### (d) $E_r$ (Case 2)
| Region | $E_r$ |
|---|---|
| $r<R$ | $\boxed{+kq/r^2}$ |
| $R<r<2R$ | $\boxed{-2kq/r^2}$ |
| $2R<r<3R$ | $\boxed{0}$ |
| $r>3R$ | $\boxed{+3kq/r^2}$ |

> **[Figure]** Correct E_r vs r graph for Case 2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/answer_keys/figures/u10-wp-06_key_d.png))

##### (e)
Grounding sets $V=0$, not $Q=0$. In Case 1 the neutral thin shell sits at $5kq/2R>0$ (set by the surrounding +q and +5q), so negative charge ($-3q$) must flow up from ground until $V=0$.

#### u10-wp-07 — Solution

##### (a)
**Gaussian surface:** a coaxial cylinder of radius $r$ ($a<r<b$) and length $\ell$. By symmetry $\vec E$ is radial and has the same magnitude on the curved side; the end caps carry no flux ($\vec E\perp d\vec A$ there).
$$\oint\vec E\cdot d\vec A=\frac{q_{\text{enc}}}{\varepsilon_0}\ \Rightarrow\ E(2\pi r\ell)=\frac{\lambda\ell}{\varepsilon_0}\ \Rightarrow\ \boxed{E=\frac{\lambda}{2\pi\varepsilon_0r}}$$
$$\Delta V=\left|-\int_a^b\vec E\cdot d\vec r\right|=\int_a^b\frac{\lambda}{2\pi\varepsilon_0r}\,dr=\boxed{\frac{\lambda}{2\pi\varepsilon_0}\ln\frac ba}$$
$$\frac{C_0}{\ell}=\frac{\lambda}{\Delta V}=\boxed{\frac{2\pi\varepsilon_0}{\ln(b/a)}}$$

##### (b)
Filling the whole gap multiplies $C$ by $\kappa$ (for fixed $\lambda$ the field and $\Delta V$ fall by $\kappa$):
$$\frac C\ell=\frac{2\pi\kappa\varepsilon_0}{\ln(b/a)}=\frac{2\pi(2.25)(8.85\times10^{-12})}{\ln(1.47/0.45)}=\frac{1.25\times10^{-10}}{1.184}=\boxed{1.06\times10^{-10}\ \text{F/m}\approx106\ \text{pF/m}}$$
(Real RG-58 coax is about 100 pF/m.)
The classmate's formula gives $\dfrac{2.25(8.85\times10^{-12})(2\pi)(4.5\times10^{-4})}{1.02\times10^{-3}}=\boxed{5.5\times10^{-11}\ \text{F/m}}$, about half the true value. $C=\kappa\varepsilon_0A/d$ assumes a **uniform** field between flat plates of equal area. Here $E\propto1/r$ and the surfaces have different areas, so the field must be found with Gauss's law and integrated. (This was the most common error on the 2025 exam's cylindrical-capacitor question.)

##### (c)
With the dielectric, $E=\dfrac{\lambda}{2\pi\kappa\varepsilon_0r}$ and $u=\tfrac12\kappa\varepsilon_0E^2$. Shell volume $dV=2\pi r\ell\,dr$:
$$U(a\to s)=\int_a^s\frac12\kappa\varepsilon_0\frac{\lambda^2}{4\pi^2\kappa^2\varepsilon_0^2r^2}\,2\pi r\ell\,dr=\frac{\lambda^2\ell}{4\pi\kappa\varepsilon_0}\ln\frac sa$$
$$\frac{U(a\to\sqrt{ab})}{U(a\to b)}=\frac{\ln(\sqrt{ab}/a)}{\ln(b/a)}=\frac{\tfrac12\ln(b/a)}{\ln(b/a)}=\boxed{\tfrac12}$$
Check: $U(a\to b)=\dfrac{\lambda^2\ell}{4\pi\kappa\varepsilon_0}\ln\dfrac ba=\dfrac{(\lambda\ell)^2}{2C}$ ✓. Here $\sqrt{ab}=0.81$ mm: half the energy sits in the inner third of the gap, where the field is strongest.

##### (d)
(i) The field is largest at $r=a$: $E_{\max}=\dfrac{\lambda}{2\pi\kappa\varepsilon_0a}$, so $\lambda_{\max}=2\pi\kappa\varepsilon_0aE_{\max}$ and
$$\Delta V_{\max}=\frac{\lambda_{\max}}{2\pi\kappa\varepsilon_0}\ln\frac ba=E_{\max}\,a\ln\frac ba=(2.0\times10^7)(4.5\times10^{-4})(1.184)=\boxed{1.1\times10^{4}\ \text{V}}$$
(ii) Maximize $f(a)=a\ln(b/a)$: $f'(a)=\ln(b/a)-1=0$ ⇒ $\boxed{a=b/e}$ ($f''=-1/a<0$, a maximum). Then $\Delta V_{\max}=E_{\max}\dfrac be=\dfrac{(2.0\times10^7)(1.47\times10^{-3})}{2.718}=\boxed{1.08\times10^{4}\ \text{V}}$, only 1.5% above (i): $a=0.45$ mm is close to $b/e=0.54$ mm. (A thinner core concentrates the field; a thicker core leaves too little gap.)

##### (e) Extension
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

#### u10-wp-07 — Answer key (checker's independent solution)

##### (a) Air
Gauss, coaxial cylinder: $E(2\pi r\ell)=\lambda\ell/\varepsilon_0$.
$$\boxed{E=\frac{\lambda}{2\pi\varepsilon_0 r}},\qquad \boxed{\Delta V=\frac{\lambda}{2\pi\varepsilon_0}\ln\frac ba},\qquad \boxed{\frac{C_0}{\ell}=\frac{2\pi\varepsilon_0}{\ln(b/a)}}\ (=47.0\ \text{pF/m})$$

##### (b) Polyethylene filled
$\ln(b/a)=\ln(3.267)=1.184$. $\;\boxed{C/\ell=2\pi\kappa\varepsilon_0/\ln(b/a)=1.06\times10^{-10}\ \text{F/m}\ (106\ \text{pF/m})}$.
Classmate's formula: $\boxed{5.5\times10^{-11}\ \text{F/m}}$ (about half). Wrong because $E\propto1/r$ is not uniform and the two surfaces have different areas; parallel-plate result holds only for $b-a\ll a$.

##### (c) Half the energy inside $\sqrt{ab}$
$u=\tfrac12\kappa\varepsilon_0E^2$, $dV=2\pi r\ell\,dr$ gives $U(a\to s)\propto\ln(s/a)$. At $s=\sqrt{ab}$: $\ln(s/a)=\tfrac12\ln(b/a)$, so the ratio is $\boxed{1/2}$ independent of $a,b,\kappa$.

##### (d)
(i) $E_{\max}$ at $r=a$: $\Delta V_{\max}=E_{\max}\,a\ln(b/a)=\boxed{1.07\times10^4\ \text{V}}$ (10 654 V).
(ii) $d/da[a\ln(b/a)]=\ln(b/a)-1=0\Rightarrow\boxed{a=b/e=0.541\ \text{mm}}$; $\boxed{\Delta V_{\max}=E_{\max}b/e=1.08\times10^4\ \text{V}}$ (10 816 V).

##### (e) Partial fill ($a<r<c$ polyethylene)
$$\Delta V=\frac{\lambda}{2\pi\varepsilon_0}\left[\frac1\kappa\ln\frac ca+\ln\frac bc\right]\Rightarrow \boxed{\frac C\ell=\frac{2\pi\varepsilon_0}{\frac1\kappa\ln\frac ca+\ln\frac bc}=7.5\times10^{-11}\ \text{F/m}}$$
(75.2 pF/m; between 47 and 106 pF/m.)

#### u10-wp-08 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

##### Worked solution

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

##### Scoring guideline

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

##### Common mistakes (drawn from Chief Reader commentary)
- Treating the connected capacitor as isolated (or the reverse) — flagged on the 2025 dielectric part and in earlier capacitor questions; decide what is fixed before writing $U$.
- Arguing "$U$ depends only on $C$": the 2023 report notes students claimed energy tracks capacitance without asking whether $Q$ or $\Delta V$ is fixed.
- Sketches that do not match the derived functional dependence (e.g. a straight line for $1/x$); the 2025 report stresses building a sketch from the expression.
- Field arrows of different lengths between the plates, or a nonzero field drawn outside the plates.
- Saying "energy is conserved, so $U$ increases by the work done" without accounting for the battery.

#### u10-wp-08 — Answer key (TBR, 12 pt)

**A.** Points 1 and 2: equal-length arrows pointing **down** (from + top plate to − bottom plate). Point 3: **$\boxed{E=0}$**.

**B.** $U=\tfrac12C\Delta V_0^2$, $C=\varepsilon_0A/x$ $\Rightarrow$ $\boxed{U=\dfrac{\varepsilon_0A\,\Delta V_0^2}{2x}}$.

**C.** Trial 1 (S closed, $\Delta V$ fixed): $U=U_0d_0/x$, decreasing, concave up, $U_0/3$ at $3d_0$.
Trial 2 (S open, $Q$ fixed): $U=Q^2x/2\varepsilon_0A=U_0x/d_0$, straight line up to $3U_0$ at $3d_0$.

> **[Figure]** Correct graphs of U vs x for both trials ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/answer_keys/figures/u10-wp-08_key_C.png))

**D.** i. **Not consistent** (U falls in Trial 1).
ii. $\Delta V$ fixed, $C$ falls, so $Q=C\Delta V_0$ falls; charge flows back into the battery. Work by person ($2U_0/3$ over $d_0\to3d_0$) plus the lost stored energy ($2U_0/3$) goes into the battery ($\Delta Q\,\Delta V_0=\tfrac43U_0$). SymPy-checked.

##### Points table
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

#### u10-wp-09 — Solution and scoring guideline

**Question 4: Qualitative/Quantitative Translation (QQT) — 8 points**

##### Worked solution

**A.** $\boxed{V_2<V_1}$. Before grounding, the shell's inner surface carries $-Q$ and its outer surface $+Q$ (the shell is neutral). Between the sphere and the shell, a Gaussian sphere encloses $+Q$ both before and after grounding, so the field there, and therefore the potential difference between sphere and shell, does not change. What changes is the shell's own potential: before, its outer $+Q$ makes a field outside, so the shell is above zero; after grounding, the outer $+Q$ flows to ground and the shell is at zero. The sphere is a fixed potential difference above the shell, so the sphere's potential drops by the same amount.

**B.** Gaussian sphere of radius $r$, $a<r<2a$: $E(4\pi r^2)=Q/\varepsilon_0$, so $E=\dfrac{Q}{4\pi\varepsilon_0r^2}$.
$$\Delta V=\left|-\int_a^{2a}\vec E\cdot d\vec r\right|=\int_a^{2a}\frac{Q}{4\pi\varepsilon_0r^2}dr=\frac{Q}{4\pi\varepsilon_0}\left(\frac1a-\frac1{2a}\right)=\frac{Q}{8\pi\varepsilon_0a}$$
$$C=\frac{Q}{\Delta V}\quad\Rightarrow\quad\boxed{C=8\pi\varepsilon_0a}$$

**C.** $\boxed{\text{Consistent.}}$ After grounding, the shell is at $V=0$, so the sphere's potential equals $\Delta V$: $V_2=\dfrac QC=\dfrac{Q}{8\pi\varepsilon_0a}$. Before grounding, the shell was at $\dfrac{Q}{4\pi\varepsilon_0(2a)}$ (outer $+Q$ seen from outside), so $V_1=\dfrac{Q}{8\pi\varepsilon_0a}+\dfrac{Q}{8\pi\varepsilon_0a}=\dfrac{Q}{4\pi\varepsilon_0a}$. The student's $V_2$ is half of $V_1$, so $V_2<V_1$, as claimed in Part A.

**Units check.** $\varepsilon_0a$: (F/m)(m) = F ✓.
**Limiting case.** General shell radius $b$: $C=\dfrac{4\pi\varepsilon_0ab}{b-a}$; $b\to\infty$ gives the isolated sphere $4\pi\varepsilon_0a$, and then $V_1=V_2$ because the outer charge is infinitely far away ✓.

##### Scoring guideline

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

##### Common mistakes (drawn from Chief Reader commentary)
- "Grounding removes all the shell's charge" — the inner $-Q$ stays; only the outer $+Q$ leaves (V = 0, not Q = 0).
- Saying "$E=0$ inside a conductor so $V=0$"; the sphere is an equipotential at a nonzero value.
- Justifications in Part A that only restate the claim; readers want the cause (field between unchanged, shell potential drops). Recent CR reports note that justifications often lack the needed physical link.
- Integrals done in one leap with the limits not shown, or $\ln$ appearing from using a cylindrical field (2025 CR).
- $C=\varepsilon_0A/d$ with $A=4\pi a^2$, $d=a$: the parallel-plate trap in spherical form.

#### u10-wp-09 — Answer key (QQT, 8 pt)

**A.** $\boxed{V_2<V_1}$. Enclosed charge between sphere and shell is $+Q$ before and after, so $\Delta V_{\text{sphere-shell}}$ is unchanged. Before: shell (neutral, outer surface +Q) is at $kQ/2a>0$; after: shell at 0. Sphere stays the same amount above the shell, so it drops. (Numerically $V_1=kQ/a$, $V_2=kQ/2a$.)

**B.** $E=Q/4\pi\varepsilon_0r^2$ for $a<r<2a$; $\Delta V=\frac{Q}{4\pi\varepsilon_0}\left(\frac1a-\frac1{2a}\right)=\frac{Q}{8\pi\varepsilon_0a}$; $\boxed{C=8\pi\varepsilon_0a}$.

**C.** $\boxed{\text{Consistent}}$. Shell at 0 after grounding, so $V_2=Q/C=Q/8\pi\varepsilon_0a=kQ/2a$, which is half of $V_1=Q/4\pi\varepsilon_0a$; thus $V_2<V_1$.

##### Points table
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

#### u10-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

##### Worked solution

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

##### Scoring guideline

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

##### Typical errors (items tagged CR are from Chief Reader notes in the Chief Reader reports)
- "Use the caliper to calculate the thickness": instruments measure, students calculate (CR 2025 Q3 A).
- Changing the plate area and the thickness in the same series.
- Plotting $C$ vs $d$ and drawing a straight line through a curve; linearize first.
- Forcing the line through the origin: here the leads add a constant, so the line should not pass through zero. Use the slope.
- Axis labels without units, or a scale built from the data values instead of equal increments (CR 2025 Q3 C).
- Using data points for the slope, or forgetting to convert pF to F and mm$^{-1}$ to m$^{-1}$ (or using $A=0.200$ instead of $0.0400$ m²).

#### u10-wp-10 — Answer key (LAB, 10 pt)

Model: $C=\varepsilon_0A/d+C_{\text{leads}}$, $A=0.0400\ \text{m}^2$.

**A (Exp 1).** Measure plate side (meterstick) and compute $A$; stack $n=1,\dots,6$ sheets, press with block; measure total thickness $d$ with caliper (several places, average); read $C$ each time. Reduce uncertainty: many thicknesses, repeat/average, remove air gaps, zero or subtract lead capacitance.

**B.** Graph $C$ vs $1/d$; slope $=\kappa\varepsilon_0A$, so $\kappa=\text{slope}/(\varepsilon_0A)$.

**C (i).** Vertical: $C$ (pF); horizontal: $1/d$ (m$^{-1}$).

| $1/d$ (m$^{-1}$) | 1000 | 667 | 500 | 333 | 250 |
|---|---|---|---|---|---|
| $C$ (pF) | 386 | 265 | 209 | 147 | 119 |

> **[Figure]** Correct C vs 1/d graph with best-fit line ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-10/answer_keys/figures/u10-wp-10_key_C.png))

**D.** Slope (least squares) $=3.56\times10^{-13}$ F$\cdot$m (intercept 29 pF = leads). $\boxed{\varepsilon_0=\text{slope}/A\approx8.9\times10^{-12}\ \text{F/m}}$ (8.90).

##### Points table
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
