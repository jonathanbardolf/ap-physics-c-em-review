# u08-wp-07 — Solution

**Setup.** Everything depends only on $r$ and the cylinders are very long, so $\vec E$ is radial (perpendicular to the axis) and depends only on $r$. Gaussian surface: a coaxial cylinder of radius $r$ and length $L$. On its curved side $\vec E\parallel d\vec A$ with constant magnitude; on the end caps $\vec E$ is parallel to the cap surface, so they carry no flux. Thus $\oint\vec E\cdot d\vec A=E(2\pi rL)$. Volume element: thin cylindrical shell $dV=2\pi sL\,ds$.

## (a)
$[\rho]=\text{C/m}^3$ and $[r]=\text{m}$, so $\boxed{[C]=\text{C/m}^2}$.

## (b)
$$q_{\text{enc}}=\int_0^r\frac{C}{s}\,2\pi sL\,ds=2\pi CLr$$
$$E(2\pi rL)=\frac{2\pi CLr}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\frac{C}{\varepsilon_0}\ \ (\text{constant, radially outward})}$$

## (c)
$\boxed{\text{Disagree.}}$ The density does blow up as $1/r$, but the volume of each thin shell shrinks as $r$ (its volume is $2\pi rL\,dr$), so each shell holds the same charge, $2\pi CL\,dr$. The enclosed charge $2\pi CLr$ therefore goes to zero linearly as $r\to0$, exactly as fast as the Gaussian area $2\pi rL$, and their ratio, $E=C/\varepsilon_0$, stays finite.

## (d)
$E=0$ for $r>c$ means a Gaussian cylinder there encloses zero charge (and by symmetry $E$ would otherwise be nonzero):
$$2\pi CLa+\rho_s\,\pi(c^2-b^2)L=0\quad\Rightarrow\quad\boxed{\rho_s=-\frac{2Ca}{c^2-b^2}}\quad(\text{negative})$$

## (e)
**$a<r<b$:** $q_{\text{enc}}=2\pi CLa$ $\Rightarrow$ $\boxed{E=\dfrac{Ca}{\varepsilon_0 r}}$ (outward)

**$b<r<c$:** $q_{\text{enc}}=2\pi CLa+\rho_s\pi(r^2-b^2)L=2\pi CLa\left[1-\dfrac{r^2-b^2}{c^2-b^2}\right]$
$$E(2\pi rL)=\frac{q_{\text{enc}}}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\frac{Ca}{\varepsilon_0 r}\cdot\frac{c^2-r^2}{c^2-b^2}}\quad(\text{outward, falling to }0\text{ at }r=c)$$

## (f)
![E(r): flat at C/eps0 from 0 to a, then falling as 1/r to C/(2 eps0) at b=2a, then falling faster to zero at c=3a, zero beyond](figures/u08-wp-07_E-vs-r.svg)

Labels: $E(a)=C/\varepsilon_0$; $E(b)=Ca/(\varepsilon_0b)=C/(2\varepsilon_0)$; $E=0$ for $r\ge c$. The graph is continuous everywhere (all charge is volume charge).

**Units check.** $C/\varepsilon_0$: $(\text{C/m}^2)/(\text{C}^2/\text{N·m}^2)=\text{N/C}$ ✓; $\rho_s$: $(\text{C/m}^2)(\text{m})/\text{m}^2=\text{C/m}^3$ ✓.
**Limiting cases.** Continuity: at $r=a$, $Ca/(\varepsilon_0a)=C/\varepsilon_0$ ✓; at $r=b$ the shell formula gives $Ca/(\varepsilon_0b)$ ✓; at $r=c$ it gives $0$ ✓. Far from a lone inner cylinder (no shell), $E=Ca/(\varepsilon_0 r)=\lambda/(2\pi\varepsilon_0r)$ with $\lambda=2\pi Ca$, the line-charge field ✓.

> **Points a reader would look for**
> - Coaxial Gaussian cylinder; curved area $2\pi rL$; caps carry no flux (stated why).
> - $q_{\text{enc}}=\int\rho\,2\pi sL\,ds$ (shell volume element includes $s$, which cancels $1/s$).
> - Constant $E$ inside, with the "shell charge is constant" argument for (c).
> - Zero net charge per length from $E=0$ outside; sign of $\rho_s$.
> - Area fraction $(r^2-b^2)/(c^2-b^2)$ (not cubes) in the shell.
> - Sketch flat, then $1/r$, then to zero at $c$, continuous.
