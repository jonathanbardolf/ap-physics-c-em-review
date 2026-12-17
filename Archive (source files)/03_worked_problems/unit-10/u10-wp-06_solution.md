# u10-wp-06 — Solution

**Tools.** (1) A Gaussian sphere inside any metal has $E=0$, so it encloses zero net charge. (2) Spherically symmetric charges: field outside a sphere of charge acts as if the charge were at the centre; inside a uniform spherical shell of charge, that shell contributes zero field and a constant potential $kQ_{\text{shell}}/r_{\text{shell}}$. (3) Grounding fixes $V=0$, not $Q=0$.

## (a) Case 1
- Thin shell, inside: Gaussian sphere just inside the thin metal must enclose zero ⇒ $\boxed{-q}$.
- Thin shell, outside: shell is neutral ⇒ $\boxed{+q}$.
- Thick shell at $2R$: Gaussian sphere in the thick metal encloses $q-q+q+Q_{2R}=0$ ⇒ $\boxed{-q}$.
- Thick shell at $3R$: $+5q-(-q)$ ⇒ $\boxed{+6q}$.

## (b) Case 1
Integrate inward from infinity. For $r>3R$: $E=\dfrac{k(6q)}{r^2}$, so $V(3R)=\dfrac{6kq}{3R}=\dfrac{2kq}{R}$. The thick metal is an equipotential: $V(2R)=\dfrac{2kq}{R}$. For $R<r<2R$: $q_{\text{enc}}=+q$, $E=\dfrac{kq}{r^2}$:
$$V(R)=V(2R)+\int_R^{2R}\frac{kq}{r^2}\,dr=\frac{2kq}{R}+kq\left(\frac1R-\frac1{2R}\right)=\boxed{\frac{5kq}{2R}}$$

## (c) Case 2
Let the thin shell's net charge be $Q_1$. Its inner surface is still $-q$; its outer surface is $q+Q_1$; then the $2R$ surface is $-(q+Q_1)$ and the $3R$ surface is $5q+q+Q_1=6q+Q_1$. Set $V(R)=0$, adding the contributions of the surfaces outside or at $R$ (each acts as a uniform shell; the point charge and the $-q$ inner surface cancel at $r\ge R$):
$$0=k\left[\frac{q+Q_1}{R}-\frac{q+Q_1}{2R}+\frac{6q+Q_1}{3R}\right]$$
Multiply by $6R/k$: $3(q+Q_1)+2(6q+Q_1)=0\Rightarrow 15q+5Q_1=0$:
$$\boxed{Q_1=-3q}$$
Surfaces: $-q$, $-2q$ (thin shell); $+2q$, $+3q$ (thick shell). Check: $V(3R)=\dfrac{3kq}{3R}=\dfrac{kq}R$, then $V(R)=\dfrac{kq}R+\displaystyle\int_R^{2R}\frac{k(-2q)}{r^2}dr=\dfrac{kq}R-\dfrac{kq}R=0$ ✓.
Charge $-3q$ (electrons) flowed up the wire **from ground** onto the thin shell.

## (d) Case 2 — Gaussian spheres of radius $r$
| Region | $q_{\text{enc}}$ | $E_r$ |
|---|---|---|
| $r<R$ | $+q$ | $\boxed{+\dfrac{kq}{r^2}}$ |
| $R<r<2R$ | $q-3q=-2q$ | $\boxed{-\dfrac{2kq}{r^2}}$ (inward) |
| $2R<r<3R$ | metal | $\boxed{0}$ |
| $r>3R$ | $q-3q+5q=+3q$ | $\boxed{+\dfrac{3kq}{r^2}}$ |

![E_r vs r: positive 1/r^2 for r<R reaching kq/R^2 at R; jumps to -2kq/R^2 just outside R and rises toward -kq/(2R^2) at 2R; zero from 2R to 3R; jumps to kq/(3R^2) at 3R and decays as 1/r^2](figures/u10-wp-06_E-vs-r_solution.svg)

Jumps at $R$, $2R$ and $3R$ are where surface charge sits (jump $=\sigma/\varepsilon_0$).

## (e)
Grounding connects the shell to a reservoir that holds it at $V=0$; charge flows until that condition is met, whatever net charge that takes. In Case 1 the thin shell, though neutral, sat at $V=\dfrac{5kq}{2R}>0$ because the charges around and inside it ($+q$ and the thick shell's $+5q$) raise its potential. To bring it to zero, negative charge must flow onto it from ground. "Grounded ⇒ neutral" only happens when nothing else nearby sets a potential.

**Units check.** $kq/R$ in volts; $kq/r^2$ in N/C ✓. $Q_1$ is a multiple of $q$ ✓.
**Limiting case.** If the thick shell were uncharged (net 0), the same algebra gives $3(q+Q_1)+2(q+Q_1)=0\Rightarrow Q_1=-q$: the grounded shell exactly cancels the centre charge and nothing exists beyond $R$, the familiar grounded-shell result. ✓

> **Points a reader would look for**
> - Inner surface $=-q$ from a Gaussian surface in the metal, in both cases.
> - Potential built by integrating $E$ inward region by region, with the metal as an equipotential.
> - Grounding imposed as $V(R)=0$, with surface charges expressed in terms of the unknown $Q_1$.
> - Correct signs of $E_r$ in each region; jumps at surface charges; zero in the metal.
> - Explicit statement: grounding sets $V$, not $Q$.
