# u08-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

## Worked solution

**A.** A positive ring's axial field points away from the ring's plane and is zero at the ring's own center.
- At $T$ ($x=R$, center of the right ring): the right ring contributes nothing; the left ring, $2R$ to the left, pushes $+x$: $\boxed{\vec E_T\text{ toward }+x}$.
- At $S$ ($x=2R$): both rings are to the left, both push $+x$: $\boxed{\vec E_S\text{ toward }+x}$.
- Negative sphere at $T$: $\vec F=q\vec E$ with $q<0$, so $\boxed{\vec a\text{ toward }-x}$, opposite $\vec E_T$.

(Both directions follow from symmetry alone. At $P$ the two rings oppose each other and the direction is a close numerical contest, which is why it is left to Part B.)

**B.** One ring, point on its axis at axial distance $u$ (signed): each $dq$ is at distance $\sqrt{u^2+R^2}$; perpendicular components cancel by symmetry, and the axial component carries $\cos\theta=u/\sqrt{u^2+R^2}$:
$$\vec E=\int\frac{k\,dq}{r^2}\hat r\quad\Rightarrow\quad E_x=\int\frac{k\,dq}{u^2+R^2}\cdot\frac{u}{\sqrt{u^2+R^2}}=\frac{kQu}{(u^2+R^2)^{3/2}}$$
(everything except $dq$ is constant around the ring, so $\int dq=Q$).

At $P$: left ring $u=+3R/2$, right ring $u=-R/2$.
$$E_x=\frac{kQ(3R/2)}{(9R^2/4+R^2)^{3/2}}-\frac{kQ(R/2)}{(R^2/4+R^2)^{3/2}}=\frac{kQ}{R^2}\left[\frac{12}{13\sqrt{13}}-\frac{4}{5\sqrt5}\right]$$
$$\boxed{E_P=\frac{kQ}{R^2}\left(\frac{4}{5\sqrt5}-\frac{12}{13\sqrt{13}}\right)\approx0.10\,\frac{kQ}{R^2}=\frac{0.10\,Q}{4\pi\varepsilon_0R^2}}\quad(\text{directed }-x)$$

**C.**
![E_x vs x for 0 to 3R: starts at zero at x = 0, dips negative (minimum about -0.10 kQ/R^2 near 0.44R), crosses zero near 0.77R, rises to a maximum of about 0.50 kQ/R^2 near 1.6R, then decreases toward zero](figures/u08-wp-09_E-vs-x_solution.svg)

Features: $E_x=0$ at $x=0$ (symmetry); negative just to the right of $O$ (consistent with B); crosses zero between $R/2$ and $R$; positive at $x=R$ (there only the left ring contributes, $E_x=2kQ/(5\sqrt5R^2)\approx0.18\,kQ/R^2$); single maximum, then decreasing toward zero, approaching $2kQ/x^2$.

**D.** $\boxed{\text{Toward }O.}$ The graph shows $E_x<0$ just to the right of $O$, so the force on a positive bead, $F_x=qE_x$, points in $-x$, back toward $O$. (By symmetry $E_x>0$ just to the left, so $O$ is a stable equilibrium *along the axis*.)

**Units check.** $kQ/R^2$ in N/C; bracket dimensionless. ✓
**Limiting cases.** One ring at its own center ($u=0$): $E=0$ ✓. Far away ($x\gg R$): the two rings look like a point charge $2Q$, $E_x\to2kQ/x^2$ ✓. At $x=R$ the right ring contributes zero ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For drawing an arrow at $T$ directed in the $+x$-direction for $\vec E_T$. |
| | A2 | For drawing an arrow at $S$ directed in the $+x$-direction for $\vec E_S$. |
| | A3 | For drawing an arrow for $\vec a$ that is directed opposite the arrow drawn for $\vec E_T$. *Scoring note: earned for consistency with A1 even if A1 is incorrect.* |
| B | B1 | For a multistep derivation that includes $\vec E=k\displaystyle\int\frac{dq}{r^2}\hat r$ (or $\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\frac{dq}{r^2}$). *Scoring note: vector notation not required.* |
| | B2 | For indicating that the components perpendicular to the axis cancel and including the factor $\cos\theta=\dfrac{u}{\sqrt{u^2+R^2}}$ (or equivalent) for the axial component. |
| | B3 | For a correct expression for the axial field of one ring, $\dfrac{kQu}{(u^2+R^2)^{3/2}}$, with the correct distances $R/2$ and $3R/2$ substituted. *Scoring note: the ring-axis result written directly earns B3 but not B2.* |
| | B4 | For combining the two ring fields as opposite in direction, giving $E_P=\dfrac{kQ}{R^2}\left(\dfrac{4}{5\sqrt5}-\dfrac{12}{13\sqrt{13}}\right)$ or equivalent ($\approx0.10\,kQ/R^2$). |
| C | C1 | For a curve that starts at $E_x=0$ at $x=0$ and is negative immediately to the right of $x=0$. *Scoring note: the minimum may be anywhere in $0<x<R/2$ or near $R/2$.* |
| | C2 | For a curve that crosses the horizontal axis once, between $x=R/2$ and $x=R$, and is positive for all larger $x$. |
| | C3 | For a curve that has a single maximum for $x>R$, followed by a decreasing curve that remains positive through $x=3R$. *Scoring note: the curve need not reach or approach the axis within the graphed region.* |
| D | D1 | For indicating that the bead moves toward Point $O$. |
| | D2 | For a justification that references the sign of $E_x$ on the graph just to the right of $O$ and that the force on a positive charge is in the direction of $\vec E$. |
| | | **Total: 12 points** |

**Example response for D:** "My graph is negative just to the right of $O$, so the field there points in $-x$. A positive charge feels a force in the field's direction, so the bead is pushed back toward $O$."

## Common mistakes (drawn from Chief Reader commentary)
- Using point-charge fields $kQ/u^2$ for each ring (treating each ring as a point at its center) — this gives the wrong direction at $P$. Readers want the $dq$ integral and the cosine factor, built from the reference sheet, not a memorized result (2025 and 2026 CR emphasis on starting from a fundamental equation).
- Adding the two ring fields as magnitudes without directions (the 2025 CR noted students added fields algebraically without checking relative directions).
- Deciding the direction of $\vec E_P$ in Part B by "the nearer ring wins": a ring's axial field is zero at its center and peaks at $u=R/\sqrt2$, so nearness is not decisive.
- Sketches not consistent with Part B (positive at $P$, or no zero crossing). The CR repeatedly asks for sketches that agree with derived expressions.
- In D, answering "away" by reasoning only from repulsion by the nearer ring, without the graph.
