# u11-wp-07 — Answer key

**(a)** $C_2,C_3$ series: $2.0\ \mu$F; parallel with $C_1$: $\boxed{C_{eq}=6.0\ \mu\text{F}}$

**(b)** (i) $t=0$: uncharged capacitors act as wires and short $R_2$: $\boxed{I_{R_1}=6.0\ \text{mA}}$, $\boxed{I_{R_2}=0}$.
(ii) Steady state, no capacitor current: $\boxed{I_{R_1}=12/6000=2.0\ \text{mA}}$.
(iii) $\Delta V_C=I R_2=8.0$ V. $\boxed{Q_1=32\ \mu\text{C}}$, $\boxed{Q_2=Q_3=16\ \mu\text{C}}$, $\boxed{\Delta V_2=5.3\ \text{V}}$, $\boxed{\Delta V_3=2.7\ \text{V}}$.

**(c)** Junction $I_1=I_2+dq/dt$; $I_2R_2=q/C_{eq}$; $\mathcal E=I_1R_1+q/C_{eq}$. Hence
$\mathcal E=R_1\dot q+q\,(R_1+R_2)/(R_2C_{eq})$, so
$$\boxed{q=\frac{R_2C_{eq}\mathcal E}{R_1+R_2}\left(1-e^{-t/\tau}\right),\quad \tau=\frac{R_1R_2}{R_1+R_2}C_{eq}=8.0\ \text{ms}}$$
Thevenin check: $V_{th}=8$ V, $R_{th}=R_1\parallel R_2=1.33$ kΩ, $\tau=R_{th}C_{eq}=8.0$ ms; $q_f=48\ \mu$C.

**(d)** (i) Battery branch open: $\boxed{\tau'=R_2C_{eq}=24\ \text{ms}}$.
(ii) $\boxed{U=\tfrac12C_{eq}(8.0)^2=1.9\times10^{-4}\ \text{J}}$ (192 μJ), all in $R_2$.
(iii) $I_{R_2}=(2.0\ \text{mA})e^{-t/24\text{ ms}}=1.0$ mA: $\boxed{t=\tau'\ln2=17\ \text{ms}}$.
