# Unit 8 common mistakes (wrong → right)

## Gauss's law: enclosed charge
1. **Cylinder fraction.** Uniform cylinder, $r<R$: ✗ $q_{\text{enc}}=Q\,r^3/R^3$ → ✓ $q_{\text{enc}}=Q\,r^2/R^2$ (volume $\pi r^2L$ grows like $r^2$; $r^3/R^3$ is for spheres only).
2. **Density in place of charge.** ✗ $E\,4\pi r^2=\rho/\varepsilon_0$ → ✓ $E\,4\pi r^2=q_{\text{enc}}/\varepsilon_0$ with $q_{\text{enc}}=\rho\cdot\frac43\pi r^3$. Units check: $\rho/\varepsilon_0$ has units N/(C·m), not N·m²/C.
3. **Non-uniform sphere.** $\rho=Ar$: ✗ $q_{\text{enc}}=Ar\cdot\frac43\pi r^3$ → ✓ $q_{\text{enc}}=\int_0^rAs\,4\pi s^2\,ds=\pi Ar^4$. You can't multiply by volume when $\rho$ varies (CR 2019 Set 2 Q2).
4. **Non-uniform cylinder.** $\rho=Ar$: ✗ $dV=4\pi r^2dr$ or $dV=\pi r^2L$ → ✓ $dV=2\pi rL\,dr$, so $q_{\text{enc}}=\frac23\pi ALr^3$.
5. **Charge at the wrong radius.** Charge on a thin shell at $R_1$: ✗ "charge fills out to $r$" → ✓ $q_{\text{enc}}=\sigma_1\,2\pi R_1L$ for every $r>R_1$ (CR 2025 Q1).
6. **Thick shell.** $a<r<b$: ✗ $q_{\text{enc}}=\rho\frac43\pi r^3$ → ✓ $\rho\frac43\pi(r^3-a^3)$; the hollow core has no charge.
7. **Mixing $\lambda,\sigma,\rho$.** ✗ $q_{\text{enc}}=\sigma L$ → ✓ match the density to its dimension: $\lambda L$, $\sigma A$, $\rho V$ (CR 2025 Q1).

## Gauss's law: the surface
8. **Cylinder area.** ✗ flux $=E(2\pi rL+2\pi r^2)$ or $E\pi r^2$ → ✓ $E\,2\pi rL$; caps carry zero flux because $\vec E\parallel$ the caps (CR 2025 Q1).
9. **Using a fixed radius.** ✗ $E\,2\pi R_1L$ → ✓ the Gaussian radius is the variable $r$ where you want $E$ (CR 2025 Q1).
10. **Surface vs volume.** ✗ "Gaussian volume $\frac43\pi r^3$" in the flux → ✓ flux uses the *area* $4\pi r^2$; volume only enters $q_{\text{enc}}$.
11. **No symmetry argument.** ✗ $EA=q/\varepsilon_0$ with no justification → ✓ state why $E$ is constant and $\perp$ the surface (readers award this; CR 2019 Set 1 Q1).
11a. ✗ Gaussian surface must enclose the *whole* line charge → ✓ a coaxial cylinder shorter than the (long) line works; only its curved side carries flux (CR 2019 Set 1 Q1).
11b. ✗ Gauss's law for a *finite* cylinder's field → ✓ true but useless there: $E$ is not constant on any simple surface (CR 2019 Set 1 Q1).

## Sheets and conductors
12. ✗ Isolated charged sheet: $E=\sigma/\varepsilon_0$ → ✓ $\sigma/2\varepsilon_0$ (flux exits both faces).
13. ✗ Just outside a conductor: $E=\sigma/2\varepsilon_0$ → ✓ $\sigma/\varepsilon_0$ (no field inside the metal, so all flux exits one face).
14. ✗ Sheet field falls off with distance → ✓ infinite sheet: same $E$ at every distance.
15. ✗ Field inside a charged *insulating* sphere is zero → ✓ only conductors have $E=0$ inside; an insulator has $E\propto r$ (uniform).

## Flux
16. ✗ Flux $=E\times$ area of a weird closed surface → ✓ $\Phi=q_{\text{enc}}/\varepsilon_0$ for any closed surface (CR 2024 Q1a).
17. ✗ $\Phi=EA\sin\theta$ with $\theta$ from the surface → ✓ $EA\cos\theta$ with $\theta$ from the **normal**.
18. ✗ Flux units N/C or none; nC left unconverted → ✓ N·m²/C, and $1$ nC $=10^{-9}$ C (CR 2024 Q1a, Set 2 Q1a).
19. ✗ Charge outside the surface changes the net flux → ✓ it changes $\vec E$ on the surface but not $\oint\vec E\cdot d\vec A$.

## Field by integration
20. ✗ $E=k\int dq/r^2$ as a scalar for a ring → ✓ keep only the axial part: multiply by $\cos\theta=x/r$ first. Scalar integration gives $kQ/(x^2+R^2)$, wrong.
21. ✗ Rod on its axis: $E=kQ/(d+L/2)^2$ (charge at the midpoint) → ✓ $kQ/[d(d+L)]$; you must integrate $r$ over the rod (CR 2024 Q1, potential version).
22. ✗ Pulling $r$ out of the integral when it varies → ✓ write $r$ in terms of the integration variable ($r=\sqrt{x^2+y^2}$) before integrating.
23. ✗ Infinite-line result for a short rod → ✓ $2k\lambda/r$ needs $r\ll L$ and a point far from the ends.
24. ✗ Working backward from a given answer → ✓ start from $\vec E=k\int dq\,\hat r/r^2$ or Gauss's law; readers give no credit to reverse-engineering (CR 2023 Q1, 2024 Q1).

## Forces and fields
25. ✗ Adding Coulomb magnitudes from different directions → ✓ add components.
26. ✗ Force on a negative charge along $\vec E$ → ✓ opposite to $\vec E$.
27. ✗ Neutral conductor feels no force from a charge → ✓ it polarizes and is attracted (induced opposite charge is closer). Polarized spheres: the like excess charges sit *farther* apart than the centres, so the force is weaker than $kq_1q_2/d^2$ (CR 2021 Q2).
28. ✗ Grounding makes the object neutral → ✓ grounding fixes $V$, and the object can keep a nonzero (induced) charge.
29. ✗ Field-vs-$r$ sketch with the wrong shape between regions → ✓ $\propto r$ (uniform solid), $\propto1/r$ (outside cylinder), $\propto1/r^2$ (outside sphere), $0$ where $q_{\text{enc}}=0$; mark jumps at charged surfaces (CR 2025 Q1).
