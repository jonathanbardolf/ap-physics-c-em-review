# u08-wp-04 — Answer key

*Independent solution (SymPy). Let $k=1/4\pi\varepsilon_0$.*

## (a) Field in each region (Gauss: $E_r\,4\pi r^2=Q_{\text{enc}}/\varepsilon_0$, concentric spherical surface; $E$ is radial with equal magnitude everywhere on it by symmetry)

| Region | $Q_{\text{enc}}$ | $E_r$ |
|---|---|---|
| (i) $r<a$ | $Q\,r^3/a^3$ | $\boxed{\dfrac{Qr}{4\pi\varepsilon_0a^3}}$ |
| (ii) $a<r<b$ | $Q$ | $\boxed{\dfrac{Q}{4\pi\varepsilon_0r^2}}$ |
| (iii) $b<r<c$ | $Q-2Q\dfrac{r^3-b^3}{c^3-b^3}$ | $\boxed{\dfrac{Q}{4\pi\varepsilon_0r^2}\left[1-\dfrac{2(r^3-b^3)}{c^3-b^3}\right]}$ |
| (iv) $r>c$ | $-Q$ | $\boxed{-\dfrac{Q}{4\pi\varepsilon_0r^2}}$ |

## (b) Zero of the field

$Q_{\text{enc}}=0\Rightarrow r_0^3-b^3=\tfrac12(c^3-b^3)$

$$\boxed{r_0=\left[\frac{b^3+c^3}{2}\right]^{1/3}}\qquad b=2a,\ c=3a:\ \boxed{r_0=(17.5)^{1/3}a\approx2.60\,a}$$

## (c) Graph ($kQ/a^2$ units)

![E_r versus r](figures/u08-wp-04_key_c.svg)

Linear rise to $kQ/a^2$ at $r=a$; $1/r^2$ decrease to $kQ/4a^2$ at $r=b=2a$ (no jump); continues falling, crosses zero at $2.60a$, reaches $-kQ/9a^2$ at $r=c$ (continuous), then $-kQ/r^2$ (negative, magnitude falling).

## (d) Continuity at $r=b$

$$\boxed{\text{Continuous.}}$$
Only volume charge is present; there is no surface charge at $r=b$, and a discontinuity in $E_r$ requires a surface charge ($\Delta E_r=\sigma/\varepsilon_0$). Formula check: region (ii) and (iii) both give $kQ/b^2$ at $r=b$.

## (e) Flux through sphere of radius $4a$

$$\boxed{\Phi=\frac{Q_{\text{enc}}}{\varepsilon_0}=-\frac{Q}{\varepsilon_0}}$$
