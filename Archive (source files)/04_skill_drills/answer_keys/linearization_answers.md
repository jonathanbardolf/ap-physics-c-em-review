# Answers: Linearizing data

Drill: [../linearization.md](../linearization.md) · Checked with SymPy.

**Method:** (1) write the physics equation, (2) match it to $y = mx + b$, (3) state slope and intercept in symbols, (4) convert units before solving.

**1.** (a) $E = \dfrac{\lambda}{2\pi\varepsilon_0}\cdot\dfrac1r$. Graph $\boxed{E \text{ vs } 1/r}$. Slope $= \lambda/2\pi\varepsilon_0 = 2k\lambda$, intercept $= 0$.
(b) $\lambda = \dfrac{27.0}{2(8.99\times10^9)} = \boxed{1.5\ \text{nC/m}}$. Units check: (V/m)/(1/m) = V ✓. Expected intercept: $\boxed{0}$.

**2.** (a) Graph $\boxed{C \text{ vs } 1/d}$. Slope $= \varepsilon_0A$, intercept $= C_s$.
(b) Convert: $177\ \text{pF·mm} = 177\times10^{-12}\ \text{F}\times10^{-3}\ \text{m} = 1.77\times10^{-13}\ \text{F·m}$.
$A = \dfrac{1.77\times10^{-13}}{8.85\times10^{-12}} = \boxed{0.020\ \text{m}^2}$. $\boxed{C_s = 12\ \text{pF}}$.

**3.** $V = kQ\cdot\frac1r$, so slope $= kQ$. Convert: $450\ \text{V·cm} = 4.50\ \text{V·m}$.
$Q = 4.50/(8.99\times10^9) = \boxed{5.0\times10^{-10}\ \text{C}}$ (0.50 nC).

**4.** (a) Energy: $|q|\Delta V = \tfrac12mv^2$, so $v^2 = \dfrac{2|q|}{m}\Delta V$. This is a line through the origin with $\boxed{\text{slope} = 2|q|/m}$.
(b) Convert: $3.52\times10^5\ (\text{km/s})^2/\text{V}\times10^6 = 3.52\times10^{11}\ \text{m}^2/(\text{s}^2\text{·V})$.
$|q|/m = 1.76\times10^{11}\ \text{C/kg}$, which is $\boxed{\text{an electron}}$ ($e/m_e$).

**5.** (a) $F = kq^2\cdot\dfrac{1}{r^2}$. Graph $\boxed{F \text{ vs } 1/r^2}$; slope $= kq^2$.

| $1/r^2$ (m$^{-2}$) | 1111 | 625 | 400 | 278 | 204 | 156 |
|---|---|---|---|---|---|---|

(b) Use two points **on the line**, not data points, for example $(200, 4.7)$ and $(1000, 23.0)$:
slope $= \dfrac{23.0-4.7}{800} = 0.0229\ \text{mN·m}^2 = \boxed{2.3\times10^{-5}\ \text{N·m}^2}$ (accept $2.2$–$2.4\times10^{-5}$).

![F vs 1/r^2: six data points close to a straight best-fit line; two points read from the line marked at (200, 4.7) and (1000, 23.0)](../figures/linearization_ans_p5.svg)

Axes need quantity and unit, an even scale that does not follow the data values, and a line drawn through the scatter.

(c) $q = \sqrt{\text{slope}/k} = \sqrt{2.29\times10^{-5}/8.99\times10^9} = \boxed{5.0\times10^{-8}\ \text{C}}$ (50 nC; accept 48–52 nC).
(d) The intercept is about $+0.2$ mN, so every reading has the same small extra amount. Possible causes: the balance was not zeroed, or air currents. A constant offset moves the line up but **does not change the slope**, so $q$ is unaffected. (Another source of error: charge leaking away over time, or the charges not acting as points at small $r$.)

**6.** (a) $Q$ is fixed, so $E_{air} = Q/\varepsilon_0A$ and $E_\kappa = E_{air}/\kappa$.
$$\Delta V = E_{air}(d-t) + \frac{E_{air}}{\kappa}t = \frac{Qd}{\varepsilon_0A} - \frac{Q}{\varepsilon_0A}\Big(1-\frac1\kappa\Big)t$$
Intercept $= Qd/\varepsilon_0A$ (the empty capacitor). Slope $= -\dfrac{Q}{\varepsilon_0A}(1-1/\kappa)$.
(b) slope ÷ intercept $= -(1-1/\kappa)/d$. So $1 - 1/\kappa = \dfrac{(35\ \text{V/mm})(4.0\ \text{mm})}{200\ \text{V}} = 0.70$, giving $\boxed{\kappa = 3.3}$.
$Q = \varepsilon_0A\cdot\dfrac{200\ \text{V}}{0.0040\ \text{m}} = (8.85\times10^{-12})(0.010)(5.0\times10^4) = \boxed{4.4\ \text{nC}}$.

**7.** (a) $E = Cr^n$ gives $\ln E = \ln C + n\ln r$, so the slope is $n \approx -1$. This means $\boxed{E\propto 1/r}$: the object behaves like a **long line or cylinder** of charge. A small sphere would give $-2$, and a large sheet would give $0$.
(b) The intercept is $\ln(2k\lambda)$, so $2k\lambda = e^{4.20} = 66.7$ V, and $\lambda = \dfrac{66.7}{2(8.99\times10^9)} = \boxed{3.7\ \text{nC/m}}$.
