# Answers: Kirchhoff's rules and RC circuits

Drill: [../kirchhoff_and_rc.md](../kirchhoff_and_rc.md) · Checked with SymPy.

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
