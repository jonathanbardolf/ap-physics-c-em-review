# u12-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

## Worked solution

**A.** Think of the slab as many long wires carrying current out of the page, side by side. Each wire's field circles it counterclockwise. Above the slab, the $y$-components from wires on the left and right cancel, and every wire contributes a field pointing to the left. Below, every wire contributes a field to the right.
- $P_1$ (above): arrow **to the left** ($-x$).
- $P_2$ (inside, above the center plane): arrow **to the left**. The current below $P_2$ (thickness $3d/2$) outweighs the current above it (thickness $d/2$), and the current below acts like the current of a sheet below the point.
- $P_3$ (below): arrow **to the right** ($+x$).
- $O$: **0**. Equal currents lie above and below, and their fields cancel.

**B.** Ampère's law:
$$\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$$
Loop: a rectangle in the $xy$-plane, symmetric about $y=0$, with two sides of length $\ell$ parallel to $x$ at heights $+y$ and $-y$ and two sides parallel to $y$.
- By symmetry the field is along $\pm x$, with the same magnitude at $+y$ and $-y$ but opposite directions. Going around the loop, both horizontal sides contribute $+B\ell$.
- On the vertical sides $\vec B\perp d\vec\ell$, giving 0.
- Enclosed current: the loop's area inside the slab is $(2y)\ell$, so $I_{\text{enc}}=J(2y\ell)$.
$$2B\ell=\mu_0J(2y)\ell\ \Rightarrow\ \boxed{B=\mu_0Jy}$$
For $|y|>d$ the loop encloses $J(2d)\ell$, so $B=\mu_0Jd$, the same at every distance outside.

**C.** $B_x=-\mu_0Jy$ for $-d\le y\le d$: a straight line through the origin with negative slope. $B_x=-\mu_0Jd$ (constant) for $y>d$ and $+\mu_0Jd$ for $y<-d$. The graph is continuous at $y=\pm d$.

![Solution: solid line at +mu0 J d for y < -d, decreasing linearly through zero at y = 0 to -mu0 J d at y = d, then constant at -mu0 J d; dashed line for the 4d slab at the same outside values but with a gentler slope between -2d and 2d](figures/u12-wp-09_Bx-vs-y_solution.svg)

**D(i).** $\boxed{\text{Less than.}}$ From Part B, inside a slab $B=\mu_0J'y$, where $J'$ is that slab's current density. $P_2$ ($y=d/2$) is inside both slabs. The distance $y$ is the same, but $J'$ is halved, so the field halves: $\mu_0Jd/4$ instead of $\mu_0Jd/2$. In terms of current: the loop through $P_2$ encloses only half as much current from the thicker, more diluted slab.

**D(ii).** $\boxed{\text{No change.}}$ $P_1$ ($y=2d$) is on the surface of the new slab, so a loop through $P_1$ encloses all of the slab's current in a width $\ell$: $\frac{J}{2}(4d)\ell=J(2d)\ell$, the same as before. So $B=\mu_0Jd$ at $P_1$ in both cases. Outside a slab, the field depends only on the current per unit width, not on how that current is spread through the thickness.

**Units check.** $\text{T}\cdot\text{m/A}\cdot\text{A/m}^2\cdot\text{m}=\text{T}$ ✓.
**Limiting case.** Very thin slab carrying current per unit width $K=2Jd$: the outside field is $\mu_0K/2$, the standard current-sheet result ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For arrows at $P_1$ and $P_2$ that both point to the left ($-x$). |
| | A2 | For an arrow at $P_3$ that points to the right ($+x$). |
| | A3 | For indicating that the field at $O$ is zero. |
| B | B1 | For a multistep derivation that includes $\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$ or equivalent. *Scoring note: the closed-integral symbol need not appear.* |
| | B2 | For describing a rectangular loop with sides parallel to the slab on both sides of the central plane (or one side at $y=0$, where $B=0$), and for evaluating the line integral as $2B\ell$ (or $B\ell$ for the one-sided loop). |
| | B3 | For an enclosed current that uses only the part of the loop inside the slab, $I_{\text{enc}}=J(2y)\ell$ (or $Jy\ell$). |
| | B4 | For a correct expression, $B=\mu_0Jy$. |
| C | C1 | For a straight line through the origin between $y=-d$ and $y=d$ with negative slope. *Scoring note: earned for consistency with a linear Part B result.* |
| | C2 | For horizontal lines for $\lvert y\rvert>d$, negative for $y>d$ and positive for $y<-d$. |
| | C3 | For a graph that is continuous at $y=\pm d$, with the constant values equal to $\pm\mu_0Jd$. |
| D | D1 | For indicating that the field at $P_2$ is smaller, with a justification that references $B\propto J'y$ from Part B with the same $y$ and half the current density. |
| | D2 | For indicating that the field at $P_1$ is unchanged, with a justification that the enclosed current per unit width is the same. |
| | | **Total: 12 points** |

## Common mistakes (from Chief Reader commentary)
- Not being able to find the enclosed current, or not evaluating the closed-loop integral (CR 2011 Q3, Ampère's law with a cylinder; CR 2019 Set 1 Q3).
- Treating the line integral as if it were a surface integral (CR 2019 Set 1 Q3).
- Drawing a curved field line some distance away instead of an arrow at the point (CR 2011 Q3).

## Typical errors
- Using all of the slab's current as $I_{\text{enc}}$ for a point inside, which gives a constant field inside.
- Arrows at $P_1$ and $P_3$ pointing the same way, or pointing toward/away from the slab.
- A sketch that decreases like $1/y$ outside the slab (treating it like a wire).
- In D(ii), saying the field drops because $J$ is halved, ignoring that the thickness doubled.
