# u08-wp-02 — Solution

**Setup.** For uniform $\vec E$ through a flat area, $\Phi_E=\vec E\cdot\vec A=EA\cos\theta$ with $\theta$ measured between $\vec E$ and the **area normal**. For closed surfaces use Gauss's law $\oint\vec E\cdot d\vec A=q_{\text{enc}}/\varepsilon_0$, outward normals.

## (a)
The plane makes $30^\circ$ with $\vec E$, so the normal makes $90^\circ-30^\circ=60^\circ$ with $\vec E$.
$$\Phi=EA\cos60^\circ=(4.0\times10^3)(0.30\times0.20)(0.50)\quad\Rightarrow\quad\boxed{\Phi=1.2\times10^{2}\ \text{N·m}^2/\text{C}}$$

## (b)
Gauss's law: no charge inside, so $\Phi_{\text{net}}=0$. Field lines that leave through the rectangle must enter somewhere else.
$$\Phi_{\text{others}}=0-(+120)\quad\Rightarrow\quad\boxed{\Phi_{\text{others}}=-1.2\times10^{2}\ \text{N·m}^2/\text{C}}\ (\text{net inward})$$

## (c)
**(i)** Total flux $q/\varepsilon_0$; the six faces are identical relative to the charge at the centre, so they share it equally:
$$\Phi_{\text{face}}=\frac{q}{6\varepsilon_0}=\frac{6.0\times10^{-9}}{6(8.85\times10^{-12})}\quad\Rightarrow\quad\boxed{\Phi_{\text{face}}=1.13\times10^{2}\ \text{N·m}^2/\text{C}}$$
**(ii)** $\boxed{\text{Stays the same.}}$ The enclosed charge is unchanged, so the total flux $q/\varepsilon_0$ is unchanged, and symmetry still splits it equally among six faces. (Each face is larger, but the field on it is weaker by the same factor: $A\propto s^2$, $E\propto1/s^2$.)

## (d)
**(i)** $\boxed{0}$ for each of the three faces touching the corner: the field of the charge is radial from the corner, so on those faces $\vec E$ lies *in* the face, parallel to the surface, and $\vec E\cdot d\vec A=0$.

**(ii)** Imagine eight identical cubes meeting at the charge; together they form one large cube with the charge at its centre, through which the flux is $q/\varepsilon_0$. By symmetry each small cube gets one-eighth:
$$\Phi_{\text{cube}}=\frac{q}{8\varepsilon_0}=\boxed{84.7\ \text{N·m}^2/\text{C}}$$
All of it passes through the three far faces, which are equivalent by symmetry:
$$\Phi_{\text{far face}}=\frac{q}{24\varepsilon_0}=\boxed{28.2\ \text{N·m}^2/\text{C}}$$

**Units check.** $\text{N/C}\cdot\text{m}^2$ and $\text{C}/(\text{C}^2/\text{N·m}^2)=\text{N·m}^2/\text{C}$. ✓
**Limiting cases.** Angle in (a): plane parallel to $\vec E$ ($0^\circ$) gives $\cos90^\circ=0$, no flux; plane perpendicular gives the full $EA=240$. ✓ In (d), $3\times28.2=84.7$ and $8\times84.7=678=q/\varepsilon_0$. ✓

> **Points a reader would look for**
> - Angle measured from the **normal** (the $\cos60^\circ$, not $\cos30^\circ$, trap).
> - Gauss's law applied to the closed surface: net zero, so the remainder is $-120$ (sign!).
> - Symmetry argument for $1/6$ and size independence.
> - Zero flux through faces where $\vec E$ is parallel to the face; the eight-cube argument for $1/8$.
