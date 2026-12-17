# Unit 13: Electromagnetic Induction (concepts)

Quick reference. Full derivations: `derivations.md`. Traps: `common_mistakes.md`.

## 13.1 Magnetic Flux
**Focus question:** How much magnetic field "threads" a loop?
- Uniform $\vec B$, flat area: $\Phi_B=\vec B\cdot\vec A=BA\cos\theta$, with $\theta$ measured from the area **normal**. Units: T·m² = Wb.
- Non-uniform $\vec B$: $\Phi_B=\int\vec B\cdot d\vec A$. Pick strips on which $B$ is constant (near a long wire: $dA=a\,dr$).
- Only the part of the loop that is actually **in** the field counts. The sign of $\Phi_B$ comes from the dot product.

**Example A: $B=0.40$ T, square loop of side $0.20$ m, normal at $60^\circ$ to $\vec B$.**
$$\Phi_B=BA\cos\theta=(0.40)(0.040)\cos60^\circ\quad\Rightarrow\quad\boxed{\Phi_B=8.0\times10^{-3}\ \text{Wb}}$$
**Example B: Rectangle (side $a$ parallel to a long wire, from $r=d$ to $r=d+b$).** $B=\mu_0I/2\pi r$ varies across the loop, so integrate strips (see `derivations.md`):
$$\boxed{\Phi_B=\dfrac{\mu_0Ia}{2\pi}\ln\dfrac{d+b}{d}}\qquad(\text{not }B\times\text{area})$$

## 13.2 Electromagnetic Induction
**Focus question:** What makes an emf appear in a loop, and which way does the current go?
- Faraday: $\mathcal E=-\dfrac{d\Phi_B}{dt}$; for $N$ turns $|\mathcal E|=N\left|\dfrac{d\Phi_B}{dt}\right|$. Only a **change** in flux matters: change $B$, change the area in the field, or change the angle.
- Fixed area: $|\mathcal E|=A\,|dB_\perp/dt|$. Fixed field: $|\mathcal E|=B\,|dA_\perp/dt|$.
- Lenz (the minus sign): the induced current makes a field that **opposes the change in flux**, not the flux. Recipe: (1) direction of $\vec B$ through the loop, (2) is $\Phi$ growing or shrinking, (3) induced $\vec B$ opposite to the change, (4) right-hand rule → current direction. Write all four on the exam.
- Why: a changing $\vec B$ creates a curly (non-conservative) $\vec E$, $\oint\vec E\cdot d\vec\ell=-d\Phi_B/dt$ (Maxwell's third equation). Charges in the wire are pushed around by it.
- Maxwell's four equations together predict EM waves moving at $c=1/\sqrt{\varepsilon_0\mu_0}$. Know the statement only; deriving it is **not** expected (CED boundary).

**Example A: 200-turn coil, area $0.010$ m², $B_\perp$ (into page) rising at $0.50$ T/s, $R=4.0\ \Omega$.** Flux into the page grows, so the induced field points out of the page inside the loop → counterclockwise current.
$$|\mathcal E|=NA\frac{dB}{dt}=(200)(0.010)(0.50)=1.0\text{ V},\qquad\boxed{I=\dfrac{\mathcal E}{R}=0.25\text{ A, counterclockwise}}$$
**Example B: Coil ($N$, $A$) spinning at $\omega$ in uniform $B$.** $\Phi=NBA\cos\omega t$, so $\boxed{\mathcal E=NBA\omega\sin\omega t}$. The emf is **zero when flux is maximum** and largest when the loop is edge-on, where flux changes fastest.

## 13.3 Induced Currents and Magnetic Forces
**Focus question:** What force does the field put on the current it induced?
- The induced current $I$ feels $\vec F=\int I\,d\vec\ell\times\vec B$, only on segments **inside** the field.
- Lenz guarantees this force opposes the motion that caused it (magnetic braking). It can also produce a torque on a loop.
- Rod of length $L$ on rails, speed $v$, perpendicular to $B$: $\mathcal E=BLv$, $I=BLv/R$, $F=ILB=B^2L^2v/R$.
- $F\propto v$, so Newton's second law gives an exponential approach: a pushed (or falling) rod reaches a **terminal speed** where the applied force equals $B^2L^2v/R$; a coasting rod slows exponentially.
- Energy: the work done against the magnetic force becomes heat in $R$ ($Fv=I^2R$).

![Rod of length L slides right at v on rails joined by R, B into page; induced current flows up the rod and the magnetic force on the rod points left](figures/u13-deriv-rails_setup.svg)

**Example A: $B=0.50$ T, $L=0.40$ m, $v=3.0$ m/s, $R=2.0\ \Omega$ (B into page, rod moving right as drawn).** Flux into the page grows, so the current is counterclockwise (up the rod); $\vec F=I\vec L\times\vec B$ points left.
$$\mathcal E=BLv=0.60\text{ V},\quad I=0.30\text{ A},\quad\boxed{F=ILB=0.060\text{ N, opposite }\vec v}$$
Check: power to keep it moving $Fv=0.18$ W $=I^2R$ ✓.

## 13.4 Inductance
**Focus question:** Why does a coil fight changes in its own current?
- A coil's own current makes flux through its own turns. Change the current and the flux changes, so Faraday gives a self-induced emf $\mathcal E=-L\,dI/dt$ that opposes the change.
- $L=N\Phi_B/I$ depends only on geometry and core. Long solenoid: $L=\dfrac{\mu_{\text{core}}N^2A}{\ell}$. Connecting wires in circuit problems: treat as ideal, $L\approx0$.
- Energy stored in the field: $U_L=\tfrac12LI^2$ (energy density $B^2/2\mu_0$). The inductor's current cannot jump; its voltage can.
- Unit: henry, $1$ H $=1$ V·s/A. (Mutual inductance is **not** in the CED.)

**Example A: Air-core solenoid, $N=500$, $\ell=0.25$ m, $A=4.0\times10^{-4}$ m², $I=2.0$ A.**
$$L=\frac{\mu_0N^2A}{\ell}=5.0\times10^{-4}\text{ H},\qquad\boxed{U_L=\tfrac12LI^2=1.0\times10^{-3}\text{ J}}$$

## 13.5 Circuits with Resistors and Inductors (LR Circuits)
**Focus question:** How does current build up and die away through an inductor?
- Loop rule: $\mathcal E=IR+L\,dI/dt$. Time constant $\tau=L/R_{\text{eq}}$ ($R_{\text{eq}}$ = resistance the inductor "sees").
- **Just after a switch changes:** inductor current = its value just before (0 if it was off). Unenergized inductor acts as an **open circuit**; $|\Delta V_L|$ equals the applied voltage on its branch.
- **Long after ($t\gg\tau$):** $dI/dt=0$, so the inductor is a **plain wire**.
- Growth: $I=\dfrac{\mathcal E}{R}(1-e^{-t/\tau})$ (63% at $t=\tau$). Decay: $I=I_0e^{-t/\tau}$ (37% at $t=\tau$). $\tau$ = time to finish if the initial rate kept going.
- The resistor turns the inductor's stored $\tfrac12LI^2$ into heat during decay.

![(a) series LR circuit: battery, switch, R and L; (b) LC circuit: capacitor with charge Q0, switch and L](figures/u13-notes_LR-LC_circuits.svg)

**Example A: Series $\mathcal E=12$ V, $R=4.0\ \Omega$, $L=2.0$ H; close S at $t=0$.** At $t=0$: $I=0$, $\Delta V_L=12$ V. Long after: inductor is a wire.
$$I_{\max}=\frac{\mathcal E}{R}=3.0\text{ A},\quad\tau=\frac LR=0.50\text{ s},\quad\boxed{U_{L,\max}=\tfrac12LI_{\max}^2=9.0\text{ J}}$$

## 13.6 Circuits with Capacitors and Inductors (LC Circuits)
**Focus question:** What happens when a charged capacitor discharges through an inductor?
- No resistor, so no loss: energy sloshes between $\dfrac{q^2}{2C}$ and $\tfrac12LI^2$; total stays constant.
- Loop rule: $L\dfrac{d^2q}{dt^2}=-\dfrac qC$, simple harmonic, so $q=Q_0\cos\omega t$ with $\omega=\dfrac1{\sqrt{LC}}$, $T=2\pi\sqrt{LC}$.
- $I_{\max}$ (from energy): $\tfrac12LI_{\max}^2=\dfrac{Q_0^2}{2C}\Rightarrow I_{\max}=\dfrac{Q_0}{\sqrt{LC}}=\omega Q_0$. Current is max when $q=0$, and zero when $|q|$ is max.
- Analogy: $q\leftrightarrow x$, $L\leftrightarrow m$, $1/C\leftrightarrow k$ (mass on a spring).

**Example A: $C=10\ \mu$F charged to $20$ V, then connected across $L=40$ mH.**
$$U=\tfrac12CV^2=2.0\times10^{-3}\text{ J}=\tfrac12LI_{\max}^2\ \Rightarrow\ \boxed{I_{\max}=0.32\text{ A}},\ \text{first reached at }t=\tfrac T4=\tfrac\pi2\sqrt{LC}=9.9\times10^{-4}\text{ s}$$

![LR growth: current rises to 63% at one tau while inductor voltage falls; LR decay: current falls to 37% at one tau; LC: charge and current are sinusoids a quarter period apart, with capacitor and inductor energy trading off](figures/u13-notes_LR-LC-graphs.svg)
