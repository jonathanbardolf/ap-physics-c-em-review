# Answers: Lenz's law, motional emf and RL circuits

Drill: [../lenz_and_motional_emf.md](../lenz_and_motional_emf.md) · Checked with SymPy.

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

![Answer: emf -3 mV (CW) for 0-2 s, 0 for 2-4 s, +4 mV (CCW) for 4-6 s, -1 mV (CW) for 6-8 s](../figures/lenz_and_motional_emf_ans_p5.svg)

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
