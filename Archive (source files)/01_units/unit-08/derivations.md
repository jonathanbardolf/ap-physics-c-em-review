# Unit 8 derivations (exam-expected only)

Scope: CED 8.4 boundary (rod, ring, arc, infinite line) and 8.6 boundary (sphere, cylinder, plane). Disk on axis is out of scope. All results checked with SymPy. $k=1/4\pi\varepsilon_0$.

![Setup: rod with dq at x and point P on the bisector at height y; ring of radius R with point P on its axis at distance x, showing dE and the surviving component](figures/u08-deriv-rod-ring_setup.svg)

---
## u08-deriv-rod-bisector: finite rod on its perpendicular bisector, and the infinite line
Rod length $L$, uniform $\lambda=Q/L$ along $x\in[-L/2,L/2]$; point P at height $y$ on the bisector.
1. $dq=\lambda\,dx$, distance $r=\sqrt{x^2+y^2}$.
2. Symmetry: $x$-components from $\pm x$ cancel; keep $dE_y=\dfrac{k\lambda\,dx}{r^2}\cdot\dfrac{y}{r}$.
3. $E_y=k\lambda y\displaystyle\int_{-L/2}^{L/2}\frac{dx}{(x^2+y^2)^{3/2}}=k\lambda y\left[\frac{x}{y^2\sqrt{x^2+y^2}}\right]_{-L/2}^{L/2}$
$$\boxed{E=\frac{2k\lambda L}{y\sqrt{L^2+4y^2}}=\frac{kQ}{y\sqrt{y^2+L^2/4}}}$$
- Units: $kQ/(\text{m}\cdot\text{m})$ = N/C. ✓
- Limit $y\gg L$: $E\to kQ/y^2$ (point charge). ✓
- Limit $L\to\infty$: $\boxed{E=\dfrac{2k\lambda}{y}=\dfrac{\lambda}{2\pi\varepsilon_0 y}}$, the infinite line (matches Gauss below). ✓

## u08-deriv-rod-collinear: finite rod, point on its own line
Rod from $s=d$ to $s=d+L$ measured from P. All $dq$ push along the same line, so no cancellation.
$$E=\int_d^{d+L}\frac{k\lambda\,ds}{s^2}=k\lambda\left(\frac1d-\frac1{d+L}\right)\quad\Rightarrow\quad\boxed{E=\frac{kQ}{d(d+L)}}$$
- Units N/C ✓. Limit $d\gg L$: $kQ/d^2$ ✓. Note it is **not** $kQ/(d+L/2)^2$.

## u08-deriv-ring-axis: thin ring on its axis
Ring radius $R$, charge $Q$; P on axis at distance $x$ from centre.
1. Every $dq$ is at $r=\sqrt{x^2+R^2}$; perpendicular components cancel around the ring.
2. $dE_x=\dfrac{k\,dq}{r^2}\cos\theta$, $\cos\theta=x/r$; $x$ and $r$ are constant over the ring, so $\int dq=Q$.
$$\boxed{E_x=\frac{kQx}{(x^2+R^2)^{3/2}}}$$
- Limits: $x=0\Rightarrow E=0$ (symmetry) ✓; $x\gg R\Rightarrow kQ/x^2$ ✓. Maximum at $x=R/\sqrt2$.

## u08-deriv-arc-center: arc at its centre of curvature
Arc radius $R$, uniform $\lambda$, subtending angle $\phi$ symmetric about the $x$-axis.
1. $dq=\lambda R\,d\theta$, all at distance $R$.
2. Off-axis components cancel; keep $dE_x=\dfrac{k\lambda R\,d\theta}{R^2}\cos\theta$.
$$E=\frac{k\lambda}{R}\int_{-\phi/2}^{\phi/2}\cos\theta\,d\theta=\frac{2k\lambda}{R}\sin\frac{\phi}{2}$$
Semicircle ($\phi=\pi$): $\boxed{E=\dfrac{2k\lambda}{R}=\dfrac{2kQ}{\pi R^2}}$, pointing away from the arc's midpoint (for $Q>0$).
- Units: $k\lambda/R$ = N·m²/C² · C/m / m = N/C ✓. Limit: full circle $\phi=2\pi\Rightarrow E=0$ ✓.

---
## Gauss's-law recipe (what a reader rewards)
![Gaussian surfaces: concentric sphere radius r, coaxial cylinder radius r and length L with zero-flux caps, pillbox of face area A through a sheet](figures/u08-deriv-gauss_surfaces.svg)

1. State the symmetry and name the surface. 2. Say where $\vec E\parallel d\vec A$ (flux $=EA$) and where $\vec E\perp d\vec A$ (flux 0). 3. Find $q_{\text{enc}}$ (integrate if $\rho$ varies). 4. Solve. 5. Units + a limit.

## u08-deriv-gauss-sphere: sphere, radius $R$ (uniform, $\rho(r)$, thick shell)
Surface: concentric sphere radius $r$; $E$ radial and constant on it, so $\oint\vec E\cdot d\vec A=E\,4\pi r^2$.
- **Uniform $\rho$, $r<R$:** $q_{\text{enc}}=\rho\frac43\pi r^3=Q\frac{r^3}{R^3}$ $\Rightarrow\ \boxed{E=\dfrac{\rho r}{3\varepsilon_0}=\dfrac{kQr}{R^3}}$. $r\ge R$: $\boxed{E=kQ/r^2}$.
- **Non-uniform $\rho=Ar$, $r<R$:** $q_{\text{enc}}=\int_0^r As\cdot4\pi s^2\,ds=\pi Ar^4$ $\Rightarrow\ \boxed{E=\dfrac{Ar^2}{4\varepsilon_0}}$; outside, $Q=\pi AR^4$ and $E=kQ/r^2$.
- **Thick shell $a<r<b$, uniform $\rho$:** $q_{\text{enc}}=\rho\frac43\pi(r^3-a^3)$ $\Rightarrow\ \boxed{E=\dfrac{\rho(r^3-a^3)}{3\varepsilon_0r^2}}$; $E=0$ for $r<a$ (no charge enclosed).
- Units: $\rho r/\varepsilon_0$ = (C/m³)(m)/(C²/N·m²) = N/C ✓ ($A$ has units C/m⁴).
- Limits: $\rho=Ar$ inside and outside agree at $r=R$ ($AR^2/4\varepsilon_0$) ✓; thick shell with $a\to0$ gives the solid result ✓.

## u08-deriv-gauss-cylinder: long cylinder, radius $R$ (uniform, $\rho(r)$, thick shell, line)
Surface: coaxial cylinder radius $r$, length $L$. $E$ radial: flux $E\,2\pi rL$ through the curved side, **0** through the caps.
- **Line charge $\lambda$ (or any $r>R$, $\lambda$ = charge per length):** $E\,2\pi rL=\lambda L/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\lambda}{2\pi\varepsilon_0 r}=\dfrac{2k\lambda}{r}}$.
- **Uniform $\rho$, $r<R$:** $q_{\text{enc}}=\rho\pi r^2L$ (fraction $r^2/R^2$, not $r^3/R^3$) $\Rightarrow\ \boxed{E=\dfrac{\rho r}{2\varepsilon_0}}$.
- **Non-uniform $\rho=Ar$, $r<R$:** $q_{\text{enc}}=\int_0^r As\cdot2\pi sL\,ds=\frac23\pi ALr^3\Rightarrow\boxed{E=\dfrac{Ar^2}{3\varepsilon_0}}$.
- **Thick shell $a<r<b$, uniform $\rho$:** $q_{\text{enc}}=\rho\pi(r^2-a^2)L\Rightarrow\boxed{E=\dfrac{\rho(r^2-a^2)}{2\varepsilon_0 r}}$.
- Units N/C ✓ ($L$ cancels, as it must for an infinite cylinder).
- Limit: uniform case at $r=R$ gives $\rho R/2\varepsilon_0=\lambda/(2\pi\varepsilon_0R)$ with $\lambda=\rho\pi R^2$, matching the outside field ✓.

## u08-deriv-gauss-plane: infinite sheet and slab
Surface: pillbox (cylinder) of face area $A$ straddling the plane, faces parallel to it. $E\perp$ the plane, so flux $EA$ through each face, 0 through the side.
- **Thin non-conducting sheet $\sigma$:** both faces carry flux: $2EA=\sigma A/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\sigma}{2\varepsilon_0}}$, independent of distance.
- **Slab thickness $2h$, uniform $\rho$** (pillbox faces at $\pm x$): $2EA=\rho(2x)A/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\rho x}{\varepsilon_0}}\ (|x|<h)$; outside $E=\rho h/\varepsilon_0$.
- **Slab with $\rho=B|x|$:** $q_{\text{enc}}=2\int_0^xBs\,A\,ds=BAx^2\Rightarrow\boxed{E=\dfrac{Bx^2}{2\varepsilon_0}}$.
- Units: $\sigma/\varepsilon_0$ = (C/m²)/(C²/N·m²) = N/C ✓.
- Limit: slab outside field $\rho h/\varepsilon_0=\sigma_{\text{eff}}/2\varepsilon_0$ with $\sigma_{\text{eff}}=2h\rho$ (a thin slab looks like a sheet) ✓.

## u08-deriv-conductor-surface: just outside a conductor
Pillbox with one face just outside the metal (area $A$), one face inside the metal.
1. Inside the conductor $E=0$ (electrostatic equilibrium) → no flux through the inner face.
2. Just outside, $\vec E\perp$ surface (else charges would slide) → no flux through the side.
3. $EA=\sigma A/\varepsilon_0\Rightarrow\boxed{E=\dfrac{\sigma}{\varepsilon_0}}$.
- Why twice the sheet value: all the flux leaves through **one** face. (A conductor plate's charge splits $\sigma/2$ per face if you quote "total" $\sigma$; always use the density on the face you are next to.)
- Check: conducting sphere radius $R$, $\sigma=Q/4\pi R^2$ gives $\sigma/\varepsilon_0=kQ/R^2$, the point-charge value at the surface ✓.
