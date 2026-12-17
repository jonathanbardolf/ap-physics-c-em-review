# u11-wp-07 — Charging a capacitor network that is shunted by a resistor

Tier 3 · CED 11.5, 11.6, 11.7, 11.8 · rc-circuit, kirchhoff, differential-equation, capacitor-energy, limiting-case-check · ~30 min

In the circuit shown, the battery is ideal, all capacitors are initially uncharged, and switch S is open.

![Battery 12 V, switch S and R1 = 2.0 kilo-ohm in series along the top wire; then three parallel branches between the top and bottom wires: R2 = 4.0 kilo-ohm, C1 = 4.0 microfarad, and C2 = 3.0 microfarad in series with C3 = 6.0 microfarad](figures/u11-wp-07_setup.svg)

**(a)** Calculate the equivalent capacitance $C_{eq}$ of the three capacitors.

**(b)** Switch S is closed at $t=0$. Calculate
  (i) the current in $R_1$ and the current in $R_2$ immediately after S is closed;
  (ii) the current in $R_1$ a long time after S is closed;
  (iii) the charge on each of the three capacitors, and the potential difference across $C_2$ and across $C_3$, a long time after S is closed.

**(c)** Let $q(t)$ be the total charge on the capacitor network ($C_{eq}$) after S is closed. Use Kirchhoff's rules to derive a differential equation for $q(t)$, solve it, and show that the network charges with time constant $\tau=\dfrac{R_1R_2}{R_1+R_2}C_{eq}$. Calculate $\tau$.

**(d)** After a long time, S is opened again at a new $t=0$.
  (i) Calculate the time constant of the discharge.
  (ii) Calculate the total energy dissipated in $R_2$ after S is opened.
  (iii) Calculate the time after S is opened at which the current in $R_2$ has fallen to $1.0$ mA.
