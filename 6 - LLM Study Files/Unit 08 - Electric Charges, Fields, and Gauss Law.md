# AP Physics C: E&M — Unit 8: Electric Charges, Fields, and Gauss's Law (AI tutor file)

Created by **Jonathan Bardolf** ([@jonathanbardolf](https://github.com/jonathanbardolf)) · source: https://github.com/jonathanbardolf/ap-physics-c-em-review · license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free for non-commercial use with credit to Jonathan Bardolf). AP® is a trademark of the College Board, which did not produce or endorse this.

**AI use disclosure.** Built by Jonathan Bardolf with Claude (Anthropic). I steered the project throughout and supplied a corpus of my own class notes and other human-made study materials. Working from that, the official AP Course and Exam Description, and released past AP exams, Claude wrote the notes and original problems, and separate AI checker agents independently re-solved and verified every problem. I reviewed the results; errors are possible, so report any you find.

*Scope: Unit 8 notes, 10 problems, then (TUTOR ONLY) solutions and keys; equation sheet at the end.*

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

## Unit 8 — Electric Charges, Fields, and Gauss's Law

### Unit 8 notes

#### Unit 8: Electric Charges, Fields, and Gauss's Law (concepts)

Quick reference. Full derivations: the derivations section. Traps: the common mistakes section.

##### 8.1 Electric Charge and Electric Force
**Focus question:** How hard, and which way, do two charges push or pull on each other?
- Charge is a signed scalar, quantized in units of $e=1.60\times10^{-19}$ C (electron $-e$, proton $+e$).
- Coulomb: $|\vec F_E|=k\dfrac{|q_1q_2|}{r^2}$, along the line joining them; like repel, unlike attract. Get the direction from the signs, not from the formula.
- Several charges: add force **vectors** (components). Exam limit: ≤4 charges unless highly symmetric.
- Gravity is always attractive and far weaker charge-for-mass; it wins at large scales only because big objects are nearly neutral.
- Permittivity $\varepsilon$ measures how easily a material polarizes; vacuum has $\varepsilon_0$.

**Example A: $+q$ at the origin, $+q$ at $x=d$, $-q$ at $x=2d$; net force on the middle charge.** Both neighbours push/pull it toward $+x$ (left one repels, right one attracts), so the magnitudes add.
$$F=\frac{kq^2}{d^2}+\frac{kq^2}{d^2}\quad\Rightarrow\quad \boxed{\vec F=\dfrac{2kq^2}{d^2}\,\hat x}$$

##### 8.2 Conservation of Electric Charge and the Process of Charging
**Focus question:** How can an object's charge change, and what stays fixed?
- Net charge of a system changes only by transfer across its boundary (usually electrons). Friction and contact transfer charge.
- Induction/polarization rearranges charge *without* changing the net charge; it happens in neutral objects too. Why a neutral object is attracted: the induced opposite charge sits closer than the like charge, so attraction beats repulsion.
- Grounding connects an object to a huge neutral reservoir (Earth); charge flows until the object is at Earth's potential, which does **not** mean it ends neutral (details in Unit 10).

**Example A: Charged rod near a neutral conducting sphere, sphere briefly grounded, ground removed, then rod removed.** Ground supplies charge opposite to the rod's while the rod holds it there; once isolated, that charge is trapped.
$$\boxed{\text{sphere ends with charge opposite in sign to the rod}}$$

##### 8.3 Electric Fields
**Focus question:** What does a charge do to the space around it?
- Definition: $\vec E=\vec F/q$ for a small positive test charge; units N/C (= V/m). Then $\vec F=q\vec E$ for any charge.
- Point charge: $E=\dfrac{k|q|}{r^2}$, away from $+$, toward $-$. Net field is a vector sum.
- Field lines: start on $+$, end on $-$, never cross; denser lines = stronger field.
- Conductor in equilibrium: $E=0$ inside, excess charge on the surface, $\vec E\perp$ surface just outside. Why: any interior field would push free charges until it is cancelled.
- Insulator: charge stays where placed (inside and on the surface), so the interior field can be nonzero.
- Outside any spherically symmetric charge, $E$ is the point-charge field of the total $Q$ at the centre.

**Example A: Electron released from rest in uniform $E$ between plates, distance $d$.** Constant force, so constant acceleration, opposite to $\vec E$ because $q<0$.
$$a=\frac{eE}{m_e},\qquad v^2=2ad\quad\Rightarrow\quad\boxed{v=\sqrt{\dfrac{2eEd}{m_e}}}$$

##### 8.4 Electric Fields of Charge Distributions
**Focus question:** How do you get $\vec E$ from a continuous object?
- Chop into $dq$ ($\lambda\,dx$, $\sigma\,dA$, $\rho\,dV$), each a point charge: $\vec E=k\displaystyle\int\frac{dq}{r^2}\hat r$. This is a **vector** integral.
- Use symmetry first: decide which components cancel, then integrate only the surviving one (e.g. multiply by $\cos\theta$).
- In scope for calculus (CED boundary): infinite wire/cylinder off axis; thin ring on its axis; semicircular arc (or part) at its centre; finite rod at a collinear point or on its perpendicular bisector. A disk on its axis is **not** on the list.
- Always check limits: far away it must look like $kQ/r^2$.

**Example A: Ring, radius $R$, charge $Q$, point on axis at $x$.** Every $dq$ is the same distance $\sqrt{x^2+R^2}$; perpendicular parts cancel by symmetry, axial parts carry $\cos\theta=x/\sqrt{x^2+R^2}$.
$$E_x=\int\frac{k\,dq}{x^2+R^2}\cdot\frac{x}{\sqrt{x^2+R^2}}\quad\Rightarrow\quad\boxed{E_x=\dfrac{kQx}{(x^2+R^2)^{3/2}}}$$
**Example B: Rod, length $L$, charge $Q$, point on its line at distance $d$ past one end.** No components cancel (all $dq$ push the same way), so integrate the magnitude: $E=\int_d^{d+L}\frac{k\lambda\,ds}{s^2}$.
$$\boxed{E=\dfrac{kQ}{d(d+L)}}\qquad(\to kQ/d^2\text{ for }d\gg L)$$

##### 8.5 Electric Flux
**Focus question:** How much field "passes through" a surface?
- Uniform $\vec E$, flat area: $\Phi_E=\vec E\cdot\vec A=EA\cos\theta$, $\theta$ measured from the area **normal**. Units N·m²/C.
- General: $\Phi_E=\int\vec E\cdot d\vec A$. On a closed surface $d\vec A$ points **outward**: field leaving is $+$, entering is $-$.
- Field parallel to a surface gives zero flux through it.

**Example A: Uniform $E$ along $+x$; closed cube of side $s$.** In through one face, out through the opposite one, zero through the four side faces.
$$\Phi=-Es^2+Es^2+0\quad\Rightarrow\quad\boxed{\Phi_{\text{net}}=0}\quad(\text{no charge inside})$$

##### 8.6 Gauss's Law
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

#### Unit 8 derivations (exam-expected only)

Scope: CED 8.4 boundary (rod, ring, arc, infinite line) and 8.6 boundary (sphere, cylinder, plane). Disk on axis is out of scope. All results checked with SymPy. $k=1/4\pi\varepsilon_0$.

> **[Figure]** Setup: rod with dq at x and point P on the bisector at height y; ring of radius R with point P on its axis at distance x, showing dE and the surviving component ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-08/figures/u08-deriv-rod-ring_setup.png))

---
##### u08-deriv-rod-bisector: finite rod on its perpendicular bisector, and the infinite line
Rod length $L$, uniform $\lambda=Q/L$ along $x\in[-L/2,L/2]$; point P at height $y$ on the bisector.
1. $dq=\lambda\,dx$, distance $r=\sqrt{x^2+y^2}$.
2. Symmetry: $x$-components from $\pm x$ cancel; keep $dE_y=\dfrac{k\lambda\,dx}{r^2}\cdot\dfrac{y}{r}$.
3. $E_y=k\lambda y\displaystyle\int_{-L/2}^{L/2}\frac{dx}{(x^2+y^2)^{3/2}}=k\lambda y\left[\frac{x}{y^2\sqrt{x^2+y^2}}\right]_{-L/2}^{L/2}$
$$\boxed{E=\frac{2k\lambda L}{y\sqrt{L^2+4y^2}}=\frac{kQ}{y\sqrt{y^2+L^2/4}}}$$
- Units: $kQ/(\text{m}\cdot\text{m})$ = N/C. ✓
- Limit $y\gg L$: $E\to kQ/y^2$ (point charge). ✓
- Limit $L\to\infty$: $\boxed{E=\dfrac{2k\lambda}{y}=\dfrac{\lambda}{2\pi\varepsilon_0 y}}$, the infinite line (matches Gauss below). ✓

##### u08-deriv-rod-collinear: finite rod, point on its own line
Rod from $s=d$ to $s=d+L$ measured from P. All $dq$ push along the same line, so no cancellation.
$$E=\int_d^{d+L}\frac{k\lambda\,ds}{s^2}=k\lambda\left(\frac1d-\frac1{d+L}\right)\quad\Rightarrow\quad\boxed{E=\frac{kQ}{d(d+L)}}$$
- Units N/C ✓. Limit $d\gg L$: $kQ/d^2$ ✓. Note it is **not** $kQ/(d+L/2)^2$.

##### u08-deriv-ring-axis: thin ring on its axis
Ring radius $R$, charge $Q$; P on axis at distance $x$ from centre.
1. Every $dq$ is at $r=\sqrt{x^2+R^2}$; perpendicular components cancel around the ring.
2. $dE_x=\dfrac{k\,dq}{r^2}\cos\theta$, $\cos\theta=x/r$; $x$ and $r$ are constant over the ring, so $\int dq=Q$.
$$\boxed{E_x=\frac{kQx}{(x^2+R^2)^{3/2}}}$$
- Limits: $x=0\Rightarrow E=0$ (symmetry) ✓; $x\gg R\Rightarrow kQ/x^2$ ✓. Maximum at $x=R/\sqrt2$.

##### u08-deriv-arc-center: arc at its centre of curvature
Arc radius $R$, uniform $\lambda$, subtending angle $\phi$ symmetric about the $x$-axis.
1. $dq=\lambda R\,d\theta$, all at distance $R$.
2. Off-axis components cancel; keep $dE_x=\dfrac{k\lambda R\,d\theta}{R^2}\cos\theta$.
$$E=\frac{k\lambda}{R}\int_{-\phi/2}^{\phi/2}\cos\theta\,d\theta=\frac{2k\lambda}{R}\sin\frac{\phi}{2}$$
Semicircle ($\phi=\pi$): $\boxed{E=\dfrac{2k\lambda}{R}=\dfrac{2kQ}{\pi R^2}}$, pointing away from the arc's midpoint (for $Q>0$).
- Units: $k\lambda/R$ = N·m²/C² · C/m / m = N/C ✓. Limit: full circle $\phi=2\pi\Rightarrow E=0$ ✓.

---
##### Gauss's-law recipe (what a reader rewards)

> **[Figure]** Gaussian surfaces: concentric sphere radius r, coaxial cylinder radius r and length L with zero-flux caps, pillbox of face area A through a sheet ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-08/figures/u08-deriv-gauss_surfaces.png))

1. State the symmetry and name the surface. 2. Say where $\vec E\parallel d\vec A$ (flux $=EA$) and where $\vec E\perp d\vec A$ (flux 0). 3. Find $q_{\text{enc}}$ (integrate if $\rho$ varies). 4. Solve. 5. Units + a limit.

##### u08-deriv-gauss-sphere: sphere, radius $R$ (uniform, $\rho(r)$, thick shell)
Surface: concentric sphere radius $r$; $E$ radial and constant on it, so $\oint\vec E\cdot d\vec A=E\,4\pi r^2$.
- **Uniform $\rho$, $r<R$:** $q_{\text{enc}}=\rho\frac43\pi r^3=Q\frac{r^3}{R^3}$ $\Rightarrow\ \boxed{E=\dfrac{\rho r}{3\varepsilon_0}=\dfrac{kQr}{R^3}}$. $r\ge R$: $\boxed{E=kQ/r^2}$.
- **Non-uniform $\rho=Ar$, $r<R$:** $q_{\text{enc}}=\int_0^r As\cdot4\pi s^2\,ds=\pi Ar^4$ $\Rightarrow\ \boxed{E=\dfrac{Ar^2}{4\varepsilon_0}}$; outside, $Q=\pi AR^4$ and $E=kQ/r^2$.
- **Thick shell $a<r<b$, uniform $\rho$:** $q_{\text{enc}}=\rho\frac43\pi(r^3-a^3)$ $\Rightarrow\ \boxed{E=\dfrac{\rho(r^3-a^3)}{3\varepsilon_0r^2}}$; $E=0$ for $r<a$ (no charge enclosed).
- Units: $\rho r/\varepsilon_0$ = (C/m³)(m)/(C²/N·m²) = N/C ✓ ($A$ has units C/m⁴).
- Limits: $\rho=Ar$ inside and outside agree at $r=R$ ($AR^2/4\varepsilon_0$) ✓; thick shell with $a\to0$ gives the solid result ✓.

##### u08-deriv-gauss-cylinder: long cylinder, radius $R$ (uniform, $\rho(r)$, thick shell, line)
Surface: coaxial cylinder radius $r$, length $L$. $E$ radial: flux $E\,2\pi rL$ through the curved side, **0** through the caps.
- **Line charge $\lambda$ (or any $r>R$, $\lambda$ = charge per length):** $E\,2\pi rL=\lambda L/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\lambda}{2\pi\varepsilon_0 r}=\dfrac{2k\lambda}{r}}$.
- **Uniform $\rho$, $r<R$:** $q_{\text{enc}}=\rho\pi r^2L$ (fraction $r^2/R^2$, not $r^3/R^3$) $\Rightarrow\ \boxed{E=\dfrac{\rho r}{2\varepsilon_0}}$.
- **Non-uniform $\rho=Ar$, $r<R$:** $q_{\text{enc}}=\int_0^r As\cdot2\pi sL\,ds=\frac23\pi ALr^3\Rightarrow\boxed{E=\dfrac{Ar^2}{3\varepsilon_0}}$.
- **Thick shell $a<r<b$, uniform $\rho$:** $q_{\text{enc}}=\rho\pi(r^2-a^2)L\Rightarrow\boxed{E=\dfrac{\rho(r^2-a^2)}{2\varepsilon_0 r}}$.
- Units N/C ✓ ($L$ cancels, as it must for an infinite cylinder).
- Limit: uniform case at $r=R$ gives $\rho R/2\varepsilon_0=\lambda/(2\pi\varepsilon_0R)$ with $\lambda=\rho\pi R^2$, matching the outside field ✓.

##### u08-deriv-gauss-plane: infinite sheet and slab
Surface: pillbox (cylinder) of face area $A$ straddling the plane, faces parallel to it. $E\perp$ the plane, so flux $EA$ through each face, 0 through the side.
- **Thin non-conducting sheet $\sigma$:** both faces carry flux: $2EA=\sigma A/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\sigma}{2\varepsilon_0}}$, independent of distance.
- **Slab thickness $2h$, uniform $\rho$** (pillbox faces at $\pm x$): $2EA=\rho(2x)A/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\rho x}{\varepsilon_0}}\ (|x|<h)$; outside $E=\rho h/\varepsilon_0$.
- **Slab with $\rho=B|x|$:** $q_{\text{enc}}=2\int_0^xBs\,A\,ds=BAx^2\Rightarrow\boxed{E=\dfrac{Bx^2}{2\varepsilon_0}}$.
- Units: $\sigma/\varepsilon_0$ = (C/m²)/(C²/N·m²) = N/C ✓.
- Limit: slab outside field $\rho h/\varepsilon_0=\sigma_{\text{eff}}/2\varepsilon_0$ with $\sigma_{\text{eff}}=2h\rho$ (a thin slab looks like a sheet) ✓.

##### u08-deriv-conductor-surface: just outside a conductor
Pillbox with one face just outside the metal (area $A$), one face inside the metal.
1. Inside the conductor $E=0$ (electrostatic equilibrium) → no flux through the inner face.
2. Just outside, $\vec E\perp$ surface (else charges would slide) → no flux through the side.
3. $EA=\sigma A/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\sigma}{\varepsilon_0}}$.
- Why twice the sheet value: all the flux leaves through **one** face. (A conductor plate's charge splits $\sigma/2$ per face if you quote "total" $\sigma$; always use the density on the face you are next to.)
- Check: conducting sphere radius $R$, $\sigma=Q/4\pi R^2$ gives $\sigma/\varepsilon_0=kQ/R^2$, the point-charge value at the surface ✓.

#### Unit 8 formula sheet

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

#### Unit 8 common mistakes (wrong → right)

##### Gauss's law: enclosed charge
1. **Cylinder fraction.** Uniform cylinder, $r<R$: ✗ $q_{\text{enc}}=Q\,r^3/R^3$ → ✓ $q_{\text{enc}}=Q\,r^2/R^2$ (volume $\pi r^2L$ grows like $r^2$; $r^3/R^3$ is for spheres only).
2. **Density in place of charge.** ✗ $E\,4\pi r^2=\rho/\varepsilon_0$ → ✓ $E\,4\pi r^2=q_{\text{enc}}/\varepsilon_0$ with $q_{\text{enc}}=\rho\cdot\frac43\pi r^3$. Units check: $\rho/\varepsilon_0$ has units N/(C·m), not N·m²/C.
3. **Non-uniform sphere.** $\rho=Ar$: ✗ $q_{\text{enc}}=Ar\cdot\frac43\pi r^3$ → ✓ $q_{\text{enc}}=\int_0^rAs\,4\pi s^2\,ds=\pi Ar^4$. You can't multiply by volume when $\rho$ varies (CR 2019 Set 2 Q2).
4. **Non-uniform cylinder.** $\rho=Ar$: ✗ $dV=4\pi r^2dr$ or $dV=\pi r^2L$ → ✓ $dV=2\pi rL\,dr$, so $q_{\text{enc}}=\frac23\pi ALr^3$.
5. **Charge at the wrong radius.** Charge on a thin shell at $R_1$: ✗ "charge fills out to $r$" → ✓ $q_{\text{enc}}=\sigma_1\,2\pi R_1L$ for every $r>R_1$ (CR 2025 Q1).
6. **Thick shell.** $a<r<b$: ✗ $q_{\text{enc}}=\rho\frac43\pi r^3$ → ✓ $\rho\frac43\pi(r^3-a^3)$; the hollow core has no charge.
7. **Mixing $\lambda,\sigma,\rho$.** ✗ $q_{\text{enc}}=\sigma L$ → ✓ match the density to its dimension: $\lambda L$, $\sigma A$, $\rho V$ (CR 2025 Q1).

##### Gauss's law: the surface
8. **Cylinder area.** ✗ flux $=E(2\pi rL+2\pi r^2)$ or $E\pi r^2$ → ✓ $E\,2\pi rL$; caps carry zero flux because $\vec E\parallel$ the caps (CR 2025 Q1).
9. **Using a fixed radius.** ✗ $E\,2\pi R_1L$ → ✓ the Gaussian radius is the variable $r$ where you want $E$ (CR 2025 Q1).
10. **Surface vs volume.** ✗ "Gaussian volume $\frac43\pi r^3$" in the flux → ✓ flux uses the *area* $4\pi r^2$; volume only enters $q_{\text{enc}}$.
11. **No symmetry argument.** ✗ $EA=q/\varepsilon_0$ with no justification → ✓ state why $E$ is constant and $\perp$ the surface (readers award this; CR 2019 Set 1 Q1).
11a. ✗ Gaussian surface must enclose the *whole* line charge → ✓ a coaxial cylinder shorter than the (long) line works; only its curved side carries flux (CR 2019 Set 1 Q1).
11b. ✗ Gauss's law for a *finite* cylinder's field → ✓ true but useless there: $E$ is not constant on any simple surface (CR 2019 Set 1 Q1).

##### Sheets and conductors
12. ✗ Isolated charged sheet: $E=\sigma/\varepsilon_0$ → ✓ $\sigma/2\varepsilon_0$ (flux exits both faces).
13. ✗ Just outside a conductor: $E=\sigma/2\varepsilon_0$ → ✓ $\sigma/\varepsilon_0$ (no field inside the metal, so all flux exits one face).
14. ✗ Sheet field falls off with distance → ✓ infinite sheet: same $E$ at every distance.
15. ✗ Field inside a charged *insulating* sphere is zero → ✓ only conductors have $E=0$ inside; an insulator has $E\propto r$ (uniform).

##### Flux
16. ✗ Flux $=E\times$ area of a weird closed surface → ✓ $\Phi=q_{\text{enc}}/\varepsilon_0$ for any closed surface (CR 2024 Q1a).
17. ✗ $\Phi=EA\sin\theta$ with $\theta$ from the surface → ✓ $EA\cos\theta$ with $\theta$ from the **normal**.
18. ✗ Flux units N/C or none; nC left unconverted → ✓ N·m²/C, and $1$ nC $=10^{-9}$ C (CR 2024 Q1a, Set 2 Q1a).
19. ✗ Charge outside the surface changes the net flux → ✓ it changes $\vec E$ on the surface but not $\oint\vec E\cdot d\vec A$.

##### Field by integration
20. ✗ $E=k\int dq/r^2$ as a scalar for a ring → ✓ keep only the axial part: multiply by $\cos\theta=x/r$ first. Scalar integration gives $kQ/(x^2+R^2)$, wrong.
21. ✗ Rod on its axis: $E=kQ/(d+L/2)^2$ (charge at the midpoint) → ✓ $kQ/[d(d+L)]$; you must integrate $r$ over the rod (CR 2024 Q1, potential version).
22. ✗ Pulling $r$ out of the integral when it varies → ✓ write $r$ in terms of the integration variable ($r=\sqrt{x^2+y^2}$) before integrating.
23. ✗ Infinite-line result for a short rod → ✓ $2k\lambda/r$ needs $r\ll L$ and a point far from the ends.
24. ✗ Working backward from a given answer → ✓ start from $\vec E=k\int dq\,\hat r/r^2$ or Gauss's law; readers give no credit to reverse-engineering (CR 2023 Q1, 2024 Q1).

##### Forces and fields
25. ✗ Adding Coulomb magnitudes from different directions → ✓ add components.
26. ✗ Force on a negative charge along $\vec E$ → ✓ opposite to $\vec E$.
27. ✗ Neutral conductor feels no force from a charge → ✓ it polarizes and is attracted (induced opposite charge is closer). Polarized spheres: the like excess charges sit *farther* apart than the centres, so the force is weaker than $kq_1q_2/d^2$ (CR 2021 Q2).
28. ✗ Grounding makes the object neutral → ✓ grounding fixes $V$, and the object can keep a nonzero (induced) charge.
29. ✗ Field-vs-$r$ sketch with the wrong shape between regions → ✓ $\propto r$ (uniform solid), $\propto1/r$ (outside cylinder), $\propto1/r^2$ (outside sphere), $0$ where $q_{\text{enc}}=0$; mark jumps at charged surfaces (CR 2025 Q1).

### Unit 8 problems (in increasing difficulty)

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

#### u08-wp-01 — Two point charges: field, force, and the null point

Tier 1 · CED 8.1, 8.3 · coulomb-superposition, qualitative-justification · ~12 min

A point charge $q_1=+4.0\ \mu\text{C}$ is fixed at the origin and a point charge $q_2=-1.0\ \mu\text{C}$ is fixed on the $x$-axis at $x=0.30$ m. Point $P$ is on the $y$-axis at $y=0.40$ m. Use $k=8.99\times10^{9}\ \text{N·m}^2/\text{C}^2$.

> **[Figure]** Charge q1 = +4.0 microcoulombs at the origin, q2 = -1.0 microcoulombs at x = 0.30 m, point P at y = 0.40 m on the y-axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-01_setup.png))

**(a)** Calculate the $x$- and $y$-components of the net electric field at $P$, and its magnitude and direction (angle from the $+x$-axis).

**(b)** A small object with charge $-2.0$ nC is placed at $P$. Calculate the magnitude of the electric force on it and describe its direction relative to the net field.

**(c)** There is exactly one location on the $x$-axis (other than at infinity) where the net electric field is zero.
  - (i) Indicate which region contains it: $x<0$, $0<x<0.30$ m, or $x>0.30$ m. Justify your answer without calculation.
  - (ii) Calculate its position.

#### u08-wp-02 — Flux through flat and closed surfaces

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

#### u08-wp-03 — Quarter-circle arc versus its chord

Tier 2 · CED 8.3, 8.4 · field-by-integration, coulomb-superposition, qualitative-justification, limiting-case-check · ~18 min

A thin nonconducting rod is bent into a quarter circle of radius $R$ centred on the origin $O$, lying in the first quadrant from $(R,0)$ to $(0,R)$. It carries total charge $+Q$ spread uniformly along its length.

> **[Figure]** Quarter-circle arc of radius R in the first quadrant with charge +Q; dashed chord joining its ends; a point charge q0 on the line y = x in the third quadrant at distance R from O ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-03_setup.png))

**(a)** Derive expressions for the $x$- and $y$-components of the electric field at $O$, and for its magnitude, in terms of $Q$, $R$ and physical constants. Begin your derivation by writing a fundamental equation.

**(b)** A point charge $q_0$ is placed on the line $y=x$ in the third quadrant, a distance $R$ from $O$. Determine $q_0$ (sign and magnitude, in terms of $Q$) such that the net field at $O$ is zero.

**(c)** The charge $q_0$ is removed. The arc is now replaced by a straight rod along the chord from $(R,0)$ to $(0,R)$, with the same total charge $+Q$ spread uniformly. Indicate whether the magnitude of the field at $O$ is greater than, less than, or equal to the arc's. Justify your answer without deriving anything.

**(d)** Derive the magnitude of the field at $O$ due to the straight rod and confirm your answer to (c).

#### u08-wp-04 — Sphere inside a thick oppositely charged shell

Tier 2 · CED 8.3, 8.6 · gauss-law-setup, field-by-region-sketch, flux, qualitative-justification · ~20 min

A solid insulating sphere of radius $a$ has charge $+Q$ distributed uniformly through its volume. It is concentric with a thick insulating spherical shell of inner radius $b$ and outer radius $c$ that has charge $-2Q$ distributed uniformly through its volume. Let $r$ be the distance from the common centre.

> **[Figure]** Cross-section: inner sphere radius a with +Q, empty gap, thick shell from b to c with -2Q ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-04_setup.png))

**(a)** Using Gauss's law, derive the radial component $E_r$ of the electric field (positive = outward) in each region, in terms of $Q$, $a$, $b$, $c$, $r$ and physical constants: (i) $r<a$; (ii) $a<r<b$; (iii) $b<r<c$; (iv) $r>c$. For one region, describe the Gaussian surface and why it works.

**(b)** There is a radius $r_0$ inside the shell where the field is zero. Derive $r_0$ in terms of $b$ and $c$, and evaluate it for $b=2a$, $c=3a$.

**(c)** For $b=2a$ and $c=3a$, sketch $E_r$ versus $r$ from $r=0$ to $r=4a$. Label the values at $r=a$, $r=b$ and just outside $r=c$.

**(d)** Indicate whether $E_r$ is continuous or jumps at $r=b$. Justify your answer.

**(e)** Determine the net electric flux through a sphere of radius $4a$ concentric with the charges.

#### u08-wp-05 — A charged sheet and a parallel line charge

Tier 2 · CED 8.3, 8.6 · gauss-law-setup, coulomb-superposition, qualitative-justification · ~18 min

A very large nonconducting sheet with uniform surface charge density $+\sigma$ lies in the $yz$-plane ($x=0$). A very long thin line charge with uniform linear density $-\lambda$ ($\lambda>0$) runs parallel to the $z$-axis through the point $x=d$, $y=0$. The figure looks down the $z$-axis.

> **[Figure]** Sheet +sigma edge-on along the y-axis; line charge -lambda pointing out of the page at x = d on the x-axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-05_setup.png))

**(a)** Using Gauss's law, derive the magnitude of the field of the line charge alone at distance $s$ from it. State the Gaussian surface and why the end caps contribute no flux.

**(b)** Using Gauss's law, show that the sheet alone produces a field of magnitude $\sigma/2\varepsilon_0$ on each side.

**(c)** Derive the net field (magnitude and direction) on the $x$-axis at (i) $x=d/2$ and (ii) $x=2d$, in terms of $\sigma$, $\lambda$, $d$ and physical constants.

**(d)** (i) Indicate in which of the regions $x<0$, $0<x<d$, $x>d$ the net field on the $x$-axis can be zero, and justify by referring to directions. (ii) Derive the location(s) of zero field. (iii) For $\sigma=4.0\ \mu\text{C/m}^2$, $\lambda=0.50\ \mu\text{C/m}$, $d=0.10$ m, calculate the location(s).

**(e)** Determine the magnitude and direction of the force per unit length that the sheet exerts on the line charge.

#### u08-wp-06 — A sphere whose charge thins out toward the surface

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

#### u08-wp-07 — A cylinder with $\rho\propto1/r$ inside a neutralizing shell

Tier 3 · CED 8.3, 8.6 · q-enclosed-nonuniform, gauss-law-setup, field-by-region-sketch, qualitative-justification · ~25 min

A very long solid insulating cylinder of radius $a$ has volume charge density $\rho(r)=C/r$ for $0<r<a$, where $C$ is a positive constant and $r$ is the distance from the axis. It is surrounded by a coaxial, very long insulating cylindrical shell of inner radius $b$ and outer radius $c$ ($a<b<c$) with **uniform** volume charge density $\rho_s$. The region $a<r<b$ is empty. It is observed that the electric field is zero everywhere outside the shell ($r>c$).

> **[Figure]** Cross-section: inner cylinder of radius a with density C/r (shaded darker at centre), empty gap, cylindrical shell from b to c with uniform density rho_s ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-07_setup.png))

**(a)** Indicate the units of $C$.

**(b)** Using Gauss's law, derive $E(r)$ for $0<r<a$. Describe your Gaussian surface and why the field is constant on the part that carries flux.

**(c)** A student says: "The charge density becomes infinite at the axis, so the field must become infinite there too." Indicate whether you agree, and justify your answer using your result from (b).

**(d)** Derive $\rho_s$ in terms of $C$, $a$, $b$ and $c$. Indicate its sign.

**(e)** Derive $E(r)$ for $a<r<b$ and for $b<r<c$.

**(f)** For $b=2a$ and $c=3a$, sketch $E(r)$ from $r=0$ to $r=4a$. Label the values at $r=a$ and $r=b$.

#### u08-wp-08 — Nonuniform slab and a charged sheet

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

#### u08-wp-09 — Two coaxial charged rings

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

#### u08-wp-10 — Coulomb's law on a digital balance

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

---

### Unit 8 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

#### u08-wp-01 — Solution

**Setup.** Find each charge's field at $P$ separately (magnitude from $k|q|/r^2$, direction from the sign), resolve into components, then add. $r_1=0.40$ m; $r_2=\sqrt{0.30^2+0.40^2}=0.50$ m.

##### (a)
$$E_1=\frac{k|q_1|}{r_1^2}=\frac{(8.99\times10^9)(4.0\times10^{-6})}{(0.40)^2}=2.25\times10^{5}\ \text{N/C},\quad\text{along }+y\ (\text{away from }+q_1).$$
$$E_2=\frac{k|q_2|}{r_2^2}=\frac{(8.99\times10^9)(1.0\times10^{-6})}{(0.50)^2}=3.60\times10^{4}\ \text{N/C},\quad\text{toward }q_2.$$
The unit vector from $P$ toward $q_2$ is $(0.30,-0.40)/0.50=(0.60,-0.80)$, so $\vec E_2=(2.16\times10^4,\,-2.88\times10^4)$ N/C.
$$E_x=2.16\times10^{4}\ \text{N/C},\qquad E_y=2.25\times10^5-2.88\times10^4=1.96\times10^{5}\ \text{N/C}$$
$$\boxed{|\vec E|=\sqrt{E_x^2+E_y^2}=1.97\times10^{5}\ \text{N/C},\quad \theta=\tan^{-1}\frac{E_y}{E_x}=83.7^\circ\text{ above }+x}$$

##### (b)
$$|\vec F|=|q|\,|\vec E|=(2.0\times10^{-9})(1.97\times10^5)\quad\Rightarrow\quad\boxed{F=3.9\times10^{-4}\ \text{N},\ \text{opposite to }\vec E\ (\text{down and slightly left})}$$
The charge is negative, so $\vec F=q\vec E$ points opposite the field.

##### (c)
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

#### u08-wp-01 — Answer key

*Independent solution (SymPy).*

##### (a) Net field at P

- $E_1=\dfrac{kq_1}{(0.40)^2}=2.2475\times10^5$ N/C, directed $+\hat y$ (away from $q_1$).
- $E_2=\dfrac{k|q_2|}{(0.50)^2}=3.596\times10^4$ N/C, directed **toward** $q_2$: unit vector $(0.6,-0.8)$, so $E_{2x}=+2.158\times10^4$, $E_{2y}=-2.877\times10^4$ N/C.

$$\boxed{E_x=+2.16\times10^{4}\ \text{N/C},\quad E_y=+1.96\times10^{5}\ \text{N/C}}$$
$$\boxed{E=1.97\times10^{5}\ \text{N/C at } 83.7^\circ \text{ above the } +x \text{ axis}}$$

##### (b) Force on $-2.0$ nC at P

$F=|q|E=(2.0\times10^{-9})(1.972\times10^5)$

$$\boxed{F=3.9\times10^{-4}\ \text{N}}$$

Direction: **opposite** to $\vec E$ (negative charge), i.e. $83.7^\circ$ below the $-x$ axis, pointing toward the lower left, at $263.7^\circ$ from $+x$.

##### (c) Null point on the x-axis

(i) **$x>0.30$ m.** Between the charges both fields point $+x$ (repelled by $q_1$, attracted by $q_2$), so no cancellation. For $x<0$ the fields oppose, but every point there is closer to the larger charge $|q_1|>|q_2|$, so $E_1>E_2$ always. Beyond $q_2$ the fields oppose and the point is closer to the smaller charge, so they can balance.

(ii) $\dfrac{kq_1}{x^2}=\dfrac{k|q_2|}{(x-0.30)^2}\Rightarrow 2(x-0.30)=x$

$$\boxed{x=0.60\ \text{m}}$$

(Squaring also gives $x=0.20$ m, rejected: there the fields add.)

#### u08-wp-02 — Solution

**Setup.** For uniform $\vec E$ through a flat area, $\Phi_E=\vec E\cdot\vec A=EA\cos\theta$ with $\theta$ measured between $\vec E$ and the **area normal**. For closed surfaces use Gauss's law $\oint\vec E\cdot d\vec A=q_{\text{enc}}/\varepsilon_0$, outward normals.

##### (a)
The plane makes $30^\circ$ with $\vec E$, so the normal makes $90^\circ-30^\circ=60^\circ$ with $\vec E$.
$$\Phi=EA\cos60^\circ=(4.0\times10^3)(0.30\times0.20)(0.50)\quad\Rightarrow\quad\boxed{\Phi=1.2\times10^{2}\ \text{N·m}^2/\text{C}}$$

##### (b)
Gauss's law: no charge inside, so $\Phi_{\text{net}}=0$. Field lines that leave through the rectangle must enter somewhere else.
$$\Phi_{\text{others}}=0-(+120)\quad\Rightarrow\quad\boxed{\Phi_{\text{others}}=-1.2\times10^{2}\ \text{N·m}^2/\text{C}}\ (\text{net inward})$$

##### (c)
**(i)** Total flux $q/\varepsilon_0$; the six faces are identical relative to the charge at the centre, so they share it equally:
$$\Phi_{\text{face}}=\frac{q}{6\varepsilon_0}=\frac{6.0\times10^{-9}}{6(8.85\times10^{-12})}\quad\Rightarrow\quad\boxed{\Phi_{\text{face}}=1.13\times10^{2}\ \text{N·m}^2/\text{C}}$$
**(ii)** $\boxed{\text{Stays the same.}}$ The enclosed charge is unchanged, so the total flux $q/\varepsilon_0$ is unchanged, and symmetry still splits it equally among six faces. (Each face is larger, but the field on it is weaker by the same factor: $A\propto s^2$, $E\propto1/s^2$.)

##### (d)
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

#### u08-wp-02 — Answer key

*Independent solution (SymPy).*

##### (a) Flux through the tilted rectangle

The plane is $30^\circ$ from $\vec E$, so the normal is $60^\circ$ from $\vec E$: $\Phi=EA\cos60^\circ=EA\sin30^\circ$.

$A=0.30\times0.20=0.060$ m$^2$

$$\boxed{\Phi=(4.0\times10^3)(0.060)(0.50)=1.2\times10^{2}\ \text{N·m}^2/\text{C}}$$

##### (b) Other faces

The surface encloses no charge, so $\Phi_{\text{net}}=0$ (Gauss's law). The rectangle contributes $+120$ N·m$^2$/C (outward normal at an acute angle, field exits).

$$\boxed{\Phi_{\text{other faces}}=-1.2\times10^{2}\ \text{N·m}^2/\text{C}}$$

(Field lines entering through the other faces exactly equal those leaving through the rectangle.)

##### (c) Charge at the centre of a cube

(i) Total $q/\varepsilon_0$, six equal faces by symmetry:
$$\boxed{\Phi_{\text{face}}=\frac{q}{6\varepsilon_0}=\frac{6.0\times10^{-9}}{6(8.85\times10^{-12})}=1.1\times10^{2}\ \text{N·m}^2/\text{C}\ (113)}$$

(ii) **Stays the same.** Gauss's law: flux depends only on enclosed charge, not on size.

##### (d) Charge at a corner

(i) The field is radial from the corner, so it lies **in** the three faces that meet there, so $\vec E\cdot\hat n=0$:
$$\boxed{\Phi=0\ \text{through each of the three faces at the corner}}$$

(ii) Eight identical cubes around the charge form a closed surface about it carrying $q/\varepsilon_0$, so each cube gets one eighth:
$$\boxed{\Phi_{\text{total}}=\frac{q}{8\varepsilon_0}=85\ \text{N·m}^2/\text{C}}$$
The three far faces are equivalent by symmetry:
$$\boxed{\Phi_{\text{far face}}=\frac{q}{24\varepsilon_0}=28\ \text{N·m}^2/\text{C}}$$

#### u08-wp-03 — Solution

**Setup.** Linear density $\lambda=\dfrac{Q}{\pi R/2}=\dfrac{2Q}{\pi R}$. An element at angle $\theta$ has $dq=\lambda R\,d\theta$, is a distance $R$ from $O$, and (being positive) pushes on $O$ in the direction **away** from itself, i.e. along $-(\cos\theta,\sin\theta)$. No component cancels (all elements are in one quadrant), so both components must be integrated.

##### (a)
$$d\vec E=\frac{k\,dq}{R^2}\,(-\cos\theta,\,-\sin\theta)=\frac{k\lambda}{R}(-\cos\theta,-\sin\theta)\,d\theta$$
$$E_x=-\frac{k\lambda}{R}\int_0^{\pi/2}\cos\theta\,d\theta=-\frac{k\lambda}{R},\qquad E_y=-\frac{k\lambda}{R}\int_0^{\pi/2}\sin\theta\,d\theta=-\frac{k\lambda}{R}$$
$$\boxed{E_x=E_y=-\frac{2kQ}{\pi R^2},\qquad |\vec E|=\frac{2\sqrt2\,kQ}{\pi R^2}\approx0.90\,\frac{kQ}{R^2}}$$
directed toward the third quadrant along $y=x$ (away from the arc's midpoint), as symmetry about $y=x$ requires.

##### (b)
$q_0$ must create a field at $O$ along $+45^\circ$ of magnitude $|\vec E_{\text{arc}}|$. A **positive** charge at $225^\circ$ pushes $O$ away from itself, i.e. toward $45^\circ$. ✓
$$\frac{kq_0}{R^2}=\frac{2\sqrt2\,kQ}{\pi R^2}\quad\Rightarrow\quad\boxed{q_0=+\frac{2\sqrt2}{\pi}Q\approx+0.90\,Q}$$

##### (c)
$\boxed{\text{Greater.}}$ The chord spans exactly the same range of directions as seen from $O$ (from the $+x$ axis to the $+y$ axis), so the amount of cancellation between perpendicular components is similar, but every point of the chord except its ends is **closer** to $O$ than $R$ (as close as $R/\sqrt2$ at its midpoint), and the field of each piece grows as $1/r^2$. Same total charge, nearer on average, so a larger field.

##### (d)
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

#### u08-wp-03 — Answer key

*Independent solution (SymPy).*

##### (a) Field at O due to the arc

Start from $d\vec E=\dfrac{k\,dq}{r^2}\hat r$ (field points away from $dq$). Linear density $\lambda=\dfrac{Q}{\pi R/2}=\dfrac{2Q}{\pi R}$, $dq=\lambda R\,d\theta$, element at angle $\theta$ from $+x$, $0\le\theta\le\pi/2$. The field at $O$ points from the element toward $O$: components $-\cos\theta,-\sin\theta$.

$$E_x=-\int_0^{\pi/2}\frac{k\lambda}{R}\cos\theta\,d\theta=-\frac{k\lambda}{R},\qquad E_y=-\frac{k\lambda}{R}$$

$$\boxed{E_x=E_y=-\frac{2kQ}{\pi R^2},\qquad E=\frac{2\sqrt2\,kQ}{\pi R^2}\approx0.900\,\frac{kQ}{R^2}}$$
directed along $225^\circ$ (toward the third quadrant).

##### (b) Cancelling charge

Needed field from $q_0$ at $O$: magnitude $\frac{2\sqrt2kQ}{\pi R^2}$ pointing along $+(1,1)$, i.e. away from $q_0$, so $q_0$ is **positive**.

$$\boxed{q_0=+\frac{2\sqrt2}{\pi}Q\approx+0.90\,Q}$$

##### (c) Chord versus arc

$$\boxed{\text{Greater}}$$

The same charge $Q$ sits on the same side of $O$, spanning the same $90^\circ$ of directions, but every point of the chord is closer to $O$ ($R/\sqrt2\le r\le R$) than the arc's constant $R$. With $E\propto1/r^2$ each bit of charge contributes more along the symmetry axis, and the perpendicular parts cancel in both cases. (Heuristic: it is not a strict proof because the uniform-length charge on the chord is spread differently in angle; part (d) settles it quantitatively.)

##### (d) Straight rod

$h=R/\sqrt2$, $\lambda_c=\dfrac{Q}{\sqrt2R}$, rod subtends $\phi=\pm\pi/4$ about the symmetry axis; transverse components cancel.

$$E=\frac{k\lambda_c}{h}\left(\sin\tfrac{\pi}{4}+\sin\tfrac{\pi}{4}\right)$$
$$\boxed{E_{\text{rod}}=\frac{\sqrt2\,kQ}{R^2}\approx1.41\,\frac{kQ}{R^2}}$$

Ratio $E_{\text{rod}}/E_{\text{arc}}=\pi/2\approx1.57>1$, confirming (c).

#### u08-wp-04 — Solution

**Setup (Gaussian surface).** The charge is spherically symmetric, so $\vec E$ is radial and has the same magnitude everywhere on any concentric sphere. Choose a concentric Gaussian sphere of radius $r$: $\vec E\parallel d\vec A$ everywhere and $E$ is constant on it, so $\oint\vec E\cdot d\vec A=E_r(4\pi r^2)$. Then $E_r=\dfrac{q_{\text{enc}}}{4\pi\varepsilon_0r^2}=\dfrac{kq_{\text{enc}}}{r^2}$.

##### (a)
- **(i) $r<a$:** $q_{\text{enc}}=Q\dfrac{r^3}{a^3}$ $\Rightarrow$ $\boxed{E_r=\dfrac{kQr}{a^3}}$
- **(ii) $a<r<b$:** $q_{\text{enc}}=Q$ $\Rightarrow$ $\boxed{E_r=\dfrac{kQ}{r^2}}$
- **(iii) $b<r<c$:** the enclosed part of the shell is the fraction $\dfrac{r^3-b^3}{c^3-b^3}$ of its volume:
$$q_{\text{enc}}=Q-2Q\frac{r^3-b^3}{c^3-b^3}\quad\Rightarrow\quad\boxed{E_r=\frac{kQ}{r^2}\left[1-\frac{2(r^3-b^3)}{c^3-b^3}\right]}$$
- **(iv) $r>c$:** $q_{\text{enc}}=Q-2Q=-Q$ $\Rightarrow$ $\boxed{E_r=-\dfrac{kQ}{r^2}}$ (points inward).

##### (b)
$E_r=0$ where $q_{\text{enc}}=0$: $\dfrac{2(r_0^3-b^3)}{c^3-b^3}=1$
$$\boxed{r_0=\left(\frac{b^3+c^3}{2}\right)^{1/3}}\qquad b=2a,\ c=3a:\ r_0=(17.5)^{1/3}a\approx\boxed{2.60\,a}$$
It lies inside the shell ($2a<2.60a<3a$). ✓

##### (c)

> **[Figure]** E_r versus r: linear rise to kQ/a^2 at a, 1/r^2 fall to kQ/b^2 at b, continues falling through zero at 2.60a to -kQ/c^2 at c, then negative and approaching zero like -1/r^2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/figures/u08-wp-04_E-vs-r.png))

Key values: $E_r(a)=kQ/a^2$; $E_r(b)=kQ/(4a^2)$; $E_r(c^+)=-kQ/(9a^2)$; zero at $r_0\approx2.60a$; approaches $0^-$ as $r\to\infty$.

##### (d)
$\boxed{\text{Continuous.}}$ A jump in $E$ needs a *surface* charge (a finite charge in zero thickness). The shell's charge is spread through its volume, so as the Gaussian sphere grows past $r=b$, $q_{\text{enc}}$ changes smoothly from $Q$; at $r=b$ both expressions (ii) and (iii) give $kQ/b^2$. Only the slope changes. (Likewise at $r=a$ and $r=c$.)

##### (e)
$$\Phi=\frac{q_{\text{enc}}}{\varepsilon_0}=\boxed{-\frac{Q}{\varepsilon_0}}\quad(\text{net inward})$$

**Units check.** $kQ/r^2$ in N/C; the bracket in (iii) is dimensionless. ✓
**Limiting cases.** In (iii), $r=b$ gives $kQ/b^2$ and $r=c$ gives $kQ(1-2)/c^2=-kQ/c^2$, matching (ii) and (iv). ✓ If the shell were thin ($c\to b$), $r_0\to b$: the field would flip sign abruptly at the shell, as a surface charge does. ✓

> **Points a reader would look for**
> - Gaussian sphere justified by symmetry; $E$ constant and parallel to $d\vec A$; area $4\pi r^2$.
> - Volume fractions $r^3/a^3$ and $(r^3-b^3)/(c^3-b^3)$ (not $r/a$ or $r^2$).
> - Sign: field points inward for $r>c$ because $q_{\text{enc}}<0$.
> - Graph: linear, then $1/r^2$, then a smooth curve through zero inside the shell, then negative $1/r^2$; no jumps.
> - Continuity argued from the absence of surface charge.

#### u08-wp-04 — Answer key

*Independent solution (SymPy). Let $k=1/4\pi\varepsilon_0$.*

##### (a) Field in each region (Gauss: $E_r\,4\pi r^2=Q_{\text{enc}}/\varepsilon_0$, concentric spherical surface; $E$ is radial with equal magnitude everywhere on it by symmetry)

| Region | $Q_{\text{enc}}$ | $E_r$ |
|---|---|---|
| (i) $r<a$ | $Q\,r^3/a^3$ | $\boxed{\dfrac{Qr}{4\pi\varepsilon_0a^3}}$ |
| (ii) $a<r<b$ | $Q$ | $\boxed{\dfrac{Q}{4\pi\varepsilon_0r^2}}$ |
| (iii) $b<r<c$ | $Q-2Q\dfrac{r^3-b^3}{c^3-b^3}$ | $\boxed{\dfrac{Q}{4\pi\varepsilon_0r^2}\left[1-\dfrac{2(r^3-b^3)}{c^3-b^3}\right]}$ |
| (iv) $r>c$ | $-Q$ | $\boxed{-\dfrac{Q}{4\pi\varepsilon_0r^2}}$ |

##### (b) Zero of the field

$Q_{\text{enc}}=0\Rightarrow r_0^3-b^3=\tfrac12(c^3-b^3)$

$$\boxed{r_0=\left[\frac{b^3+c^3}{2}\right]^{1/3}}\qquad b=2a,\ c=3a:\ \boxed{r_0=(17.5)^{1/3}a\approx2.60\,a}$$

##### (c) Graph ($kQ/a^2$ units)

> **[Figure]** E_r versus r ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/answer_keys/figures/u08-wp-04_key_c.png))

Linear rise to $kQ/a^2$ at $r=a$; $1/r^2$ decrease to $kQ/4a^2$ at $r=b=2a$ (no jump); continues falling, crosses zero at $2.60a$, reaches $-kQ/9a^2$ at $r=c$ (continuous), then $-kQ/r^2$ (negative, magnitude falling).

##### (d) Continuity at $r=b$

$$\boxed{\text{Continuous.}}$$
Only volume charge is present; there is no surface charge at $r=b$, and a discontinuity in $E_r$ requires a surface charge ($\Delta E_r=\sigma/\varepsilon_0$). Formula check: region (ii) and (iii) both give $kQ/b^2$ at $r=b$.

##### (e) Flux through sphere of radius $4a$

$$\boxed{\Phi=\frac{Q_{\text{enc}}}{\varepsilon_0}=-\frac{Q}{\varepsilon_0}}$$

#### u08-wp-05 — Solution

##### (a) Line charge alone
**Surface:** a coaxial cylinder of radius $s$ and length $\ell$ around the line. By symmetry $\vec E$ is radial and constant in magnitude on the curved side; on the end caps $\vec E$ is parallel to the cap's surface (perpendicular to $d\vec A$), so the caps carry zero flux.
$$\oint\vec E\cdot d\vec A=E(2\pi s\ell)=\frac{\lambda\ell}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E_{\text{line}}=\frac{\lambda}{2\pi\varepsilon_0 s}}\quad(\text{toward the line, since it is negative})$$

##### (b) Sheet alone
**Surface:** a pillbox (cylinder) of cap area $A$ straddling the sheet, axis perpendicular to it. By symmetry $\vec E$ is perpendicular to the sheet, equal in magnitude on both sides; it pierces both caps outward and is parallel to the curved side (zero flux there).
$$2EA=\frac{\sigma A}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E_{\text{sheet}}=\frac{\sigma}{2\varepsilon_0}}\quad(\text{away from the sheet, independent of distance})$$

##### (c) Superposition on the $x$-axis
- **(i) $x=d/2$** (between): sheet field $+x$; line field toward the line, also $+x$; $s=d/2$.
$$\boxed{\vec E=\left(\frac{\sigma}{2\varepsilon_0}+\frac{\lambda}{\pi\varepsilon_0 d}\right)\hat x}$$
- **(ii) $x=2d$** (beyond the line): sheet field $+x$; line field toward the line, now $-x$; $s=d$.
$$\boxed{\vec E=\left(\frac{\sigma}{2\varepsilon_0}-\frac{\lambda}{2\pi\varepsilon_0 d}\right)\hat x}\quad(\text{direction depends on which term is larger})$$

##### (d)
**(i)** In $0<x<d$ both fields point $+x$: never zero. For $x>d$ the sheet field is $+x$ and the line field is $-x$; the line field is huge near the line and falls toward zero far away while the sheet field stays constant, so they are equal somewhere: **always one zero**. For $x<0$ the sheet field is $-x$ and the line field is $+x$, but the line field is at most $\lambda/(2\pi\varepsilon_0 d)$ there (largest at $x=0^-$), so a zero exists only if $\lambda/(2\pi\varepsilon_0 d)>\sigma/2\varepsilon_0$, i.e. $\lambda>\pi\sigma d$.

**(ii)** Set magnitudes equal: $\dfrac{\sigma}{2\varepsilon_0}=\dfrac{\lambda}{2\pi\varepsilon_0 s}\Rightarrow s=\dfrac{\lambda}{\pi\sigma}$ from the line.
$$\boxed{x_1=d+\frac{\lambda}{\pi\sigma}\ (\text{always});\qquad x_2=d-\frac{\lambda}{\pi\sigma}\ (\text{only if }\lambda>\pi\sigma d,\ \text{then }x_2<0)}$$

**(iii)** $\lambda/(\pi\sigma)=\dfrac{0.50\times10^{-6}}{\pi(4.0\times10^{-6})}=0.040$ m $<d$, so only $x_1$ exists:
$$\boxed{x=0.14\ \text{m}}$$

##### (e)
The sheet's field at the line is $\sigma/2\varepsilon_0$ in $+x$; the line's charge is negative, so the force is in $-x$ (toward the sheet, attraction).
$$\frac{F}{\ell}=\lambda\,\frac{\sigma}{2\varepsilon_0}\quad\Rightarrow\quad\boxed{\frac{F}{\ell}=\frac{\lambda\sigma}{2\varepsilon_0},\ \text{toward the sheet}}$$

**Units check.** $\lambda/(\varepsilon_0 s)$: $(\text{C/m})/(\text{C}^2/\text{N·m}^2\cdot\text{m})=\text{N/C}$ ✓; $\lambda/\sigma$ is (C/m)/(C/m²) = m ✓; $\lambda\sigma/\varepsilon_0$ is N/m ✓.
**Limiting cases.** Check by substitution: at $s=\lambda/(\pi\sigma)$ the line field is $\dfrac{\lambda}{2\pi\varepsilon_0}\cdot\dfrac{\pi\sigma}{\lambda}=\dfrac{\sigma}{2\varepsilon_0}$, equal to the sheet's. ✓ $\sigma\to0$: $x_1\to\infty$, since a lone line charge has no finite null point. ✓ $\lambda\to0$: the null point closes in on the line itself, where the line's field can still match any finite $\sigma/2\varepsilon_0$. ✓

> **Points a reader would look for**
> - Cylinder (line) and pillbox (sheet) surfaces named, with why the caps/curved side carry no flux; areas $2\pi s\ell$ and $2A$.
> - Directions of each field stated in each region before adding (vector superposition).
> - Region argument for the zero(s), including the condition $\lambda>\pi\sigma d$.
> - Force direction from the **negative** line charge.

#### u08-wp-05 — Answer key

*Independent solution (SymPy).*

##### (a) Line charge (Gauss)

Coaxial cylinder radius $s$, length $L$. By symmetry $\vec E$ is radial (toward the line since $-\lambda$), constant on the curved wall, parallel to the end caps so $\vec E\cdot\hat n=0$ there (zero flux).
$$E(2\pi sL)=\frac{\lambda L}{\varepsilon_0}\Rightarrow\boxed{E=\frac{\lambda}{2\pi\varepsilon_0 s}}\ \text{(directed toward the line)}$$

##### (b) Sheet (Gauss)

Pillbox of face area $A$ straddling the sheet, $\vec E\perp$ sheet, pointing away, symmetric on both sides: $2EA=\sigma A/\varepsilon_0$, so
$$\boxed{E=\frac{\sigma}{2\varepsilon_0}}$$

##### (c) Net field on the x-axis

(i) $x=d/2$: sheet $+\hat x$ and line (attracting, at distance $d/2$) $+\hat x$:
$$\boxed{E=\left(\frac{\sigma}{2\varepsilon_0}+\frac{\lambda}{\pi\varepsilon_0d}\right)\hat x}$$

(ii) $x=2d$: sheet $+\hat x$, line (distance $d$) pulls $-\hat x$:
$$\boxed{E=\left(\frac{\sigma}{2\varepsilon_0}-\frac{\lambda}{2\pi\varepsilon_0d}\right)\hat x=\frac{\pi d\sigma-\lambda}{2\pi\varepsilon_0d}\,\hat x}$$
($+\hat x$ if $\sigma>\lambda/\pi d$, else $-\hat x$.)

##### (d) Zero field

(i) $0<x<d$: both fields $+\hat x$, never zero. Possible in $x<0$ (sheet $-\hat x$, line $+\hat x$) and in $x>d$ (sheet $+\hat x$, line $-\hat x$).

(ii) Setting $\sigma/2\varepsilon_0=\lambda/2\pi\varepsilon_0|x-d|$ gives $|x-d|=\lambda/\pi\sigma$:
$$\boxed{x=d+\frac{\lambda}{\pi\sigma}\ (x>d)\quad\text{and}\quad x=d-\frac{\lambda}{\pi\sigma}\ (\text{valid only if }\lambda/\pi\sigma>d)}$$

(iii) $\lambda/\pi\sigma=0.0398$ m $<d$, so the $x<0$ candidate ($x=+0.060$ m) is not in $x<0$: rejected.
$$\boxed{x=0.14\ \text{m (only)}}$$

##### (e) Force per unit length on the line from the sheet

$F/L=\lambda E_{\text{sheet}}$; sheet is positive, line negative: attraction.
$$\boxed{\frac{F}{L}=\frac{\sigma\lambda}{2\varepsilon_0},\ \text{directed in }-\hat x\text{ (toward the sheet)}}$$

#### u08-wp-06 — Solution

**Setup.** $\rho$ depends only on $r$, so the distribution is spherically symmetric: $\vec E$ is radial and uniform in magnitude on any concentric sphere. Use a concentric Gaussian sphere of radius $r$; $\oint\vec E\cdot d\vec A=E(4\pi r^2)$. Because $\rho$ varies, $q_{\text{enc}}$ must be built from thin shells $dV=4\pi s^2\,ds$ (use a dummy variable $s$ for the integration, $r$ for the limit).

##### (a)
$$Q=\int_0^R\rho_0\left(1-\frac{s}{R}\right)4\pi s^2\,ds=4\pi\rho_0\left[\frac{R^3}{3}-\frac{R^3}{4}\right]\quad\Rightarrow\quad\boxed{Q=\frac{\pi\rho_0R^3}{3}}$$

##### (b)
$$q_{\text{enc}}(r)=4\pi\rho_0\left(\frac{r^3}{3}-\frac{r^4}{4R}\right)$$
$$E(4\pi r^2)=\frac{q_{\text{enc}}}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E(r)=\frac{\rho_0}{\varepsilon_0}\left(\frac{r}{3}-\frac{r^2}{4R}\right)}\qquad(r<R)$$

##### (c)
$$\frac{dE}{dr}=\frac{\rho_0}{\varepsilon_0}\left(\frac13-\frac{r}{2R}\right)=0\quad\Rightarrow\quad\boxed{r_{\max}=\frac{2R}{3}}$$
$$E_{\max}=\frac{\rho_0}{\varepsilon_0}\left(\frac{2R}{9}-\frac{R}{9}\right)=\boxed{\frac{\rho_0R}{9\varepsilon_0}}$$
($d^2E/dr^2=-\rho_0/(2\varepsilon_0R)<0$, so it is a maximum.) The maximum is *inside* the sphere: beyond $2R/3$ the extra charge added per shell is too small to keep up with the growing $4\pi r^2$.

##### (d)
$q_{\text{enc}}=Q$ for $r>R$:
$$E(4\pi r^2)=\frac{\pi\rho_0R^3}{3\varepsilon_0}\quad\Rightarrow\quad\boxed{E(r)=\frac{\rho_0R^3}{12\varepsilon_0r^2}}\qquad(r>R)$$
At $r=R$: outside gives $\rho_0R/(12\varepsilon_0)$; inside gives $\frac{\rho_0}{\varepsilon_0}\left(\frac R3-\frac R4\right)=\frac{\rho_0R}{12\varepsilon_0}$. ✓ Continuous (no surface charge; in fact $\rho(R)=0$).

##### (e)
**(i)** $\boxed{\text{Greater.}}$ Both spheres have the same total $Q$, but the nonuniform one has its charge concentrated toward the centre (density largest at $r=0$, zero at $R$). So a Gaussian sphere of radius $R/2$ encloses **more** charge for the nonuniform sphere, and with the same Gaussian area $4\pi(R/2)^2$, Gauss's law gives a larger $E$.

**(ii)** Uniform sphere: $E_u=\dfrac{kQr}{R^3}=\dfrac{Qr}{4\pi\varepsilon_0R^3}=\dfrac{\rho_0r}{12\varepsilon_0}$. At $r=R/2$:
$$E_{nu}=\frac{\rho_0R}{\varepsilon_0}\left(\frac16-\frac1{16}\right)=\frac{5\rho_0R}{48\varepsilon_0},\qquad E_u=\frac{\rho_0R}{24\varepsilon_0}\quad\Rightarrow\quad\boxed{\frac{E_{nu}}{E_u}=\frac52}$$

**(iii)** $E_{nu}-E_u=\dfrac{\rho_0}{\varepsilon_0}\left(\dfrac r4-\dfrac{r^2}{4R}\right)=\dfrac{\rho_0\,r(R-r)}{4\varepsilon_0R}>0$ for $0<r<R$, so they are **not equal inside**; they become equal at $r=R$ and **remain equal for all $r\ge R$**, because outside, each acts as a point charge $Q$ at the centre.

##### (f)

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

#### Answer key: u08-wp-06 (charge thinning toward the surface)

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

#### u08-wp-07 — Solution

**Setup.** Everything depends only on $r$ and the cylinders are very long, so $\vec E$ is radial (perpendicular to the axis) and depends only on $r$. Gaussian surface: a coaxial cylinder of radius $r$ and length $L$. On its curved side $\vec E\parallel d\vec A$ with constant magnitude; on the end caps $\vec E$ is parallel to the cap surface, so they carry no flux. Thus $\oint\vec E\cdot d\vec A=E(2\pi rL)$. Volume element: thin cylindrical shell $dV=2\pi sL\,ds$.

##### (a)
$[\rho]=\text{C/m}^3$ and $[r]=\text{m}$, so $\boxed{[C]=\text{C/m}^2}$.

##### (b)
$$q_{\text{enc}}=\int_0^r\frac{C}{s}\,2\pi sL\,ds=2\pi CLr$$
$$E(2\pi rL)=\frac{2\pi CLr}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\frac{C}{\varepsilon_0}\ \ (\text{constant, radially outward})}$$

##### (c)
$\boxed{\text{Disagree.}}$ The density does blow up as $1/r$, but the volume of each thin shell shrinks as $r$ (its volume is $2\pi rL\,dr$), so each shell holds the same charge, $2\pi CL\,dr$. The enclosed charge $2\pi CLr$ therefore goes to zero linearly as $r\to0$, exactly as fast as the Gaussian area $2\pi rL$, and their ratio, $E=C/\varepsilon_0$, stays finite.

##### (d)
$E=0$ for $r>c$ means a Gaussian cylinder there encloses zero charge (and by symmetry $E$ would otherwise be nonzero):
$$2\pi CLa+\rho_s\,\pi(c^2-b^2)L=0\quad\Rightarrow\quad\boxed{\rho_s=-\frac{2Ca}{c^2-b^2}}\quad(\text{negative})$$

##### (e)
**$a<r<b$:** $q_{\text{enc}}=2\pi CLa$ $\Rightarrow$ $\boxed{E=\dfrac{Ca}{\varepsilon_0 r}}$ (outward)

**$b<r<c$:** $q_{\text{enc}}=2\pi CLa+\rho_s\pi(r^2-b^2)L=2\pi CLa\left[1-\dfrac{r^2-b^2}{c^2-b^2}\right]$
$$E(2\pi rL)=\frac{q_{\text{enc}}}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\frac{Ca}{\varepsilon_0 r}\cdot\frac{c^2-r^2}{c^2-b^2}}\quad(\text{outward, falling to }0\text{ at }r=c)$$

##### (f)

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

#### Answer key: u08-wp-07 (cylinder with rho = C/r inside a neutralizing shell)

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

#### u08-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

##### Worked solution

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

##### Scoring guideline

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

##### Common mistakes (drawn from Chief Reader commentary on Gauss's-law questions)
- Using $q_{\text{enc}}=\rho\cdot(\text{volume})$ with the nonuniform $\rho$ (gives $\rho_0x^3/(\varepsilon_0d^2)$, missing the $1/3$). The 2025 CR report flagged confusion among linear, area and volume densities and among enclosed-charge regions.
- Counting flux through the curved side of the pillbox, or only one cap when the surface straddles the midplane.
- Using a radius-like variable or $d$ in place of $x$ in the integrand (the CR noted students replacing the variable with a boundary value).
- Sketch inconsistent with the derived expression: linear or parabolic inside, or field decaying outside. Readers check the sketch against A(i)–(ii).
- Taking $\sigma>0$ by assuming "the sheet must cancel" without checking directions on the right of the sheet.

#### Answer key: u08-wp-08 (exam-mimic MR, 10 points)

Independent solution; SymPy check.

**A(i)** Pillbox, caps of area $A$ at $\pm x$ (E outward, zero flux through the side): $2EA=q_{enc}/\varepsilon_0$, $q_{enc}=2A\int_0^x\rho_0 s^2/d^2\,ds=2A\rho_0x^3/(3d^2)$.

$$\boxed{E=\dfrac{\rho_0x^3}{3\varepsilon_0d^2}}$$

**A(ii)** Limits $-d$ to $d$:

$$\boxed{E_{out}=\dfrac{\rho_0 d}{3\varepsilon_0}}$$

**A(iii)** $E_x$ is odd: cubic through the origin (zero slope there) inside, flat at $\pm\rho_0d/(3\varepsilon_0)$ outside, continuous at $\pm d$.

> **[Figure]** E_x versus x: constant negative for x<-d, cubic through origin for |x|<d, constant positive for x>d ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-08/answer_keys/figures/u08-wp-08_key_Aiii.png))

**B** At $x=3d$ the slab gives $+\rho_0d/(3\varepsilon_0)$; a sheet gives $\sigma/(2\varepsilon_0)$ (pointing $+x$ there if $\sigma>0$). Zero net field:

$$\boxed{\sigma=-\dfrac{2\rho_0 d}{3}}$$

##### Points (official scoring-guideline style)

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

#### u08-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

##### Worked solution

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

##### Scoring guideline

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

##### Common mistakes (drawn from Chief Reader commentary)
- Using point-charge fields $kQ/u^2$ for each ring (treating each ring as a point at its center) — this gives the wrong direction at $P$. Readers want the $dq$ integral and the cosine factor, built from the reference sheet, not a memorized result (2025 and 2026 CR emphasis on starting from a fundamental equation).
- Adding the two ring fields as magnitudes without directions (the 2025 CR noted students added fields algebraically without checking relative directions).
- Deciding the direction of $\vec E_P$ in Part B by "the nearer ring wins": a ring's axial field is zero at its center and peaks at $u=R/\sqrt2$, so nearness is not decisive.
- Sketches not consistent with Part B (positive at $P$, or no zero crossing). The CR repeatedly asks for sketches that agree with derived expressions.
- In D, answering "away" by reasoning only from repulsion by the nearer ring, without the graph.

#### Answer key: u08-wp-09 (exam-mimic TBR, 12 points)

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

##### Points (official scoring-guideline style)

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

#### u08-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

##### Worked solution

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

##### Scoring guideline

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

##### Common mistakes (drawn from Chief Reader commentary on LAB questions)
- Saying a tool "calculates" (the 2025 CR: "use the ruler to calculate the length"); instruments **measure**, students **calculate**.
- Varying two quantities at once (both charge and distance in the same series).
- Plotting $\Delta m$ vs $r$ and drawing a straight line through a curve; the CR repeatedly rewards linearizing first.
- Axis labels without units, or scales built from the data values instead of equal increments (2025 CR, Q3 C).
- Using data points instead of points on the best-fit line for the slope; forgetting to convert grams to kilograms or nC to C.
- Writing the slope with no link to the physics ("slope $=Q_A$"); the CR wants the equation relating slope to the unknown.

#### Answer key: u08-wp-10 (exam-mimic LAB, 10 points)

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

##### Points (official scoring-guideline style)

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
