# u13-wp-06 — Solution

**Setup.** Axes: $+x$ right, $+y$ up, $+z$ out of the page; $\vec B=B\hat y$. Down the slope is $\hat s=(\cos\theta,-\sin\theta,0)$. The circuit (rod, rails, $R$) lies in the inclined plane, whose normal makes angle $\theta$ with the vertical. So only $B\cos\theta$, the component of $\vec B$ perpendicular to the rails' plane, threads the circuit.

## (a)
Let $x$ be the distance the rod has slid. The area of the circuit grows at rate $L\,dx/dt=Lv$, and the flux is $\Phi_B=B\cos\theta\cdot A$. So
$$|\mathcal E|=\frac{d\Phi_B}{dt}=B\cos\theta\,\frac{dA}{dt}=BLv\cos\theta\ \checkmark$$
(Equivalently, only the velocity component perpendicular to $\vec B$, $v\cos\theta$, produces a $\vec v\times\vec B$ force along the rod.)

## (b)
For positive charges in the rod: $\vec v\times\vec B=v(\cos\theta\hat x-\sin\theta\hat y)\times B\hat y=vB\cos\theta\,\hat z$. $\boxed{\text{Current in the rod flows out of the page.}}$

Force: $\vec F=I\vec L\times\vec B=IL\hat z\times B\hat y=-ILB\,\hat x$. $\boxed{\text{Horizontal, to the left}}$ (toward the uphill side). Its component along the slope is $ILB\cos\theta$ **up** the slope (the other component presses the rod into the rails). This retarding force grows with $v$ (because $I\propto v$), so the net force down the slope shrinks as the rod speeds up, and the acceleration falls from $g\sin\theta$ toward zero.

## (c)
**(i)** $I=\dfrac{BLv\cos\theta}{R}$, so the up-slope magnetic component is $\dfrac{B^2L^2\cos^2\theta}{R}v$:
$$m\frac{dv}{dt}=mg\sin\theta-\frac{B^2L^2\cos^2\theta}{R}\,v$$
**(ii)** At terminal speed $dv/dt=0$:
$$\boxed{v_T=\frac{mgR\sin\theta}{B^2L^2\cos^2\theta}}=\frac{(0.20)(9.8)(0.40)(0.50)}{(0.80)^2(0.50)^2(0.75)}\ \Rightarrow\ \boxed{v_T=3.3\ \text{m/s}}$$
**(iii)** With $k=B^2L^2\cos^2\theta/R=0.12$ kg/s, the equation is $\dfrac{dv}{dt}=\dfrac{v_T-v}{\tau}$ with $\tau=m/k$. Separate: $\displaystyle\int_0^v\frac{dv'}{v_T-v'}=\int_0^t\frac{dt'}{\tau}$, so
$$\boxed{v(t)=v_T\left(1-e^{-t/\tau}\right)},\qquad \tau=\frac{mR}{B^2L^2\cos^2\theta}=\frac{0.20}{0.12}\ \Rightarrow\ \boxed{\tau=0.67\ \text{s}}$$
Check: initial slope $v_T/\tau=g\sin\theta=4.9$ m/s² ✓.

## (d)
**(i)** $e^{-t/\tau}=0.10\Rightarrow t=\tau\ln10\ \Rightarrow\ \boxed{t=1.5\ \text{s}}$ (1.54 s).
$$x=\int_0^t v\,dt'=v_T\left[t-\tau\left(1-e^{-t/\tau}\right)\right]=3.267\,[1.535-0.667(0.90)]\ \Rightarrow\ \boxed{x=3.1\ \text{m}}$$
**(ii)** Energy conservation: loss of gravitational energy $=$ kinetic energy gained $+$ heat. At this time $v=0.90v_T=2.94$ m/s.
$$Q=mgx\sin\theta-\tfrac12mv^2=(0.20)(9.8)(3.05)(0.50)-\tfrac12(0.20)(2.94)^2=2.99-0.86\ \Rightarrow\ \boxed{Q=2.1\ \text{J}}$$
(Integrating $I^2R$ over time gives the same 2.13 J.)

## (e)
At $v_T$: $P_{\text{grav}}=mgv_T\sin\theta=(0.20)(9.8)(3.267)(0.50)=3.20$ W. $P_R=\dfrac{(BLv_T\cos\theta)^2}{R}=\dfrac{(0.80\cdot0.50\cdot3.267\cdot0.866)^2}{0.40}=3.20$ W ✓. In symbols, using $v_T$: $\dfrac{B^2L^2\cos^2\theta\,v_T^2}{R}=\left(\dfrac{B^2L^2\cos^2\theta}{R}v_T\right)v_T=(mg\sin\theta)v_T$. The kinetic energy is constant, so all of gravity's work becomes heat.

## (f)
$\boxed{\text{Smaller.}}$ With $\vec B$ perpendicular to the rails, the full field threads the circuit and the full force $ILB$ acts up the slope. The emf for a given speed is larger (no $\cos\theta$), so the current is larger and the retarding force is larger, and balance with $mg\sin\theta$ occurs at a lower speed: $v_T=mgR\sin\theta/B^2L^2=2.45$ m/s.

**Units check.** $\dfrac{\text{kg·m/s}^2\cdot\Omega}{\text{T}^2\text{m}^2}$: since $B^2L^2v/R$ is a force (N), $B^2L^2/R$ is N·s/m, and N$/(\text{N·s/m})=$ m/s ✓.
**Limiting cases.** $\theta\to0$: $v_T\to0$ (no driving force) ✓. $\theta\to90^\circ$: rails vertical and parallel to $\vec B$, no flux change, $v_T\to\infty$ (free fall) ✓. $B\to0$: $\tau\to\infty$, $v=gt\sin\theta$ ✓.

> **Points a reader would look for**
> - Flux uses the component of $\vec B$ normal to the rails' plane ($\cos\theta$), in both the emf and the force component (CR 2015 Q3: wrong angle).
> - Both gravity and the magnetic force in Newton's second law (CR 2012 Q3: gravity left out; differential equation not shown).
> - Direction from the right-hand rule, stated with the reasoning, not just "RHR" (CR 2012 Q3, 2013 Q3).
> - Energy bookkeeping: heat $=$ gravitational loss $-$ kinetic gain.
