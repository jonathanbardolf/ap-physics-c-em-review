# u12-wp-03 — Solution

**Setup.** No Amperian loop has the symmetry needed for a finite segment or an arc, so Ampère's law can't give $B$ here (CR 2008 Q3: students who tried it lost the points). Use
$$d\vec B=\frac{\mu_0}{4\pi}\frac{I\,d\vec\ell\times\hat r}{r^2},$$
with $\hat r$ pointing from the current element to the field point. For every element in these problems $d\vec\ell\times\hat r$ points the same way, so the magnitudes can be added directly.

## (a)
Put the segment on the $x$-axis from $-L$ to $L$, $P$ at $(0,d)$. An element $dx$ at $x$ is a distance $r=\sqrt{x^2+d^2}$ from $P$. The angle $\phi$ between $d\vec\ell$ ($+x$) and $\hat r$ has $\sin\phi=d/r$.
$$dB=\frac{\mu_0I}{4\pi}\frac{dx\,\sin\phi}{r^2}=\frac{\mu_0I}{4\pi}\frac{d\,dx}{(x^2+d^2)^{3/2}}$$
$$B=\frac{\mu_0Id}{4\pi}\int_{-L}^{L}\frac{dx}{(x^2+d^2)^{3/2}}=\frac{\mu_0Id}{4\pi}\left[\frac{x}{d^2\sqrt{x^2+d^2}}\right]_{-L}^{L}\ \Rightarrow\ \boxed{B=\frac{\mu_0IL}{2\pi d\sqrt{L^2+d^2}}}$$
Direction: $d\vec\ell\times\hat r$ with $d\vec\ell$ to the right and $\hat r$ up toward $P$ gives $\hat x\times\hat y=\hat z$: **out of the page** (every element agrees).

## (b)
For $L\gg d$, $\sqrt{L^2+d^2}\to L$:
$$B\to\frac{\mu_0IL}{2\pi dL}=\frac{\mu_0I}{2\pi d}\ \checkmark$$
the same result Ampère's law gives for a long wire.

## (c)
Each side is a segment with $L=s/2$, viewed from its perpendicular bisector at $d=s/2$:
$$B_{\text{side}}=\frac{\mu_0I(s/2)}{2\pi(s/2)\sqrt{s^2/4+s^2/4}}=\frac{\mu_0I}{2\pi}\cdot\frac{\sqrt2}{s}$$
By symmetry all four sides give equal contributions in the same direction (for a counterclockwise current the centre is to the left of each side's current, and each side's field there is out of the page):
$$\boxed{B_C=4B_{\text{side}}=\frac{2\sqrt2\,\mu_0I}{\pi s},\ \text{out of the page}}$$
$$B_C=\frac{2\sqrt2(4\pi\times10^{-7})(5.0)}{\pi(0.100)}\ \Rightarrow\ \boxed{B_C=5.7\times10^{-5}\ \text{T}}$$

## (d)
Radial segments: every element points along the line to $O$, so $d\vec\ell\times\hat r=0$. They contribute nothing.

An arc of radius $\rho$ and angle $\theta$: every element is perpendicular to $\hat r$ at the same distance $\rho$, so
$$B=\frac{\mu_0I}{4\pi\rho^2}\int d\ell=\frac{\mu_0I(\rho\theta)}{4\pi\rho^2}=\frac{\mu_0I\theta}{4\pi\rho}.\qquad \theta=\frac{\pi}{2}:\ B=\frac{\mu_0I}{8\rho}$$
- Inner arc ($\rho=a$, counterclockwise around $O$): $\dfrac{\mu_0I}{8a}$, **out of the page**.
- Outer arc ($\rho=2a$, clockwise around $O$): $\dfrac{\mu_0I}{16a}$, **into the page**.
$$\boxed{B_O=\frac{\mu_0I}{8a}-\frac{\mu_0I}{16a}=\frac{\mu_0I}{16a},\ \text{out of the page}}$$
$$B_O=\frac{(4\pi\times10^{-7})(5.0)}{16(0.040)}\ \Rightarrow\ \boxed{B_O=9.8\times10^{-6}\ \text{T}}$$
The inner arc wins because it is closer.

**Units check.** $\dfrac{(\text{T}\cdot\text{m/A})\,\text{A}\cdot\text{m}}{\text{m}\cdot\text{m}}=\text{T}$ ✓.
**Limiting cases.** (a) $d\gg L$: $B\to\dfrac{\mu_0I(2L)}{4\pi d^2}$, the field of one short element ($I\,\Delta\ell/r^2$ form) ✓. (c) The same wire length $4s$ bent into a circle ($R=2s/\pi$) gives $B=\mu_0I/2R=\pi\mu_0I/4s$; the square's centre field is larger by $8\sqrt2/\pi^2\approx1.15$ ✓. This is plausible: every point of the circle is the same distance $R=2s/\pi\approx0.64s$ from the centre, while the square's nearest points (side midpoints, $s/2=0.5s$) are closer than $R$ and its farthest points (corners, $s/\sqrt2\approx0.71s$) are only slightly farther. Since $B\propto1/r^2$, being about 22% closer at the midpoints gains more than being about 10% farther at the corners loses, so a modestly larger square field (15%) is the right sign and size ✓. (d) Outer radius $\to\infty$: $B_O\to\mu_0I/8a$, the inner arc alone ✓.

> **Points a reader would look for**
> - Biot–Savart written with the cross product (or $\sin\phi$) and $r$ measured from the element to the point.
> - Correct $r=\sqrt{x^2+d^2}$, $\sin\phi=d/r$ and limits $-L$ to $L$.
> - Arc element $d\ell=\rho\,d\theta$ with each arc's own radius (CR 2008 Q3); radial leads contribute zero.
> - Directions from the right-hand rule, with opposite senses subtracted.
