# Equation Sheet Notes (AP Physics C: E&M)

**Source:** the official reference information, CED Appendix V.1 (pp. 178-181), copy at `02_past_frqs/_local_pdfs/equation_sheet.pdf`. Transcribed from the rendered page images (the text layer mangles formulas). College Board material; this file is a student study aid.

**Read this first.** The sheet is a *reminder list*, not a toolbox. It has no derived results (no field of a sheet or line, no spherical-capacitor $C$, no RC solutions). Anything in Part B you must memorize or re-derive in under a minute.

The booklet also contains a full **Mechanics page** (p. 180) that you may use, e.g. $a_c=v^2/r$, $F_x=-dU/dx$, $T=2\pi/\omega=1/f$, $\vec\tau=\vec r\times\vec F$, $x=x_{\max}\cos(\omega t+\phi)$ (verified against sheet p. 4 by coordinator, 2026-12-12).

Conventions printed on the sheet: inertial frame; no friction/air resistance; ideal strings, springs, batteries, wires, meters; $V=0$ at infinity for an isolated point charge; current direction = direction positive charge would drift; resistors and bulbs are ohmic; **capacitors are air-filled ($\kappa=1.0$)** unless stated.

---

## Part A. What IS on the sheet

### A0. Constants and conversions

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

### A1. Unit 8: Electric Charges, Fields, and Gauss's Law

| Sheet equation | When to use / when NOT to use |
|---|---|
| $\left|\vec F_E\right|=\dfrac{1}{4\pi\varepsilon_0}\dfrac{\left|q_1q_2\right|}{r^2}=k\dfrac{\left|q_1q_2\right|}{r^2}$ | Use for two **point** charges (or uniform spheres, outside). Magnitude only; get direction from signs. NOT for extended objects unless you integrate. |
| $\vec E=\dfrac{\vec F_E}{q}$ | Definition of field; use to convert between force and field. $q$ is the test charge; it does not change $\vec E$. |
| $\vec E=\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\dfrac{dq}{r^2}\,\hat r$ | Continuous distributions (ring, arc, finite rod). $\hat r$ points from the source element to the field point, so it is a **vector** integral: use symmetry to cancel components. Do not integrate $dq/r^2$ as a scalar when components cancel. |
| $\Phi_E=\displaystyle\int\vec E\cdot d\vec A$ | Flux through any surface. Reduces to $EA\cos\theta$ only when $E$ is uniform over a flat surface. |
| $\displaystyle\oint\vec E\cdot d\vec A=\dfrac{q_{\text{enc}}}{\varepsilon_0}$ | Gauss's law; always true, but only *solves for $E$* with spherical, cylindrical, or planar symmetry. Surface must be **closed**. $q_{\text{enc}}$ is charge, not charge density. |
| $Q_{\text{total}}=\displaystyle\int\rho(r)\,dV$ | Find $q_{\text{enc}}$ for non-uniform volume charge. Use the right $dV$: $4\pi r^2dr$ (sphere), $2\pi r\ell\,dr$ (cylinder). |

(The sheet's $\rho$ is overloaded: charge density here, resistivity in Unit 11. Check context.)

### A2. Unit 9: Electric Potential

| Sheet equation | When to use / when NOT to use |
|---|---|
| $U_E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r}$ | Potential energy of **two** point charges, zero at infinity; **signed** (no absolute values). For several charges, sum over **pairs**. |
| $V=\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\dfrac{dq}{r}$ | Potential of a continuous distribution. A **scalar** integral (no direction headaches). Assumes $V=0$ at infinity, so NOT valid directly for infinite line charges (diverges). |
| $\Delta V=-\displaystyle\int_a^b\vec E\cdot d\vec r$ | Potential difference from a known $E(r)$; do it region by region. Sign: moving against $\vec E$ raises $V$. |
| $E_x=-\dfrac{dV}{dx}$ | Field from a known $V(x)$ (one component at a time). Slope of $V$, not value of $V$: $V=0$ does not mean $E=0$. |
| $\Delta U_E=q\,\Delta V$ | Energy change of a charge moved through $\Delta V$; combine with $\Delta K+\Delta U=0$. Keep the sign of $q$. |

### A3. Unit 10: Conductors and Capacitors

| Sheet equation | When to use / when NOT to use |
|---|---|
| $C=\dfrac{Q}{\Delta V}$ | Definition; always valid. $C$ depends on geometry (and dielectric) only, not on $Q$ or $\Delta V$. |
| $C=\dfrac{\kappa\varepsilon_0A}{d}$ | **Parallel plate** only (small $d$, edge effects ignored); $\kappa$ fills the whole gap. NOT for partial fills (treat as series/parallel pieces), spherical, or cylindrical. |
| $U_C=\dfrac12Q\,\Delta V$ | Energy stored. Sheet gives only this form; combine with $C=Q/\Delta V$ to get $\frac12C\Delta V^2$ and $\frac{Q^2}{2C}$ (see Part B). |
| $\kappa=\dfrac{\varepsilon}{\varepsilon_0}$ | Defines dielectric constant. $\kappa\ge1$. Inserting a dielectric multiplies $C$ by $\kappa$ at fixed geometry. |
| $C_{\text{eq,p}}=\sum_iC_i$ | Parallel capacitors (same $\Delta V$). Opposite of resistors. |
| $\dfrac{1}{C_{\text{eq,s}}}=\sum_i\dfrac{1}{C_i}$ | Series capacitors (same $Q$). Opposite of resistors. |

Conductor facts (E = 0 inside, equipotential, charge on surface) are **not** equations; they are reasoning tools tested in 10.1-10.2.

### A4. Unit 11: Electric Circuits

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

### A5. Unit 12: Magnetic Fields and Electromagnetism

| Sheet equation | When to use / when NOT to use |
|---|---|
| $\displaystyle\oint\vec B\cdot d\vec A=0$ | Gauss's law for magnetism: no magnetic monopoles; field lines form closed loops. Conceptual constraint, not a way to find $B$. |
| $\vec F_B=q\,(\vec v\times\vec B)$ | Force on a moving point charge. Always $\perp\vec v$, so does no work and cannot change speed. NOT for a charge at rest. Flip direction for negative $q$. |
| $d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,(d\vec\ell\times\hat r)}{r^2}$ | Biot-Savart: field from a current element. Use when symmetry is too low for Ampere's law (finite segment, loop axis, arc center). $\hat r$ from element to field point. |
| $\vec F_B=\displaystyle\int I\,(d\vec\ell\times\vec B)$ | Force on a current-carrying wire; for a straight wire in uniform $B$ gives $I\ell B\sin\theta$. |
| $\displaystyle\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$ | Ampere's law, for long straight wires, long solenoids, thick cylindrical conductors/slabs with symmetric $J$. NOT for a finite wire or a loop (no symmetry). $I_{\text{enc}}$ may require $\int\vec J\cdot d\vec A$. |
| $B_{\text{sol}}=\mu_0nI$ | **Ideal long solenoid, inside only**; $n$ = turns per unit length. NOT outside (about $0$) and not near the ends. |

Note: the sheet's $\mu_0$ here, and $\mu_{\text{core}}$ in $L_{\text{sol}}$, share the symbol $\mu$ (magnetic permeability).

### A6. Unit 13: Electromagnetic Induction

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

### A7. Math and geometry on the sheet (relevant to E&M)

- **Geometry:** rectangle $A=bh$; triangle $A=\tfrac12bh$; circle $A=\pi r^2$, $C=2\pi r$, $s=r\theta$; rectangular solid $V=\ell wh$; cylinder $V=\pi r^2\ell$, $S=2\pi r\ell+2\pi r^2$; sphere $V=\tfrac43\pi r^3$, $S=4\pi r^2$; right triangle $a^2+b^2=c^2$, $\sin\theta=a/c$, $\cos\theta=b/c$, $\tan\theta=a/b$.
  *Trap:* the cylinder surface area includes both end caps. A Gaussian cylinder's curved area is only $2\pi r\ell$.
- **Vectors:** $\vec A\cdot\vec B=AB\cos\theta$; $|\vec A\times\vec B|=AB\sin\theta$; $\vec r=A\hat i+B\hat j+C\hat k$; component addition of vectors.
- **Calculus:** $\frac{df}{dx}=\frac{df}{du}\frac{du}{dx}$; $\frac{d}{dx}x^n=nx^{n-1}$; $\frac{d}{dx}e^{ax}=ae^{ax}$; $\frac{d}{dx}\ln ax=\frac1x$; $\frac{d}{dx}\sin ax=a\cos ax$; $\frac{d}{dx}\cos ax=-a\sin ax$; $\int x^ndx=\frac{1}{n+1}x^{n+1}$ ($n\ne-1$); $\int e^{ax}dx=\frac1ae^{ax}$; $\int\frac{dx}{x+a}=\ln|x+a|$; $\int\cos ax\,dx=\frac1a\sin ax$; $\int\sin ax\,dx=-\frac1a\cos ax$.
  *Not on the sheet:* $\int\frac{dx}{(x^2+a^2)^{3/2}}$ and $\int\frac{x\,dx}{(x^2+a^2)^{3/2}}$ (finite rod, ring, disk), and $\int\frac{dx}{\sqrt{x^2+a^2}}$. Know the first two or the substitution $x=a\tan\theta$. Also no integration by parts and no $\int\ln$.
- **Identities:** $\log(a\cdot b^x)=\log a+x\log b$; $\sin^2\theta+\cos^2\theta=1$; $\sin2\theta=2\sin\theta\cos\theta$; $\frac{\sin\theta}{\cos\theta}=\tan\theta$.

---

## Part B. What is NOT on the sheet (memorize or derive)

Each item below was checked against the rendered pages 2-5 of the sheet and is absent. Derivations live in `01_units/unit-XX/derivations.md`.

### Unit 8
- Point-charge field magnitude $E=\dfrac{kq}{r^2}$ (sheet gives only $F/q$ and the integral; derive from Coulomb).
- Gauss's-law results: sphere $E=\dfrac{kQ_{\text{enc}}}{r^2}$; infinite line $E=\dfrac{\lambda}{2\pi\varepsilon_0r}$; infinite sheet (non-conducting) $E=\dfrac{\sigma}{2\varepsilon_0}$; surface of a conductor $E=\dfrac{\sigma}{\varepsilon_0}$.
- Ring on axis $E_x=\dfrac{kQx}{(x^2+R^2)^{3/2}}$; uniform-density definitions $\lambda,\sigma,\rho$ and $dq=\lambda\,dx=\sigma\,dA=\rho\,dV$.
- Electric-dipole torque/energy: absent from the sheet and **not in the CED** (only magnetic dipoles, in 12.1); out of scope.
- Net force from a field: $\vec F=q\vec E$ (follows from $\vec E=\vec F/q$).

### Unit 9
- Point-charge potential $V=\dfrac{kq}{r}$; potential of several charges by scalar sum.
- Uniform field: $\Delta V=-E\,\Delta x$, $E=\Delta V/d$.
- Energy conservation form $\Delta K+q\Delta V=0$.
- Potential inside/outside a uniformly charged sphere, line charge potential $V=-\dfrac{\lambda}{2\pi\varepsilon_0}\ln r$ + const (choose a reference other than infinity).

### Unit 10
- Other energy forms: $U_C=\tfrac12C\Delta V^2=\dfrac{Q^2}{2C}$.
- **Spherical capacitor** $C=4\pi\varepsilon_0\dfrac{ab}{b-a}$; **cylindrical (coaxial)** $C=\dfrac{2\pi\varepsilon_0\ell}{\ln(b/a)}$; isolated sphere $C=4\pi\varepsilon_0R$. (The CED says these three geometries are the only ones quantitatively assessed.)
- Electric energy density $u_E=\tfrac12\varepsilon_0E^2$ (or $\tfrac12\kappa\varepsilon_0E^2$ in a dielectric).
- Conductor rules: $E=0$ inside, whole conductor one potential, excess charge on the surface; charge sharing between connected conductors equalizes **potential** (not charge). Grounding sets $V=0$ by letting charge flow, not $Q=0$.
- Battery-connected vs isolated capacitor bookkeeping (what stays constant when $d$ or $\kappa$ changes): $\Delta V$ fixed vs $Q$ fixed.
- Force between plates comes from energy: $F_x=-dU/dx$, which **is** printed on the Mechanics page; apply it to $U=Q^2/2C(x)$.

### Unit 11
- $P=I^2R=\dfrac{(\Delta V)^2}{R}$ (from $P=I\Delta V$ and Ohm's law).
- **Kirchhoff's loop rule** $\sum\Delta V=0$ and **junction rule** $\sum I_{\text{in}}=\sum I_{\text{out}}$.
- Capacitor/resistor element voltages: $\Delta V_R=IR$, $\Delta V_C=q/C$.
- **RC charging** (through $R$ from emf $\mathcal E$): $q=C\mathcal E\left(1-e^{-t/\tau}\right)$, $I=\dfrac{\mathcal E}{R}e^{-t/\tau}$.
  **Discharging:** $q=Q_0e^{-t/\tau}$, $I=\dfrac{Q_0}{\tau}e^{-t/\tau}$ (magnitudes). Initial ($t=0$): uncharged capacitor acts as a wire; final ($t\to\infty$): capacitor acts as an open circuit.
- Ideal ammeter has zero resistance, ideal voltmeter infinite resistance (CED states this).
- Temperature dependence of resistivity is qualitative only.

### Unit 12
- Radius of circular motion $r=\dfrac{mv}{|q|B}$, period $T=\dfrac{2\pi m}{|q|B}$ (from $F_B=ma_c$). Velocity-selector balance $qE=qvB$. Hall voltage from $qE_H=qvB$ (the CED discusses the Hall effect qualitatively; no equation on the sheet).
- Combined force $\vec F=q\vec E+q\vec v\times\vec B$ (CED: the two forces act independently).
- Long straight wire $B=\dfrac{\mu_0I}{2\pi r}$ (Ampere). Force per length between parallel wires $\dfrac{F}{\ell}=\dfrac{\mu_0I_1I_2}{2\pi d}$.
- Field on the axis of a loop $B=\dfrac{\mu_0IR^2}{2(R^2+x^2)^{3/2}}$ (center: $\dfrac{\mu_0I}{2R}$); center of an arc subtending $\theta$: $\dfrac{\mu_0I\theta}{4\pi R}$; finite straight wire from Biot-Savart. These come from Biot-Savart and are explicitly the CED's named cases.
- Toroid $B=\dfrac{\mu_0NI}{2\pi r}$ (a legitimate Ampere application but not among the CED-named shapes; low priority); thick-wire field inside $B=\dfrac{\mu_0Ir}{2\pi R^2}$ (uniform $J$) and outside $\dfrac{\mu_0I}{2\pi r}$.
- Magnetic field of a single moving charge $\vec B=\dfrac{\mu_0}{4\pi}\dfrac{q\vec v\times\hat r}{r^2}$ (CED 12.2.A; not printed on the sheet; it follows from Biot-Savart with $I\,d\vec\ell\to q\vec v$).
- Right-hand rules (force, field of a wire, solenoid polarity).
- The Ampere-Maxwell term is NOT required quantitatively (CED boundary statement, 12.4): know only that a changing electric field generates a magnetic field. (The boundary that the speed of light need not be derived from Maxwell's equations is in Topic 13.2.)

### Unit 13
- **Motional emf** $\mathcal E=B\ell v$ for a rod moving $\perp$ to $\vec B$ (the sheet has no motional-emf formula; derive from $d\Phi_B/dt$ or $F=qvB$). Current $I=B\ell v/R$ and magnetic braking force $F=B^2\ell^2v/R$ follow.
- Flux through a coil rotating at $\omega$: $\Phi=BA\cos\omega t$, so $\mathcal E=BA\omega\sin\omega t$.
- Magnetic energy density $u_B=\dfrac{B^2}{2\mu_0}$.
- **LR solutions** (series L, R, emf $\mathcal E$): growth $I=\dfrac{\mathcal E}{R}\left(1-e^{-t/\tau}\right)$; decay $I=I_0e^{-t/\tau}$; $\tau=L/R$ is on the sheet but the exponentials are not. Initial: inductor acts as an open circuit (resists change); final: acts as a wire.
- **LC oscillations:** $q=Q_{\max}\cos(\omega t+\phi)$, $I=-Q_{\max}\omega\sin(\omega t+\phi)$; energy swap $\tfrac12LI^2+\dfrac{q^2}{2C}=\text{const}$; $\omega=1/\sqrt{LC}$ is on the sheet; $T=2\pi/\omega=1/f$ is on the Mechanics page, but $T=2\pi\sqrt{LC}$ is not. Loop-rule form: $L\dfrac{d^2q}{dt^2}+\dfrac{q}{C}=0$.
- Inductor of a given geometry: use $L=\dfrac{\Phi_{\text{total}}}{I}$ ($N\Phi_B/I$) to build $L$ for coaxial cable or toroid (derivation, not memorized).
- Mutual inductance: not on the sheet and **not in the CED** (13.4 is self-inductance only); out of scope.

---

## Part C. Quick traps tied to the sheet

1. $\rho$ means charge density in Unit 8 and resistivity in Unit 11. The emf symbol $\mathcal E$ and the permittivity $\varepsilon$ look alike by hand; keep them distinct, and do not confuse either with the field $E$.
2. Sheet capacitor formulas assume an air gap ($\kappa=1$) unless a dielectric is stated.
3. $B_{\text{sol}}=\mu_0nI$ uses turns **per length** $n$; $L_{\text{sol}}$ and $\mathcal E_{\text{sol}}$ use **total** turns $N$.
4. $\tau=R_{\text{eq}}C_{\text{eq}}$ and $\tau=L/R_{\text{eq}}$: bigger $RC$ is slower, and bigger $L$ (or smaller $R$) is slower. In LR, $R$ sits in the denominator.
5. Capacitor and resistor combination rules are mirror images; do not mix them.

*Verification status:* Part A is transcribed from the rendered sheet images and matches line for line. Part B formulas were checked symbolically.
