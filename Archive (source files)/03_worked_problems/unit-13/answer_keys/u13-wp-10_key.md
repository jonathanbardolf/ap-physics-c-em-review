# Answer key: u13-wp-10 (Measuring with induced emf), LAB, 10 points

**Part A(i)** While the coil's leading side moves into the gap at constant speed $v$ (only that side cuts field), $\mathcal E=NBwv$. Push the cart at several speeds; for each run read the motion sensor's velocity during entry and the (steady) emf from the voltage sensor; measure $w$ with the meterstick (N from the coil label/count).
**A(ii)** Any one: take several runs per speed and average; use a wide range of speeds; push gently so $v$ is steady while entering; read $v$ and $\mathcal E$ at the same time interval.

**Part B(i)** Vertical axis $\mathcal E$, horizontal axis $v$.
**B(ii)** Slope $=NBw$, so $\boxed{\mathbf{B=\dfrac{\text{slope}}{Nw}}}$.

**Part C** $\mathcal E=N_2\,\pi r_2^2\,\mu_0 n\,\dfrac{dI}{dt}$. Vertical axis $|\mathcal E|$ (mV), horizontal axis $dI/dt$ (A/s). Scale suggestion: horizontal 10 A/s per square (0 to 160 A/s), vertical 1 mV per square (0 to 20 mV). The best-fit line has slope 0.102 mV/(A/s) and a small intercept (0.08 mV).

![Plot of |emf| in mV against dI/dt in A/s with best-fit line, slope 0.102 mV per A/s](../figures/u13-wp-10_key_c.svg)

**Part D** slope $=N_2\pi r_2^2\mu_0 n$, so
$$N_2=\frac{\text{slope}}{\pi r_2^2\mu_0 n}=\frac{0.102\times10^{-3}\ \text{V/(A/s)}}{(4.52\times10^{-4})(1.88\times10^{-3})}=\boxed{\mathbf{\approx 1.2\times10^{2}\ turns}}$$
(SymPy fit: 119.8; through the origin: 120.7; accept roughly 115 to 125, which covers hand-drawn lines.)

| Part | Point | Scoring |
|---|---|---|
| A(i) | A1 | Speed from the motion sensor and emf from the voltage sensor, varied entry speeds, taken while only the leading side is in the field |
| A(ii) | A2 | Any reasonable uncertainty-reducing method (repeat trials, average, steady speed) |
| B(i) | B1 | $\mathcal E$ vs $v$ (or equivalent) |
| B(ii) | B2 | slope $=NBw$ used to find $B$ |
| C(i) | C1 | Axes labeled $|\mathcal E|$ and $dI/dt$ with units |
| C(ii) | C2 | Linear numerical scales using over half the grid |
| | C3 | All six points plotted correctly |
| C(iii) | C4 | Straight line following the trend |
| D | D1 | Slope (from the line) related to $N_2$ |
| | D2 | $N_2$ in 110 to 130 |
| Total | 10 | |
