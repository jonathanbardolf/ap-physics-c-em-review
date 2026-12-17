# u12-wp-04 — Solution

## (a)
**(i)** A rectangle $abcd$ with side $ab$ (length $h$) inside the solenoid, parallel to the axis, and side $cd$ outside; sides $bc$ and $da$ cross the windings perpendicular to the axis. The rectangle is shorter than the solenoid and away from its ends (CR 2019 Set 1 Q3: many students could not draw this loop).

![Amperian rectangle on the solenoid cross-section: side ab of length h inside along the axis, side cd outside, short sides crossing the windings](figures/u12-wp-04_key_a1.svg)

**(ii)** Around the rectangle:
- $ab$ (inside): $\vec B$ is uniform and parallel to the side, giving $Bh$.
- $cd$ (outside): $B\approx0$ for an ideal solenoid, giving 0.
- $bc$, $da$: $\vec B\perp d\vec\ell$ inside, $B=0$ outside, giving 0.

The loop encloses $nh$ turns, each carrying $I$, with $n=N/\ell$:
$$\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}\ \Rightarrow\ Bh=\mu_0(nh)I\ \Rightarrow\ \boxed{B=\mu_0nI=\frac{\mu_0NI}{\ell}}$$
$$n=\frac{800}{0.50}=1600\ \text{m}^{-1},\qquad B=(4\pi\times10^{-7})(1600)(2.5)\ \Rightarrow\ \boxed{B=5.0\times10^{-3}\ \text{T}}$$

**(iii)** $\boxed{\text{To the right.}}$ A top wire (current out of the page) makes a counterclockwise field; directly below it, at the axis, that field points right. A bottom wire (current into the page) makes a clockwise field; directly above it, the field also points right. Every turn contributes the same way, so the field along the whole axis points right.

## (b)
**(i)** Split $\vec v$ into $v_\parallel=v\cos30^\circ=1.73\times10^6$ m/s along $\vec B$ and $v_\perp=v\sin30^\circ=1.0\times10^6$ m/s perpendicular to it. Only $v_\perp$ gives a force ($|q|v_\perp B$, perpendicular to both), so the motion is uniform circular in the plane perpendicular to the axis, while $v_\parallel$ is unchanged: **a helix (spiral) wrapped around a line parallel to the axis**, at constant speed.

**(ii)**
$$r=\frac{m_ev_\perp}{eB}=\frac{(9.11\times10^{-31})(1.0\times10^6)}{(1.60\times10^{-19})(5.03\times10^{-3})}\ \Rightarrow\ \boxed{r=1.1\times10^{-3}\ \text{m}=1.1\ \text{mm}}$$
$$T=\frac{2\pi r}{v_\perp}=\frac{2\pi m_e}{eB}\ \Rightarrow\ \boxed{T=7.1\times10^{-9}\ \text{s}}$$
**(iii)** The pitch:
$$p=v_\parallel T=(1.73\times10^6)(7.11\times10^{-9})\ \Rightarrow\ \boxed{p=1.2\times10^{-2}\ \text{m}=1.2\ \text{cm}}$$
(About 20 turns of the spiral before reaching the end, 25 cm away.)

## (c)
**(i)** Amperian loop: a circle of radius $r$ centred on the toroid's centre, inside the windings. By symmetry $B$ is the same everywhere on it and tangent to it. The circle passes through the hole of every turn once, so it encloses current $NI$:
$$B(2\pi r)=\mu_0NI\ \Rightarrow\ \boxed{B=\frac{\mu_0NI}{2\pi r}}$$
**(ii)** $\mu_0NI/2\pi=(2\times10^{-7})(800)(2.5)=4.0\times10^{-4}$ T·m:
$$\boxed{B_{\max}=B(a)=4.0\times10^{-3}\ \text{T},\qquad B_{\min}=B(b)=2.9\times10^{-3}\ \text{T}}$$
**(iii)** $\boxed{B=0}$ for both. A circle with $r<a$ encloses no current. A circle with $r>b$ is crossed by each turn twice, once going up (inner side) and once going down (outer side), so $I_{\text{enc}}=NI-NI=0$. By symmetry $B$ is uniform around each circle, so $B=0$.

**Units check.** $\text{T}\cdot\text{m/A}\cdot\text{m}^{-1}\cdot\text{A}=\text{T}$ ✓; $\text{m/s}\cdot\text{s}=\text{m}$ ✓.
**Limiting cases.** Toroid with $b-a\ll a$: $B\approx\mu_0NI/(2\pi a)=\mu_0nI$ with $n=N/(2\pi a)$, the solenoid result ✓. Electron fired along the axis ($30^\circ\to0^\circ$): $v_\perp=0$, $r=0$, a straight line ✓.

> **Points a reader would look for**
> - Rectangle drawn with one long side inside, along the axis; why the other three sides give zero.
> - $I_{\text{enc}}=nhI$ (turns per metre), not $NI$ for the whole solenoid.
> - Direction from the current, not from the "winding" (CR 2019 Set 1 Q3).
> - $v_\perp$ for the radius, $v_\parallel$ for the pitch; period independent of speed.
> - Toroid: $B\propto1/r$, and zero outside because the enclosed current cancels.
