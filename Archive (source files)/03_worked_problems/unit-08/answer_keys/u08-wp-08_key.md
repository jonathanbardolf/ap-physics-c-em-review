# Answer key: u08-wp-08 (exam-mimic MR, 10 points)

Independent solution; SymPy check.

**A(i)** Pillbox, caps of area $A$ at $\pm x$ (E outward, zero flux through the side): $2EA=q_{enc}/\varepsilon_0$, $q_{enc}=2A\int_0^x\rho_0 s^2/d^2\,ds=2A\rho_0x^3/(3d^2)$.

$$\boxed{E=\dfrac{\rho_0x^3}{3\varepsilon_0d^2}}$$

**A(ii)** Limits $-d$ to $d$:

$$\boxed{E_{out}=\dfrac{\rho_0 d}{3\varepsilon_0}}$$

**A(iii)** $E_x$ is odd: cubic through the origin (zero slope there) inside, flat at $\pm\rho_0d/(3\varepsilon_0)$ outside, continuous at $\pm d$.

![E_x versus x: constant negative for x<-d, cubic through origin for |x|<d, constant positive for x>d](figures/u08-wp-08_key_Aiii.svg)

**B** At $x=3d$ the slab gives $+\rho_0d/(3\varepsilon_0)$; a sheet gives $\sigma/(2\varepsilon_0)$ (pointing $+x$ there if $\sigma>0$). Zero net field:

$$\boxed{\sigma=-\dfrac{2\rho_0 d}{3}}$$

## Points (official scoring-guideline style)

| Part | Point | For ... |
|---|---|---|
| A(i) | A1 | a multistep derivation that includes $\oint\vec E\cdot d\vec A=q_{enc}/\varepsilon_0$ |
| | A2 | correct flux through the Gaussian surface (e.g. $2EA$) |
| | A3 | integrating $\rho$ over the enclosed volume with correct limits, giving $E=\rho_0x^3/(3\varepsilon_0d^2)$ |
| A(ii) | A4 | enclosing the full thickness (limits $-d$ to $d$, or $0$ to $d$ one-sided) |
| | A5 | correct $E_{out}=\rho_0d/(3\varepsilon_0)$ |
| A(iii) | A6 | curve zero at origin, increasing with increasing slope for $0<x<d$, odd (negative for $x<0$) |
| | A7 | horizontal lines for $|x|>d$ with correct signs, joined continuously at $\pm d$ |
| B | B1 | derivation that includes Gauss's law for the sheet or $E=\sigma/2\varepsilon_0$ |
| | B2 | indicating slab and sheet fields add and must oppose at $x=3d$ |
| | B3 | $\sigma=-2\rho_0d/3$ (negative) |
| | | **Total 10** |
