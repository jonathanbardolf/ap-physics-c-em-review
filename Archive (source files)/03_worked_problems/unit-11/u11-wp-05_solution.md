# u11-wp-05 — Solution

**Setup.** Take clockwise current $I=dq/dt>0$ while the capacitor charges. Going around the loop: gain $\mathcal E$ across the battery, drop $IR$ across the resistor, drop $q/C$ across the capacitor. $\tau=RC=(20\times10^3)(50\times10^{-6})=1.0$ s.

## (a)
At $t=0$, $q=0$, so the capacitor has no potential difference and acts like a wire: $\boxed{I_0=\mathcal E/R=9.0/20\,000=4.5\times10^{-4}\ \text{A}=0.45\ \text{mA}}$.
After a long time $I\to0$, so the capacitor has the full emf: $\boxed{Q_f=C\mathcal E=450\ \mu\text{C}}$.

## (b)
$$\mathcal E-R\frac{dq}{dt}-\frac{q}{C}=0\quad\Rightarrow\quad \frac{dq}{C\mathcal E-q}=\frac{dt}{RC}$$
$$\int_0^{q}\frac{dq'}{C\mathcal E-q'}=\int_0^{t}\frac{dt'}{RC}\ \Rightarrow\ -\ln\frac{C\mathcal E-q}{C\mathcal E}=\frac{t}{RC}\ \Rightarrow\ \boxed{q(t)=C\mathcal E\left(1-e^{-t/RC}\right)}$$
Then $I=dq/dt=(\mathcal E/R)e^{-t/RC}$, consistent with (a).

## (c)
$\Delta V_C=q/C=\mathcal E(1-e^{-t/\tau})=6.0$ V $\Rightarrow e^{-t/\tau}=1/3$:
$$\boxed{t=\tau\ln3=1.1\ \text{s}}$$

## (d)
(i) The battery moves charge $Q_f$ through potential difference $\mathcal E$: $\boxed{W=Q_f\mathcal E=C\mathcal E^2=4.05\times10^{-3}\ \text{J}}$.
(ii) $\boxed{U=\tfrac12C\mathcal E^2=2.0\times10^{-3}\ \text{J}}$.
(iii) Energy conservation: $\boxed{E_R=W-U=\tfrac12C\mathcal E^2=2.0\times10^{-3}\ \text{J}}$. (Check by integration: $\int_0^\infty I^2R\,dt=\tfrac12C\mathcal E^2$ ✓.) Half the battery's work is always lost in the resistor, whatever $R$ is.

## (e)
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
