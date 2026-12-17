# Unit 10: Formula sheet

"Sheet" = printed on the official AP reference sheet. Everything marked **no** you must derive or remember.

| Formula | Sheet? | Use when | Do NOT use when |
|---|---|---|---|
| $C=Q/\Delta V$ | yes | Always (definition); start every derivation here | — |
| $C=\kappa\varepsilon_0A/d$ | yes | Parallel plates, gap fully filled | Cylinder/sphere (CR 2025 Q1); partial fills |
| $U_C=\tfrac12Q\Delta V$ | yes | Any capacitor | — |
| $U_C=\tfrac12C\Delta V^2$ | no | $\Delta V$ is fixed (battery connected) | Isolated capacitor whose $C$ changes |
| $U_C=Q^2/2C$ | no | $Q$ is fixed (isolated) | Battery connected while $C$ changes |
| $\kappa=\varepsilon/\varepsilon_0$ | yes | Define $\kappa$; replace $\varepsilon_0\to\kappa\varepsilon_0$ in the filled region | — |
| $C=\kappa C_0$ | no (CED) | Dielectric fills the **whole** gap | Partial fills (use series/parallel) |
| $\kappa=E_0/E$ | no (CED) | Isolated capacitor, dielectric inserted | Battery connected ($E$ stays $\Delta V/d$) |
| $C_p=\sum C_i$, $1/C_s=\sum1/C_i$ | yes | Topic 11.8 (Unit 11): parallel = same $\Delta V$; series = same $Q$ | Mixing up with resistor rules |
| $E=Q/(\varepsilon_0A)=\sigma/\varepsilon_0$ | no (CED) | Between parallel plates; just outside any conductor | Isolated single sheet ($\sigma/2\varepsilon_0$) |
| $E=\sigma/2\varepsilon_0$ | no | One isolated, thin, infinite sheet | At a conductor's surface |
| $\Delta V=Ed$ | no | Uniform field (parallel plates) | Spherical/cylindrical gaps (integrate) |
| $C_{\text{sph}}=4\pi\varepsilon_0ab/(b-a)$ | no | Concentric spheres | — (derive it: recipe in derivations.md) |
| $C_{\text{iso}}=4\pi\varepsilon_0a$ | no | Isolated sphere ($b\to\infty$) | — |
| $C_{\text{cyl}}=2\pi\varepsilon_0L/\ln(b/a)$ | no | Coaxial cylinders, $L\gg b$ | — (always $\ln(\text{outer}/\text{inner})$) |
| $C=\varepsilon_0A/(d-t+t/\kappa)$ | no | Slab of thickness $t$, full area | Slab covering part of the area |
| $C=\varepsilon_0(\kappa A_1+A_2)/d$ | no | Slab fills gap over part of the area | Slab partly fills the gap |
| $C=\varepsilon_0A/(d-t)$ | no | Uncharged metal slab, thickness $t$ | — |
| $u_E=\tfrac12\varepsilon_0E^2$ | no | Energy per volume; integrate over the gap | In a dielectric use $\tfrac12\kappa\varepsilon_0E^2$ |
| $q_1/q_2=R_1/R_2$ | no | Far-apart spheres joined by a wire | Spheres close together |
| $V=kQ/R$ | no | Surface (and interior) of a charged conducting sphere | — |

**Decide first:** isolated → $Q$ constant; battery connected → $\Delta V$ constant; grounded → $V=0$ (not $Q=0$).

**Quick changes, parallel plate** ($d\to2d$): isolated: $C\div2$, $\Delta V\times2$, $E$ same, $U\times2$. Battery: $C\div2$, $Q\div2$, $E\div2$, $U\div2$.
