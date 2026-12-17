# Unit 8 formula sheet

"Sheet?" = printed on the official reference sheet (`00_course_framework/equation_sheet_notes.md`). Anything marked **no**: memorize or re-derive (see `derivations.md`).

| Formula | Sheet? | Use when | Don't use when |
|---|---|---|---|
| $\lvert\vec F_E\rvert=k\dfrac{\lvert q_1q_2\rvert}{r^2}$ | yes | two point charges, or outside spherical charges | extended objects (integrate); direction comes from signs |
| $\vec E=\vec F_E/q$, so $\vec F=q\vec E$ | yes | converting field ↔ force on any charge | — ($q$ is the charge feeling the field, not the source) |
| $E=\dfrac{k\lvert q\rvert}{r^2}$ | no | point charge, or outside a spherical distribution | inside a charged sphere, near lines/sheets |
| $\vec E=k\displaystyle\int\frac{dq}{r^2}\hat r$ | yes | rod, ring, arc (CED list) | as a scalar integral when components cancel |
| $dq=\lambda\,dx=\sigma\,dA=\rho\,dV$ | no | setting up any integral or $q_{\text{enc}}$ | — check units: C/m, C/m², C/m³ |
| $\Phi_E=\vec E\cdot\vec A=EA\cos\theta$ | no (sheet has $\Phi_E=\oint\vec E\cdot d\vec A$) | uniform $E$ through a flat area; $\theta$ from the normal | non-uniform $E$ or curved surface (integrate) |
| $\Phi_E=\displaystyle\int\vec E\cdot d\vec A$ | yes | flux through any surface | — |
| $\displaystyle\oint\vec E\cdot d\vec A=\frac{q_{\text{enc}}}{\varepsilon_0}$ | yes | flux through any **closed** surface; solving for $E$ with sphere/cylinder/plane symmetry | low symmetry (true but useless for $E$); open surfaces |
| $Q=\displaystyle\int\rho\,dV$, $dV=4\pi r^2dr$ or $2\pi rL\,dr$ | yes ($\int\rho\,dV$ only) | non-uniform $\rho(r)$ | uniform $\rho$ (just $\rho\times$volume) |
| Sphere, $r\ge R$: $E=\dfrac{kQ}{r^2}$; uniform, $r<R$: $E=\dfrac{kQr}{R^3}$ | no | spherical symmetry | non-uniform $\rho$ inside (redo $q_{\text{enc}}$) |
| Line / outside cylinder: $E=\dfrac{\lambda}{2\pi\varepsilon_0r}=\dfrac{2k\lambda}{r}$ | no | infinite line or long cylinder, $r>R$ | finite rods (use bisector formula), points near the ends |
| Uniform cylinder inside: $E=\dfrac{\rho r}{2\varepsilon_0}$ | no | $r<R$, uniform $\rho$ | — ($q_{\text{enc}}\propto r^2$, not $r^3$) |
| Non-conducting sheet: $E=\dfrac{\sigma}{2\varepsilon_0}$ | no | isolated sheet of charge, any distance | next to a conductor surface |
| Conductor surface: $E=\dfrac{\sigma}{\varepsilon_0}$ | no | just outside a conductor ($\sigma$ on that face) | an isolated insulating sheet |
| Ring axis: $E=\dfrac{kQx}{(x^2+R^2)^{3/2}}$ | no | on the axis only | off axis |
| Rod bisector: $E=\dfrac{kQ}{y\sqrt{y^2+L^2/4}}$; collinear: $E=\dfrac{kQ}{d(d+L)}$ | no | finite uniform rod, those two locations | other points (not in scope) |
| Semicircle at centre: $E=\dfrac{2k\lambda}{R}$ | no | uniform semicircular arc | quarter arcs etc.: redo the $\cos\theta$ integral |

Constants (on sheet): $k=9.0\times10^9$ N·m²/C², $\varepsilon_0=8.85\times10^{-12}$ C²/(N·m²), $e=1.60\times10^{-19}$ C.
Integrals **not** on the sheet: $\int\frac{dx}{(x^2+a^2)^{3/2}}=\frac{x}{a^2\sqrt{x^2+a^2}}$, $\int\frac{x\,dx}{(x^2+a^2)^{3/2}}=-\frac{1}{\sqrt{x^2+a^2}}$.
