# Answers: Enclosed charge by geometry

Drill: [../q_enclosed_geometry.md](../q_enclosed_geometry.md) · Checked with SymPy.

**1.** Uniform: $Q_{enc} = Q\,(r/R)^3$ while inside.
(a) $\boxed{Q/8}$  (b) the whole sphere is inside, so $\boxed{Q}$.

**2.** Uniform $\rho$, so $Q_{enc} = \rho\cdot\tfrac43\pi(r^3 - a^3)$ between the radii.
(a) $r$ is inside the empty hollow: $\boxed{0}$.
(b) $\tfrac43\pi(0.03^3-0.02^3)(6.0\times10^{-4}) = \boxed{4.8\times10^{-8}\ \text{C}}$ (48 nC).
(c) Stop at the outer radius: $\tfrac43\pi(0.04^3-0.02^3)(6.0\times10^{-4}) = \boxed{1.4\times10^{-7}\ \text{C}}$.

**3.** (a) Thin shell element $dV = 4\pi r'^2\,dr'$:
$$Q_{enc} = \int_0^r \rho_0\frac{r'}{R}\,4\pi r'^2\,dr' = \boxed{\frac{\pi\rho_0 r^4}{R}}$$
(b) Total $Q = \pi\rho_0R^3$. Ratio $(1/2)^4 = \boxed{1/16}$. Most of the charge is near the surface, because $\rho$ grows with $r$.

**4.** (a) A coaxial cylinder of radius $r$ and length $L$. By symmetry the field points straight out from the axis; it skims along the end caps (never through them), so the caps add no flux.
(b) Element $dV = 2\pi r' L\,dr'$:
$$Q_{enc} = \int_0^r \rho_0\Big(1-\frac{r'}{R}\Big)2\pi r'L\,dr' = \boxed{2\pi L\rho_0\Big(\frac{r^2}{2} - \frac{r^3}{3R}\Big)}$$
(c) Set $r = R$ and divide by $L$: $\boxed{\lambda = \pi\rho_0R^2/3}$.

**5.** (a) Charge sits between $-x$ and $+x$ through area $A$: $\boxed{Q_{enc} = 2\rho A x}$ for $x<d$, and $\boxed{2\rho A d}$ for $x>d$ (stops growing at the slab face).
(b) Use the symmetry: $Q_{enc} = 2\int_0^x \rho_0\frac{x'}{d}A\,dx' = \boxed{\rho_0 A x^2/d}$.

**6.** (a) $\int_a^r \frac{\alpha}{r'}4\pi r'^2\,dr' = 2\pi\alpha(r^2-a^2)$, so
$$\boxed{Q_{enc} = 2\pi\alpha(r^2 - a^2) - q}$$
(b) $E = 0$ outside needs $Q_{enc}(b) = 0$: $\boxed{\alpha = \dfrac{q}{2\pi(b^2-a^2)}}$.

**7.** (a) Student: $\tfrac43\pi\rho_0 r^4/R$. Correct: $\pi\rho_0 r^4/R$. Too large by a factor $\boxed{4/3}$.
(b) $\rho$ is not the same at every radius, so you cannot multiply one value of $\rho$ by the volume. Add up thin shells instead: $\int\rho\,4\pi r^2\,dr$. The student used the largest density inside the Gaussian sphere (the value at radius $r$) for all of the charge.
