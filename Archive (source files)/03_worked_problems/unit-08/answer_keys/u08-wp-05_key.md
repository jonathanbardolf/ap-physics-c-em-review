# u08-wp-05 — Answer key

*Independent solution (SymPy).*

## (a) Line charge (Gauss)

Coaxial cylinder radius $s$, length $L$. By symmetry $\vec E$ is radial (toward the line since $-\lambda$), constant on the curved wall, parallel to the end caps so $\vec E\cdot\hat n=0$ there (zero flux).
$$E(2\pi sL)=\frac{\lambda L}{\varepsilon_0}\Rightarrow\boxed{E=\frac{\lambda}{2\pi\varepsilon_0 s}}\ \text{(directed toward the line)}$$

## (b) Sheet (Gauss)

Pillbox of face area $A$ straddling the sheet, $\vec E\perp$ sheet, pointing away, symmetric on both sides: $2EA=\sigma A/\varepsilon_0$, so
$$\boxed{E=\frac{\sigma}{2\varepsilon_0}}$$

## (c) Net field on the x-axis

(i) $x=d/2$: sheet $+\hat x$ and line (attracting, at distance $d/2$) $+\hat x$:
$$\boxed{E=\left(\frac{\sigma}{2\varepsilon_0}+\frac{\lambda}{\pi\varepsilon_0d}\right)\hat x}$$

(ii) $x=2d$: sheet $+\hat x$, line (distance $d$) pulls $-\hat x$:
$$\boxed{E=\left(\frac{\sigma}{2\varepsilon_0}-\frac{\lambda}{2\pi\varepsilon_0d}\right)\hat x=\frac{\pi d\sigma-\lambda}{2\pi\varepsilon_0d}\,\hat x}$$
($+\hat x$ if $\sigma>\lambda/\pi d$, else $-\hat x$.)

## (d) Zero field

(i) $0<x<d$: both fields $+\hat x$, never zero. Possible in $x<0$ (sheet $-\hat x$, line $+\hat x$) and in $x>d$ (sheet $+\hat x$, line $-\hat x$).

(ii) Setting $\sigma/2\varepsilon_0=\lambda/2\pi\varepsilon_0|x-d|$ gives $|x-d|=\lambda/\pi\sigma$:
$$\boxed{x=d+\frac{\lambda}{\pi\sigma}\ (x>d)\quad\text{and}\quad x=d-\frac{\lambda}{\pi\sigma}\ (\text{valid only if }\lambda/\pi\sigma>d)}$$

(iii) $\lambda/\pi\sigma=0.0398$ m $<d$, so the $x<0$ candidate ($x=+0.060$ m) is not in $x<0$: rejected.
$$\boxed{x=0.14\ \text{m (only)}}$$

## (e) Force per unit length on the line from the sheet

$F/L=\lambda E_{\text{sheet}}$; sheet is positive, line negative: attraction.
$$\boxed{\frac{F}{L}=\frac{\sigma\lambda}{2\varepsilon_0},\ \text{directed in }-\hat x\text{ (toward the sheet)}}$$
