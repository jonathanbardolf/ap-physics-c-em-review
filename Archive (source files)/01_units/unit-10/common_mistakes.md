# Unit 10: Common mistakes (wrong → right)

## Isolated vs connected
- **Using $\tfrac12C\Delta V^2$ when $\Delta V$ isn't fixed.** Wrong: isolated capacitor, $d$ doubled, "$C$ halves so $U=\tfrac12C V^2$ halves." → Right: $Q$ is fixed, so use $U=Q^2/2C$: $U$ **doubles**.
- **Not deciding what is held constant.** Wrong: treating an isolated capacitor as battery-connected (CR 2025 Q1). → Right: battery removed ⇒ $Q$ const; battery attached ⇒ $\Delta V$ const. A circuit diagram with an open switch is still isolated.
- **"$U$ depends only on $C$."** Wrong: "$C$ doubles so $U$ doubles." → Right: $U$ also depends on $Q$ or $\Delta V$; pick the form with the constant quantity (CR 2023 Q3).

## Dielectrics
- **Claiming $E$ changes when a dielectric is inserted with the battery connected.** Wrong: "$E=E_0/\kappa$." → Right: $\Delta V$ and $d$ are fixed, so $E=\Delta V/d$ is **unchanged**; $Q$ rises by $\kappa$ to keep it so. $E=E_0/\kappa$ is the **isolated** case.
- **"Field doesn't change" for an isolated capacitor.** Wrong: $E$ same (CR 2025 Q1). → Right: isolated ⇒ $E=E_0/\kappa$.
- **Applying $C=\kappa C_0$ to a partial fill.** Wrong: slab of thickness $d/2$ ⇒ $C=\kappa C_0$. → Right: series: $C=\dfrac{2\kappa}{\kappa+1}C_0$.
- **Mixing up series and parallel fills.** Slab over full area, part of gap → series. Slab across full gap, part of area → parallel ($C=\tfrac{\kappa+1}{2}C_0$ for half).
- **Metal slab treated as a dielectric of some finite $\kappa$ or as "no effect."** → Right: $E=0$ inside metal; $C=\varepsilon_0A/(d-t)$, independent of position.
- **Energy with dielectric, isolated.** Wrong: $U\to\kappa U_0$. → Right: $U\to U_0/\kappa$ (battery case is $\kappa U_0$).

## Geometry and integration
- **Parallel-plate formula on a cylinder** (the most common 2025 error, CR 2025 Q1). Wrong: $C=\kappa\varepsilon_0(2\pi rL)/(b-a)$. → Right: Gauss → $E\propto1/r$ → integrate → $C=2\pi\kappa\varepsilon_0L/\ln(b/a)$.
- **Sign of $\ln(b/a)$ ⇒ negative $C$.** Wrong: $C=2\pi\varepsilon_0L/\ln(a/b)<0$. → Right: $\Delta V$ is a magnitude, integrate inner→outer of $E\,dr$: $\ln(\text{outer}/\text{inner})>0$. Negative $C$ is always a sign error.
- **Spherical: $1/a-1/b$ flipped.** Wrong: $\Delta V\propto(1/b-1/a)<0$. → Right: $(1/a-1/b)=(b-a)/ab>0$ for $a<b$.
- **Gaussian surface errors** (CR 2025 Q1). Wrong: cross-section $\pi r^2$, counting end caps, using $R_1$ as the radius, or $Q_{\text{enc}}$ filling out to $r$. → Right: lateral area $2\pi rL$, caps carry no flux, $Q_{\text{enc}}=\sigma_1(2\pi R_1L)$ sits at $R_1$.
- **Integral shortcuts** (CR 2025 Q1). Wrong: substituting limits in one leap or replacing $r$ by $R_1$ in the integrand. → Right: write $\int E\,dr$, keep $r$ variable, show limits.
- **$E(r)$ sketch for coax** (CR 2025 Q1). Wrong: linear/parabolic curve, nonzero inside or outside. → Right: $0$ for $r<R_1$, $\propto1/r$ between, $0$ outside (net $Q_{\text{enc}}=0$); mark jumps.

## Conductors and grounding
- **$\sigma/2\varepsilon_0$ vs $\sigma/\varepsilon_0$.** Wrong: field just outside a conductor $=\sigma/2\varepsilon_0$. → Right: $\sigma/\varepsilon_0$ (field is zero on the metal side). $\sigma/2\varepsilon_0$ is a lone thin sheet. Between plates: $\sigma/2\varepsilon_0+\sigma/2\varepsilon_0=\sigma/\varepsilon_0$.
- **Grounding makes net charge zero.** Wrong: grounded shell around $+q$ has $Q=0$. → Right: grounding sets $V=0$; shell holds $-q$ (inner surface $-q$, outer $0$).
- **Inner-surface charge depends on the shell's net charge.** Wrong: $Q_{\text{inner}}=Q_s$. → Right: $Q_{\text{inner}}=-q_{\text{inside}}$ always; $Q_{\text{outer}}=Q_s+q$.
- **"Charge spreads uniformly on a sphere" with another charge nearby** (CR 2023 Q1). → Right: the conductor polarizes; opposite charge gathers on the near side.
- **Connected spheres get equal charge.** Wrong: $q_1=q_2$. → Right: equal **potential**, $q\propto R$; smaller sphere has larger $\sigma$.
- **$E=0$ inside ⇒ $V=0$ inside.** → Right: $V$ is constant (equal to the surface value), not zero.

## Charge sharing and energy (CR 2023 Q3)
- **Ignoring charge conservation.** Wrong: each ends with $Q_0$, or $Q_0/2$ each (only true for equal $C$). → Right: $Q_1+Q_2=Q_0$ and equal $\Delta V$: $Q_0/3$ on $C$, $2Q_0/3$ on $2C$.
- **Integrating $I^2R$ to get dissipated energy.** → Right: $E_{\text{diss}}=U_i-U_f$ of the capacitors.
- **Assuming energy is conserved when capacitors share charge.** → Right: $U_f=U_i/3$ in the example above; the loss is real (resistance/radiation).
