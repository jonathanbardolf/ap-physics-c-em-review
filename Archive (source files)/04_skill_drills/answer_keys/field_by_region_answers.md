# Answers: Field by region

Drill: [../field_by_region.md](../field_by_region.md) · Checked with SymPy.

![Answer sketches for Problems 2, 3, 4 and 6](../figures/field_by_region_ans_sketches.svg)

**1.** Inside, $Q_{enc}=0$, so $\boxed{E=0}$. Outside, $\boxed{E = kQ/r^2}$.
Jump at $R$: $\dfrac{Q}{4\pi\varepsilon_0R^2} - 0 = \dfrac{1}{\varepsilon_0}\cdot\dfrac{Q}{4\pi R^2} = \sigma/\varepsilon_0$. ✓

**2.** Inside: $Q_{enc} = Q r^3/R^3$, so $E\cdot4\pi r^2 = Q_{enc}/\varepsilon_0$ gives $\boxed{E = kQr/R^3}$. Outside: $\boxed{E = kQ/r^2}$.
Sketch: straight line from 0 up to $kQ/R^2$ at $R$, then a $1/r^2$ curve going down. **No jump.** The charge is spread through a volume, so there is no surface charge at $R$ and both formulas give $kQ/R^2$ there.

**3.** (a) $E=0$ in the conductor $b<r<c$, so the inner surface holds $\boxed{-2Q}$. Shell net $-Q$, so the outer surface holds $\boxed{+Q}$. The sphere's charge sits on its surface: $\boxed{+2Q}$ at $r=a$.
(b) $r<a$: $\boxed{0}$ (inside conductor). $a<r<b$: $\boxed{2kQ/r^2}$ outward. $b<r<c$: $\boxed{0}$. $r>c$: $\boxed{kQ/r^2}$ outward ($Q_{enc} = 2Q - Q$).
(c) See sketch. Jumps up by $2kQ/a^2$ at $a$, down to 0 at $b$, up to $kQ/c^2$ at $c$.

**4.** $r<a$: $\boxed{E_r = 0}$ (conductor).
$a<r<b$: $\boxed{E_r = +\lambda/(2\pi\varepsilon_0 r)}$ (outward). Use only the side of the Gaussian cylinder: $E\cdot2\pi rL = \lambda L/\varepsilon_0$.
$r>b$: $Q_{enc}/L = \lambda - 2\lambda$, so $\boxed{E_r = -\lambda/(2\pi\varepsilon_0 r)}$ (inward).
Sketch: zero, then a $1/r$ curve, then a jump at $b$ to the negative side. The size of the jump is $\lambda/(\pi\varepsilon_0 b) = |\sigma_b|/\varepsilon_0$.

**5.** Each sheet gives $|\sigma_{sheet}|/2\varepsilon_0$, pointing away from + and toward −.
- $x<0$: $-\dfrac{\sigma}{\varepsilon_0} + \dfrac{\sigma}{2\varepsilon_0} = \boxed{-\dfrac{\sigma}{2\varepsilon_0}}$
- $0<x<d$: $+\dfrac{\sigma}{\varepsilon_0} + \dfrac{\sigma}{2\varepsilon_0} = \boxed{+\dfrac{3\sigma}{2\varepsilon_0}}$
- $x>d$: $+\dfrac{\sigma}{\varepsilon_0} - \dfrac{\sigma}{2\varepsilon_0} = \boxed{+\dfrac{\sigma}{2\varepsilon_0}}$

Jumps: at $x=0$, $\tfrac32 - (-\tfrac12) = 2\sigma/\varepsilon_0$ ✓. At $x=d$, $\tfrac12 - \tfrac32 = -\sigma/\varepsilon_0$ ✓.

**6.** (a) $Q_{enc} = \pi\rho_0 r^4/R$ (from the $Q_{enc}$ drill). Total $Q_s = \pi\rho_0R^3$.
- $r<R$: $\boxed{E = \dfrac{\rho_0 r^2}{4\varepsilon_0R}}$
- $R<r<2R$: $\boxed{E = \dfrac{\rho_0R^3}{4\varepsilon_0 r^2}}$
- $r>2R$: $Q_{enc}=0$, so $\boxed{E=0}$

(b) See sketch. The curve rises like $r^2$ (flat at the origin, curving up) to $\rho_0R/4\varepsilon_0$ at $R$, with no jump there. It then falls as $1/r^2$ to $\rho_0R/16\varepsilon_0$ just inside $2R$ and drops to 0. That drop equals $|\sigma|/\varepsilon_0$ of the shell.

**7.** Reading the graph region by region:
- $0<r<R$: $E\propto r$, which is the uniform-sphere pattern. So there is a **uniform volume charge $+Q$** in $r<R$ ($E_0 = kQ/R^2$).
- At $r=R$: no jump, so **no surface charge**.
- $R<r<2R$: $E\propto 1/r^2$ with $kQ/(2R)^2 = E_0/4$ ✓, so **no charge** in this region.
- At $r=2R$: $E$ jumps up to $E_0/2 = kQ_{tot}/(2R)^2$, so $Q_{tot} = 2Q$. A **thin shell at $2R$ carries $+Q$**.
- $r>2R$: $1/r^2$, so **no more charge**.

$\boxed{\text{uniform } +Q \text{ in } r<R;\ \text{surface charge } +Q \text{ at } r=2R}$
