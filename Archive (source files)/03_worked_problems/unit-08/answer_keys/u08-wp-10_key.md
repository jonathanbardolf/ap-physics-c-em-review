# Answer key: u08-wp-10 (exam-mimic LAB, 10 points)

Independent solution; numerical fit checked.

**Physics.** Like charges repel, so B is pushed down and the balance reads more: $F=\Delta m\,g=kQ_Aq_B/r^2$ ($\Delta m>0$ means $Q_A>0$).

**A(i)** Measure: the force on B from the increase in balance reading ($F=\Delta m\,g$, digital balance); charges $q_A,q_B$ (charge sensor); center-to-center separation $r$ (meterstick). Change only one variable per series (recharge at fixed $r$, or fix charges and vary $r$).
**A(ii)** Any one: repeat trials and average; many values of the independent variable and fit; re-read charges after each balance reading (leakage).

**B(i)/(ii).** Plot $F=\Delta m\,g$ vs $q_Aq_B/r^2$. Straight line through origin, $\text{slope}=1/(4\pi\varepsilon_0)$, so $\varepsilon_0=1/(4\pi\,\text{slope})$. (Equivalent: $F$ vs $q_Aq_B$ at fixed $r$, slope $=1/(4\pi\varepsilon_0r^2)$.)

**C(i)** Vertical: $\Delta m$ (g). Horizontal: $1/r^2$ (m$^{-2}$). Slope $=kQ_Aq_B/g$.

**C(ii)-(iii)**

| $1/r^2$ (m$^{-2}$) | 400 | 278 | 204 | 156 | 100 |
|---|---|---|---|---|---|
| $\Delta m$ (g) | 0.290 | 0.208 | 0.147 | 0.112 | 0.075 |

![Delta m versus 1/r^2, five points on a straight best-fit line, slope 7.27e-4 g m^2](figures/u08-wp-10_key_C.svg)

**D** Least-squares slope $=7.27\times10^{-4}$ g·m$^2=7.27\times10^{-7}$ kg·m$^2$ (intercept 0.0008 g):

$$Q_A=\dfrac{(\text{slope})\,g}{k\,q_B}=\dfrac{(7.27\times10^{-7})(9.8)}{(8.99\times10^9)(25\times10^{-9})}\ \Rightarrow\ \boxed{Q_A\approx 3.2\times10^{-8}\ \text{C}\approx 32\ \text{nC (positive)}}$$

Fit 31.7 nC; through origin 31.8 nC; first-to-last-point slope 31.2 nC; individual points 31.3 to 32.7 nC.

## Points (official scoring-guideline style)

| Part | Point | For ... |
|---|---|---|
| A | A1 | indicating measured quantities (force via balance, charges and/or $r$) with an instrument for each |
| | A2 | a reasonable method of reducing experimental uncertainty (repeat/average, many values, re-measure charge) |
| B | B1 | quantities giving a linear graph consistent with A |
| | B2 | relating slope to $\varepsilon_0$ |
| C | C1 | $\Delta m$ (or $F$) vs $1/r^2$, or an equivalent linear pair |
| | C2 | both axes labeled, including units where appropriate, with a linear scale |
| | C3 | data points correctly plotted |
| | C4 | best-fit line approximating the trend |
| D | D1 | relating slope to $Q_A$ ($\text{slope}=kQ_Aq_B/g$) |
| | D2 | $Q_A$ within 29 to 34 nC |
| | | **Total 10** |
