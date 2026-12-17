# Unit 13 derivations (exam-expected only)

Scope: CED 13.1–13.6. Self-inductance only (mutual inductance is not in the CED); deriving $c=1/\sqrt{\varepsilon_0\mu_0}$ is not expected. All results checked with SymPy. Signs: Faraday's minus sign gives direction only; magnitudes below are $|\mathcal E|$.

**What a reader rewards:** start from $\Phi_B=\int\vec B\cdot d\vec A$ and $\mathcal E=-d\Phi_B/dt$ (or the loop rule), not from Ohm's law alone. A derivation with no fundamental equation earns nothing (CR 2024 Set 1 & Set 2 Q3).

---
## u13-deriv-wire-loop-flux: flux near a long wire, and the emf when $I$ changes
![Long wire carrying I to the right; rectangular loop below it with side a parallel to the wire, from distance d to d+b; a strip of width dr at distance r; B into page](figures/u13-deriv-wire-loop_setup.svg)

1. $B=\dfrac{\mu_0I}{2\pi r}$ (Ampère), into the page below the wire. $B$ varies with $r$ but is constant along a strip parallel to the wire.
2. Strip: $dA=a\,dr$, so $d\Phi=\dfrac{\mu_0I}{2\pi r}\,a\,dr$.
3. $\Phi_B=\dfrac{\mu_0Ia}{2\pi}\displaystyle\int_d^{d+b}\frac{dr}{r}$
$$\boxed{\Phi_B=\frac{\mu_0Ia}{2\pi}\ln\frac{d+b}{d}}$$
4. If $I$ changes (geometry fixed): $\boxed{|\mathcal E|=\dfrac{\mu_0a}{2\pi}\ln\dfrac{d+b}{d}\,\left|\dfrac{dI}{dt}\right|}$, and $I_{\text{loop}}=|\mathcal E|/R$.
5. Lenz, $I$ increasing: flux into page grows → induced $\vec B$ out of page inside → **counterclockwise**. Its near side carries current opposite to the wire's, so the loop is pushed away (opposes the change) ✓.
- Units: $\mu_0Ia$ = (T·m/A)(A)(m) = T·m² = Wb ✓ (ln is dimensionless).
- Limit $b\ll d$: $\ln(1+b/d)\approx b/d$, so $\Phi\to\dfrac{\mu_0I}{2\pi d}\,ab$ = (field at $d$) × area ✓.

## u13-deriv-rotating-coil: coil spinning in uniform $B$
$N$ turns, area $A$, angle between normal and $\vec B$ is $\theta=\omega t$.
$$\Phi=NBA\cos\omega t\ \Rightarrow\ \mathcal E=-\frac{d\Phi}{dt}=NBA\omega\sin\omega t,\qquad\boxed{I_{\max}=\frac{NBA\omega}{R}}$$
- $\mathcal E=0$ when $\Phi$ is extreme ($t=0,T/2$); $|\mathcal E|$ max when the coil is edge-on ($T/4,3T/4$). Doubling $\omega$ doubles the amplitude **and** the frequency (CR 2021 Q3, 2025 Q2).
- Units: T·m²·s⁻¹ = V ✓. Limit $\omega\to0$: $\mathcal E\to0$ ✓.

## u13-deriv-energy-dissipated: energy, not power, when the emf changes
Loop of area $A$, resistance $R$, field $\perp$ to it: $B=B_0e^{-t/\tau}$.
1. $\Phi=AB_0e^{-t/\tau}$, $|\mathcal E|=\dfrac{AB_0}{\tau}e^{-t/\tau}$.
2. $P=\mathcal E^2/R$ changes with time, so $E=\int P\,dt$, **not** $Pt$:
$$E=\int_0^\infty\frac{A^2B_0^2}{R\tau^2}e^{-2t/\tau}dt\quad\Rightarrow\quad\boxed{E=\frac{A^2B_0^2}{2R\tau}}$$
- Units: (m⁴T²)/(Ω·s) = V²·s/Ω = J ✓. Limit $\tau\to\infty$ (field barely changes): $E\to0$ ✓.

---
## u13-deriv-motional-emf: rod on rails, $\mathcal E=BLv$, current, force
![Rod of length L slides right at v on rails closed by R, uniform B into page; induced current up the rod; magnetic force on the rod to the left](figures/u13-deriv-rails_setup.svg)

1. Area in the field $=Lx$, so $\Phi=BLx$. $\dfrac{d\Phi}{dt}=BL\dfrac{dx}{dt}$ ⇒ $\boxed{\mathcal E=BLv}$.
   (Same result from forces: charges in the rod feel $qvB$; equilibrium $qE=qvB$ ⇒ $\Delta V=EL=BLv$.)
2. $I=\dfrac{BLv}{R}$. Lenz: flux into page grows → counterclockwise → current **up** the rod.
3. $\vec F=I\vec L\times\vec B$: up × into = **left**, opposing $\vec v$. $\boxed{F=ILB=\dfrac{B^2L^2v}{R}}$.
- Units: T·m·(m/s) = V ✓. Energy: $Fv=\dfrac{B^2L^2v^2}{R}=I^2R$ ✓.

## u13-deriv-rod-terminal: $v(t)$ from Newton's second law
Let $\tau_m=\dfrac{mR}{B^2L^2}$ (units kg·Ω/(T²·m²) = s ✓).
- **Coasting from $v_0$ (no other force):** $m\dfrac{dv}{dt}=-\dfrac{B^2L^2}{R}v$ ⇒ $\displaystyle\int_{v_0}^v\frac{dv'}{v'}=-\int_0^t\frac{dt'}{\tau_m}$ ⇒ $\boxed{v=v_0e^{-t/\tau_m}}$. Total distance $\int_0^\infty v\,dt=v_0\tau_m=\dfrac{mv_0R}{B^2L^2}$; all of $\tfrac12mv_0^2$ ends up as heat ✓.
- **Constant pull $F_0$ from rest** (or a rod falling on vertical rails: $F_0=mg$): $m\dfrac{dv}{dt}=F_0-\dfrac{B^2L^2}{R}v$.
  Terminal ($dv/dt=0$): $\boxed{v_T=\dfrac{F_0R}{B^2L^2}}$ (falling: $\dfrac{mgR}{B^2L^2}$). Separate variables: $\boxed{v=v_T\left(1-e^{-t/\tau_m}\right)}$.
- Limits: $t=0$ gives $a=F_0/m$ (no current yet) ✓; $B\to0$: $v_T\to\infty$ (no braking) ✓. At $v_T$, $F_0v_T=I^2R$ ✓.

---
## u13-deriv-solenoid-L: inductance and stored energy
Solenoid: $N$ turns, length $\ell$, area $A$, $n=N/\ell$.
1. $B=\mu_0nI$ inside (Ampère), uniform over $A$; flux through one turn $\Phi_1=BA=\dfrac{\mu_0NIA}{\ell}$.
2. $L=\dfrac{N\Phi_1}{I}$ ⇒ $\boxed{L=\dfrac{\mu_0N^2A}{\ell}}$ ($\mu_{\text{core}}$ replaces $\mu_0$ with a core). $L\propto N^2$: more turns → more flux **and** more turns linking it.
3. Energy: power into the inductor $P=I\Delta V_L=LI\dfrac{dI}{dt}$, so $U=\displaystyle\int_0^{I}LI'\,dI'$ ⇒ $\boxed{U_L=\tfrac12LI^2}$.
- Units: H = Wb/A = V·s/A; $\tfrac12LI^2$ → V·s·A = J ✓.
- Check: $\tfrac12LI^2=\dfrac{B^2}{2\mu_0}(A\ell)$, energy density × volume ✓.

## u13-deriv-lr-growth-decay: LR circuit from the loop rule
**Growth** (series $\mathcal E$, $R$, $L$; $I(0)=0$):
1. Loop rule: $\mathcal E-IR-L\dfrac{dI}{dt}=0$ ⇒ $\dfrac{dI}{\mathcal E/R-I}=\dfrac{R}{L}dt$.
2. $\displaystyle\int_0^I\frac{dI'}{\mathcal E/R-I'}=\int_0^t\frac{dt'}{\tau}$ ⇒ $-\ln\left(1-\frac{IR}{\mathcal E}\right)=\frac t\tau$
$$\boxed{I=\frac{\mathcal E}{R}\left(1-e^{-t/\tau}\right),\quad\tau=\frac LR},\qquad \Delta V_L=L\frac{dI}{dt}=\mathcal Ee^{-t/\tau}$$
**Decay** (battery removed, $I(0)=I_0$): $IR+L\dfrac{dI}{dt}=0$ ⇒ $\boxed{I=I_0e^{-t/\tau}}$.
- Units: H/Ω = (V·s/A)/(V/A) = s ✓.
- Limits: $t=0$: $I=0$, $\Delta V_L=\mathcal E$ (open circuit) ✓; $t\to\infty$: $I=\mathcal E/R$, $\Delta V_L=0$ (wire) ✓. Initial slope $\mathcal E/L$ would reach $\mathcal E/R$ at exactly $t=\tau$ ✓. Decay heat $\int I^2R\,dt=\tfrac12LI_0^2$ ✓.
- Exam form (CR 2024 Set 2 Q2): "derive the differential equation" means write the loop rule and solve for $dI/dt$, e.g. $\dfrac{dI}{dt}=\dfrac{\mathcal E-IR_{\text{eq}}}{L}$, then **stop**.

## u13-deriv-lc-oscillation: LC circuit
Capacitor charged to $Q_0$, connected to $L$ at $t=0$; $I=dq/dt$.
1. Loop rule: $\dfrac qC+L\dfrac{dI}{dt}=0$ ⇒ $\boxed{\dfrac{d^2q}{dt^2}=-\dfrac{1}{LC}q}$, the SHM equation ($\ddot x=-\omega^2x$).
2. So $\omega=\dfrac1{\sqrt{LC}}$, $q=Q_0\cos\omega t$, $I=-\omega Q_0\sin\omega t$.
3. Energy: $\dfrac{q^2}{2C}+\tfrac12LI^2=\dfrac{Q_0^2}{2C}$ (constant) ⇒ $\boxed{I_{\max}=\dfrac{Q_0}{\sqrt{LC}}}$.
- Units: $\sqrt{\text{H·F}}=\sqrt{(\text{V·s/A})(\text{A·s/V})}$ = s ✓.
- Check: $q=0$ ↔ $|I|$ max and all energy in $L$; $L\to0$ gives $\omega\to\infty$ (instant discharge) ✓.
