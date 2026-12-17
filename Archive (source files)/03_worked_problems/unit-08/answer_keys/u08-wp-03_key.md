# u08-wp-03 — Answer key

*Independent solution (SymPy).*

## (a) Field at O due to the arc

Start from $d\vec E=\dfrac{k\,dq}{r^2}\hat r$ (field points away from $dq$). Linear density $\lambda=\dfrac{Q}{\pi R/2}=\dfrac{2Q}{\pi R}$, $dq=\lambda R\,d\theta$, element at angle $\theta$ from $+x$, $0\le\theta\le\pi/2$. The field at $O$ points from the element toward $O$: components $-\cos\theta,-\sin\theta$.

$$E_x=-\int_0^{\pi/2}\frac{k\lambda}{R}\cos\theta\,d\theta=-\frac{k\lambda}{R},\qquad E_y=-\frac{k\lambda}{R}$$

$$\boxed{E_x=E_y=-\frac{2kQ}{\pi R^2},\qquad E=\frac{2\sqrt2\,kQ}{\pi R^2}\approx0.900\,\frac{kQ}{R^2}}$$
directed along $225^\circ$ (toward the third quadrant).

## (b) Cancelling charge

Needed field from $q_0$ at $O$: magnitude $\frac{2\sqrt2kQ}{\pi R^2}$ pointing along $+(1,1)$, i.e. away from $q_0$, so $q_0$ is **positive**.

$$\boxed{q_0=+\frac{2\sqrt2}{\pi}Q\approx+0.90\,Q}$$

## (c) Chord versus arc

$$\boxed{\text{Greater}}$$

The same charge $Q$ sits on the same side of $O$, spanning the same $90^\circ$ of directions, but every point of the chord is closer to $O$ ($R/\sqrt2\le r\le R$) than the arc's constant $R$. With $E\propto1/r^2$ each bit of charge contributes more along the symmetry axis, and the perpendicular parts cancel in both cases. (Heuristic: it is not a strict proof because the uniform-length charge on the chord is spread differently in angle; part (d) settles it quantitatively.)

## (d) Straight rod

$h=R/\sqrt2$, $\lambda_c=\dfrac{Q}{\sqrt2R}$, rod subtends $\phi=\pm\pi/4$ about the symmetry axis; transverse components cancel.

$$E=\frac{k\lambda_c}{h}\left(\sin\tfrac{\pi}{4}+\sin\tfrac{\pi}{4}\right)$$
$$\boxed{E_{\text{rod}}=\frac{\sqrt2\,kQ}{R^2}\approx1.41\,\frac{kQ}{R^2}}$$

Ratio $E_{\text{rod}}/E_{\text{arc}}=\pi/2\approx1.57>1$, confirming (c).
