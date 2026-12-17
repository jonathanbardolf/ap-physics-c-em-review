# u13-wp-01 — Solution

**Setup.** The field is uniform over the loop, so $\Phi_B=\vec B\cdot\vec A=BA\cos\theta$. Take the area vector out of the page (along $\vec B$, so $\theta=0$ in parts (a)–(c)). Area $A=(0.25)(0.15)=0.0375$ m².

## (a)
$$\Phi_B(0)=B(0)A=(0.80)(0.0375)\ \Rightarrow\ \boxed{\Phi_B=3.0\times10^{-2}\ \text{Wb}}$$

## (b)
**(i)** Faraday's law with fixed area:
$$\mathcal E=-\frac{d\Phi_B}{dt}=-A\frac{dB}{dt}=-(0.0375)(-0.20)\ \Rightarrow\ \boxed{|\mathcal E|=7.5\times10^{-3}\ \text{V}}$$
$$I=\frac{|\mathcal E|}{R}=\frac{7.5\times10^{-3}}{0.50}\ \Rightarrow\ \boxed{I=1.5\times10^{-2}\ \text{A}=15\ \text{mA}}$$
Both are constant, because $B$ falls at a constant rate.

**(ii)** $\boxed{\text{Counterclockwise}}$. The flux through the loop points out of the page and is **decreasing**. The induced current makes its own field opposing this change, so the induced field inside the loop must point **out of the page** (to make up for the lost flux). By the right-hand rule, a current that makes a field out of the page inside the loop circulates counterclockwise.

## (c)
$$q=I\,\Delta t=(0.015)(4.0)\ \Rightarrow\ \boxed{q=6.0\times10^{-2}\ \text{C}}$$
Check: $q=\dfrac{|\Delta\Phi_B|}{R}=\dfrac{(0.80-0)(0.0375)}{0.50}=0.060$ C ✓ (the field reaches 0 at $t=4.0$ s).

## (d)
Only the component of $\vec B$ along the normal contributes: $\Phi_B=BA\cos60^\circ$.
$$|\mathcal E|=A\cos60^\circ\left|\frac{dB}{dt}\right|=(0.0375)(0.50)(0.20)\ \Rightarrow\ \boxed{|\mathcal E|=3.8\times10^{-3}\ \text{V}}$$
(half the value in (b)).

**Units check.** m²·T/s $=$ Wb/s $=$ V ✓; A·s $=$ C ✓.
**Limiting cases.** Normal perpendicular to $\vec B$ ($90^\circ$): no flux, so no emf ✓. Constant $B$: no emf, however large $B$ is ✓.

> **Points a reader would look for**
> - $\Phi_B=BA$ with the area converted correctly, units Wb (T·m²).
> - Faraday's law as a derivative of flux, $|\mathcal E|=A\,|dB/dt|$, then $I=\mathcal E/R$.
> - Lenz: name the flux direction, say it is **decreasing**, and say the induced field opposes the **change** (CR 2010 Q3, 2013 Q3: "opposes the field" is not accepted).
> - Tilted loop: $\cos\theta$ with $\theta$ measured from the normal (CR 2015 Q3).
