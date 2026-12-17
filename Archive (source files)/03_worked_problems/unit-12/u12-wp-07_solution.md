# u12-wp-07 — Solution

**Setup.** Axes: $+x$ right (away from the wire), $+y$ up, $+z$ out of the page. The force on a current element is $d\vec F=I_2\,d\vec\ell\times\vec B$. When $\vec B$ changes along a side, add the element forces by integrating; a uniform-field shortcut ($F=ILB$) works only where $B$ is constant along the side.

## (a)
Ampère's law around a circle of radius $x$ centred on the wire: $B(2\pi x)=\mu_0I_1$, so
$$\boxed{B(x)=\frac{\mu_0I_1}{2\pi x},\ \text{into the page everywhere to the right of the wire}}$$
(Right thumb up along $I_1$: the fingers go into the page on the right side.) $\vec B=-B(x)\hat z$.

## (b)
Each of sides 1 and 3 is at one distance, so $B$ is constant along it.
- **Side 1** (current $+y$, parallel to $I_1$), $x=a$: $\hat y\times(-\hat z)=-\hat x$, **toward the wire**.
$$F_1=I_2L\frac{\mu_0I_1}{2\pi a}=\frac{(4\pi\times10^{-7})(20)(5.0)(0.100)}{2\pi(0.020)}\ \Rightarrow\ \boxed{F_1=1.0\times10^{-4}\ \text{N, toward the wire }(-x)}$$
- **Side 3** (current $-y$, antiparallel), $x=b$: $(-\hat y)\times(-\hat z)=+\hat x$, **away from the wire**.
$$F_3=\frac{\mu_0I_1I_2L}{2\pi b}\ \Rightarrow\ \boxed{F_3=3.3\times10^{-5}\ \text{N, away from the wire }(+x)}$$

## (c)
Side 2 carries current in the $+x$-direction ($d\vec\ell=dx\,\hat x$) from $x=a$ to $x=b$:
$$d\vec F=I_2\,dx\,\hat x\times\left(-\frac{\mu_0I_1}{2\pi x}\hat z\right)=+\frac{\mu_0I_1I_2}{2\pi}\frac{dx}{x}\,\hat y$$
$$F_2=\frac{\mu_0I_1I_2}{2\pi}\int_a^b\frac{dx}{x}\ \Rightarrow\ \boxed{F_2=\frac{\mu_0I_1I_2}{2\pi}\ln\frac{b}{a},\ \text{in the }+y\text{-direction}}$$
$$F_2=(2\times10^{-7})(20)(5.0)\ln3\ \Rightarrow\ \boxed{F_2=2.2\times10^{-5}\ \text{N, up the page}}$$
Side 4 has the same field values along it and opposite current: $\boxed{F_4=2.2\times10^{-5}\ \text{N, down the page}}$. Forces on 2 and 4 cancel.

## (d)
$$F_{\text{net}}=F_1-F_3=1.0\times10^{-4}-3.3\times10^{-5}\ \Rightarrow\ \boxed{F_{\text{net}}=6.7\times10^{-5}\ \text{N, toward the wire}}$$
A closed loop has zero net force only in a **uniform** field. Here sides 1 and 3 carry equal and opposite currents but sit in different fields, $B\propto1/x$. The near side, parallel to $I_1$, is in the stronger field, so its attraction wins.

## (e)
Along the rod $y=x-a$, so $d\vec\ell=(dx,\,dx)$:
$$d\vec F=I_2(dx\,\hat x+dx\,\hat y)\times\left(-B(x)\hat z\right)=I_2B(x)\,dx\,(\hat y-\hat x)$$
since $\hat x\times(-\hat z)=\hat y$ and $\hat y\times(-\hat z)=-\hat x$. Integrating from $x=a$ to $x=b$:
$$\boxed{F_y=+\frac{\mu_0I_1I_2}{2\pi}\ln\frac{b}{a},\qquad F_x=-\frac{\mu_0I_1I_2}{2\pi}\ln\frac{b}{a}}$$
$$|F|=\sqrt2\,(2.2\times10^{-5})\ \Rightarrow\ \boxed{|F|=3.1\times10^{-5}\ \text{N}}$$
directed up and toward the wire, perpendicular to the rod. Every element's force is perpendicular to the rod and points the same way (up and toward the wire), so their vector sum is also perpendicular to the rod.

**Units check.** $\dfrac{\text{T}\cdot\text{m}}{\text{A}}\cdot\text{A}^2=\text{T}\cdot\text{A}\cdot\text{m}=\text{N}$ ✓ ($\ln$ is dimensionless).
**Limiting cases.** $b\to a$: $\ln(b/a)\approx(b-a)/a$, so $F_2\to I_2(b-a)\,\dfrac{\mu_0I_1}{2\pi a}$, the uniform-field result $ILB$ ✓. $a,b\to\infty$ with $b-a$ fixed: $F_1-F_3\to0$, the uniform-field limit with zero net force ✓.

> **Points a reader would look for**
> - Field direction to the right of an upward current: into the page.
> - Parallel sides: constant $B$, $F=ILB$, directions from $I\vec L\times\vec B$ (parallel attracts, antiparallel repels).
> - Perpendicular sides: $dF=I\,B(x)\,dx$ with $B(x)=\mu_0I_1/2\pi x$, limits $a$ to $b$, giving $\ln(b/a)$ (not $B$ at one point times length).
> - Net force from non-uniform field; cancellation of sides 2 and 4 stated.
