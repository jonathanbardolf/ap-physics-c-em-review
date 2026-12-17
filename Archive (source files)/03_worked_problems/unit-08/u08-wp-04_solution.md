# u08-wp-04 — Solution

**Setup (Gaussian surface).** The charge is spherically symmetric, so $\vec E$ is radial and has the same magnitude everywhere on any concentric sphere. Choose a concentric Gaussian sphere of radius $r$: $\vec E\parallel d\vec A$ everywhere and $E$ is constant on it, so $\oint\vec E\cdot d\vec A=E_r(4\pi r^2)$. Then $E_r=\dfrac{q_{\text{enc}}}{4\pi\varepsilon_0r^2}=\dfrac{kq_{\text{enc}}}{r^2}$.

## (a)
- **(i) $r<a$:** $q_{\text{enc}}=Q\dfrac{r^3}{a^3}$ $\Rightarrow$ $\boxed{E_r=\dfrac{kQr}{a^3}}$
- **(ii) $a<r<b$:** $q_{\text{enc}}=Q$ $\Rightarrow$ $\boxed{E_r=\dfrac{kQ}{r^2}}$
- **(iii) $b<r<c$:** the enclosed part of the shell is the fraction $\dfrac{r^3-b^3}{c^3-b^3}$ of its volume:
$$q_{\text{enc}}=Q-2Q\frac{r^3-b^3}{c^3-b^3}\quad\Rightarrow\quad\boxed{E_r=\frac{kQ}{r^2}\left[1-\frac{2(r^3-b^3)}{c^3-b^3}\right]}$$
- **(iv) $r>c$:** $q_{\text{enc}}=Q-2Q=-Q$ $\Rightarrow$ $\boxed{E_r=-\dfrac{kQ}{r^2}}$ (points inward).

## (b)
$E_r=0$ where $q_{\text{enc}}=0$: $\dfrac{2(r_0^3-b^3)}{c^3-b^3}=1$
$$\boxed{r_0=\left(\frac{b^3+c^3}{2}\right)^{1/3}}\qquad b=2a,\ c=3a:\ r_0=(17.5)^{1/3}a\approx\boxed{2.60\,a}$$
It lies inside the shell ($2a<2.60a<3a$). ✓

## (c)
![E_r versus r: linear rise to kQ/a^2 at a, 1/r^2 fall to kQ/b^2 at b, continues falling through zero at 2.60a to -kQ/c^2 at c, then negative and approaching zero like -1/r^2](figures/u08-wp-04_E-vs-r.svg)

Key values: $E_r(a)=kQ/a^2$; $E_r(b)=kQ/(4a^2)$; $E_r(c^+)=-kQ/(9a^2)$; zero at $r_0\approx2.60a$; approaches $0^-$ as $r\to\infty$.

## (d)
$\boxed{\text{Continuous.}}$ A jump in $E$ needs a *surface* charge (a finite charge in zero thickness). The shell's charge is spread through its volume, so as the Gaussian sphere grows past $r=b$, $q_{\text{enc}}$ changes smoothly from $Q$; at $r=b$ both expressions (ii) and (iii) give $kQ/b^2$. Only the slope changes. (Likewise at $r=a$ and $r=c$.)

## (e)
$$\Phi=\frac{q_{\text{enc}}}{\varepsilon_0}=\boxed{-\frac{Q}{\varepsilon_0}}\quad(\text{net inward})$$

**Units check.** $kQ/r^2$ in N/C; the bracket in (iii) is dimensionless. ✓
**Limiting cases.** In (iii), $r=b$ gives $kQ/b^2$ and $r=c$ gives $kQ(1-2)/c^2=-kQ/c^2$, matching (ii) and (iv). ✓ If the shell were thin ($c\to b$), $r_0\to b$: the field would flip sign abruptly at the shell, as a surface charge does. ✓

> **Points a reader would look for**
> - Gaussian sphere justified by symmetry; $E$ constant and parallel to $d\vec A$; area $4\pi r^2$.
> - Volume fractions $r^3/a^3$ and $(r^3-b^3)/(c^3-b^3)$ (not $r/a$ or $r^2$).
> - Sign: field points inward for $r>c$ because $q_{\text{enc}}<0$.
> - Graph: linear, then $1/r^2$, then a smooth curve through zero inside the shell, then negative $1/r^2$; no jumps.
> - Continuity argued from the absence of surface charge.
