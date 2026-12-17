# u09-wp-08 — Solution and scoring guideline

**Question 4: Qualitative/Quantitative Translation (QQT) — 8 points**

## Worked solution

**A.** $\boxed{v_2=v_1}$. Every element $dq$ of either arc is the same distance $R$ from $O$, so $V_O=k\displaystyle\int\frac{dq}{R}=\frac{kQ}{R}$ in both scenarios. Potential is a scalar: how the charge is arranged around $O$ does not matter, only its amount and distance. The field at $O$ does differ between the two scenarios (direction and size), but the speed far away depends only on the potential difference between $O$ and infinity: $\tfrac12mv^2=q\,(V_O-0)$. Same $V_O$, same final speed.

**B.** Energy conservation from $O$ (rest) to infinity ($V=0$):
$$K_i+U_i=K_f+U_f\quad\Rightarrow\quad0+qV_O=\tfrac12mv_3^2+0$$
Potential at $O$, using $V=k\displaystyle\int\frac{dq}{r}$:
- Arc: every $dq$ at distance $R$: $V_{\text{arc}}=\dfrac{kQ}{R}$.
- Rod: $dq=\dfrac{Q}{L}dx$ at distance $x$ from $O$, for $R\le x\le R+L$:
$$V_{\text{rod}}=k\int_R^{R+L}\frac{(Q/L)\,dx}{x}=\frac{kQ}{L}\ln\!\left(\frac{R+L}{R}\right)$$
$$\boxed{v_3=\sqrt{\frac{2kqQ}{m}\left[\frac1R+\frac1L\ln\!\left(1+\frac LR\right)\right]}=\sqrt{\frac{qQ}{2\pi\varepsilon_0m}\left[\frac1R+\frac1L\ln\!\left(1+\frac LR\right)\right]}}$$

**C.** $\boxed{v_4<v_3}$. In the expression from Part B the rod contributes $\dfrac1L\ln\!\left(1+\dfrac LR\right)$. Replacing $L$ by $2L$ gives $\dfrac1{2L}\ln\!\left(1+\dfrac{2L}{R}\right)$, which is smaller: the logarithm less than doubles while the prefactor halves (since $(1+L/R)^2>1+2L/R$). So $V_O$ is smaller and the sphere gains less kinetic energy. Physically, the same charge $Q$ is spread over positions farther from $O$, so $\sum k\,dq/r$ is smaller.

**Units check.** $\ln(\cdot)$ is dimensionless; the bracket has units 1/m; $kqQ/(m\cdot\text{m})$ is $\text{J/kg}=\text{m}^2/\text{s}^2$ ✓.
**Limiting cases.** $L\to0$: $\dfrac1L\ln(1+L/R)\to\dfrac1R$, so the rod acts as a point charge $Q$ at distance $R$ and $V_O\to2kQ/R$ ✓. $L\to\infty$: the rod's contribution $\to0$ (its charge is spread out to infinity), leaving the arc alone ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For indicating $v_2=v_1$. |
| | A2 | For indicating that every element of charge on either arc is the same distance $R$ from Point $O$ and potential is a scalar, so the potential at $O$ is the same (e.g. $V=kQ/R$ in both). |
| | A3 | For indicating that the final speed depends only on the potential (or potential energy) at the starting point relative to infinity, e.g. by using energy conservation. *Note: reasoning from the field or force at $O$ alone does not earn this point.* |
| B | B1 | For a multistep derivation that includes conservation of energy, e.g. $q\,\Delta V=-\Delta K$ or $U_i=K_f$, **or** $V=\dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\frac{dq}{r}$. |
| | B2 | For an integral for the rod's potential with $dq=\dfrac QL\,dx$ (or $\lambda\,dx$ with $\lambda=Q/L$), distance $x$, and limits $R$ to $R+L$. |
| | B3 | For a correct expression for $v_3$, e.g. $v_3=\sqrt{\dfrac{2kqQ}{m}\left[\dfrac1R+\dfrac1L\ln\dfrac{R+L}{R}\right]}$. *Note: equivalent forms, e.g. $\ln(R+L)-\ln R$, are accepted.* |
| C | C1 | For indicating $v_4<v_3$. |
| | C2 | For a justification that correctly references the functional dependence of the rod's term on $L$ in the expression from Part B (the term decreases when $L$ doubles with $Q$ fixed), **or** that the same charge is, on average, farther from $O$, so the potential at $O$ is smaller. |
| | | **Total: 8 points** |

**Example response for A:** "$v_2=v_1$. All of the charge on both arcs is a distance $R$ from $O$, and potential is a scalar, so $V_O=kQ/R$ either way. The sphere's kinetic energy far away equals $q(V_O-0)$, so the speeds are the same even though the fields at $O$ point in different directions."

## Typical errors (items tagged CR are from Chief Reader notes in the Chief Reader reports)
- Arguing Part A from the field: "the quarter arc's field is stronger at $O$, so the sphere goes faster." The field at the start does not set the final speed; the potential difference does.
- Using constant-acceleration kinematics, or equating force, field or potential directly to kinetic energy. The field changes along the path, so only energy conservation works (CR 2008 Q1 (d), released-charge part).
- Writing $V_{\text{rod}}=kQ/R$ or $kQ/(R+L/2)$, as if the rod were a point charge. Set up $\int dq/r$ with the right distance and limits.
- Adding the arc and rod contributions as vectors or with components. Potential is a scalar: just add.
- In C, answering from "the rod is longer, so there is more charge." The total charge is fixed; the justification must refer to the derived expression.
