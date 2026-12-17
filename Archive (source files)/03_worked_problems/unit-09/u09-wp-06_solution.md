# u09-wp-06 — Solution

**Setup.** Spherical symmetry, so use a concentric Gaussian sphere of radius $r$, on which $\vec E$ is radial and has constant magnitude: $E\,4\pi r^2=Q_{\text{enc}}/\varepsilon_0$. Because $\rho$ varies, $Q_{\text{enc}}=\int_0^r\rho\,4\pi r'^2\,dr'$ (thin shells of volume $4\pi r'^2dr'$). Then find $V$ by integrating $-\int E\,dr$ inward from infinity, region by region.

## (a)
$$Q=\int_0^R\rho_0\frac{r}{R}\,4\pi r^2\,dr=\frac{4\pi\rho_0}{R}\cdot\frac{R^4}{4}\quad\Rightarrow\quad\boxed{Q=\pi\rho_0R^3}$$
The shell carries $-Q$, so the net charge of the whole system is zero.

## (b)
**$r<R$:** $Q_{\text{enc}}=\dfrac{\pi\rho_0r^4}{R}$, so $E\cdot4\pi r^2=\dfrac{\pi\rho_0r^4}{\varepsilon_0R}\Rightarrow\boxed{E=\dfrac{\rho_0r^2}{4\varepsilon_0R}}$ (outward).
**$R<r<2R$:** $Q_{\text{enc}}=Q$: $\boxed{E=\dfrac{Q}{4\pi\varepsilon_0r^2}=\dfrac{\rho_0R^3}{4\varepsilon_0r^2}}$ (outward). At $r=R$ both give $\rho_0R/(4\varepsilon_0)$ ✓.
**$r>2R$:** $Q_{\text{enc}}=0$: $\boxed{E=0}$.

## (c)
**$r\ge2R$:** $E=0$ all the way from infinity, so $\boxed{V=0}$.

**$R\le r\le2R$:**
$$V(r)=0-\int_{2R}^{r}\frac{\rho_0R^3}{4\varepsilon_0r'^2}\,dr'\quad\Rightarrow\quad\boxed{V=\frac{\rho_0R^3}{4\varepsilon_0}\left(\frac1r-\frac1{2R}\right)},\qquad V(R)=\frac{\rho_0R^2}{8\varepsilon_0}$$

**$r\le R$:**
$$V(r)=\frac{\rho_0R^2}{8\varepsilon_0}-\int_R^{r}\frac{\rho_0r'^2}{4\varepsilon_0R}\,dr'\quad\Rightarrow\quad\boxed{V=\frac{\rho_0R^2}{8\varepsilon_0}+\frac{\rho_0\left(R^3-r^3\right)}{12\varepsilon_0R}}$$
At $r=0$: $V(0)=\dfrac{\rho_0R^2}{\varepsilon_0}\left(\dfrac18+\dfrac1{12}\right)=\boxed{\dfrac{5\rho_0R^2}{24\varepsilon_0}}$ ✓.

## (d)
![V(r): decreasing from 5 rho0 R^2/24 eps0 at r = 0 (flat top), through rho0 R^2/8 eps0 at R, to zero at 2R, zero beyond. A dashed curve for a uniform sphere of the same charge starts higher, at rho0 R^2/4 eps0, and joins the solid curve at r = R](figures/u09-wp-06_V-vs-r.svg)

Features: zero slope at $r=0$ ($E(0)=0$); $V$ continuous and smooth at $R$ (no surface charge there); a corner at $2R$, where $E$ drops to zero; $V=0$ for $r\ge2R$.

## (e)
For $r<2R$, $\vec E$ points outward, so the force on the negative particle points **inward**: it speeds up all the way to the center, moving from $V=0$ to $V(0)$:
$$\tfrac12mv^2=-(-q)\,[V(0)-0]=\frac{5q\rho_0R^2}{24\varepsilon_0}\quad\Rightarrow\quad\boxed{v=\sqrt{\frac{5q\rho_0R^2}{12\varepsilon_0m}}}$$

## (f)
**(i)** $\boxed{\text{Greater.}}$ Outside $r=R$ the two spheres (with the same shell) produce the same field, so $V(R)$ is the same. Inside, the uniform sphere has more of its charge near the center, so a Gaussian sphere of radius $r<R$ encloses **more** charge ($Qr^3/R^3$ versus $Qr^4/R^4$) and the outward field is stronger. Since $V(0)=V(R)+\int_0^RE\,dr$, a stronger interior field gives a larger rise to the center.

**(ii)** Uniform: $E=\dfrac{Qr}{4\pi\varepsilon_0R^3}$ inside, $\int_0^RE\,dr=\dfrac{Q}{8\pi\varepsilon_0R}=\dfrac{\rho_0R^2}{8\varepsilon_0}$.
$$\boxed{V_{\text{uniform}}(0)=\frac{\rho_0R^2}{8\varepsilon_0}+\frac{\rho_0R^2}{8\varepsilon_0}=\frac{\rho_0R^2}{4\varepsilon_0}=\frac{6\rho_0R^2}{24\varepsilon_0}}>\frac{5\rho_0R^2}{24\varepsilon_0}\ ✓$$

**Units check.** $\rho_0R^2/\varepsilon_0$: $(\text{C/m}^3)(\text{m}^2)(\text{N·m}^2/\text{C}^2)=\text{N·m/C}=\text{V}$ ✓.
**Limiting case / superposition check.** At the center, $V(0)=k\displaystyle\int\frac{dq}{r}-\frac{kQ}{2R}=k\int_0^R\frac{\rho_0(r/R)4\pi r^2dr}{r}-\frac{\rho_0R^2}{8\varepsilon_0}=\frac{\rho_0R^2}{3\varepsilon_0}-\frac{\rho_0R^2}{8\varepsilon_0}=\frac{5\rho_0R^2}{24\varepsilon_0}$ ✓. Removing the shell would raise $V$ by the constant $\rho_0R^2/(8\varepsilon_0)$ everywhere inside $2R$ and leave $E$ unchanged there ✓.

> **Points a reader would look for**
> - $Q_{\text{enc}}=\int\rho\,4\pi r^2dr$, with the upper limit $r$ inside and $R$ outside.
> - Gaussian surface named and justified by symmetry.
> - $V$ integrated inward from the reference, using the right $E(r)$ in each region and carrying $V(2R)$, $V(R)$ across.
> - Sketch: continuous $V$, zero slope at the center, zero outside $2R$.
> - Sign logic for a negative charge (it gains $K$ moving to higher $V$).
> - Comparison argued from enclosed charge and the stronger interior field.
