# u08-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

## Worked solution

**Gaussian surface.** The slab is infinite in $y$ and $z$ and $\rho$ is even in $x$, so $\vec E$ is along $\pm x$, depends only on $|x|$, points away from the midplane ($\rho>0$), and is zero at $x=0$. Use a cylindrical pillbox with its axis along $x$, caps of area $A$ at $-x$ and $+x$. $\vec E$ is perpendicular to both caps and outward on both; on the curved side $\vec E$ is parallel to the surface, so no flux. Thus $\oint\vec E\cdot d\vec A=2EA$.

**A(i).**
$$\oint\vec E\cdot d\vec A=\frac{q_{\text{enc}}}{\varepsilon_0},\qquad q_{\text{enc}}=\int\rho\,dV=\int_{-x}^{x}\rho_0\frac{s^2}{d^2}A\,ds=\frac{2\rho_0Ax^3}{3d^2}$$
$$2EA=\frac{2\rho_0Ax^3}{3\varepsilon_0d^2}\quad\Rightarrow\quad\boxed{E=\frac{\rho_0x^3}{3\varepsilon_0d^2}}$$

**A(ii).** For $x>d$ the pillbox encloses the whole thickness:
$$2E_{\text{out}}A=\frac{1}{\varepsilon_0}\int_{-d}^{d}\rho_0\frac{s^2}{d^2}A\,ds=\frac{2\rho_0Ad}{3\varepsilon_0}\quad\Rightarrow\quad\boxed{E_{\text{out}}=\frac{\rho_0d}{3\varepsilon_0}}$$
(independent of distance, like any infinite planar distribution).

**A(iii).**
![E_x vs x: flat at -rho0 d/(3 eps0) for x < -d, a cubic curve rising through zero with zero slope at x = 0 for -d < x < d, flat at +rho0 d/(3 eps0) for x > d](figures/u08-wp-08_E-vs-x_solution.svg)

$E_x$ is an odd function: negative (pointing $-x$) for $x<0$ and positive for $x>0$; cubic inside (flat at the origin, concave up for $0<x<d$), continuous at $\pm d$, constant outside.

**B.** Superposition at $x=3d$ (to the right of both). Slab: $+\rho_0d/(3\varepsilon_0)$ along $+x$. Sheet (by Gauss's law, $\oint\vec E\cdot d\vec A=q_{\text{enc}}/\varepsilon_0$ with a pillbox through the sheet: $2E_sA=|\sigma|A/\varepsilon_0$): magnitude $|\sigma|/(2\varepsilon_0)$, along $+x$ on the right if $\sigma>0$. For zero net field the sheet's field must point $-x$ at $x=3d$, so $\sigma<0$:
$$\frac{\rho_0d}{3\varepsilon_0}+\frac{\sigma}{2\varepsilon_0}=0\quad\Rightarrow\quad\boxed{\sigma=-\frac{2\rho_0d}{3}}$$
Check: the total charge per area is $\frac{2\rho_0d}{3}+\sigma=0$, so the system is neutral per unit area and the field outside both (to the far left as well) vanishes. ✓

**Units check.** $\rho_0x^3/(\varepsilon_0d^2)$: $(\text{C/m}^3)\text{m}/(\text{C}^2/\text{N·m}^2)=\text{N/C}$ ✓; $\rho_0d$ is C/m² ✓.
**Limiting case.** At $x=d$, A(i) gives $\rho_0d/(3\varepsilon_0)$, matching A(ii): continuous because there is no surface charge. ✓ If $\rho$ were uniform ($\rho_0$), the same method gives $E=\rho_0x/\varepsilon_0$, the known uniform-slab result. ✓

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A(i) | A1 | For a multistep derivation that includes the equation $\oint\vec E\cdot d\vec A=\dfrac{q_{\text{enc}}}{\varepsilon_0}$. *Scoring note: vector notation not required.* |
| | A2 | For a correct expression for the flux through an appropriate Gaussian surface (e.g. $2EA$ for a pillbox with both faces inside the slab, or $EA$ with one face at the midplane where $E=0$). |
| | A3 | For an attempt to integrate the charge density to obtain $q_{\text{enc}}$ that includes correct limits (e.g. $\int_{-x}^{x}\rho_0\frac{s^2}{d^2}A\,ds$ or $\int_0^x$ with a one-sided surface), leading to $E=\dfrac{\rho_0x^3}{3\varepsilon_0d^2}$ or equivalent. |
| A(ii) | A4 | For enclosing the full slab thickness: limits $-d$ to $d$ (or $0$ to $d$ for a one-sided surface). |
| | A5 | For a correct expression, $E_{\text{out}}=\dfrac{\rho_0d}{3\varepsilon_0}$ or algebraic equivalent. *Scoring note: consistent with A(i) setup earns this point.* |
| A(iii) | A6 | For a curve inside the slab ($-d<x<d$) that passes through $E_x=0$ at $x=0$, is positive and increasing for $0<x<d$, and is negative for $-d<x<0$ (odd symmetry). *Scoring note: a zero slope at $x=0$ and a precise cubic shape are not required; any smooth increasing curve consistent with A(i) earns this point.* |
| | A7 | For horizontal lines for $|x|>d$, with $E_x>0$ for $x>d$ and $E_x<0$ for $x<-d$, meeting the interior curve at $x=\pm d$. |
| B | B1 | For a multistep derivation that includes Gauss's law for the sheet or the expression $E_{\text{sheet}}=\dfrac{\sigma}{2\varepsilon_0}$. |
| | B2 | For indicating that the net field at $x=3d$ is the sum of the slab and sheet fields and that they must point in opposite directions. |
| | B3 | For a correct expression, $\sigma=-\dfrac{2\rho_0d}{3}$. *Scoring note: the magnitude $\frac{2\rho_0d}{3}$ with sign stated or clearly indicated as negative earns this point; a positive answer does not.* |
| | | **Total: 10 points** |

**Acceptable alternatives.** A one-sided pillbox from $x=0$ (where $E=0$ by symmetry) to $x$ with flux $EA$ and $q_{\text{enc}}=\int_0^x$; superposition of thin sheets $dE=\rho\,ds/(2\varepsilon_0)$ (earns A2–A5 if correct; A1 requires Gauss's law as asked).

## Common mistakes (drawn from Chief Reader commentary on Gauss's-law questions)
- Using $q_{\text{enc}}=\rho\cdot(\text{volume})$ with the nonuniform $\rho$ (gives $\rho_0x^3/(\varepsilon_0d^2)$, missing the $1/3$). The 2025 CR report flagged confusion among linear, area and volume densities and among enclosed-charge regions.
- Counting flux through the curved side of the pillbox, or only one cap when the surface straddles the midplane.
- Using a radius-like variable or $d$ in place of $x$ in the integrand (the CR noted students replacing the variable with a boundary value).
- Sketch inconsistent with the derived expression: linear or parabolic inside, or field decaying outside. Readers check the sketch against A(i)–(ii).
- Taking $\sigma>0$ by assuming "the sheet must cancel" without checking directions on the right of the sheet.
