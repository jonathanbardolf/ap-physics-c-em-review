# u12-wp-08 — Answer key

**Part A(i)** $d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\vec\ell\times\hat r}{r^2}$. Every element is $\perp\hat r$, distance $\sqrt{R^2+z^2}$; only the axial component survives, factor $R/\sqrt{R^2+z^2}$; $\oint d\ell=2\pi R$:
$\boxed{B_1=\dfrac{\mu_0IR^2}{2\,(R^2+z^2)^{3/2}}}$

**A(ii)** Loops at $z=\pm R/2$, currents in the same sense, so fields add on the axis (all along the same direction):
$B(z)=\dfrac{\mu_0IR^2}{2}\left[\left(R^2+(z-\tfrac R2)^2\right)^{-3/2}+\left(R^2+(z+\tfrac R2)^2\right)^{-3/2}\right]$
Key values in $\mu_0I/R$: $z=0$: $0.716$; $\pm R/2$: $0.677$; $\pm R$: $0.443$; $\pm2R$: $0.111$. Symmetric, maximum at $O$ and very flat there ($d^2B/dz^2=0$), falling smoothly, never zero.

![Key sketch of B versus z](../figures/u12-wp-08_key_a2.svg)

**Part B** $B_O=\left(\tfrac45\right)^{3/2}\mu_0I/R=\dfrac{8\sqrt5}{25}\dfrac{\mu_0I}{R}$. $v\perp B$: $evB=mv^2/r$:
$\boxed{r=\dfrac{mv}{eB_O}=\left(\dfrac54\right)^{3/2}\dfrac{mvR}{e\mu_0I}=\dfrac{5\sqrt5}{8}\dfrac{mvR}{e\mu_0I}\approx1.40\dfrac{mvR}{e\mu_0I}}$

## Points (10 pt, own scheme)
| Part | Criterion | Pts |
|---|---|---|
| A(i) | Starts from Biot–Savart or equivalent | 1 |
| | Distance $\sqrt{R^2+z^2}$ and perpendicularity | 1 |
| | Axial component factor $R/\sqrt{R^2+z^2}$ | 1 |
| | Integrates ($2\pi R$) | 1 |
| | Correct final expression | 1 |
| A(ii) | Symmetric about $z=0$, maximum at $O$ | 1 |
| | Flat/rounded top, no dip or zero; value about 0.72 at $O$ | 1 |
| | Falls monotonically to about 0.11 at $\pm2R$, smooth, positive | 1 |
| B | $r=mv/(eB)$ with force equation | 1 |
| | Correct $B_O$ substituted, correct final | 1 |
| **Total** | | **10** |
