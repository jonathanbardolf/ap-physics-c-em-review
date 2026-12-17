# u12-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

## Worked solution

**A(i).** Biot–Savart law for one element $d\vec\ell$ of Loop 1, at a point on the axis a distance $z$ from the loop's center:
$$d\vec B=\frac{\mu_0}{4\pi}\frac{I\,d\vec\ell\times\hat r}{r^2},\qquad r=\sqrt{R^2+z^2}$$
Every element is perpendicular to the line joining it to the point, so $|d\vec\ell\times\hat r|=d\ell$ and $dB=\dfrac{\mu_0I\,d\ell}{4\pi(R^2+z^2)}$. Each $d\vec B$ is perpendicular to $\hat r$, so it is tilted away from the axis. The element on the opposite side of the loop gives a $d\vec B$ whose perpendicular part points the other way, so all perpendicular components cancel. Only the axial components, $dB\cos\alpha$ with $\cos\alpha=\dfrac{R}{\sqrt{R^2+z^2}}$, add:
$$B=\oint\frac{\mu_0I\,d\ell}{4\pi(R^2+z^2)}\cdot\frac{R}{\sqrt{R^2+z^2}}=\frac{\mu_0IR}{4\pi(R^2+z^2)^{3/2}}\oint d\ell=\frac{\mu_0IR\,(2\pi R)}{4\pi(R^2+z^2)^{3/2}}$$
$$\boxed{B_1(z)=\frac{\mu_0IR^2}{2(R^2+z^2)^{3/2}}}$$
Direction (not required): at the top of each loop the current comes out of the page, so the field circles it counterclockwise and points in the $+z$-direction (to the right) just below it, on the axis side. Both loops give a field in the $+z$-direction everywhere on the axis.

**A(ii).** The loops are at $z=\pm R/2$, and their fields on the axis point the same way, so they add:
$$B(z)=\frac{\mu_0IR^2}{2}\left[\frac{1}{\left(R^2+(z-R/2)^2\right)^{3/2}}+\frac{1}{\left(R^2+(z+R/2)^2\right)^{3/2}}\right]$$
Key values: $B(0)=0.72\,\mu_0I/R$ (a broad, flat maximum: with spacing $R$ the second derivative is also zero at $O$), $B(\pm R/2)=0.68\,\mu_0I/R$, $B(\pm R)=0.44\,\mu_0I/R$, $B(\pm2R)=0.11\,\mu_0I/R$. The graph is symmetric about $z=0$, never reaches zero, and falls toward zero outside the pair.

![Solution: a symmetric bell-shaped curve with a flat top of about 0.72 mu0 I / R between the loops, 0.68 at the loop planes, 0.44 at plus or minus R and 0.11 at plus or minus 2R](figures/u12-wp-08_B-vs-z_solution.svg)

**B.** At $O$ each loop is a distance $z=R/2$ from its center, so by superposition
$$B_O=2\cdot\frac{\mu_0IR^2}{2\left(R^2+R^2/4\right)^{3/2}}=\frac{\mu_0IR^2}{(5R^2/4)^{3/2}}=\frac{8\mu_0I}{5\sqrt5\,R}$$
The electron's velocity is perpendicular to $\vec B$ (which is along the axis), so the magnetic force has magnitude $evB_O$, is perpendicular to $\vec v$, and provides the centripetal force:
$$evB_O=\frac{mv^2}{r}\ \Rightarrow\ r=\frac{mv}{eB_O}\ \Rightarrow\ \boxed{r=\frac{5\sqrt5\,mvR}{8\mu_0eI}}$$

**Units check.** A(i): $\dfrac{(\text{T}\cdot\text{m/A})\,\text{A}\cdot\text{m}^2}{\text{m}^3}=\text{T}$ ✓. B: $\dfrac{\text{kg}\cdot(\text{m/s})\cdot\text{m}}{(\text{T}\cdot\text{m/A})\,\text{C}\cdot\text{A}}=\dfrac{\text{kg}\cdot\text{m/s}}{\text{T}\cdot\text{C}}=\text{m}$ ✓.
**Limiting cases.** $z=0$: $B_1=\mu_0I/2R$, the field at a loop's center ✓. $z\gg R$: $B_1\to\mu_0IR^2/2z^3$, falling as $1/z^3$ like any dipole ✓. Larger $I$ → stronger field → smaller circle ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A(i) | A1 | For a multistep derivation that starts from the Biot–Savart law, $dB=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\ell\times\hat r}{r^2}$ or an equivalent form. *Scoring note: vector notation is not required.* |
| | A2 | For using the distance $r=\sqrt{R^2+z^2}$ from each element to the field point, with $d\vec\ell\perp\hat r$ (no extra sine factor). |
| | A3 | For keeping only the axial component of $d\vec B$, using a factor $\dfrac{R}{\sqrt{R^2+z^2}}$ or equivalent, with the cancellation of the other components stated or shown. |
| | A4 | For integrating around the loop, $\oint d\ell=2\pi R$ (or $\int_0^{2\pi}R\,d\phi$). |
| | A5 | For a correct expression, $B=\dfrac{\mu_0IR^2}{2(R^2+z^2)^{3/2}}$ or algebraic equivalent. |
| A(ii) | A6 | For a curve that is symmetric about $z=0$ with its largest value at or near $z=0$ (a flat top between the loops is acceptable; a dip at $z=0$ to below the value at the loop planes is not). |
| | A7 | For a curve that is nonzero everywhere and decreases toward zero as $\lvert z\rvert$ increases beyond the loops, concave up far from the loops. |
| B | B1 | For a multistep derivation that includes $F=qvB$ (or $\vec F=q\vec v\times\vec B$) set equal to $\dfrac{mv^2}{r}$. |
| | B2 | For indicating that the field at $O$ is the sum of the two loops' fields, each found from the Part A(i) expression with $z=R/2$. *Scoring note: earned for consistency with an incorrect Part A(i) expression.* |
| | B3 | For a correct expression, $r=\dfrac{5\sqrt5\,mvR}{8\mu_0eI}$ or algebraic equivalent. |
| | | **Total: 10 points** |

## Common mistakes (from Chief Reader commentary)
- Wrong distance $r$ in the Biot–Savart setup, for example using $R$ or $z$ alone instead of $\sqrt{R^2+z^2}$ (CR 2008 Q3, Biot–Savart for loops).
- Claiming the two loops' fields point in opposite directions at a point between them (CR 2008 Q3 noted this for a two-loop setup). Here both point in the $+z$-direction.
- Using Ampère's law where no symmetric Amperian loop exists (CR 2008 Q3).
- Setting magnetic force equal to centripetal force but not finishing the algebra (CR 2019 Set 2 Q3).

## Typical errors
- Integrating the magnitude $dB$ around the loop without taking the axial component, giving $\mu_0IR/2(R^2+z^2)$; this falls off as $1/z^2$ far away instead of $1/z^3$, so it fails the $z\gg R$ check.
- Sketching $B$ dropping to zero at $z=0$, as if the loops' fields cancelled there.
- Using the field at the center of one loop ($\mu_0I/2R$) for $B_O$, or doubling it.
