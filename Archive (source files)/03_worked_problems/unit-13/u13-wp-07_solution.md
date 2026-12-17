# u13-wp-07 — Solution

**Setup.** Inside a long solenoid $B=\mu_0nI$ (uniform); outside, $B\approx0$. By symmetry, the induced $\vec E$ has the same magnitude at every point of a circle centered on the axis and is tangent to it. So for a circular path of radius $r$, $\oint\vec E\cdot d\vec\ell=E\,(2\pi r)$.

## (a)
$$\frac{dB}{dt}=\mu_0n\frac{dI}{dt}=(4\pi\times10^{-7})(2000)(150)\ \Rightarrow\ \boxed{\frac{dB}{dt}=0.38\ \text{T/s}}$$

## (b)
**(i)** Inside, $r<R$: the circle encloses flux $\pi r^2B$.
$$E(2\pi r)=\pi r^2\frac{dB}{dt}\ \Rightarrow\ \boxed{E=\frac r2\frac{dB}{dt}}$$
Outside, $r>R$: only the area $\pi R^2$ carries field.
$$E(2\pi r)=\pi R^2\frac{dB}{dt}\ \Rightarrow\ \boxed{E=\frac{R^2}{2r}\frac{dB}{dt}}$$
Both give $\tfrac R2\,dB/dt$ at $r=R$, so $E$ is continuous. The outside field is **not** zero even though $B$ is zero there.

**(ii)** $\boxed{\text{Clockwise.}}$ The flux out of the page is increasing. The induced emf drives current (and the induced $\vec E$ points) in the sense that would make a field **into** the page inside the circle, opposing the increase. By the right-hand rule that sense is clockwise.

**(iii)**

![E rises linearly from 0 at the axis to (R/2)dB/dt at r = R, then falls as 1/r outside; marked values (R/4)dB/dt at R/2 and at 2R](figures/u13-wp-07_E-vs-r_solution.svg)

## (c)
$$|\mathcal E|=\frac{d\Phi_B}{dt}=\pi R^2\frac{dB}{dt}=\pi(0.030)^2(0.377)\ \Rightarrow\ \boxed{|\mathcal E|=1.1\times10^{-3}\ \text{V}}$$
$$I=\frac{|\mathcal E|}{R_{\text{ring}}}=\frac{1.07\times10^{-3}}{0.050}\ \Rightarrow\ \boxed{I=2.1\times10^{-2}\ \text{A, clockwise}}$$
Check: $E(2R)=\tfrac R4\frac{dB}{dt}=2.83\times10^{-3}$ V/m, and $E\cdot2\pi(2R)=1.07\times10^{-3}$ V ✓.

## (d)
$E(R/2)=\dfrac{R}{4}\dfrac{dB}{dt}=\dfrac{0.030}{4}(0.377)=2.8\times10^{-3}$ V/m.
$$F=eE=(1.60\times10^{-19})(2.83\times10^{-3})\ \Rightarrow\ \boxed{F=4.5\times10^{-22}\ \text{N}}$$
Direction: tangent to the circle of radius $R/2$ through $P$. The electron is negative, so the force is opposite to $\vec E$: **counterclockwise**. At $P$ as drawn (to the right of the axis) that is **toward the top of the page**. The electron is at rest, so there is no magnetic force on it.

## (e)
$\boxed{\text{Less than.}}$ The emf is the same, $\pi R^2\,dB/dt$, because the flux through any coaxial ring outside the solenoid is the same: only the solenoid's interior has field. The resistance is 1.5 times larger, so the current is $1/1.5$ of the value in (c), $0.014$ A.

**Units check.** $\text{m}\cdot\text{T/s}=\text{V/m}$, since $\text{T·m}^2/\text{s}=\text{V}$ ✓.
**Limiting cases.** $r\to0$: $E\to0$ on the axis, as symmetry requires ✓. $r\to\infty$: $E\to0$ ✓.

> **Points a reader would look for**
> - $\oint\vec E\cdot d\vec\ell=E(2\pi r)$ with symmetry stated; enclosed flux $\pi r^2B$ inside but only $\pi R^2B$ outside.
> - Faraday's law as a derivative of flux; $dB/dt=\mu_0n\,dI/dt$.
> - Lenz direction argued from the **change** in flux, not the flux itself (CR 2010 Q3, 2013 Q3).
> - Force on a negative charge opposite to $\vec E$.
