# u11-wp-01 — Solution

**Setup.** Charge cannot pile up at the joint in steady state, so the same current flows in both sections. What changes is how that current is spread over the cross-section: $J=I/A$, $v_d=J/(ne)$, $E=\rho J$, and each section is a uniform resistor $R=\rho L/A$.

Areas: $A_1=\pi(1.0\times10^{-3})^2=3.14\times10^{-6}\ \text{m}^2$, $A_2=\pi(0.50\times10^{-3})^2=7.85\times10^{-7}\ \text{m}^2=A_1/4$.

## (a)
**(i)** $\boxed{I_2=I_1=3.0\ \text{A}}$. Charge is conserved and in steady state none collects at $M$, so the charge per second leaving Section 1 must enter Section 2 (junction rule with one wire in, one wire out).

**(ii)**
$$J_1=\frac{I}{A_1}=\frac{3.0}{3.14\times10^{-6}}\ \Rightarrow\ \boxed{J_1=9.5\times10^{5}\ \text{A/m}^2},\qquad J_2=\frac{I}{A_2}\ \Rightarrow\ \boxed{J_2=3.8\times10^{6}\ \text{A/m}^2}$$
$\vec J$ points along the conventional current, from $P$ toward $Q$; the electrons (negative carriers) drift the other way, from $Q$ toward $P$.

## (b)
$$v_d=\frac{J}{ne}:\qquad v_{d1}=\frac{9.55\times10^5}{(8.5\times10^{28})(1.60\times10^{-19})}\ \Rightarrow\ \boxed{v_{d1}=7.0\times10^{-5}\ \text{m/s}},\qquad \boxed{v_{d2}=2.8\times10^{-4}\ \text{m/s}}$$
The thinner section has 4 times the drift speed (same carriers per second through 1/4 the area).

## (c)
**(i)** $E=\rho J$:
$$\boxed{E_1=(1.7\times10^{-8})(9.55\times10^5)=0.016\ \text{V/m}},\qquad \boxed{E_2=0.065\ \text{V/m}}$$
**(ii)** The field is uniform in each section, so $\Delta V=EL$ for each:
$$V_P-V_Q=E_1L+E_2L=(0.0162)(2.0)+(0.0649)(2.0)\ \Rightarrow\ \boxed{V_P-V_Q=0.16\ \text{V}}$$
(Equivalently $R_1=\rho L/A_1=0.011\ \Omega$, $R_2=0.043\ \Omega$, $\Delta V=I(R_1+R_2)$.) $P$ is at the higher potential, as it must be for current to flow from $P$ to $Q$.

**(iii)** $P=I^2R$: $\boxed{P_1=0.097\ \text{W},\ P_2=0.39\ \text{W}}$. Both sections are 2.0 m long, so **Section 2** produces 4 times as much thermal energy per meter: same current, 4 times the resistance per length.

**Units check.** $\text{A}/\text{m}^2\div(\text{m}^{-3}\cdot\text{C})=\text{(C/s)}\,\text{m}/\text{C}=\text{m/s}$ ✓; $\Omega\cdot\text{m}\cdot\text{A/m}^2=\text{V/m}$ ✓.
**Limiting case.** If both diameters were equal, $J$, $v_d$ and $E$ would be the same in both sections and $\Delta V$ would split evenly; here everything in Section 2 scales by $(d_1/d_2)^2=4$, as found. ✓

> **Points a reader would look for**
> - Same current in both sections, justified by charge conservation (not "current gets used up" or "current squeezes faster").
> - Correct areas from *diameters* (radius = half the diameter).
> - $\vec J$ along conventional current; electrons drift opposite.
> - $E=\rho J$ (or $\Delta V=IR$, $E=\Delta V/L$) for each section separately.
> - Power compared with $I^2R$ (same $I$), not $\Delta V^2/R$ with a wrong $\Delta V$.
