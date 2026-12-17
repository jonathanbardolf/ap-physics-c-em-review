# Answer key: u08-wp-09 (exam-mimic TBR, 12 points)

Independent solution; SymPy/numerics check.

Axial field of one ring, signed distance $u$ from its plane: $E_x=kQu/(u^2+R^2)^{3/2}$.

**A**
- $\vec E_T$ (at $x=R$, center of right ring): toward **$+x$** (right ring contributes zero; left ring, $2R$ away, pushes right; $E_T=2kQ/(5\sqrt5R^2)\approx0.179\,kQ/R^2$).
- $\vec E_S$ (at $2R$): toward **$+x$** (both rings push right).
- $\vec a$ at $T$: toward **$-x$** (negative charge, opposite to $\vec E_T$).

**B** (direction of $\vec E_P$ is $-x$, a numerical contest between the rings) $\vec E=k\int dq\,\hat r/r^2$; transverse components cancel, axial factor $u/\sqrt{u^2+R^2}$. Left ring $u=+3R/2$, right ring $u=-R/2$:

$$\boxed{E_P=\dfrac{kQ}{R^2}\left(\dfrac{4}{5\sqrt5}-\dfrac{12}{13\sqrt{13}}\right)\approx 0.102\dfrac{kQ}{R^2}\ \ (\text{toward }-x)}$$

**C** Computed features (kQ/R$^2$ units): $E_x(0)=0$ with slope $-\sqrt2/4$; minimum $-0.105$ at $x\approx0.44R$; zero at $x\approx0.77R$; $E_x(R)=+0.179$; maximum $+0.500$ at $x\approx1.64R$; $E_x(3R)=+0.236$, still decreasing.

![E_x versus x for 0 to 3R: zero at origin, small negative dip, zero crossing near 0.77R, maximum near 1.6R, then slow decrease](figures/u08-wp-09_key_C.svg)

**D** **Toward $O$.** Graph: $E_x<0$ just right of $O$, so the force on a positive bead is in $-x$ (restoring).

## Points (official scoring-guideline style)

| Part | Point | For ... |
|---|---|---|
| A | A1 | arrow at $T$ in the $+x$ direction |
| | A2 | arrow at $S$ in the $+x$ direction |
| | A3 | $\vec a$ arrow opposite the $\vec E_T$ arrow drawn |
| B | B1 | multistep derivation including $E=k\int dq/r^2$ (or equivalent) |
| | B2 | perpendicular components cancel / axial $\cos\theta$ factor |
| | B3 | correct single-ring axial expression with distances $R/2$ and $3R/2$ |
| | B4 | combining as opposite directions, correct final $E_P$ |
| C | C1 | starts at 0 at $x=0$, negative just right of 0 (minimum anywhere in $0<x<R/2$ or near $R/2$) |
| | C2 | crosses axis once, between $R/2$ and $R$, positive beyond |
| | C3 | single maximum for $x>R$, then decreasing and staying positive through $3R$ (need not approach the axis) |
| D | D1 | toward $O$ |
| | D2 | justification from sign of $E_x$ on the graph and force along $\vec E$ for positive charge |
| | | **Total 12** |
