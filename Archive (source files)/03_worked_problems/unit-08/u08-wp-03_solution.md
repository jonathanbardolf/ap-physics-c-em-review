# u08-wp-03 — Solution

**Setup.** Linear density $\lambda=\dfrac{Q}{\pi R/2}=\dfrac{2Q}{\pi R}$. An element at angle $\theta$ has $dq=\lambda R\,d\theta$, is a distance $R$ from $O$, and (being positive) pushes on $O$ in the direction **away** from itself, i.e. along $-(\cos\theta,\sin\theta)$. No component cancels (all elements are in one quadrant), so both components must be integrated.

## (a)
$$d\vec E=\frac{k\,dq}{R^2}\,(-\cos\theta,\,-\sin\theta)=\frac{k\lambda}{R}(-\cos\theta,-\sin\theta)\,d\theta$$
$$E_x=-\frac{k\lambda}{R}\int_0^{\pi/2}\cos\theta\,d\theta=-\frac{k\lambda}{R},\qquad E_y=-\frac{k\lambda}{R}\int_0^{\pi/2}\sin\theta\,d\theta=-\frac{k\lambda}{R}$$
$$\boxed{E_x=E_y=-\frac{2kQ}{\pi R^2},\qquad |\vec E|=\frac{2\sqrt2\,kQ}{\pi R^2}\approx0.90\,\frac{kQ}{R^2}}$$
directed toward the third quadrant along $y=x$ (away from the arc's midpoint), as symmetry about $y=x$ requires.

## (b)
$q_0$ must create a field at $O$ along $+45^\circ$ of magnitude $|\vec E_{\text{arc}}|$. A **positive** charge at $225^\circ$ pushes $O$ away from itself, i.e. toward $45^\circ$. ✓
$$\frac{kq_0}{R^2}=\frac{2\sqrt2\,kQ}{\pi R^2}\quad\Rightarrow\quad\boxed{q_0=+\frac{2\sqrt2}{\pi}Q\approx+0.90\,Q}$$

## (c)
$\boxed{\text{Greater.}}$ The chord spans exactly the same range of directions as seen from $O$ (from the $+x$ axis to the $+y$ axis), so the amount of cancellation between perpendicular components is similar, but every point of the chord except its ends is **closer** to $O$ than $R$ (as close as $R/\sqrt2$ at its midpoint), and the field of each piece grows as $1/r^2$. Same total charge, nearer on average, so a larger field.

## (d)
The chord has length $\ell=\sqrt2R$, $\lambda'=Q/(\sqrt2R)$, and $O$ lies on its perpendicular bisector at distance $y_0=R/\sqrt2$ from its midpoint. Let $s$ be the position along the rod from its midpoint; components along the rod cancel in pairs, the perpendicular parts add:
$$E=\int_{-\ell/2}^{\ell/2}\frac{k\lambda'\,ds}{s^2+y_0^2}\cdot\frac{y_0}{\sqrt{s^2+y_0^2}}=\frac{k\lambda'\ell}{y_0\sqrt{y_0^2+\ell^2/4}}=\frac{kQ}{(R/\sqrt2)\sqrt{R^2/2+R^2/2}}$$
$$\boxed{E_{\text{rod}}=\frac{\sqrt2\,kQ}{R^2}\approx1.41\,\frac{kQ}{R^2}}\qquad\frac{E_{\text{rod}}}{E_{\text{arc}}}=\frac{\pi}{2}\approx1.57>1\ \checkmark$$
directed along $y=x$ toward the third quadrant, like the arc's.

**Units check.** $kQ/R^2$: $(\text{N·m}^2/\text{C}^2)(\text{C})/\text{m}^2=\text{N/C}$. ✓
**Limiting cases.** Extending the same integral to a semicircle ($0$ to $\pi$) gives $E_x=0$, $|E_y|=2k\lambda/R$, the known semicircle result. ✓ A full circle ($0$ to $2\pi$) gives zero. ✓ Squeezing the arc to a tiny angle $\Delta\theta$ around $45^\circ$ gives $k(\lambda R\Delta\theta)/R^2=kQ/R^2$, a point charge. ✓

> **Points a reader would look for**
> - $\vec E=k\int dq\,\hat r/r^2$ with $dq=\lambda R\,d\theta$ and $\lambda=2Q/(\pi R)$ (arc length $\pi R/2$, not $\pi R$).
> - Both components integrated with limits $0$ to $\pi/2$; magnitude by Pythagoras; direction stated.
> - Sign of $q_0$ argued from direction, magnitude matched.
> - Comparison justified by distance (closer) with equal angular spread, not "a rod is stronger".
> - Perpendicular-bisector integral set up with $\cos$ factor $y_0/\sqrt{s^2+y_0^2}$ and correct limits.
