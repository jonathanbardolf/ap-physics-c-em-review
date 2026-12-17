# u11-wp-08 — Answer key (MR, 10 points)

**A(i)** $t=0$: capacitor acts as a wire, $I_0=\mathcal E/(R+r)$, $\Delta V_T=\mathcal E-I_0r=\boxed{\dfrac{\mathcal E R}{R+r}}$
**A(ii)** $I=0$: $\boxed{\Delta V_T=\mathcal E}$

**B** Loop rule: $\mathcal E-Ir-IR-q/C=0$; differentiate ($\dot q=I$): $(R+r)\,dI/dt=-I/C$; separate and integrate:
$$\boxed{I=\frac{\mathcal E}{R+r}\,e^{-t/[(R+r)C]}}$$

**C** $\Delta V_T=\mathcal E-Ir=\mathcal E\left[1-\dfrac{r}{R+r}e^{-t/(R+r)C}\right]$: starts at $\mathcal ER/(R+r)$, rises, concave down, asymptote $\mathcal E$.

![Correct sketch of Delta V_T versus t](figures/u11-wp-08_key_C.svg)

**D** Total dissipated $=C\mathcal E^2-\tfrac12C\mathcal E^2=\tfrac12C\mathcal E^2$, shared in ratio $r:R$ (same current):
$$\boxed{E_r=\frac{C\mathcal E^2 r}{2(R+r)}}$$
(Check: $\int_0^\infty I^2r\,dt$ gives the same.)

| Part | Point | Criterion |
|---|---|---|
| A | A1 | $\Delta V_T(0)=\mathcal ER/(R+r)$ |
| A | A2 | $\Delta V_T=\mathcal E$ at long times |
| B | B1 | Loop rule including $r$ |
| B | B2 | Separation and integration with limits |
| B | B3 | Time constant $(R+r)C$ |
| B | B4 | Correct $I(t)$ |
| C | C1 | Starts nonzero below $\mathcal E$, increasing |
| C | C2 | Concave down, asymptote $\mathcal E$ |
| D | D1 | Energy dissipated $=\tfrac12C\mathcal E^2$ or integral of $I^2r$ |
| D | D2 | $E_r=C\mathcal E^2r/[2(R+r)]$ |
| | | **Total 10** |
