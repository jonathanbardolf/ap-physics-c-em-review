# u11-wp-04 — Solution

**Setup.** A real battery = ideal emf in series with $r$. With an ideal ammeter, the voltmeter across $R$ reads the terminal voltage $\Delta V_T=\mathcal E-Ir$, and $I=\Delta V/R$.

## (a)
Currents: $I_1=8.0/4.0=2.0$ A, $I_2=6.0/1.5=4.0$ A.
$$\mathcal E-2.0r=8.0,\qquad \mathcal E-4.0r=6.0\ \Rightarrow\ \boxed{r=1.0\ \Omega,\quad \mathcal E=10\ \text{V}}$$
More current means a larger drop across $r$ and a lower terminal voltage, as the data show.

## (b)
$I=2.0$ A: $\boxed{P_R=I^2R=16\ \text{W}}$, $\boxed{P_r=I^2r=4.0\ \text{W}}$, battery output $I\mathcal E=20$ W, $\boxed{\text{fraction}=16/20=80\%}$.

## (c)
$$I=\frac{\mathcal E}{R+r}\quad\Rightarrow\quad \boxed{P_R=I^2R=\frac{\mathcal E^2R}{(R+r)^2}}$$
$$\frac{dP_R}{dR}=\mathcal E^2\,\frac{(R+r)^2-2R(R+r)}{(R+r)^4}=\mathcal E^2\frac{r-R}{(R+r)^3}=0\ \Rightarrow\ \boxed{R=r=1.0\ \Omega}$$
$$\boxed{P_{max}=\frac{\mathcal E^2}{4r}=\frac{(10)^2}{4(1.0)}=25\ \text{W}}$$
(At maximum power only half the battery's output reaches the load: maximum power is not maximum efficiency.)

## (d)
The ammeter adds $0.20\ \Omega$ in series:
$$\boxed{I=\frac{10}{4.0+1.0+0.20}=1.92\ \text{A}},\qquad \boxed{\Delta V_R=(1.92)(4.0)=7.7\ \text{V}}$$
A real ammeter has resistance, so inserting it increases the total resistance of the loop and lowers the very current it is supposed to measure (2.0 A → 1.92 A, a 4% error). An ideal ammeter has zero resistance and changes nothing.

**Units check.** $\text{V}^2/\Omega=\text{W}$ ✓.
**Limiting cases.** $R\to0$: short circuit, $P_R\to0$ (all power in $r$). $R\to\infty$: $I\to0$, $P_R\to0$ and the voltmeter reads $\mathcal E$. A maximum in between is required ✓. Ammeter resistance $\to0$ recovers 2.0 A ✓.

> **Points a reader would look for**
> - $\Delta V_T=\mathcal E-Ir$ written for both trials; two equations, two unknowns.
> - Same current through $r$ and $R$ (series).
> - Derivative of $P_R(R)$ set to zero (or a clear argument), giving $R=r$.
> - Nonideal meter explained through its effect on total resistance.
