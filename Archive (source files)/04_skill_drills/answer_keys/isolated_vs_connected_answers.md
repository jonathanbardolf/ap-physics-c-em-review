# Answers: Isolated vs. connected capacitors

Drill: [../isolated_vs_connected.md](../isolated_vs_connected.md) · Checked with SymPy.

First step every time: **What is fixed?**

**1.** Isolated, so $Q$ is fixed. $C\to C/2$.
$\boxed{Q\times1,\ \Delta V\times2,\ E\times1,\ U\times2}$
$E = \sigma/\varepsilon_0$ depends only on $Q/A$, so it does not change. Use $U = Q^2/2C$, since $Q$ is the fixed quantity.

**2.** Connected, so $\Delta V$ is fixed. $C\to C/2$.
$\boxed{Q\times\tfrac12,\ \Delta V\times1,\ E\times\tfrac12,\ U\times\tfrac12}$
$E = \Delta V/d$. Use $U = \tfrac12 C\Delta V^2$.

**3.** The switch is open, so the battery is *not* connected and $Q$ is fixed. $C\to3C$.
$\boxed{Q\times1,\ \Delta V\times\tfrac13,\ E\times\tfrac13,\ U\times\tfrac13}$. The voltmeter reads $9.0/3 = \boxed{3.0\ \text{V}}$.
Typical error: seeing the battery and holding $\Delta V$ at 9.0 V.

**4.** (a) Charge is shared, total $Q = (4.0)(12) = 48\ \mu$C. The two capacitors end at the same $\Delta V$:
$\Delta V = 48/(4.0+2.0) = \boxed{8.0\ \text{V}}$, $Q_4 = \boxed{32\ \mu\text{C}}$, $Q_2 = \boxed{16\ \mu\text{C}}$.
(b) Before: $\tfrac12(4.0)(12)^2 = 288\ \mu$J. After: $\tfrac12(6.0)(8.0)^2 = 192\ \mu$J. $\boxed{96\ \mu\text{J lost}}$ (one third), as heat and radiation in the wires.

**5.** $Q$ is fixed and $C\to10$ pF. $U = Q^2/2C$:
$U_i = \dfrac{(200\times10^{-12})^2}{2(20\times10^{-12})} = 1.0$ nJ, $U_f = 2.0$ nJ.
$W_{ext} = \Delta U = \boxed{+1.0\ \text{nJ}}$. The plates attract, so you must pull.

**6.** $\Delta V = 10$ V is fixed and $C\to10$ pF.
(a) $Q$: $200 \to 100$ pC, so $\boxed{\Delta Q = -100\ \text{pC}}$. $U$: $1.0\to0.5$ nJ, so $\boxed{\Delta U = -0.5\ \text{nJ}}$.
(b) Charge is pushed back *into* the battery: $W_{batt} = \Delta Q\,\mathcal{E} = -1.0$ nJ done by the battery, so $\boxed{+1.0\ \text{nJ}}$ is done **on** the battery (it gains energy).
(c) Energy balance: $W_{ext} + W_{batt} = \Delta U$, so $W_{ext} = -0.5 - (-1.0) = \boxed{+0.5\ \text{nJ}}$. It is positive: the plates still attract, so you still pull, even though $U$ goes down.

**7.** (a) $S$ is open, so $Q$ is fixed and $C\to2C$. The reading is $9.0/2 = \boxed{4.5\ \text{V}}$. $U = Q^2/2C$ **goes down** (halves). The attracting plates do positive work as they come together.
(b) Closing $S$ reconnects the battery, so the reading is $\boxed{9.0\ \text{V}}$. With $C$ now doubled, $Q = 2C\mathcal{E}$, which is $\boxed{\text{twice}}$ the original charge. The extra charge flows from the battery.
