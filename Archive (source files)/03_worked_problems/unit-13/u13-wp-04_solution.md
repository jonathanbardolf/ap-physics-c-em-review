# u13-wp-04 — Solution

**Setup.** The circuit is rod + rails + $R$. As the rod moves right, the enclosed area grows at rate $Lv$, so $|\mathcal E|=BLv$, $I=BLv/R$, and the field pushes on the current in the rod with $F=ILB=B^2L^2v/R$, opposing the motion. Axes: $+x$ right, $+y$ up (toward the top rail), $+z$ out of the page; $\vec B=-B\hat z$.

## (a)
$\boxed{\text{Toward the top rail (up the rod).}}$ The flux into the page through the circuit grows as the area grows. The induced current makes a field out of the page inside the circuit to oppose this increase, so the current is counterclockwise: up through the rod. (Same answer from the force on charges in the rod: $\vec v\times\vec B=\hat x\times(-\hat z)=+\hat y$.)

## (b)
$$I_0=\frac{BLv_0}{R}=\frac{(0.60)(0.25)(4.0)}{0.30}\ \Rightarrow\ \boxed{I_0=2.0\ \text{A}},\qquad F_0=I_0LB=(2.0)(0.25)(0.60)\ \Rightarrow\ \boxed{F_0=0.30\ \text{N, to the left}}$$
Direction: $I\,L\hat y\times(-B\hat z)=-ILB\,\hat x$.

## (c)
**(i)** The magnetic force is the only horizontal force:
$$m\frac{dv}{dt}=-\frac{B^2L^2}{R}v$$
**(ii)** Separate variables: $\displaystyle\int_{v_0}^{v}\frac{dv'}{v'}=-\frac{B^2L^2}{mR}\int_0^t dt'$, so
$$\boxed{v(t)=v_0e^{-t/\tau},\quad \tau=\frac{mR}{B^2L^2}}\qquad \tau=\frac{(0.050)(0.30)}{(0.60)^2(0.25)^2}\ \Rightarrow\ \boxed{\tau=0.67\ \text{s}}$$

## (d)
$$x=\int_0^\infty v_0e^{-t/\tau}dt=v_0\tau=(4.0)(0.667)\ \Rightarrow\ \boxed{x=2.7\ \text{m}}$$
The rod never quite stops, but it covers a finite distance.

## (e)
All the kinetic energy goes into the resistor: $Q=\tfrac12mv_0^2=\tfrac12(0.050)(4.0)^2\ \Rightarrow\ \boxed{Q=0.40\ \text{J}}$.
Check by integration: $\int_0^\infty I^2R\,dt=\dfrac{B^2L^2v_0^2}{R}\cdot\dfrac{\tau}{2}=0.40$ J ✓.

Charge: $q=\int I\,dt=\dfrac{BL}{R}\int v\,dt=\dfrac{BLx}{R}=\dfrac{(0.60)(0.25)(2.67)}{0.30}\ \Rightarrow\ \boxed{q=1.3\ \text{C}}$.
Check with impulse: $\int F\,dt=BL\,q=mv_0\Rightarrow q=\dfrac{mv_0}{BL}=1.33$ C ✓.

**Units check.** $B^2L^2v/R$ is a force, so $B^2L^2/R$ is N·s/m $=$ kg/s, and $m/(\text{kg/s})=$ s ✓.
**Limiting cases.** $R\to\infty$ (open circuit): $\tau\to\infty$, the rod coasts forever ✓. Heavier rod: longer $\tau$, farther travel ✓.

> **Points a reader would look for**
> - $\mathcal E=BLv$ from the changing area, $I=\mathcal E/R$, $F=ILB$.
> - Newton's second law with the magnetic force as the only horizontal force; the differential equation shown, not just the answer (CR 2012 Q3).
> - Correct separation and limits giving an exponential with $\tau=mR/B^2L^2$.
> - Energy: dissipated heat equals the initial kinetic energy.
