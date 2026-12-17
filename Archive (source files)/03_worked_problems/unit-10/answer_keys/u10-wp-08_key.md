# u10-wp-08 — Answer key (TBR, 12 pt)

**A.** Points 1 and 2: equal-length arrows pointing **down** (from + top plate to − bottom plate). Point 3: **$\boxed{E=0}$**.

**B.** $U=\tfrac12C\Delta V_0^2$, $C=\varepsilon_0A/x$ $\Rightarrow$ $\boxed{U=\dfrac{\varepsilon_0A\,\Delta V_0^2}{2x}}$.

**C.** Trial 1 (S closed, $\Delta V$ fixed): $U=U_0d_0/x$, decreasing, concave up, $U_0/3$ at $3d_0$.
Trial 2 (S open, $Q$ fixed): $U=Q^2x/2\varepsilon_0A=U_0x/d_0$, straight line up to $3U_0$ at $3d_0$.

![Correct graphs of U vs x for both trials](figures/u10-wp-08_key_C.svg)

**D.** i. **Not consistent** (U falls in Trial 1).
ii. $\Delta V$ fixed, $C$ falls, so $Q=C\Delta V_0$ falls; charge flows back into the battery. Work by person ($2U_0/3$ over $d_0\to3d_0$) plus the lost stored energy ($2U_0/3$) goes into the battery ($\Delta Q\,\Delta V_0=\tfrac43U_0$). SymPy-checked.

## Points table
| Part | Pt | Criterion |
|---|---|---|
| A | A1 | Arrows at 1 and 2 point downward |
| | A2 | Arrows at 1 and 2 about equal length |
| | A3 | $E=0$ at Point 3 |
| B | B1 | Multistep derivation with $U=\tfrac12Q\Delta V$ or $\tfrac12C\Delta V^2$ and $C=\varepsilon_0A/x$ |
| | B2 | $\Delta V$ stays $\Delta V_0$ as $x$ changes |
| | B3 | $U=\varepsilon_0A\Delta V_0^2/2x$ |
| C | C1 | Trial 1 decreasing, concave up from $(d_0,U_0)$ |
| | C2 | Trial 2 straight line increasing from $(d_0,U_0)$ |
| | C3 | Values consistent: about $U_0/3$ and $3U_0$ at $3d_0$ |
| D | D1 | Not consistent with Trial 1 graph |
| | D2 | Charge on plates decreases (returns to battery) |
| | D3 | Work by person and lost stored energy go to the battery |
| | | **Total 12** |
