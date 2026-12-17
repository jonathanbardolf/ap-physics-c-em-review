# u12-wp-06 — Solution

**Setup.** The current has cylindrical symmetry, so $\vec B$ circles the axis and has the same magnitude at every point of a circle of radius $r$ centred on the axis. The Amperian loop is that circle: $\oint\vec B\cdot d\vec\ell=B(2\pi r)$. Because $J$ varies with $r$, the enclosed current is an integral over thin rings of area $dA=2\pi r'\,dr'$.

## (a)
$$I=\int_0^R J\,dA=\int_0^R J_0\left(1-\frac{r'}{R}\right)2\pi r'\,dr'=2\pi J_0\left[\frac{r'^2}{2}-\frac{r'^3}{3R}\right]_0^R=\frac{\pi J_0R^2}{3}$$
$$\boxed{J_0=\frac{3I}{\pi R^2}}$$
(Three times the average current density $I/\pi R^2$, as expected for a current concentrated near the axis.)

## (b)
**(i)** $0<r<R$:
$$I_{\text{enc}}(r)=2\pi J_0\left(\frac{r^2}{2}-\frac{r^3}{3R}\right),\qquad B(2\pi r)=\mu_0I_{\text{enc}}\ \Rightarrow\ \boxed{B=\mu_0J_0\left(\frac{r}{2}-\frac{r^2}{3R}\right)}$$
**(ii)** $R<r<2R$: the loop encloses the whole wire, $I_{\text{enc}}=\pi J_0R^2/3$:
$$B(2\pi r)=\mu_0\frac{\pi J_0R^2}{3}\ \Rightarrow\ \boxed{B=\frac{\mu_0J_0R^2}{6r}}$$
**(iii)** $r>2R$: $I_{\text{enc}}=I-I=0$, and by symmetry $B$ is uniform around the loop, so $\boxed{B=0}$.

## (c)
**(i)** Outside the wire $B$ decreases, so the maximum is inside:
$$\frac{dB}{dr}=\mu_0J_0\left(\frac12-\frac{2r}{3R}\right)=0\ \Rightarrow\ \boxed{r=\frac{3R}{4}},\qquad B_{\max}=\mu_0J_0\left(\frac{3R}{8}-\frac{3R}{16}\right)\ \Rightarrow\ \boxed{B_{\max}=\frac{3\mu_0J_0R}{16}}$$
Unlike a uniform wire, the strongest field is **inside** the wire, not at its surface: beyond $3R/4$ very little extra current is added, while the loop's circumference keeps growing.

**(ii)** $B(R/2)=\mu_0J_0\left(\dfrac R4-\dfrac{R}{12}\right)=\dfrac{\mu_0J_0R}{6}$ and $B(R)=\mu_0J_0\left(\dfrac R2-\dfrac R3\right)=\dfrac{\mu_0J_0R}{6}$. $\boxed{\text{Equal}}$ ✓

**(iii)** Starts at 0 on the axis, rises (concave down) to $\mu_0J_0R/6$ at $R/2$ and its maximum $3\mu_0J_0R/16$ at $3R/4$, falls back to $\mu_0J_0R/6$ at $R$, then joins smoothly onto $\mu_0J_0R^2/6r$, reaching $\mu_0J_0R/12$ just inside $2R$. It drops to zero at the shell and stays zero.

![Solution: B rises from zero at the axis to a maximum 3 mu0 J0 R/16 at 3R/4, equals mu0 J0 R/6 at R/2 and at R, falls as 1/r to mu0 J0 R/12 at 2R, then drops to zero and stays zero](figures/u12-wp-06_B-vs-r_solution.svg)

## (d)
Direction of $\vec B$ at $P$: the wire's current is out of the page, so the field circles counterclockwise; at $P$ (right of the axis) it points **up the page** ($+y$). Force on the electron, $\vec v=v\hat z$:
$$\vec F=(-e)\,\vec v\times\vec B=(-e)\,vB\,(\hat z\times\hat y)=(-e)\,vB\,(-\hat x)=+evB\,\hat x$$
$$\boxed{F=\frac{\mu_0J_0Rev}{6}=\frac{\mu_0Iev}{2\pi R},\ \text{directed away from the axis}}$$
(A positive charge moving with the current would be pulled toward the axis; this is why a parallel current is attracted. The electron's sign reverses that.)

**Units check.** $J_0R^2$: $\text{A/m}^2\cdot\text{m}^2=\text{A}$ ✓; $\mu_0J_0R$: $\dfrac{\text{T}\cdot\text{m}}{\text{A}}\cdot\dfrac{\text{A}}{\text{m}^2}\cdot\text{m}=\text{T}$ ✓; $evB$ in N ✓.
**Limiting cases.** $r\to0$: $B\approx\mu_0J_0r/2$, the uniform-wire result with $J=J_0$ near the axis ✓. At $r=R$ the inside and outside expressions agree ($\mu_0J_0R/6$), so $B$ is continuous at the wire's surface, as it must be with no surface current there ✓. Just inside $2R$, $\mu_0I/(2\pi\cdot2R)=\mu_0J_0R/12$ ✓.

> **Points a reader would look for**
> - Circular Amperian loop of radius $r$ through the field point, with the symmetry argument.
> - $I_{\text{enc}}=\int_0^rJ(r')\,2\pi r'\,dr'$ with correct limits (not $J\cdot\pi r^2$, see unit common mistakes).
> - Enclosed current zero outside the shell.
> - Maximum found by setting $dB/dr=0$, and a sketch whose features match the expressions.
> - Field direction at $P$ first, then the force with the electron's sign.
