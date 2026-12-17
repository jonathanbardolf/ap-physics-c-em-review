# u08-wp-01 — Solution

**Setup.** Find each charge's field at $P$ separately (magnitude from $k|q|/r^2$, direction from the sign), resolve into components, then add. $r_1=0.40$ m; $r_2=\sqrt{0.30^2+0.40^2}=0.50$ m.

## (a)
$$E_1=\frac{k|q_1|}{r_1^2}=\frac{(8.99\times10^9)(4.0\times10^{-6})}{(0.40)^2}=2.25\times10^{5}\ \text{N/C},\quad\text{along }+y\ (\text{away from }+q_1).$$
$$E_2=\frac{k|q_2|}{r_2^2}=\frac{(8.99\times10^9)(1.0\times10^{-6})}{(0.50)^2}=3.60\times10^{4}\ \text{N/C},\quad\text{toward }q_2.$$
The unit vector from $P$ toward $q_2$ is $(0.30,-0.40)/0.50=(0.60,-0.80)$, so $\vec E_2=(2.16\times10^4,\,-2.88\times10^4)$ N/C.
$$E_x=2.16\times10^{4}\ \text{N/C},\qquad E_y=2.25\times10^5-2.88\times10^4=1.96\times10^{5}\ \text{N/C}$$
$$\boxed{|\vec E|=\sqrt{E_x^2+E_y^2}=1.97\times10^{5}\ \text{N/C},\quad \theta=\tan^{-1}\frac{E_y}{E_x}=83.7^\circ\text{ above }+x}$$

## (b)
$$|\vec F|=|q|\,|\vec E|=(2.0\times10^{-9})(1.97\times10^5)\quad\Rightarrow\quad\boxed{F=3.9\times10^{-4}\ \text{N},\ \text{opposite to }\vec E\ (\text{down and slightly left})}$$
The charge is negative, so $\vec F=q\vec E$ points opposite the field.

## (c)
**(i)** $\boxed{x>0.30\ \text{m}}$. Between the charges, $q_1$'s field points $+x$ (away from $+$) and $q_2$'s field also points $+x$ (toward $-$), so they cannot cancel. Outside the pair the two fields point in opposite directions, but cancellation also needs equal magnitudes, so the point must be closer to the *smaller* charge, $|q_2|$. For $x<0$ the point is always closer to the larger charge $q_1$, so $E_1>E_2$ there.

**(ii)** At $x>0.30$ m:
$$\frac{k(4.0\,\mu\text{C})}{x^2}=\frac{k(1.0\,\mu\text{C})}{(x-0.30)^2}\ \Rightarrow\ 2(x-0.30)=x\ \Rightarrow\ \boxed{x=0.60\ \text{m}}$$
(The other algebraic root, $x=0.20$ m, lies between the charges where the directions do not oppose: reject it.)

**Units check.** $\text{N·m}^2/\text{C}^2\cdot\text{C}/\text{m}^2=\text{N/C}$; $\text{C}\cdot\text{N/C}=\text{N}$. ✓
**Limiting case.** If $q_2\to0$, $\vec E\to2.25\times10^5$ N/C straight up ($\theta=90^\circ$); our $83.7^\circ$ is a small tilt toward $q_2$, as expected since $q_2$ is weak. In (c), if $|q_2|=|q_1|$ the null point would move to infinity (equal and opposite charges never cancel on the axis outside): $2(x-0.3)=x$ becomes $(x-0.3)=x$, no solution. ✓

> **Points a reader would look for**
> - Correct magnitudes $E_1$, $E_2$ with $r_2=0.50$ m (not 0.30 m).
> - Direction of $\vec E_2$ **toward** the negative charge, resolved with $0.60$/$0.80$.
> - Vector (component) addition, not adding magnitudes.
> - $\vec F$ opposite $\vec E$ for a negative charge.
> - Null-point region justified by *directions and* by *closer to the smaller charge*; the extraneous root rejected.
