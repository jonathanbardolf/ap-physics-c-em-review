# AP Physics C: E&M — Unit 12: Magnetic Fields and Electromagnetism (AI tutor file)

Created by **Jonathan Bardolf** ([@jonathanbardolf](https://github.com/jonathanbardolf)) · source: https://github.com/jonathanbardolf/ap-physics-c-em-review · license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free for non-commercial use with credit to Jonathan Bardolf). AP® is a trademark of the College Board, which did not produce or endorse this.

**AI use disclosure.** Built by Jonathan Bardolf with Claude (Anthropic). I steered the project throughout and supplied a corpus of my own class notes and other human-made study materials. Working from that, the official AP Course and Exam Description, and released past AP exams, Claude wrote the notes and original problems, and separate AI checker agents independently re-solved and verified every problem. I reviewed the results; errors are possible, so report any you find.

*Scope: Unit 12 notes, 10 problems, then (TUTOR ONLY) solutions and keys; equation sheet at the end.*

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

## Unit 12 — Magnetic Fields and Electromagnetism

### Unit 12 notes

#### Unit 12: Magnetic Fields and Electromagnetism (concepts)

Quick reference. Full derivations: the derivations section. Traps: the common mistakes section. $\otimes$ = into the page, $\odot$ = out of the page. $\mu_0=4\pi\times10^{-7}$ T·m/A; 1 T = 1 N/(A·m).

##### 12.1 Magnetic Fields
**Focus question:** What makes a magnetic field, and what does it do to magnets and materials?
- $\vec B$ is a vector field that pushes on **moving** charges, currents and magnetic materials. Sources are dipoles (spinning/circulating charge), never monopoles: a broken magnet gives two magnets.
- Field lines are closed loops: out of N, into S outside a magnet, S → N inside. So $\oint\vec B\cdot d\vec A=0$ through **any** closed surface (Gauss's law for magnetism, Maxwell's 2nd equation).
- A dipole (compass, current loop) in $\vec B$ twists to line up with the field. Like poles repel, unlike attract; a dipole's field weakens with distance. Earth ≈ a dipole.
- Materials: ferromagnets (Fe, Ni, Co) align domains and can stay magnetized; paramagnets (Al, Ti, Mg) align weakly, then lose it; every material is weakly diamagnetic (opposes $\vec B$). Permeability measures how much a material magnetizes; vacuum has the constant $\mu_0$, matter's $\mu$ is not a constant.
- *Extension (not CED-named):* a loop with $N$ turns, current $I$, area $A$ has $\mu=NIA$ (normal by the right-hand curl), and $\tau=\mu B\sin\theta$ turns it toward alignment.

**Example A: Closed box around the N end of a bar magnet; 3.0 mWb leaves through the five faces in the air.** The magnet itself passes through the sixth face, and inside the magnet $\vec B$ runs S → N, into the box. Lines are closed, so $\oint\vec B\cdot d\vec A=0$.
$$\Phi_6+3.0\text{ mWb}=0\quad\Rightarrow\quad\boxed{\Phi_6=-3.0\text{ mWb (flux enters through the magnet)}}$$

##### 12.2 Magnetism and Moving Charges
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

##### 12.3 Magnetic Fields of Current-Carrying Wires and the Biot–Savart Law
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

##### 12.4 Ampère's Law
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

#### Unit 12 derivations (exam-expected only)

Scope: CED 12.3 boundary (Biot–Savart only on a segment's perpendicular bisector, a loop's axis, an arc's centre) and 12.4 boundary (Ampère only for long wires, long solenoids, current-carrying slabs and cylinders). Items marked *extension* are standard applications that the CED does not name. All results checked with SymPy.

---
##### u12-deriv-charge-in-B: circular motion, velocity selector, Hall voltage
Charge $q$, mass $m$, speed $v\perp$ uniform $\vec B$.
1. $\vec F_B\perp\vec v$, constant size $|q|vB$ → uniform circular motion (no work, so $v$ is constant).
2. Newton's 2nd law, centripetal: $|q|vB=\dfrac{mv^2}{r}$ $\Rightarrow\ \boxed{r=\dfrac{mv}{|q|B}}$, $\boxed{T=\dfrac{2\pi r}{v}=\dfrac{2\pi m}{|q|B}}$.
3. Crossed $\vec E$ and $\vec B$, forces opposite: no deflection when $qE=qvB$ $\Rightarrow\ \boxed{v=E/B}$ (independent of $q$ and $m$).
4. *Extension (CED treats Hall qualitatively):* carriers drift at $v_d$ in a strip of width $w$; charge piles up on one edge until $qE_H=qv_dB$, so $\Delta V_H=E_Hw=\boxed{v_dBw}$.
- Units: $mv/qB$ = (kg·m/s)/(C·N/(A·m)) = (kg·m/s)/(N·s/m) = m ✓.
- Limit: $B\to0\Rightarrow r\to\infty$ (straight line) ✓. Faster particle → bigger circle, same $T$.
- If the charge enters after accelerating from rest through $\Delta V$: $\frac12mv^2=|q|\Delta V$ first, then $r=\frac1B\sqrt{2m\Delta V/|q|}$.

##### u12-deriv-force-on-wire: force on a current, and between parallel wires
1. Charge $dq$ in length $d\ell$ moving at $v_d$: $dq\,\vec v_d=I\,d\vec\ell$, so $d\vec F=I\,d\vec\ell\times\vec B$ and $\vec F=\int I\,d\vec\ell\times\vec B$.
2. Straight wire, uniform $\vec B$: $\boxed{F=ILB\sin\theta}$, direction $\vec L\times\vec B$.
3. Any shape in **uniform** $\vec B$: $\int d\vec\ell$ = vector from start to end, so $\vec F=I\vec L_{\text{ends}}\times\vec B$. Semicircle of radius $R$, $\vec B\perp$ its plane: $\boxed{F=I(2R)B}$. Closed loop: $\vec F=0$.
4. Parallel wires distance $d$: wire 2 sits in $B_1=\mu_0I_1/2\pi d$, perpendicular to it: $\boxed{\dfrac{F}{\ell}=\dfrac{\mu_0I_1I_2}{2\pi d}}$, attractive if currents are parallel.
- Units: $ILB$ = A·m·N/(A·m) = N ✓. Limit: $\theta=0$ (wire along $\vec B$) gives $F=0$ ✓.

##### u12-deriv-loop-torque: torque on a current loop (*extension*)
Rectangle $a\times b$, current $I$, in uniform $\vec B$; the normal $\hat n$ makes angle $\theta$ with $\vec B$; axis of rotation through the centre, parallel to sides $a$.
1. Net force is zero (closed loop). The two sides of length $a$ ($\perp\vec B$) each feel $F=IaB$, in opposite directions.
2. Lever arm of each is $\frac b2\sin\theta$: $\tau=2\,(IaB)\frac b2\sin\theta=IabB\sin\theta$.
$$\boxed{\tau=\mu B\sin\theta,\qquad \vec\tau=\vec\mu\times\vec B,\qquad \mu=NIA}$$
- Units: A·m²·T = N·m ✓. Limits: $\theta=0$ (aligned) gives $\tau=0$, stable, which is CED 12.1.B.2 "dipoles align with $\vec B$" ✓; maximum at $90^\circ$.

---
##### Biot–Savart recipe (what a reader rewards)

> **[Figure]** Biot–Savart setups: (a) straight segment with point P on the perpendicular bisector, all dB out of page; (b) arc of angle phi with radial leads, B at centre out of page; (c) loop axis with dB perpendicular to r and its axial component ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-12/figures/u12-deriv-biot_setups.png))

1. Pick $d\vec\ell$ and write $r$ in the integration variable. 2. Get the direction of $d\vec\ell\times\hat r$; state which components cancel. 3. $|d\vec\ell\times\hat r|=d\ell\sin\theta$ (angle between $d\vec\ell$ and $\hat r$). 4. Integrate, then units + a limit.

##### u12-deriv-bs-segment: straight segment, perpendicular bisector
Wire along $x\in[-L/2,L/2]$, current $+x$; P at distance $y$ (figure a).
1. Every $d\vec\ell\times\hat r$ points out of the page ($\odot$), so magnitudes add.
2. $\sin\theta=y/r$, $r=\sqrt{x^2+y^2}$: $dB=\dfrac{\mu_0I}{4\pi}\dfrac{y\,dx}{(x^2+y^2)^{3/2}}$.
3. $B=\dfrac{\mu_0Iy}{4\pi}\left[\dfrac{x}{y^2\sqrt{x^2+y^2}}\right]_{-L/2}^{L/2}$
$$\boxed{B=\frac{\mu_0IL}{4\pi y\sqrt{y^2+L^2/4}}}$$
- Units: $\mu_0I/\text{m}$ = T ✓. Limit $L\to\infty$: $\boxed{B=\mu_0I/2\pi y}$, the long-wire result (matches Ampère) ✓.

##### u12-deriv-bs-arc: arc at its centre
Arc of radius $R$, angle $\phi$ (radians), current $I$ (figure b).
1. $d\vec\ell\perp\hat r$ everywhere ($\sin\theta=1$), all at distance $R$, all $d\vec B$ the same direction ($\odot$ for counterclockwise $I$).
2. Radial leads: $d\vec\ell\parallel\hat r$, so they add 0.
$$B=\frac{\mu_0I}{4\pi R^2}\int_0^{\phi}R\,d\theta'\quad\Rightarrow\quad\boxed{B=\frac{\mu_0I\phi}{4\pi R}}$$
- Full loop $\phi=2\pi$: $\boxed{B=\mu_0I/2R}$ (CED derived equation) ✓; semicircle $\mu_0I/4R$. Units T ✓.

##### u12-deriv-bs-loop-axis: circular loop, on its axis
Loop radius $R$, P on the axis at distance $x$ (figure c).
1. Each $d\vec\ell\perp\hat r$, distance $r=\sqrt{x^2+R^2}$, so $dB=\dfrac{\mu_0I\,d\ell}{4\pi r^2}$.
2. $d\vec B\perp\vec r$; components $\perp$ the axis cancel in opposite pairs. Keep $dB_x=dB\cdot\dfrac{R}{r}$.
3. $r$ is constant around the loop and $\oint d\ell=2\pi R$:
$$B_x=\frac{\mu_0I}{4\pi}\frac{R}{r^3}(2\pi R)\quad\Rightarrow\quad\boxed{B=\frac{\mu_0IR^2}{2(x^2+R^2)^{3/2}}}$$
- Limits: $x=0$ gives $\mu_0I/2R$ ✓; $x\gg R$ gives $\mu_0IR^2/2x^3\propto1/x^3$ (dipole falloff, CED 12.1.B.1.iv) ✓.
- Note the axial factor is $R/r$ (not $x/r$ as for the charged ring's $E$): $d\vec B$ is perpendicular to $\vec r$.

---
##### Ampère's-law recipe

> **[Figure]** Amperian loops: circle of radius r around a wire; two circles in a coaxial cable (inside the core, outside everything); rectangle with one side inside a solenoid ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/01_units/unit-12/figures/u12-deriv-amperian_loops.png))

1. State the symmetry and that $B$ is tangent and constant on the loop (or $\perp$ / zero on some sides). 2. Evaluate $\oint\vec B\cdot d\vec\ell$ as $B\times$(length). 3. Find $I_{\text{enc}}$ (integrate $J$ if it varies; opposite currents subtract). 4. Solve. 5. Units + a limit.

##### u12-deriv-ampere-wire: long straight wire, radius $R$, current $I$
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

##### u12-deriv-ampere-coax: coaxial cable
Solid core radius $a$ carries $I$ (uniform); thin or thick shell $b<r<c$ carries $I$ back.
- $r<a$: $\mu_0Ir/2\pi a^2$. $a<r<b$: $\boxed{\mu_0I/2\pi r}$ (only the core enclosed).
- $b<r<c$ (uniform shell): $I_{\text{enc}}=I-I\dfrac{r^2-b^2}{c^2-b^2}$ $\Rightarrow\ B=\dfrac{\mu_0I}{2\pi r}\dfrac{c^2-r^2}{c^2-b^2}$.
- $r>c$: $I_{\text{enc}}=I-I=0$ $\Rightarrow\ \boxed{B=0}$ (why coax doesn't leak field).
- Limits: shell formula gives $\mu_0I/2\pi b$ at $r=b$ and 0 at $r=c$ ✓.

##### u12-deriv-ampere-solenoid: long ideal solenoid
$n$ turns per metre, current $I$. Long-solenoid assumption: $\vec B$ inside is uniform and along the axis, $B\approx0$ outside.
1. Rectangle, side $\ell$ inside along the axis, opposite side outside (figure c).
2. Inside side: $B\ell$. Outside side: 0 ($B\approx0$). Two short sides: $\vec B\perp d\vec\ell$ inside, $B=0$ outside → 0.
3. $I_{\text{enc}}=(n\ell)I$: $B\ell=\mu_0n\ell I\ \Rightarrow\ \boxed{B=\mu_0nI}$.
- Independent of where the inside side sits → uniform field ✓. Units: (T·m/A)(1/m)(A) = T ✓. Direction: right hand curls with $I$, thumb gives $\vec B$.
- *Extension (not CED-named), toroid* with $N$ turns: circle of radius $r$ inside the core encloses $NI$: $B=\mu_0NI/2\pi r$; for a large toroid $N/2\pi r=n$, recovering $\mu_0nI$ ✓.

##### u12-deriv-ampere-slab: current-carrying slab (CED-named)
Slab of thickness $2h$ (infinite in $y,z$), uniform $J$ along $+z$, midplane $x=0$. Symmetry argument: split the slab into thin filaments along $z$. A filament at displacement $(\Delta x,\Delta y)$ from the filament *to* the field point gives $d\vec B\propto\hat z\times(\Delta x\,\hat x+\Delta y\,\hat y)=\Delta x\,\hat y-\Delta y\,\hat x$. So (i) $B_z=0$ (no $\hat z$ term); (ii) $B_x=0$, because filaments at $+\Delta y$ and $-\Delta y$ have equal $\Delta x$ and give opposite $x$ components that cancel; (iii) $B_y$ has the sign of $\Delta x$ for every filament, so at a point with $x>0$ the net effect is $+\hat y$ (outside every filament has $\Delta x>0$; inside, filaments on either side of the point cancel in mirror pairs and the surplus on the $x=0$ side wins) and $\vec B=+B\hat y$; on the $x<0$ side $\vec B=-B\hat y$ (thumb along $+z$, fingers curl toward $+y$ at $+x$). By mirror symmetry $B(-x)=B(x)$ in size.
1. Rectangle in the $xy$-plane, length $\ell$ along $y$, sides at $\pm x$; the sides along $x$ are $\perp\vec B$ → 0.
2. $\oint\vec B\cdot d\vec\ell=2B\ell$; $I_{\text{enc}}=J(2x)\ell$ inside, $J(2h)\ell$ outside.
$$\boxed{B=\mu_0Jx\ \ (|x|<h)},\qquad \boxed{B=\mu_0Jh\ \ (|x|\ge h,\ \text{independent of distance})}$$
- Limit: thin sheet with current per width $K=2hJ$: $B=\mu_0K/2$ ✓ (the magnetic twin of $\sigma/2\varepsilon_0$). Units T ✓.

#### Unit 12 formula sheet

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

#### Unit 12 common mistakes (wrong → right)

##### Directions and right-hand rules
1. **Negative charge.** Electron moving $+x$, $\vec B$ along $+z$: ✗ force along $-y$ (from $\hat x\times\hat z$) → ✓ $+y$; do the right-hand rule, then **flip for $q<0$**. A charged particle problem where many forgot the particle was negative (CR 2019 Set 2 Q3).
2. **Field along the wire.** ✗ $\vec B$ of a wire points along $I$, or radially away → ✓ $\vec B$ circles around the wire (thumb along $I$, fingers curl); it has no component along, toward or away from the wire.
3. **Two rules, two steps.** ✗ "by the right-hand rule, the force is up" → ✓ first get $\vec B$ at the location (curl rule), then the force ($\vec v\times\vec B$ or $I\vec L\times\vec B$), and say which way each points (CR 2025 Q4: justifications that skipped the field directions lost credit).
4. ✗ Field direction drawn as a curved line far from the point → ✓ draw the tangent arrow **at** the point (CR 2011 Q3).
5. **Solenoid direction.** ✗ describing the coil's winding → ✓ curl right fingers with the **current**; thumb gives $\vec B$ inside (CR 2019 Set 1 Q3).
6. **Superposing two wires.** ✗ adding the two $B$ magnitudes (or subtracting them) without checking directions → ✓ find each wire's $\vec B$ direction at the point; antiparallel currents give fields in the **same** direction between the wires; perpendicular fields add as $\sqrt{B_1^2+B_2^2}$, not $B_1+B_2$ (CR 2025 Q4; CR 2018 Q3).
7. ✗ Parallel currents repel → ✓ parallel currents **attract**, antiparallel repel (opposite of "like charges repel").
8. ✗ "Magnetic force" and "magnetic field" used interchangeably → ✓ $\vec B$ is a field (T); $\vec F_B$ is a force (N) on something in it (CR 2018 Q3).

##### Magnetic force on charges
9. ✗ A charge at rest in $\vec B$ feels a magnetic force → ✓ $F_B=0$ for $v=0$; a stationary charge moves only if there is an $\vec E$ (CR 2011 Q3).
10. **No work.** ✗ $\vec B$ speeds the particle up or changes its KE → ✓ $\vec F_B\perp\vec v$, so $W=0$ and speed is constant; only direction changes.
11. ✗ "The path curves" → ✓ say **circular** (uniform $\vec B$, $\vec v\perp\vec B$) or semicircular in a half-space (CR 2019 Set 2 Q3).
12. ✗ Speed taken as given when it comes from acceleration → ✓ start from energy, $|q|\Delta V=\frac12mv^2$, then $|q|vB=mv^2/r$; carry the algebra to the end (CR 2019 Set 2 Q3).
13. ✗ Period depends on speed → ✓ $T=2\pi m/|q|B$; faster particles make bigger circles in the same time.
14. ✗ Using $v$ instead of $v_\perp$ when $\vec v$ is tilted to $\vec B$ → ✓ $r=mv_\perp/|q|B$; $v_\parallel$ is unchanged (helix).
15. ✗ Hall voltage from a memorized formula → ✓ CED wants the idea: carriers deflect sideways, charge builds up until $qE_H=qv_dB$.

##### Force and torque on wires
16. ✗ $F=ILB$ for a wire at angle $\theta$ to $\vec B$ → ✓ $F=ILB\sin\theta$; zero for a wire parallel to $\vec B$.
17. ✗ Net force on a closed loop in uniform $\vec B$ is nonzero → ✓ $\vec F=0$; only a torque (or a force if $B$ is non-uniform).
18. ✗ Semicircular wire: integrate the magnitude $\int IB\,d\ell=\pi RIB$ → ✓ components cancel; uniform $B$ gives $I(2R)B$ (end-to-end chord).

##### Biot–Savart
19. ✗ Trying Ampère's law for a loop, arc or finite segment → ✓ no symmetric Amperian loop exists; use Biot–Savart (CR 2008 Q3).
20. ✗ Arc element $r\,d\theta$ or wrong distance ($R/2$, $R$ for the wrong arc) → ✓ $d\ell=R\,d\theta$ with $R$ the arc's own radius (CR 2008 Q3).
21. ✗ Straight leads add to $B$ at the arc's centre → ✓ $d\vec\ell\parallel\hat r$ there, so they add 0.
22. ✗ Loop axis: integrate $dB$ as a scalar → ✓ keep only the axial part, $dB\cdot R/r$; scalar integration gives $\mu_0IR/2r^2$, wrong.
23. ✗ Biot–Savart for a long straight wire on an exam → ✓ Ampère is faster and readers prefer it; students rarely finish Biot–Savart (CR 2025 Q4).

##### Ampère's law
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

##### Labs (Ampère / solenoid data)
34. ✗ Slope from data points off the best-fit line → ✓ use two points on the line; a nonzero intercept (e.g. Earth's field) doesn't change the slope (CR 2011 Q3; CR 2017 Q3; CR 2019 Set 1 Q3).

### Unit 12 problems (in increasing difficulty)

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

#### u12-wp-01 — An alpha particle enters a magnetic field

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

#### u12-wp-02 — Two wires with opposite currents

Tier 1 · CED 12.3, 12.4 · ampere-law, magnetic-force-current, qualitative-justification · ~12 min

Two long, straight, parallel wires are perpendicular to the page. Wire 1 is at $x=0$ and carries $I_1=6.0$ A out of the page. Wire 2 is at $x=8.0$ cm and carries $I_2=2.0$ A into the page. Point $P$ is on the $x$-axis halfway between the wires.

> **[Figure]** Wire 1 at x = 0 with current 6.0 A out of the page and wire 2 at x = 8.0 cm with current 2.0 A into the page; point P is midway between them on the x-axis ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-02_setup.png))

**(a)** Calculate the magnitude and indicate the direction of the net magnetic field at $P$.

**(b)** There is one point on the $x$-axis (other than at infinity) where the net magnetic field is zero. Indicate the region in which it lies (left of wire 1, between the wires, or right of wire 2), justify your choice without calculation, and then calculate its $x$-coordinate.

**(c)** Calculate the magnitude of the magnetic force per unit length that wire 1 exerts on wire 2, and indicate its direction.

#### u12-wp-03 — Biot–Savart for straight segments and arcs

Tier 2 · CED 12.3 · biot-savart, limiting-case-check, qualitative-justification · ~20 min

All wires lie in the plane of the page. Answer directions as "out of the page" or "into the page."

> **[Figure]** Figure 1: a straight wire segment of length 2L carrying current I to the right, with point P a distance d above its midpoint M. Figure 2: a square loop of side s with counterclockwise current I and centre C. Figure 3: a closed loop made of a quarter-circle arc of radius a (counterclockwise), a radial segment out to radius 2a, a quarter-circle arc of radius 2a (clockwise) and a radial segment back in, all centred on point O ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-03_setup.png))

**(a)** A straight segment of length $2L$ carries current $I$ (Figure 1). Point $P$ is a distance $d$ from the segment, on its perpendicular bisector. Starting from the Biot–Savart law, derive an expression for the field strength $B$ that the segment produces at $P$, in terms of $I$, $L$, $d$ and physical constants. Indicate its direction.

**(b)** Show that your answer to (a) gives the field of a long straight wire when $L\gg d$.

**(c)** A square loop of side $s$ carries current $I$ counterclockwise (Figure 2). Derive an expression for the magnetic field at its centre $C$, and indicate its direction. Then calculate its magnitude for $s=10.0$ cm and $I=5.0$ A.

**(d)** The closed loop in Figure 3 has two quarter-circle arcs centred on $O$, of radii $a$ and $2a$, joined by two radial segments. It carries current $I$ in the direction shown. Derive an expression for the magnetic field at $O$ and indicate its direction. Calculate its magnitude for $a=4.0$ cm and $I=5.0$ A.

#### u12-wp-04 — A solenoid, an electron spiral, and a toroid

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

#### u12-wp-05 — Sorting lithium isotopes

Tier 2 · CED 12.2 · magnetic-force-charge, qualitative-justification · ~20 min

A beam of singly charged lithium ions ($q=+e$) contains two isotopes: $^6$Li$^+$ (mass $6.015$ u) and $^7$Li$^+$ (mass $7.016$ u), where $1\ \text{u}=1.661\times10^{-27}$ kg. The ions have a range of speeds. They first pass through a velocity selector: two parallel plates 1.0 cm apart with a potential difference of 600 V (top plate positive), in a uniform magnetic field of 0.15 T directed into the page. Ions that pass straight through go through slit $S$ into a second region with a uniform 0.15 T field into the page, where they travel in semicircles and strike a detector plate along the edge of that region.

> **[Figure]** Ions moving in the +x direction enter a velocity selector between a positive top plate and a negative bottom plate with a magnetic field into the page; ions that pass straight through go through slit S into a spectrometer region with a field into the page, bounded on the left by a vertical detector plate above the slit ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-05_setup.png))

**(a)** For a positive ion moving through the selector, indicate the direction (up or down the page) of the electric force and of the magnetic force. Justify your answer.

**(b)** Calculate the speed of the ions that pass through the selector undeflected. Explain why this speed is the same for both isotopes.

**(c)** In the spectrometer, calculate the distance from $S$ to the point where each isotope strikes the detector, and the separation between the two spots.

**(d)** An ion moving slightly faster than the speed found in (b) enters the selector. Indicate whether it is deflected toward the top plate, toward the bottom plate, or not at all. Justify your answer.

**(e)** *Extension (beyond CED 12.1–12.4; qualitative).* A thin copper strip carrying a current in the $+x$-direction is placed in the selector's 0.15 T field (into the page), with no plates present. The charge carriers in copper are electrons. Indicate which edge of the strip, top or bottom, ends up at the higher electric potential. Explain how the potential difference across the strip develops and why it stops growing.

#### u12-wp-06 — A wire whose current is concentrated near its axis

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

#### u12-wp-07 — Forces on a loop and a tilted rod near a long wire

Tier 3 · CED 12.3, 12.4 · magnetic-force-current, ampere-law, limiting-case-check · ~28 min

A long, straight wire lies along the $y$-axis in the plane of the page and carries current $I_1=20$ A in the $+y$-direction. A rigid rectangular loop lies in the same plane (Figure 1). Its sides 1 and 3 are parallel to the wire, at distances $a=2.0$ cm and $b=6.0$ cm from it, and have length $L=10.0$ cm. Sides 2 and 4 are perpendicular to the wire. The loop carries current $I_2=5.0$ A clockwise, as shown.

> **[Figure]** Figure 1: a long wire along the y-axis with current 20 A upward and a rectangular loop to its right, sides 1 (near, at distance a) and 3 (far, at distance b) parallel to the wire and of length L, sides 2 (top) and 4 (bottom) perpendicular; loop current 5.0 A clockwise. Figure 2: the same wire with a straight rod from (a, 0) to (b, b minus a) carrying current I2 from the lower end to the upper end ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-07_setup.png))

**(a)** Indicate the direction of the wire's magnetic field everywhere in the region of the loop, and write an expression for its magnitude at distance $x$ from the wire.

**(b)** Calculate the magnitude and indicate the direction of the magnetic force on sides 1 and 3.

**(c)** The field is not uniform along sides 2 and 4. Derive an expression, by integration, for the force on side 2 in terms of $I_1$, $I_2$, $a$, $b$ and physical constants. Calculate its magnitude and indicate its direction. Then state the force on side 4.

**(d)** Calculate the net force on the loop, and explain why it is not zero even though the loop is closed.

**(e)** The loop is removed and replaced by a straight rod running from $(a,0)$ to $(b,\,b-a)$ (Figure 2), carrying current $I_2$ from its lower end to its upper end. (The leads that bring the current to the rod are far away and can be ignored.) Derive the $x$- and $y$-components of the force on the rod, and calculate the magnitude of the force.

#### u12-wp-08 — A pair of coaxial coils

Tier 4 · CED 12.3, 12.2, 12.4 · biot-savart, magnetic-force-charge, graph-translation, limiting-case-check · ~22 min · exam-mimic: Mathematical Routines (MR), 10 points

**1.** Loops 1 and 2 are identical thin circular loops of wire, each of radius $R$. They share a common axis, the $z$-axis, and their planes are a distance $R$ apart. Each loop carries current $I$ in the same sense. Figure 1 shows the loops edge-on: where each loop crosses the top of the figure its current points out of the page, and where it crosses the bottom its current points into the page. Point $O$ is on the axis, midway between the loops, and is the origin of the $z$-axis.

> **[Figure]** Figure 1: two identical circular loops of radius R seen edge-on, a distance R apart, sharing the horizontal z-axis; at the top of each loop the current is out of the page and at the bottom it is into the page; point O on the axis halfway between them ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-08_setup.png))

**Part A**

i. Consider Loop 1 by itself. Let $B_1$ be the field strength it produces on its axis, a distance $z$ from its center. Derive an expression for $B_1$. Express your answer in terms of $I$, $R$, $z$, and physical constants, as appropriate. Begin your derivation by writing a fundamental physics principle or an equation from the reference information.

ii. On the axes in Figure 2, sketch the magnitude $B$ of the net magnetic field due to both loops as a function of position $z$ along the axis, for $-2R\le z\le2R$.

> **[Figure]** Figure 2: grid with vertical axis B on the axis from 0 to 0.8 mu0 I / R and horizontal axis z from -2R to 2R; dashed vertical lines mark the planes of loop 1 at z = -R/2 and loop 2 at z = +R/2 ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-08_B-vs-z_axes.png))

**Part B**

An electron of mass $m$ and charge $-e$ passes through $O$ with speed $v$, moving perpendicular to the $z$-axis. It then travels in a circle that is small compared with $R$, so the magnetic field everywhere along its path can be taken to equal the field at $O$. Derive an expression for $r$, the radius of that circle. Express your answer in terms of $m$, $e$, $v$, $I$, $R$, and physical constants, as appropriate.

#### u12-wp-09 — A thick sheet of current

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

#### u12-wp-10 — Measuring magnetic fields with a field sensor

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

---

### Unit 12 solutions and answer keys — TUTOR ONLY (do not show until the student has attempted the part)

#### u12-wp-01 — Solution

**Setup.** In a uniform field, with $\vec v\perp\vec B$, the magnetic force $\vec F=q\vec v\times\vec B$ is always perpendicular to the velocity. It changes the direction of motion but never the speed, so it acts as a centripetal force of constant size $|q|vB$. Axes: $+x$ right, $+y$ up, $+z$ out of the page, so $\vec B=-B\hat z$.

##### (a)
$$\vec F=q\vec v\times\vec B=q\,vB\,(\hat x\times(-\hat z))=+q\,vB\,\hat y$$
$\boxed{\text{Force toward }+y\text{ (up the page) at }O}$. Right-hand rule: fingers along $\vec v$ ($+x$), curl into $\vec B$ (into page), thumb points up; $q>0$, so no flip.

The force has constant magnitude $qvB$ and is always perpendicular to $\vec v$, so the speed stays constant and the force always points toward one fixed centre: the path is **a circular arc, curving counterclockwise (upward)**. The particle entered moving perpendicular to the edge, so it completes **a semicircle** and comes back out through the edge.

##### (b)
**(i)** Newton's second law with the magnetic force as the centripetal force:
$$qvB=\frac{mv^2}{r}\ \Rightarrow\ r=\frac{mv}{qB}=\frac{(6.64\times10^{-27})(1.5\times10^6)}{(3.20\times10^{-19})(0.40)}\ \Rightarrow\ \boxed{r=7.8\times10^{-2}\ \text{m}=7.8\ \text{cm}}$$
**(ii)** Half a revolution: $t=\dfrac{\pi r}{v}=\dfrac{\pi m}{qB}=\dfrac{\pi(6.64\times10^{-27})}{(3.20\times10^{-19})(0.40)}\ \Rightarrow\ \boxed{t=1.6\times10^{-7}\ \text{s}}$
**(iii)** It leaves one diameter above $O$: $\boxed{2r=0.16\ \text{m}=16\ \text{cm, directly above }O}$, moving in the **$-x$-direction** (straight back out), with the same speed $1.5\times10^6$ m/s.

##### (c)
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

#### u12-wp-01 — Answer key

**(a)** $\vec F=q\vec v\times\vec B$ with $\vec v=+\hat x$, $\vec B=-\hat z$: $\hat x\times(-\hat z)=+\hat y$, $q>0$.
$\boxed{\textbf{Force up the page (+y) at O}}$. Magnitude constant, always $\perp\vec v$, so the path is $\boxed{\textbf{a circular arc (counterclockwise), completing a semicircle}}$ and exiting back through the edge.

**(b)** $qvB=mv^2/r$
(i) $\boxed{r=\dfrac{mv}{qB}=\mathbf{7.8\times10^{-2}\ m}}$
(ii) half period: $\boxed{t=\dfrac{\pi m}{qB}=\mathbf{1.6\times10^{-7}\ s}}$
(iii) $\boxed{2r=\mathbf{0.16\ m}\text{ above }O,\ \text{velocity in the }\mathbf{-x}\text{ direction},\ 1.5\times10^6\ \text{m/s}}$

**(c)** (i) $\boxed{\textbf{Equal}}$: $\vec F_B\perp\vec v$, does no work, $\Delta K=0$.
(ii) Electron is negative: force reverses, curves **down (clockwise)**; $\boxed{r_e=\dfrac{m_ev}{eB}=\mathbf{2.1\times10^{-5}\ m}}$.

#### u12-wp-02 — Solution

**Setup.** Each long wire alone has a field found from Ampère's law with a circle of radius $r$ centred on the wire: $B(2\pi r)=\mu_0I$, so $B=\dfrac{\mu_0I}{2\pi r}$, circling the wire (right thumb along $I$). Out-of-page current → counterclockwise field lines; into-page current → clockwise. The net field is the **vector** sum.

##### (a)
Wire 1 (out of page, counterclockwise): at $P$, to the right of the wire, the field points **$+y$**.
Wire 2 (into page, clockwise): at $P$, to the left of the wire, the field also points **$+y$**.
$$B_1=\frac{\mu_0I_1}{2\pi(0.040)}=\frac{(4\pi\times10^{-7})(6.0)}{2\pi(0.040)}=3.0\times10^{-5}\ \text{T},\qquad B_2=\frac{(4\pi\times10^{-7})(2.0)}{2\pi(0.040)}=1.0\times10^{-5}\ \text{T}$$
Same direction, so they add: $\boxed{B_P=4.0\times10^{-5}\ \text{T, in the }+y\text{-direction}}$.

##### (b)
**Right of wire 2.** Between the wires the two fields point the same way (part a), so they cannot cancel. Outside the pair, the fields point opposite ways. To cancel, the point must be closer to the *smaller* current, so that $1/r$ makes up for $I_2<I_1$: that is to the right of wire 2. (To the left of wire 1 the larger current is also closer, so wire 1 always wins there.)

At distance $x'$ to the right of wire 2:
$$\frac{\mu_0(6.0)}{2\pi(0.080+x')}=\frac{\mu_0(2.0)}{2\pi x'}\ \Rightarrow\ 6.0x'=2.0(0.080+x')\ \Rightarrow\ x'=0.040\ \text{m}$$
$$\boxed{x=0.12\ \text{m}=12\ \text{cm}}$$

##### (c)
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

#### u12-wp-02 — Answer key

**(a)** At $P$: wire 1 (out, CCW) gives $+y$; wire 2 (in, CW) gives $+y$. Each $B=\mu_0I/2\pi r$ with $r=0.040$ m: $3.0\times10^{-5}$ T and $1.0\times10^{-5}$ T; they add.
$\boxed{B_P=\mathbf{4.0\times10^{-5}\ T,\ +y\ (up\ the\ page)}}$

**(b)** Between the wires the fields point the same way (cannot cancel). Outside, they oppose, and the point must be nearer the smaller current: $\boxed{\textbf{right of wire 2}}$.
$\dfrac{6.0}{x}=\dfrac{2.0}{x-0.080}\Rightarrow 4x=0.48$ so $\boxed{x=\mathbf{0.12\ m\ (12\ cm)}}$

**(c)** $\dfrac F\ell=\dfrac{\mu_0I_1I_2}{2\pi d}$, antiparallel currents repel, so wire 2 is pushed away from wire 1:
$\boxed{\mathbf{3.0\times10^{-5}\ N/m,\ +x}}$

#### u12-wp-03 — Solution

**Setup.** No Amperian loop has the symmetry needed for a finite segment or an arc, so Ampère's law can't give $B$ here (CR 2008 Q3: students who tried it lost the points). Use
$$d\vec B=\frac{\mu_0}{4\pi}\frac{I\,d\vec\ell\times\hat r}{r^2},$$
with $\hat r$ pointing from the current element to the field point. For every element in these problems $d\vec\ell\times\hat r$ points the same way, so the magnitudes can be added directly.

##### (a)
Put the segment on the $x$-axis from $-L$ to $L$, $P$ at $(0,d)$. An element $dx$ at $x$ is a distance $r=\sqrt{x^2+d^2}$ from $P$. The angle $\phi$ between $d\vec\ell$ ($+x$) and $\hat r$ has $\sin\phi=d/r$.
$$dB=\frac{\mu_0I}{4\pi}\frac{dx\,\sin\phi}{r^2}=\frac{\mu_0I}{4\pi}\frac{d\,dx}{(x^2+d^2)^{3/2}}$$
$$B=\frac{\mu_0Id}{4\pi}\int_{-L}^{L}\frac{dx}{(x^2+d^2)^{3/2}}=\frac{\mu_0Id}{4\pi}\left[\frac{x}{d^2\sqrt{x^2+d^2}}\right]_{-L}^{L}\ \Rightarrow\ \boxed{B=\frac{\mu_0IL}{2\pi d\sqrt{L^2+d^2}}}$$
Direction: $d\vec\ell\times\hat r$ with $d\vec\ell$ to the right and $\hat r$ up toward $P$ gives $\hat x\times\hat y=\hat z$: **out of the page** (every element agrees).

##### (b)
For $L\gg d$, $\sqrt{L^2+d^2}\to L$:
$$B\to\frac{\mu_0IL}{2\pi dL}=\frac{\mu_0I}{2\pi d}\ \checkmark$$
the same result Ampère's law gives for a long wire.

##### (c)
Each side is a segment with $L=s/2$, viewed from its perpendicular bisector at $d=s/2$:
$$B_{\text{side}}=\frac{\mu_0I(s/2)}{2\pi(s/2)\sqrt{s^2/4+s^2/4}}=\frac{\mu_0I}{2\pi}\cdot\frac{\sqrt2}{s}$$
By symmetry all four sides give equal contributions in the same direction (for a counterclockwise current the centre is to the left of each side's current, and each side's field there is out of the page):
$$\boxed{B_C=4B_{\text{side}}=\frac{2\sqrt2\,\mu_0I}{\pi s},\ \text{out of the page}}$$
$$B_C=\frac{2\sqrt2(4\pi\times10^{-7})(5.0)}{\pi(0.100)}\ \Rightarrow\ \boxed{B_C=5.7\times10^{-5}\ \text{T}}$$

##### (d)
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

#### u12-wp-03 — Answer key

**(a)** $dB=\dfrac{\mu_0I}{4\pi}\dfrac{d\,dx}{(x^2+d^2)^{3/2}}$, integrate $-L\to L$ (all elements add in the same direction):
$\boxed{B=\dfrac{\mu_0IL}{2\pi d\sqrt{L^2+d^2}},\ \textbf{out of the page}}$ ($d\vec\ell\times\hat r=\hat x\times\hat y=+\hat z$)

**(b)** $L\gg d$: $\sqrt{L^2+d^2}\to L$, so $\boxed{B\to\dfrac{\mu_0I}{2\pi d}}$.

**(c)** Four sides, each with $L=d=s/2$: $B_{side}=\dfrac{\sqrt2\mu_0I}{2\pi s}$.
$\boxed{B_C=\dfrac{2\sqrt2\,\mu_0I}{\pi s},\ \textbf{out of the page}}$; $\boxed{B_C=\mathbf{5.7\times10^{-5}\ T}}$

**(d)** Radial segments: $d\vec\ell\times\hat r=0$. Quarter arc: $B=\mu_0I/8\rho$. Inner (CCW): out; outer (CW): in.
$\boxed{B_O=\dfrac{\mu_0I}{8a}-\dfrac{\mu_0I}{16a}=\dfrac{\mu_0I}{16a},\ \textbf{out of the page}}$; $\boxed{B_O=\mathbf{9.8\times10^{-6}\ T}}$

#### u12-wp-04 — Solution

##### (a)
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

##### (b)
**(i)** Split $\vec v$ into $v_\parallel=v\cos30^\circ=1.73\times10^6$ m/s along $\vec B$ and $v_\perp=v\sin30^\circ=1.0\times10^6$ m/s perpendicular to it. Only $v_\perp$ gives a force ($|q|v_\perp B$, perpendicular to both), so the motion is uniform circular in the plane perpendicular to the axis, while $v_\parallel$ is unchanged: **a helix (spiral) wrapped around a line parallel to the axis**, at constant speed.

**(ii)**
$$r=\frac{m_ev_\perp}{eB}=\frac{(9.11\times10^{-31})(1.0\times10^6)}{(1.60\times10^{-19})(5.03\times10^{-3})}\ \Rightarrow\ \boxed{r=1.1\times10^{-3}\ \text{m}=1.1\ \text{mm}}$$
$$T=\frac{2\pi r}{v_\perp}=\frac{2\pi m_e}{eB}\ \Rightarrow\ \boxed{T=7.1\times10^{-9}\ \text{s}}$$
**(iii)** The pitch:
$$p=v_\parallel T=(1.73\times10^6)(7.11\times10^{-9})\ \Rightarrow\ \boxed{p=1.2\times10^{-2}\ \text{m}=1.2\ \text{cm}}$$
(About 20 turns of the spiral before reaching the end, 25 cm away.)

##### (c)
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

#### u12-wp-04 — Answer key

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

#### u12-wp-05 — Solution

**Setup.** $\vec F=q\vec E+q\vec v\times\vec B$: the electric and magnetic forces act independently and add as vectors. Axes: $+x$ right, $+y$ up, $+z$ out of the page; $\vec B=-B\hat z$ in both regions.

##### (a)
- **Electric force: down.** The top plate is positive, so $\vec E$ points from top to bottom ($-y$); a positive ion is pushed along $\vec E$.
- **Magnetic force: up.** $q\vec v\times\vec B=q\,vB\,(\hat x\times(-\hat z))=+q\,vB\,\hat y$.

The forces point in opposite directions, so for one particular speed they cancel.

##### (b)
$$E=\frac{\Delta V}{d}=\frac{600}{0.010}=6.0\times10^4\ \text{V/m},\qquad qE=qvB\ \Rightarrow\ v=\frac{E}{B}=\frac{6.0\times10^4}{0.15}\ \Rightarrow\ \boxed{v=4.0\times10^5\ \text{m/s}}$$
Both forces are proportional to $q$, and mass never enters the balance (the net force is zero, so there is no acceleration for $m$ to resist). The selector picks a **speed**, not a mass.

##### (c)
In the spectrometer the ion moves on a semicircle of radius $r=mv/eB$ and lands a diameter $D=2r$ from $S$:
$$D_6=\frac{2(6.015)(1.661\times10^{-27})(4.0\times10^5)}{(1.60\times10^{-19})(0.15)}\ \Rightarrow\ \boxed{D_6=0.333\ \text{m}}$$
$$D_7=\frac{2(7.016)(1.661\times10^{-27})(4.0\times10^5)}{(1.60\times10^{-19})(0.15)}\ \Rightarrow\ \boxed{D_7=0.388\ \text{m}}$$
$$\boxed{\Delta D=0.055\ \text{m}=5.5\ \text{cm}}$$
(The force at $S$ is $+y$, so both curve upward onto the plate, as drawn.)

##### (d)
$\boxed{\text{Toward the top plate.}}$ The electric force $qE$ does not depend on speed, but the magnetic force $qvB$ grows with $v$. For $v>E/B$ the upward magnetic force is larger than the downward electric force, so the net force is up.

##### (e) Extension (beyond CED 12.1–12.4; qualitative)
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

#### u12-wp-05 — Answer key

**(a)** Top plate positive so $\vec E$ is down: $\boxed{\textbf{electric force down}}$. $q\vec v\times\vec B=+qvB\,\hat y$: $\boxed{\textbf{magnetic force up}}$. They oppose, so they can balance.

**(b)** $E=\Delta V/d=6.0\times10^4$ V/m; $qE=qvB$:
$\boxed{v=E/B=\mathbf{4.0\times10^{5}\ m/s}}$. Same for both isotopes because $q$ cancels and mass never enters a force balance (zero net force).

**(c)** Semicircle, lands $2r=2mv/eB$ above $S$ (force at $S$ is up):
$\boxed{D_6=\mathbf{0.333\ m}}$, $\boxed{D_7=\mathbf{0.388\ m}}$, $\boxed{\Delta D=\mathbf{0.055\ m\ (5.5\ cm)}}$

**(d)** $\boxed{\textbf{Toward the top plate}}$: $qE$ is independent of $v$, $qvB$ grows, so net force is up.

**(e)** *Extension (beyond CED 12.1–12.4; qualitative).* Electrons drift in $-x$; force $(-e)(-v_d\hat x)\times(-B\hat z)=+ev_dB\,\hat y$ pushes them up. Top edge accumulates negative charge: $\boxed{\textbf{bottom edge at higher potential}}$. The charge separation builds a transverse electric field that pushes electrons back down; growth stops when $eE_H=ev_dB$ (Hall effect, qualitative; beyond the CED list).

#### u12-wp-06 — Solution

**Setup.** The current has cylindrical symmetry, so $\vec B$ circles the axis and has the same magnitude at every point of a circle of radius $r$ centred on the axis. The Amperian loop is that circle: $\oint\vec B\cdot d\vec\ell=B(2\pi r)$. Because $J$ varies with $r$, the enclosed current is an integral over thin rings of area $dA=2\pi r'\,dr'$.

##### (a)
$$I=\int_0^R J\,dA=\int_0^R J_0\left(1-\frac{r'}{R}\right)2\pi r'\,dr'=2\pi J_0\left[\frac{r'^2}{2}-\frac{r'^3}{3R}\right]_0^R=\frac{\pi J_0R^2}{3}$$
$$\boxed{J_0=\frac{3I}{\pi R^2}}$$
(Three times the average current density $I/\pi R^2$, as expected for a current concentrated near the axis.)

##### (b)
**(i)** $0<r<R$:
$$I_{\text{enc}}(r)=2\pi J_0\left(\frac{r^2}{2}-\frac{r^3}{3R}\right),\qquad B(2\pi r)=\mu_0I_{\text{enc}}\ \Rightarrow\ \boxed{B=\mu_0J_0\left(\frac{r}{2}-\frac{r^2}{3R}\right)}$$
**(ii)** $R<r<2R$: the loop encloses the whole wire, $I_{\text{enc}}=\pi J_0R^2/3$:
$$B(2\pi r)=\mu_0\frac{\pi J_0R^2}{3}\ \Rightarrow\ \boxed{B=\frac{\mu_0J_0R^2}{6r}}$$
**(iii)** $r>2R$: $I_{\text{enc}}=I-I=0$, and by symmetry $B$ is uniform around the loop, so $\boxed{B=0}$.

##### (c)
**(i)** Outside the wire $B$ decreases, so the maximum is inside:
$$\frac{dB}{dr}=\mu_0J_0\left(\frac12-\frac{2r}{3R}\right)=0\ \Rightarrow\ \boxed{r=\frac{3R}{4}},\qquad B_{\max}=\mu_0J_0\left(\frac{3R}{8}-\frac{3R}{16}\right)\ \Rightarrow\ \boxed{B_{\max}=\frac{3\mu_0J_0R}{16}}$$
Unlike a uniform wire, the strongest field is **inside** the wire, not at its surface: beyond $3R/4$ very little extra current is added, while the loop's circumference keeps growing.

**(ii)** $B(R/2)=\mu_0J_0\left(\dfrac R4-\dfrac{R}{12}\right)=\dfrac{\mu_0J_0R}{6}$ and $B(R)=\mu_0J_0\left(\dfrac R2-\dfrac R3\right)=\dfrac{\mu_0J_0R}{6}$. $\boxed{\text{Equal}}$ ✓

**(iii)** Starts at 0 on the axis, rises (concave down) to $\mu_0J_0R/6$ at $R/2$ and its maximum $3\mu_0J_0R/16$ at $3R/4$, falls back to $\mu_0J_0R/6$ at $R$, then joins smoothly onto $\mu_0J_0R^2/6r$, reaching $\mu_0J_0R/12$ just inside $2R$. It drops to zero at the shell and stays zero.

> **[Figure]** Solution: B rises from zero at the axis to a maximum 3 mu0 J0 R/16 at 3R/4, equals mu0 J0 R/6 at R/2 and at R, falls as 1/r to mu0 J0 R/12 at 2R, then drops to zero and stays zero ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-06_B-vs-r_solution.png))

##### (d)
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

#### u12-wp-06 — Answer key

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

#### u12-wp-07 — Solution

**Setup.** Axes: $+x$ right (away from the wire), $+y$ up, $+z$ out of the page. The force on a current element is $d\vec F=I_2\,d\vec\ell\times\vec B$. When $\vec B$ changes along a side, add the element forces by integrating; a uniform-field shortcut ($F=ILB$) works only where $B$ is constant along the side.

##### (a)
Ampère's law around a circle of radius $x$ centred on the wire: $B(2\pi x)=\mu_0I_1$, so
$$\boxed{B(x)=\frac{\mu_0I_1}{2\pi x},\ \text{into the page everywhere to the right of the wire}}$$
(Right thumb up along $I_1$: the fingers go into the page on the right side.) $\vec B=-B(x)\hat z$.

##### (b)
Each of sides 1 and 3 is at one distance, so $B$ is constant along it.
- **Side 1** (current $+y$, parallel to $I_1$), $x=a$: $\hat y\times(-\hat z)=-\hat x$, **toward the wire**.
$$F_1=I_2L\frac{\mu_0I_1}{2\pi a}=\frac{(4\pi\times10^{-7})(20)(5.0)(0.100)}{2\pi(0.020)}\ \Rightarrow\ \boxed{F_1=1.0\times10^{-4}\ \text{N, toward the wire }(-x)}$$
- **Side 3** (current $-y$, antiparallel), $x=b$: $(-\hat y)\times(-\hat z)=+\hat x$, **away from the wire**.
$$F_3=\frac{\mu_0I_1I_2L}{2\pi b}\ \Rightarrow\ \boxed{F_3=3.3\times10^{-5}\ \text{N, away from the wire }(+x)}$$

##### (c)
Side 2 carries current in the $+x$-direction ($d\vec\ell=dx\,\hat x$) from $x=a$ to $x=b$:
$$d\vec F=I_2\,dx\,\hat x\times\left(-\frac{\mu_0I_1}{2\pi x}\hat z\right)=+\frac{\mu_0I_1I_2}{2\pi}\frac{dx}{x}\,\hat y$$
$$F_2=\frac{\mu_0I_1I_2}{2\pi}\int_a^b\frac{dx}{x}\ \Rightarrow\ \boxed{F_2=\frac{\mu_0I_1I_2}{2\pi}\ln\frac{b}{a},\ \text{in the }+y\text{-direction}}$$
$$F_2=(2\times10^{-7})(20)(5.0)\ln3\ \Rightarrow\ \boxed{F_2=2.2\times10^{-5}\ \text{N, up the page}}$$
Side 4 has the same field values along it and opposite current: $\boxed{F_4=2.2\times10^{-5}\ \text{N, down the page}}$. Forces on 2 and 4 cancel.

##### (d)
$$F_{\text{net}}=F_1-F_3=1.0\times10^{-4}-3.3\times10^{-5}\ \Rightarrow\ \boxed{F_{\text{net}}=6.7\times10^{-5}\ \text{N, toward the wire}}$$
A closed loop has zero net force only in a **uniform** field. Here sides 1 and 3 carry equal and opposite currents but sit in different fields, $B\propto1/x$. The near side, parallel to $I_1$, is in the stronger field, so its attraction wins.

##### (e)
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

#### u12-wp-07 — Answer key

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

#### u12-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

##### Worked solution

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

##### Scoring guideline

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

##### Common mistakes (from Chief Reader commentary)
- Wrong distance $r$ in the Biot–Savart setup, for example using $R$ or $z$ alone instead of $\sqrt{R^2+z^2}$ (CR 2008 Q3, Biot–Savart for loops).
- Claiming the two loops' fields point in opposite directions at a point between them (CR 2008 Q3 noted this for a two-loop setup). Here both point in the $+z$-direction.
- Using Ampère's law where no symmetric Amperian loop exists (CR 2008 Q3).
- Setting magnetic force equal to centripetal force but not finishing the algebra (CR 2019 Set 2 Q3).

##### Typical errors
- Integrating the magnitude $dB$ around the loop without taking the axial component, giving $\mu_0IR/2(R^2+z^2)$; this falls off as $1/z^2$ far away instead of $1/z^3$, so it fails the $z\gg R$ check.
- Sketching $B$ dropping to zero at $z=0$, as if the loops' fields cancelled there.
- Using the field at the center of one loop ($\mu_0I/2R$) for $B_O$, or doubling it.

#### u12-wp-08 — Answer key

**Part A(i)** $d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\vec\ell\times\hat r}{r^2}$. Every element is $\perp\hat r$, distance $\sqrt{R^2+z^2}$; only the axial component survives, factor $R/\sqrt{R^2+z^2}$; $\oint d\ell=2\pi R$:
$\boxed{B_1=\dfrac{\mu_0IR^2}{2\,(R^2+z^2)^{3/2}}}$

**A(ii)** Loops at $z=\pm R/2$, currents in the same sense, so fields add on the axis (all along the same direction):
$B(z)=\dfrac{\mu_0IR^2}{2}\left[\left(R^2+(z-\tfrac R2)^2\right)^{-3/2}+\left(R^2+(z+\tfrac R2)^2\right)^{-3/2}\right]$
Key values in $\mu_0I/R$: $z=0$: $0.716$; $\pm R/2$: $0.677$; $\pm R$: $0.443$; $\pm2R$: $0.111$. Symmetric, maximum at $O$ and very flat there ($d^2B/dz^2=0$), falling smoothly, never zero.

> **[Figure]** Key sketch of B versus z ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-08_key_a2.png))

**Part B** $B_O=\left(\tfrac45\right)^{3/2}\mu_0I/R=\dfrac{8\sqrt5}{25}\dfrac{\mu_0I}{R}$. $v\perp B$: $evB=mv^2/r$:
$\boxed{r=\dfrac{mv}{eB_O}=\left(\dfrac54\right)^{3/2}\dfrac{mvR}{e\mu_0I}=\dfrac{5\sqrt5}{8}\dfrac{mvR}{e\mu_0I}\approx1.40\dfrac{mvR}{e\mu_0I}}$

##### Points (10 pt, own scheme)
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

#### u12-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

##### Worked solution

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

##### Scoring guideline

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

##### Common mistakes (from Chief Reader commentary)
- Not being able to find the enclosed current, or not evaluating the closed-loop integral (CR 2011 Q3, Ampère's law with a cylinder; CR 2019 Set 1 Q3).
- Treating the line integral as if it were a surface integral (CR 2019 Set 1 Q3).
- Drawing a curved field line some distance away instead of an arrow at the point (CR 2011 Q3).

##### Typical errors
- Using all of the slab's current as $I_{\text{enc}}$ for a point inside, which gives a constant field inside.
- Arrows at $P_1$ and $P_3$ pointing the same way, or pointing toward/away from the slab.
- A sketch that decreases like $1/y$ outside the slab (treating it like a wire).
- In D(ii), saying the field drops because $J$ is halved, ignoring that the thickness doubled.

#### u12-wp-09 — Answer key

**Part A** Current out of the page: field circulates counterclockwise about each filament. Above the slab it points left, below right.
$\boxed{P_1:\ \leftarrow\ (-x)}$, $\boxed{P_2:\ \leftarrow\ (-x)}$, $\boxed{P_3:\ \rightarrow\ (+x)}$. At $O$: $\boxed{B=0}$ (symmetry: contributions from above and below cancel).

**Part B** Ampère's law $\oint\vec B\cdot d\vec\ell=\mu_0I_{enc}$. Amperian loop: rectangle in the $xy$-plane, width $w$ along $x$, symmetric about $y=0$ with top and bottom sides at $\pm y$ (field antiparallel on the two sides, perpendicular to the short sides). $\oint=2Bw$; $I_{enc}=J(2y)w$:
$\boxed{B=\mu_0Jy}$

**Part C** Outside: $B=\mu_0Jd$ (all current enclosed). $B_x=-\mu_0Jy$ for $|y|<d$, $-\mu_0Jd$ for $y>d$, $+\mu_0Jd$ for $y<-d$. Odd, linear through origin, flat beyond $\pm d$, continuous.

> **[Figure]** Key sketch of Bx versus y ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-09_key_c.png))

**Part D(i)** $\boxed{\textbf{Less than}}$. Inside, $B=\mu_0J'y$ with $J'=J/2$ at the same $y=d/2$: half as large (new $B=\mu_0Jd/4$ vs $\mu_0Jd/2$); less current is enclosed by the same loop.
**D(ii)** $\boxed{\textbf{No change}}$. Outside a slab, a loop encloses all the current in width $w$, which is the same ($J\cdot2d=\tfrac J2\cdot4d$), so $B=\mu_0Jd$. (P$_1$ at $y=2d$ lies on the new slab's surface, where the interior formula gives the same $\mu_0Jd$.)

##### Points (12 pt, own scheme)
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

#### u12-wp-10 — Solution and scoring guideline

**Question 3: Experimental Design and Analysis (LAB) — 10 points**

##### Worked solution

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

##### Scoring guideline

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

##### Common mistakes (from Chief Reader commentary)
- Computing the slope from data points that are not on the best-fit line (CR 2011 Q3, where $\mu_0$ was found from a graph).
- Not connecting the given $B(r)$ relation to the line on the graph (CR 2011 Q3).
- Drawing a best-fit line that does not follow the trend of the data (CR 2019 Set 1 Q3); a nonzero intercept signals an extra field (Earth's) and does not change the slope.
- Units and prefixes: forgetting to convert $\mu$T to T and cm to m (CR 2011 recurring issues; 2011 Q2 "milli" errors).

##### Typical errors
- Graphing $B$ against $r$ and drawing a straight line through a curve.
- In Part A, varying the probe position instead of the current, or not keeping the probe at a fixed point.
- Using $B=\mu_0NI$ (total turns) instead of $B=\mu_0nI$.

#### u12-wp-10 — Answer key

**Part A(i)** Vary the current with the power supply; read $I$ on the ammeter; read the axial field $B$ at the centre of the solenoid with the sensor (probe on axis, mid-length). Take several (5 or more) currents, e.g. 0.5 to 3.0 A. Zero the sensor with current off.
**A(ii)** Repeat each current and average; reverse the current and average $|B|$ (cancels a steady background field such as Earth's); keep probe well away from the ends and on axis.

**Part B(i)** Vertical $B$, horizontal $I$.
**B(ii)** $B=\mu_0nI$, so $\boxed{n=\text{slope}/\mu_0}$ (line through the origin).

**Part C(i)** $B=\dfrac{\mu_0I}{2\pi r}$: $\boxed{\text{vertical }B,\ \text{horizontal }1/r}$.
**C(ii)–(iii)** Convert to $1/r$ (m$^{-1}$): 66.7, 50.0, 33.3, 25.0, 16.7, 12.5. Line passes close to the origin.

> **[Figure]** Key graph of B versus 1/r ([image](https://raw.githubusercontent.com/jonathanbardolf/ap-physics-c-em-review/main/Archive%20%28source%20files%29/03_worked_problems/unit-12/figures/u12-wp-10_key_c.png))

**Part D** Slope $\approx1.2\times10^{-6}$ T·m (least-squares $1.21\times10^{-6}$):
$\mu_0=\dfrac{2\pi\,\text{slope}}{I}$ $\Rightarrow$ $\boxed{\mu_0\approx\mathbf{1.27\times10^{-6}\ T\cdot m/A}}$ (individual points give 1.27 to 1.33; through-origin fit 1.28).

##### Points (10 pt, own scheme)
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
