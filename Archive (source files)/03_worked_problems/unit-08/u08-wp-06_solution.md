# u08-wp-06 — Solution

**Setup.** $\rho$ depends only on $r$, so the distribution is spherically symmetric: $\vec E$ is radial and uniform in magnitude on any concentric sphere. Use a concentric Gaussian sphere of radius $r$; $\oint\vec E\cdot d\vec A=E(4\pi r^2)$. Because $\rho$ varies, $q_{\text{enc}}$ must be built from thin shells $dV=4\pi s^2\,ds$ (use a dummy variable $s$ for the integration, $r$ for the limit).

## (a)
$$Q=\int_0^R\rho_0\left(1-\frac{s}{R}\right)4\pi s^2\,ds=4\pi\rho_0\left[\frac{R^3}{3}-\frac{R^3}{4}\right]\quad\Rightarrow\quad\boxed{Q=\frac{\pi\rho_0R^3}{3}}$$

## (b)
$$q_{\text{enc}}(r)=4\pi\rho_0\left(\frac{r^3}{3}-\frac{r^4}{4R}\right)$$
$$E(4\pi r^2)=\frac{q_{\text{enc}}}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E(r)=\frac{\rho_0}{\varepsilon_0}\left(\frac{r}{3}-\frac{r^2}{4R}\right)}\qquad(r<R)$$

## (c)
$$\frac{dE}{dr}=\frac{\rho_0}{\varepsilon_0}\left(\frac13-\frac{r}{2R}\right)=0\quad\Rightarrow\quad\boxed{r_{\max}=\frac{2R}{3}}$$
$$E_{\max}=\frac{\rho_0}{\varepsilon_0}\left(\frac{2R}{9}-\frac{R}{9}\right)=\boxed{\frac{\rho_0R}{9\varepsilon_0}}$$
($d^2E/dr^2=-\rho_0/(2\varepsilon_0R)<0$, so it is a maximum.) The maximum is *inside* the sphere: beyond $2R/3$ the extra charge added per shell is too small to keep up with the growing $4\pi r^2$.

## (d)
$q_{\text{enc}}=Q$ for $r>R$:
$$E(4\pi r^2)=\frac{\pi\rho_0R^3}{3\varepsilon_0}\quad\Rightarrow\quad\boxed{E(r)=\frac{\rho_0R^3}{12\varepsilon_0r^2}}\qquad(r>R)$$
At $r=R$: outside gives $\rho_0R/(12\varepsilon_0)$; inside gives $\frac{\rho_0}{\varepsilon_0}\left(\frac R3-\frac R4\right)=\frac{\rho_0R}{12\varepsilon_0}$. ✓ Continuous (no surface charge; in fact $\rho(R)=0$).

## (e)
**(i)** $\boxed{\text{Greater.}}$ Both spheres have the same total $Q$, but the nonuniform one has its charge concentrated toward the centre (density largest at $r=0$, zero at $R$). So a Gaussian sphere of radius $R/2$ encloses **more** charge for the nonuniform sphere, and with the same Gaussian area $4\pi(R/2)^2$, Gauss's law gives a larger $E$.

**(ii)** Uniform sphere: $E_u=\dfrac{kQr}{R^3}=\dfrac{Qr}{4\pi\varepsilon_0R^3}=\dfrac{\rho_0r}{12\varepsilon_0}$. At $r=R/2$:
$$E_{nu}=\frac{\rho_0R}{\varepsilon_0}\left(\frac16-\frac1{16}\right)=\frac{5\rho_0R}{48\varepsilon_0},\qquad E_u=\frac{\rho_0R}{24\varepsilon_0}\quad\Rightarrow\quad\boxed{\frac{E_{nu}}{E_u}=\frac52}$$

**(iii)** $E_{nu}-E_u=\dfrac{\rho_0}{\varepsilon_0}\left(\dfrac r4-\dfrac{r^2}{4R}\right)=\dfrac{\rho_0\,r(R-r)}{4\varepsilon_0R}>0$ for $0<r<R$, so they are **not equal inside**; they become equal at $r=R$ and **remain equal for all $r\ge R$**, because outside, each acts as a point charge $Q$ at the centre.

## (f)
![E(r): nonuniform sphere rises steeply to a maximum rho0 R/(9 eps0) at 2R/3, then falls to rho0 R/(12 eps0) at R; the uniform sphere rises linearly to the same value at R; both then fall together as 1/r^2](figures/u08-wp-06_E-vs-r.svg)

**Units check.** $\rho_0R^3$ is C ✓; $\rho_0r/\varepsilon_0$: $(\text{C/m}^3)(\text{m})/(\text{C}^2/\text{N·m}^2)=\text{N/C}$ ✓.
**Limiting cases.** $r\to0$: $E\approx\rho_0r/(3\varepsilon_0)$, the uniform-sphere result for density $\rho_0$, correct because near the centre $\rho\approx\rho_0$. ✓ $r\gg R$: $E\to kQ/r^2$. ✓

> **Points a reader would look for**
> - Gaussian sphere justified by spherical symmetry.
> - $q_{\text{enc}}=\int\rho\,4\pi s^2\,ds$ with limits $0\to r$ (inside) and $0\to R$ (total); not $\rho\cdot\frac43\pi r^3$.
> - Correct $E(r)$ with $4\pi r^2$ in the denominator.
> - Maximum by setting $dE/dr=0$.
> - Comparison justified by **enclosed charge** at equal Gaussian area.
> - Sketch: maximum inside at $2R/3$, continuous at $R$, common $1/r^2$ tail.
