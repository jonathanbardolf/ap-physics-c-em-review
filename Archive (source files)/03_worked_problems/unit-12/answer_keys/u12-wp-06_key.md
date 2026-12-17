# u12-wp-06 — Answer key

**(a)** $I=\int_0^R J\,2\pi r\,dr=2\pi J_0\left(\tfrac{R^2}{2}-\tfrac{R^2}{3}\right)=\tfrac{\pi J_0R^2}{3}$:
$\boxed{J_0=\dfrac{3I}{\pi R^2}}$

**(b)** Ampère with circular loops, $B\,2\pi r=\mu_0 I_{enc}$.
(i) $I_{enc}=2\pi J_0\left(\tfrac{r^2}{2}-\tfrac{r^3}{3R}\right)$: $\boxed{B=\mu_0J_0\left(\dfrac r2-\dfrac{r^2}{3R}\right)}$
(ii) $I_{enc}=I=\pi J_0R^2/3$: $\boxed{B=\dfrac{\mu_0J_0R^2}{6r}}$
(iii) $I_{enc}=I-I=0$: $\boxed{B=0}$

**(c)(i)** $dB/dr=0\Rightarrow r=3R/4$: $\boxed{r=\tfrac34R,\quad B_{max}=\tfrac{3}{16}\mu_0J_0R}$
**(ii)** $B(R/2)=\mu_0J_0R(\tfrac14-\tfrac1{12})=\tfrac16\mu_0J_0R$ and $B(R)=\tfrac{\mu_0J_0R}{2}-\tfrac{\mu_0J_0R}{3}=\tfrac16\mu_0J_0R$. Equal (P and the surface lie symmetrically about the maximum at $3R/4$).
**(iii)** Values: $R/2$: $\tfrac16$; $3R/4$: $\tfrac3{16}$; $R$: $\tfrac16$; $2R$ (just inside): $\tfrac1{12}$, in units of $\mu_0J_0R$. Drops to 0 for $r>2R$.

![Key sketch of B versus r](../figures/u12-wp-06_key_a.svg)

**(d)** Field at P is counterclockwise (current out of page), so at P it points $+y$. Electron: $\vec F=-e\vec v\times\vec B$, $\hat z\times\hat y=-\hat x$, so $\vec F=+evB\hat x$.
$\boxed{F=\dfrac{e v\mu_0J_0R}{6}}$, **away from the axis** (P is on the $+x$ side). Check: electron moving out of the page is a current into the page, antiparallel to the wire current, so it is repelled.
