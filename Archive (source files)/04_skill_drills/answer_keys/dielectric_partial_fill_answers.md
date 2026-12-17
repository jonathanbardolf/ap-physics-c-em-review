# Answers: Partly filled capacitors

Drill: [../dielectric_partial_fill.md](../dielectric_partial_fill.md) · Checked with SymPy.

**Rule:** layers stacked across the gap → **series** (the same $Q$ passes through each layer). Pieces side by side → **parallel** (the same $\Delta V$ across each piece).

**1.** $\boxed{C = \kappa C_0}$.

**2.** **Series.** Each layer is a capacitor with gap $d/2$: $C_{air} = 2C_0$ and $C_\kappa = 2\kappa C_0$.
$$\frac1C = \frac{1}{2C_0} + \frac{1}{2\kappa C_0}\ \Rightarrow\ \boxed{C = \frac{2\kappa}{\kappa+1}C_0}$$
For $\kappa=3$: $\boxed{C = 1.5\,C_0}$.

**3.** **Parallel.** Each half has area $A/2$ and the full gap: $C_{air} = C_0/2$ and $C_\kappa = \kappa C_0/2$.
$\boxed{C = \dfrac{(1+\kappa)}{2}C_0}$. For $\kappa=3$: $\boxed{C = 2C_0}$.
Same $\kappa$ and same volume of dielectric as Problem 2, but a larger $C$.

**4.** (a) Without: $C_0 = \dfrac{(8.85\times10^{-12})(0.020)}{0.0040} = \boxed{44\ \text{pF}}$. With: the field is zero inside the metal, so the effective gap is $d - t = 3.0$ mm:
$C = \dfrac{\varepsilon_0A}{d-t} = \boxed{59\ \text{pF}}$.
(b) **No.** The two air gaps are in series and their thicknesses always add to $d-t$, so $C = \varepsilon_0A/(d-t)$ wherever the slab sits.

**5.** $\kappa\to\infty$: $C\to\boxed{2C_0}$. This is a metal slab of thickness $d/2$, which matches Problem 4's rule: $\varepsilon_0A/(d/2) = 2C_0$ ✓.
$\kappa\to1$: $C\to\boxed{C_0}$, because the "dielectric" is just air ✓.

**6.** Isolated, so $Q$ is fixed, and the free $\sigma = Q/A$ is the same over the whole plate.
(a) $E_{air} = \dfrac{Q}{\varepsilon_0A} = \dfrac{6.0\times10^{-9}}{(8.85\times10^{-12})(0.010)} = \boxed{6.8\times10^4\ \text{V/m}}$. $E_\kappa = E_{air}/\kappa = \boxed{1.7\times10^4\ \text{V/m}}$.
(b) Add the layers: $\Delta V = E_{air}(d/2) + E_\kappa(d/2) = 67.8 + 16.9 = \boxed{85\ \text{V}}$.
$C = Q/\Delta V = \boxed{71\ \text{pF}}$. Check: $\tfrac{2(4)}{5}C_0 = 1.6(44.3\ \text{pF}) = 71$ pF ✓.

**7.** The left half is in parallel with the right half. The right half is a series stack.
- Left (area $A/2$, full gap, $\kappa_1$): $\kappa_1 C_0/2$.
- Right: air layer $\varepsilon_0(A/2)/(d/2) = C_0$ in series with $\kappa_2 C_0$, which gives $\dfrac{\kappa_2}{1+\kappa_2}C_0$.

$$\boxed{C = \Big(\frac{\kappa_1}{2} + \frac{\kappa_2}{1+\kappa_2}\Big)C_0}$$
For 3 and 2: $1.5 + 0.667 = \boxed{\tfrac{13}{6}C_0 \approx 2.17\,C_0}$.

**8.** (a) **Equal**: both halves have the same $\Delta V$ across the same gap, so $E = \Delta V/d$ in each.
(b) The free $\sigma$ over the dielectric half is **$\kappa$ times** larger. The dielectric's bound charge cancels part of the field, so more free charge is needed for the same $E$.
(c) $C$ increases at fixed $\Delta V$, so $Q = C\Delta V$ increases. Charge flows **out of the battery onto the plates**.
