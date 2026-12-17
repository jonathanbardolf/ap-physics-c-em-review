# u08-wp-05 — Solution

## (a) Line charge alone
**Surface:** a coaxial cylinder of radius $s$ and length $\ell$ around the line. By symmetry $\vec E$ is radial and constant in magnitude on the curved side; on the end caps $\vec E$ is parallel to the cap's surface (perpendicular to $d\vec A$), so the caps carry zero flux.
$$\oint\vec E\cdot d\vec A=E(2\pi s\ell)=\frac{\lambda\ell}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E_{\text{line}}=\frac{\lambda}{2\pi\varepsilon_0 s}}\quad(\text{toward the line, since it is negative})$$

## (b) Sheet alone
**Surface:** a pillbox (cylinder) of cap area $A$ straddling the sheet, axis perpendicular to it. By symmetry $\vec E$ is perpendicular to the sheet, equal in magnitude on both sides; it pierces both caps outward and is parallel to the curved side (zero flux there).
$$2EA=\frac{\sigma A}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E_{\text{sheet}}=\frac{\sigma}{2\varepsilon_0}}\quad(\text{away from the sheet, independent of distance})$$

## (c) Superposition on the $x$-axis
- **(i) $x=d/2$** (between): sheet field $+x$; line field toward the line, also $+x$; $s=d/2$.
$$\boxed{\vec E=\left(\frac{\sigma}{2\varepsilon_0}+\frac{\lambda}{\pi\varepsilon_0 d}\right)\hat x}$$
- **(ii) $x=2d$** (beyond the line): sheet field $+x$; line field toward the line, now $-x$; $s=d$.
$$\boxed{\vec E=\left(\frac{\sigma}{2\varepsilon_0}-\frac{\lambda}{2\pi\varepsilon_0 d}\right)\hat x}\quad(\text{direction depends on which term is larger})$$

## (d)
**(i)** In $0<x<d$ both fields point $+x$: never zero. For $x>d$ the sheet field is $+x$ and the line field is $-x$; the line field is huge near the line and falls toward zero far away while the sheet field stays constant, so they are equal somewhere: **always one zero**. For $x<0$ the sheet field is $-x$ and the line field is $+x$, but the line field is at most $\lambda/(2\pi\varepsilon_0 d)$ there (largest at $x=0^-$), so a zero exists only if $\lambda/(2\pi\varepsilon_0 d)>\sigma/2\varepsilon_0$, i.e. $\lambda>\pi\sigma d$.

**(ii)** Set magnitudes equal: $\dfrac{\sigma}{2\varepsilon_0}=\dfrac{\lambda}{2\pi\varepsilon_0 s}\Rightarrow s=\dfrac{\lambda}{\pi\sigma}$ from the line.
$$\boxed{x_1=d+\frac{\lambda}{\pi\sigma}\ (\text{always});\qquad x_2=d-\frac{\lambda}{\pi\sigma}\ (\text{only if }\lambda>\pi\sigma d,\ \text{then }x_2<0)}$$

**(iii)** $\lambda/(\pi\sigma)=\dfrac{0.50\times10^{-6}}{\pi(4.0\times10^{-6})}=0.040$ m $<d$, so only $x_1$ exists:
$$\boxed{x=0.14\ \text{m}}$$

## (e)
The sheet's field at the line is $\sigma/2\varepsilon_0$ in $+x$; the line's charge is negative, so the force is in $-x$ (toward the sheet, attraction).
$$\frac{F}{\ell}=\lambda\,\frac{\sigma}{2\varepsilon_0}\quad\Rightarrow\quad\boxed{\frac{F}{\ell}=\frac{\lambda\sigma}{2\varepsilon_0},\ \text{toward the sheet}}$$

**Units check.** $\lambda/(\varepsilon_0 s)$: $(\text{C/m})/(\text{C}^2/\text{N·m}^2\cdot\text{m})=\text{N/C}$ ✓; $\lambda/\sigma$ is (C/m)/(C/m²) = m ✓; $\lambda\sigma/\varepsilon_0$ is N/m ✓.
**Limiting cases.** Check by substitution: at $s=\lambda/(\pi\sigma)$ the line field is $\dfrac{\lambda}{2\pi\varepsilon_0}\cdot\dfrac{\pi\sigma}{\lambda}=\dfrac{\sigma}{2\varepsilon_0}$, equal to the sheet's. ✓ $\sigma\to0$: $x_1\to\infty$, since a lone line charge has no finite null point. ✓ $\lambda\to0$: the null point closes in on the line itself, where the line's field can still match any finite $\sigma/2\varepsilon_0$. ✓

> **Points a reader would look for**
> - Cylinder (line) and pillbox (sheet) surfaces named, with why the caps/curved side carry no flux; areas $2\pi s\ell$ and $2A$.
> - Directions of each field stated in each region before adding (vector superposition).
> - Region argument for the zero(s), including the condition $\lambda>\pi\sigma d$.
> - Force direction from the **negative** line charge.
