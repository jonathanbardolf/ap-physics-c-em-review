# u09-wp-04 — Solution

**Setup.** Spherical symmetry, so use a concentric Gaussian sphere of radius $r$: $\vec E$ is radial and has the same magnitude everywhere on it, giving $E_r\,4\pi r^2=Q_{\text{enc}}/\varepsilon_0$, i.e. $E_r=kQ_{\text{enc}}/r^2$. Then integrate $V(r)=V(r_0)-\int_{r_0}^{r}E_r\,dr$ inward from infinity, one region at a time. At each boundary, carry the potential across: $V$ is continuous.

## (a)
| Region | $Q_{\text{enc}}$ | $E_r$ |
|---|---|---|
| $r<R$ | $0$ | $0$ |
| $R<r<2R$ | $+Q$ | $+\dfrac{kQ}{r^2}$ (outward) |
| $2R<r<3R$ | $Q-2Q=-Q$ | $-\dfrac{kQ}{r^2}$ (inward) |
| $r>3R$ | $0$ | $0$ |

## (b)
**$r\ge3R$:** $E=0$ out to infinity, so $\boxed{V=0}$.

**$2R\le r\le3R$:**
$$V(r)=0-\int_{3R}^{r}\left(-\frac{kQ}{r'^2}\right)dr'=kQ\left[-\frac1{r'}\right]_{3R}^{r}\quad\Rightarrow\quad\boxed{V=kQ\left(\frac1{3R}-\frac1r\right)},\qquad V(2R)=-\frac{kQ}{6R}$$

**$R\le r\le2R$:**
$$V(r)=-\frac{kQ}{6R}-\int_{2R}^{r}\frac{kQ}{r'^2}dr'=-\frac{kQ}{6R}+kQ\left(\frac1r-\frac1{2R}\right)\quad\Rightarrow\quad\boxed{V=\frac{kQ}{r}-\frac{2kQ}{3R}},\qquad V(R)=\frac{kQ}{3R}$$

**$r\le R$:** $E=0$, so $V$ is constant: $\boxed{V=\dfrac{kQ}{3R}}$.

*Superposition check at the center:* $V(0)=\dfrac{kQ}{R}+\dfrac{k(-2Q)}{2R}+\dfrac{kQ}{3R}=\dfrac{kQ}{3R}$. ✓ (Inside a thin shell, each shell contributes $kq/(\text{its radius})$.)

## (c)
![V(r): flat at kQ/3R for r<R, decreasing through zero at 3R/2 to -kQ/6R at 2R, rising back to zero at 3R, zero beyond. E_r(r): zero for r<R, jumps to kQ/R^2 and falls as 1/r^2 to kQ/4R^2 at 2R, jumps to -kQ/4R^2 and rises toward -kQ/9R^2 at 3R, then zero](figures/u09-wp-04_V-and-E-vs-r.svg)

Key features: $V$ is **continuous** everywhere (it has corners, not jumps, at the shells); $E_r$ **jumps** at each charged shell; $E_r=0$ in both regions where $V$ is flat; $V$ falls where $E_r>0$ and rises where $E_r<0$.

## (d)
- $r=\dfrac{3R}{2}$: from $\dfrac{kQ}{r}-\dfrac{2kQ}{3R}=0$. Here $\boxed{E_r=+\dfrac{4kQ}{9R^2}\neq0}$.
- Every $r>3R$: $V=0$ **and** $E=0$ (the shells' total charge is zero). At $r=3R$ itself $V=0$ but $E$ is discontinuous (the outer shell is there): the field jumps from $-\dfrac{kQ}{9R^2}$ just inside to $0$ just outside, so $E$ has no single value at $r=3R$.

## (e)
Just outside $R$ the field is outward, so the proton moves outward through the holes. Energy: $\tfrac12m_pv^2=-e\,\Delta V=e\,(V_{\text{start}}-V)$.

**(i)** $V_{\text{start}}-V(2R)=\dfrac{kQ}{3R}+\dfrac{kQ}{6R}=\dfrac{kQ}{2R}$:
$$\boxed{v_{2R}=\sqrt{\frac{ekQ}{m_pR}}=\sqrt{\frac{eQ}{4\pi\varepsilon_0m_pR}}}$$

**(ii)** Between $2R$ and $3R$ the field is inward, so the proton slows down; it still escapes because $V(3R)=0<V_{\text{start}}$. Beyond $3R$ there is no field.
$$\tfrac12m_pv^2=e\,\frac{kQ}{3R}\quad\Rightarrow\quad\boxed{v_\infty=\sqrt{\frac{2ekQ}{3m_pR}}}$$

**Units check.** $kQ/R$ is in V; $eV/m_p$ in J/kg = m²/s² ✓.
**Limiting cases.** If the outer shell had no charge, the net charge would be $-Q$ and $V(r>2R)=-kQ/r$, a point-charge result; our formula for $2R<r<3R$ minus the outer shell's constant $kQ/3R$ gives exactly $-kQ/r$ ✓. As $r\to3R^-$, $V\to0$, matching the outside ✓.

> **Points a reader would look for**
> - Gaussian sphere justified by symmetry; correct $Q_{\text{enc}}$ in each region (signs!).
> - Integration limits from a known reference ($3R$ with $V=0$), carrying $V$ across each boundary instead of restarting at zero.
> - $V$ constant (not zero) where $E=0$ inside $r<R$.
> - Graph: $V$ continuous; $E$ discontinuous at the shells.
> - Energy conservation with the correct sign for a positive charge; the speed far away does not depend on what happens in between.
