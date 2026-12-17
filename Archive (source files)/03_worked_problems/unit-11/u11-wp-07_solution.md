# u11-wp-07 — Solution

**Setup.** $R_2$ and the capacitor network sit between the same two nodes, so they always have the same potential difference $\Delta V_C$. Rules: an uncharged capacitor acts as a wire at $t=0$; a capacitor in steady state carries no current.

## (a)
$C_2$ and $C_3$ in series: $\left(\frac13+\frac16\right)^{-1}=2.0\ \mu$F. In parallel with $C_1$:
$$\boxed{C_{eq}=4.0+2.0=6.0\ \mu\text{F}}$$

## (b)
**(i)** At $t=0$ the uncharged capacitors have $\Delta V=0$ and act as wires, which short out $R_2$:
$$\boxed{I_{R_1}=\frac{\mathcal E}{R_1}=\frac{12}{2000}=6.0\ \text{mA}},\qquad \boxed{I_{R_2}=0}$$
**(ii)** In steady state no current enters the capacitors, so $R_1$ and $R_2$ are in series: $\boxed{I_{R_1}=\dfrac{12}{6000}=2.0\ \text{mA}}$.
**(iii)** $\Delta V_C=I R_2=(2.0\ \text{mA})(4.0\ \text{kΩ})=8.0$ V.
$$\boxed{Q_1=C_1(8.0)=32\ \mu\text{C}},\qquad \boxed{Q_2=Q_3=(2.0\ \mu\text{F})(8.0)=16\ \mu\text{C}}$$
(series capacitors carry equal charge), $\boxed{\Delta V_2=16/3.0=5.3\ \text{V},\ \ \Delta V_3=16/6.0=2.7\ \text{V}}$ (sum 8.0 V ✓; the *smaller* series capacitor takes the larger share).

## (c)
Let $I_1$ be the current in $R_1$, $I_2$ in $R_2$, and $dq/dt$ into the network.
- Junction: $I_1=I_2+\dfrac{dq}{dt}$.
- Loop through $R_2$ and the network: $I_2R_2=\dfrac{q}{C_{eq}}$.
- Outer loop through battery, $R_1$, network: $\mathcal E-I_1R_1-\dfrac{q}{C_{eq}}=0$.

Eliminating $I_1$ and $I_2$:
$$\mathcal E=R_1\frac{dq}{dt}+q\,\frac{R_1+R_2}{R_2C_{eq}}\quad\Longrightarrow\quad \frac{dq}{dt}=\frac{1}{\tau}\left(q_f-q\right),\ \ \tau=\frac{R_1R_2}{R_1+R_2}C_{eq},\ \ q_f=\frac{R_2}{R_1+R_2}C_{eq}\mathcal E$$
Separating and integrating from $q=0$ at $t=0$:
$$\boxed{q(t)=\frac{R_2C_{eq}\mathcal E}{R_1+R_2}\left(1-e^{-t/\tau}\right)},\qquad \boxed{\tau=\frac{(2.0\ \text{kΩ})(4.0\ \text{kΩ})}{6.0\ \text{kΩ}}(6.0\ \mu\text{F})=8.0\ \text{ms}}$$
$q_f=48\ \mu$C $=32+16$ ✓. Interpretation: seen from the capacitor, the battery and the two resistors look like a source of $\frac{R_2}{R_1+R_2}\mathcal E$ behind $R_1\parallel R_2$.

## (d)
**(i)** With S open, the battery and $R_1$ are out of the loop; the network discharges through $R_2$ only:
$\boxed{\tau'=R_2C_{eq}=(4.0\ \text{kΩ})(6.0\ \mu\text{F})=24\ \text{ms}}$ — three times longer than the charging time constant.

**(ii)** All the stored energy ends up in $R_2$:
$$\boxed{E=\tfrac12C_{eq}(\Delta V_C)^2=\tfrac12(6.0\times10^{-6})(8.0)^2=1.9\times10^{-4}\ \text{J}}$$

**(iii)** $I_{R_2}=\frac{8.0\ \text{V}}{4.0\ \text{kΩ}}e^{-t/\tau'}=(2.0\ \text{mA})e^{-t/\tau'}$. (Note $R_2$'s current does *not* jump when S opens: it depends only on $\Delta V_C$, which is continuous.)
$$e^{-t/\tau'}=\tfrac12\ \Rightarrow\ \boxed{t=\tau'\ln2=17\ \text{ms}}$$

**Units check.** $\text{kΩ}\cdot\mu\text{F}=10^{3}\cdot10^{-6}\ \text{s}=\text{ms}$ ✓; F·V² = J ✓.
**Limiting cases.** $R_2\to\infty$ (no shunt): $\tau\to R_1C_{eq}$ and $q_f\to C_{eq}\mathcal E$, the plain series RC ✓. $R_2\to0$: $q_f\to0$, the capacitor is shorted ✓.

> **Points a reader would look for**
> - Series capacitors: equal charge, voltages inversely proportional to $C$.
> - $t=0$ (capacitor as wire, $R_2$ shorted) and $t\to\infty$ (no capacitor current) pictures stated explicitly.
> - Junction rule *and* loop rule used in the derivation; DE written before solving (the CR repeatedly penalizes writing only the memorized solution).
> - Different time constants for charging (with $R_1\parallel R_2$) and discharging ($R_2$ only), with reasons.
> - Energy dissipated taken from the change in stored energy, not by integrating $I^2R$.
