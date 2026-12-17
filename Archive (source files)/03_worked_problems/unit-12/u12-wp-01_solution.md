# u12-wp-01 — Solution

**Setup.** In a uniform field, with $\vec v\perp\vec B$, the magnetic force $\vec F=q\vec v\times\vec B$ is always perpendicular to the velocity. It changes the direction of motion but never the speed, so it acts as a centripetal force of constant size $|q|vB$. Axes: $+x$ right, $+y$ up, $+z$ out of the page, so $\vec B=-B\hat z$.

## (a)
$$\vec F=q\vec v\times\vec B=q\,vB\,(\hat x\times(-\hat z))=+q\,vB\,\hat y$$
$\boxed{\text{Force toward }+y\text{ (up the page) at }O}$. Right-hand rule: fingers along $\vec v$ ($+x$), curl into $\vec B$ (into page), thumb points up; $q>0$, so no flip.

The force has constant magnitude $qvB$ and is always perpendicular to $\vec v$, so the speed stays constant and the force always points toward one fixed centre: the path is **a circular arc, curving counterclockwise (upward)**. The particle entered moving perpendicular to the edge, so it completes **a semicircle** and comes back out through the edge.

## (b)
**(i)** Newton's second law with the magnetic force as the centripetal force:
$$qvB=\frac{mv^2}{r}\ \Rightarrow\ r=\frac{mv}{qB}=\frac{(6.64\times10^{-27})(1.5\times10^6)}{(3.20\times10^{-19})(0.40)}\ \Rightarrow\ \boxed{r=7.8\times10^{-2}\ \text{m}=7.8\ \text{cm}}$$
**(ii)** Half a revolution: $t=\dfrac{\pi r}{v}=\dfrac{\pi m}{qB}=\dfrac{\pi(6.64\times10^{-27})}{(3.20\times10^{-19})(0.40)}\ \Rightarrow\ \boxed{t=1.6\times10^{-7}\ \text{s}}$
**(iii)** It leaves one diameter above $O$: $\boxed{2r=0.16\ \text{m}=16\ \text{cm, directly above }O}$, moving in the **$-x$-direction** (straight back out), with the same speed $1.5\times10^6$ m/s.

## (c)
**(i)** $\boxed{\text{Equal.}}$ The magnetic force is perpendicular to the velocity at every instant, so it does no work ($\vec F\cdot\vec v=0$). With no other forces, the work–energy theorem gives $\Delta K=0$.

**(ii)** The charge is negative, so the force at $O$ is reversed: **toward $-y$, the electron curves downward (clockwise)**.
$$r_e=\frac{m_ev}{eB}=\frac{(9.11\times10^{-31})(1.5\times10^6)}{(1.60\times10^{-19})(0.40)}\ \Rightarrow\ \boxed{r_e=2.1\times10^{-5}\ \text{m}}$$
about 3600 times smaller than the alpha's circle (much smaller $m/|q|$).

**Units check.** $\dfrac{\text{kg}\cdot\text{m/s}}{\text{C}\cdot\text{T}}=\dfrac{\text{kg}\cdot\text{m/s}}{\text{C}\cdot\text{N}/(\text{A}\cdot\text{m})}=\dfrac{\text{kg}\cdot\text{m}^2}{\text{N}\cdot\text{s}^2}=\text{m}$ ✓; $\dfrac{\text{kg}}{\text{C}\cdot\text{T}}=\text{s}$ ✓.
**Limiting cases.** $B\to0$: $r\to\infty$, a straight line ✓. Doubling $v$ doubles $r$ but leaves $t=\pi m/qB$ unchanged: the period does not depend on speed ✓.

> **Points a reader would look for**
> - Force direction from $\vec v\times\vec B$ with the sign of $q$ (and the flip for the electron).
> - "Circular" or "semicircular", not just "curved" (CR 2019 Set 2 Q3).
> - $qvB=mv^2/r$ set up explicitly, then numbers with units.
> - No work by the magnetic force, so constant speed and kinetic energy.
