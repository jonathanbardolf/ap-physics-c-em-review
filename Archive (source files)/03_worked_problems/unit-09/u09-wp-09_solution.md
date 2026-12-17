# u09-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

## Worked solution

**A.** $E_x=-dV/dx$: the field points toward **decreasing** $V$, and it is zero where the graph is flat.
- $P$ ($x=1.0$ cm): $V$ increases with $x$ (slope $+$), so $\boxed{\vec E\text{ points in }-x}$.
- $Q$ ($x=3.0$ cm): $V$ is constant, so $\boxed{E=0}$.
- $S$ ($x=6.0$ cm): $V$ decreases with $x$ (slope $-$), so $\boxed{\vec E\text{ points in }+x}$.

**B.**
$$E_x=-\frac{dV}{dx}=-\frac{d}{dx}\left[V_1-\beta(x-x_1)^2\right]\quad\Rightarrow\quad\boxed{E_x=2\beta\,(x-x_1)}$$
At $S$: $E_x=2(7.5\times10^4\ \text{V/m}^2)(0.060-0.040)\ \text{m}\Rightarrow\boxed{E_x=3.0\times10^{3}\ \text{V/m}}$ (positive: $+x$, consistent with Part A).

**C.** Region by region:
- $0<x<2.0$ cm: constant slope $\dfrac{60\ \text{V}}{0.020\ \text{m}}=3.0\times10^3$ V/m, so $E_x=-3.0\times10^3$ V/m.
- $2.0<x<4.0$ cm: $E_x=0$.
- $4.0<x<8.0$ cm: $E_x=2\beta(x-x_1)$, a straight line from $0$ at $4.0$ cm to $6.0\times10^3$ V/m at $8.0$ cm.

![E_x graph: a horizontal segment at -3 x 10^3 V/m from 0 to 2 cm, a horizontal segment at zero from 2 to 4 cm, then a straight line rising from zero at 4 cm to 6 x 10^3 V/m at 8 cm](figures/u09-wp-09_E-axes_solution.svg)

(The jump at $x=2.0$ cm means a sheet of charge sits there; the field is continuous at $x=4.0$ cm, where the graph of $V$ is smooth.)

**D.**
**i.** $\boxed{x=1.0\ \text{cm}}$ (Point $P$).

**ii.** *Energy (Figure 1):* the electron starts and stops with $K=0$, so $\Delta U=-e\,\Delta V=0$: it stops where $V$ is again equal to its starting value, $V(S)=60-7.5\times10^4(0.020)^2=30$ V. *Force (Part C):* at $S$, $E_x>0$, so the force on the negative electron, $F_x=-eE_x$, points in $-x$: it moves toward lower $x$ (toward higher $V$) and speeds up until $x=4.0$ cm. Between $2.0$ and $4.0$ cm, $E_x=0$, so it coasts at constant speed. For $x<2.0$ cm, $E_x<0$, so the force on it is in $+x$, opposite its motion, and it slows down. On the graph of $V$, the first point to the left of $S$ where $V=30$ V is $x=1.0$ cm.

(Its maximum speed, in $2.0\le x\le4.0$ cm, is from $\tfrac12m_ev^2=e(60-30)\ \text{V}$: $v\approx3.2\times10^6$ m/s.)

**Units check.** $\beta(x-x_1)$: $(\text{V/m}^2)(\text{m})=\text{V/m}$ ✓.
**Limiting case.** At $x=x_1$, $E_x=0$, matching the flat region to its left ✓. At $x=8.0$ cm, $E_x=2\beta(0.040)=6.0\times10^3$ V/m, equal to the slope of the tangent read from Figure 1 ($\approx60$ V/cm) ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For an arrow at $P$ directed in the $-x$-direction. |
| | A2 | For indicating $E=0$ at $Q$ (no arrow). |
| | A3 | For an arrow at $S$ directed in the $+x$-direction. |
| B | B1 | For a multistep derivation that includes $E_x=-\dfrac{dV}{dx}$. |
| | B2 | For a correct expression, $E_x=2\beta(x-x_1)$. *Scoring note: an expression with the opposite sign earns this point only if the direction at $S$ is stated correctly.* |
| | B3 | For a value of $E_x$ at $S$ of $3.0\times10^3$ V/m (or 3000 N/C), with units. |
| C | C1 | For a horizontal segment with negative $E_x$ for $0<x<2.0$ cm, at about $-3\times10^3$ V/m. |
| | C2 | For $E_x=0$ for $2.0<x<4.0$ cm. |
| | C3 | For a straight line with positive slope from $E_x=0$ at $x=4.0$ cm to about $6\times10^3$ V/m at $x=8.0$ cm. *Scoring note: earned for a line consistent with the expression in Part B even if B3 was not earned.* |
| D | D1 | For indicating $x=1.0$ cm. |
| | D2 | For a justification that uses energy conservation: the electron stops where the potential equals its starting potential (30 V), read from Figure 1. |
| | D3 | For a justification that uses the sketch: the force on the electron is opposite $\vec E$, so it speeds up where $E_x>0$, has constant speed where $E_x=0$, and slows down where $E_x<0$. |
| | | **Total: 12 points** |

**Example response for D(ii):** "The electron starts and stops at rest, so its potential energy $-eV$ must be the same at both places, so $V$ must be 30 V again; Figure 1 gives that at 1.0 cm. My $E_x$ graph shows why it gets there: $E_x$ is positive at $S$, so the force on the negative electron points left and it speeds up; it coasts where $E_x=0$; then for $x<2$ cm $E_x$ is negative, the force points right, and it slows to a stop."

## Typical errors (none here is tied to a specific Chief Reader note)
- Drawing the field toward **higher** potential, or reading the field from the *value* of $V$ instead of its *slope*.
- Putting an arrow at $Q$: a constant potential means zero field, not zero potential.
- Losing the minus sign in $E_x=-dV/dx$, then sketching an $E_x$ graph that disagrees with Part A. Keep the sketch consistent with Part A.
- Drawing the $E_x$ graph as a copy of the shape of $V$ (a downward curve) instead of its negative slope (a rising straight line).
- In D, treating the electron like a positive charge and sending it toward $+x$; or using constant-acceleration kinematics across the whole region.
