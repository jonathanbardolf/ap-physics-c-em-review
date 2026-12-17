# u13-wp-09 — Solution and scoring guideline

**Question 2: Translation Between Representations (TBR) — 12 points**

## Worked solution

**A.** The loop occupies $x_f-s<x<x_f$. Add the area inside region 1 (positive) and subtract the area inside region 2:

| $x_f$ | what is inside the fields | $\Phi_B$ |
|---|---|---|
| $x_f<0$ | nothing | $0$ |
| $0\to s$ | width $x_f$ in region 1 | $Bs\,x_f$, rising to $Bs^2$ |
| $s\to2s$ | whole loop in region 1 | $Bs^2$ (constant) |
| $2s\to3s$ | $3s-x_f$ in region 1, $x_f-2s$ in region 2 | $Bs(5s-2x_f)$: from $+Bs^2$ to $-Bs^2$, zero at $x_f=5s/2$ |
| $3s\to4s$ | $4s-x_f$ in region 2 | $-Bs(4s-x_f)$, rising from $-Bs^2$ to 0 |
| $x_f>4s$ | nothing | $0$ |

![Solution: flux zero, then rising linearly to +Bs^2 at x_f = s, flat until 2s, falling linearly with twice the slope to -Bs^2 at 3s, then rising linearly to 0 at 4s, then zero](figures/u13-wp-09_Phi-vs-x_solution.svg)

**B.**
- $x_f=s/2$: **counterclockwise.** Flux into the page is increasing as more of the loop enters region 1. The induced current opposes this increase by producing a field out of the page inside the loop, which requires a counterclockwise current.
- $x_f=3s/2$: **zero.** The loop is entirely in the uniform field of region 1, so the flux is constant and there is no emf.
- $x_f=5s/2$: **clockwise.** The flux (into the page positive) is decreasing: into-page flux is being lost from region 1 and out-of-page flux is being gained from region 2. Opposing this change requires a field into the page inside the loop, so the current is clockwise. (The net flux happens to be zero here, but what matters is that it is changing.)

**C.** Faraday's law:
$$\mathcal E=-\frac{d\Phi_B}{dt}=-\frac{d\Phi_B}{dx_f}\frac{dx_f}{dt}$$
For $2s<x_f<3s$, $\Phi_B=Bs(5s-2x_f)$, so $d\Phi_B/dx_f=-2Bs$, and $dx_f/dt=v$:
$$|\mathcal E|=2Bsv,\qquad I=\frac{|\mathcal E|}{R}\ \Rightarrow\ \boxed{I=\frac{2Bsv}{R}}$$
Check with moving edges: the leading edge (in region 2) and trailing edge (in region 1) each have emf $Bsv$. Their $\vec v\times\vec B$ directions are opposite because the fields are opposite, so both drive current the same way around the loop, and the emfs add.

**D.** The external force must balance the magnetic force on the loop's current. When only one vertical edge is in a field, $F=IsB=\dfrac{B^2s^2v}{R}$. When $2s<x_f<3s$, both vertical edges are in fields, each carries $I=2Bsv/R$, and both forces point in $-x$, so $F=2\cdot\dfrac{2Bsv}{R}\cdot sB=\dfrac{4B^2s^2v}{R}$. Forces on the horizontal edges cancel.

![Solution: force zero for x_f < 0, B^2 s^2 v / R for 0 to s, zero for s to 2s, 4 B^2 s^2 v / R for 2s to 3s, B^2 s^2 v / R for 3s to 4s, zero beyond 4s](figures/u13-wp-09_F-vs-x_solution.svg)

**E.** **Consistent.** At constant speed, the external force does work at the rate the loop dissipates energy: $Fv=\mathcal E^2/R$. Since $|\mathcal E|=v\,|d\Phi_B/dx_f|$,
$$F=\frac{v}{R}\left(\frac{d\Phi_B}{dx_f}\right)^2.$$
So the force depends on the **square of the slope** of the flux graph. Where the flux graph is flat ($s<x_f<2s$ and outside the fields), the force is zero. Where the slope has magnitude $Bs$ ($0<x_f<s$ and $3s<x_f<4s$), the force is $B^2s^2v/R$, the same for a positive or negative slope. Where the slope has magnitude $2Bs$ ($2s<x_f<3s$), the force is four times as large. The force does not depend on the value of the flux itself, which is why it is zero at $x_f=3s/2$ (maximum flux) and largest at $x_f=5s/2$ (zero flux).

**Units check.** $\text{T}^2\text{m}^2(\text{m/s})/\Omega$: $Bsv$ is volts, $(Bsv)/R$ amps, times $sB$ gives A·m·T $=$ N ✓.
**Limiting case.** If region 2 had zero field, the middle segment would match the entry segment: slope magnitude $Bs$ and force $B^2s^2v/R$ ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For a sketch that is zero before $x_f=0$, increases linearly from 0 to a positive maximum between $0$ and $s$, and is constant between $s$ and $2s$. |
| | A2 | For a sketch that decreases linearly between $2s$ and $3s$ to a negative value equal in magnitude to the maximum, crossing zero at $5s/2$. |
| | A3 | For a sketch that returns linearly to zero between $3s$ and $4s$, with a slope smaller in magnitude than between $2s$ and $3s$ (half as steep), and stays at zero afterward. |
| B | B1 | For indicating counterclockwise at $s/2$, zero at $3s/2$, and clockwise at $5s/2$. Scoring note: two of the three correct earns this point if the third is consistent with the student's Part A sketch. |
| | B2 | For a justification that connects the direction of the current to opposing the **change** in flux (not the flux itself) for at least one nonzero case, and states that constant flux gives no current. |
| C | C1 | For a multistep derivation starting from Faraday's law, $\mathcal E=-d\Phi_B/dt$, or from $\mathcal E=B\ell v$ applied to the moving edges, together with $I=\mathcal E/R$. |
| | C2 | For accounting for both edges (or the slope $2Bs$ of the flux), so that the emf is $2Bsv$. |
| | C3 | For the correct answer $I=2Bsv/R$. |
| D | D1 | For a sketch with nonzero, equal force for $0<x_f<s$ and $3s<x_f<4s$, and zero force where the loop is fully inside region 1 or outside both regions. |
| | D2 | For a sketch whose value for $2s<x_f<3s$ is four times the value for $0<x_f<s$. Scoring note: a ratio consistent with an incorrect current in Part C earns this point. |
| E | E1 | For indicating that the sketches are consistent (or not, if consistent with the student's own sketches). |
| | E2 | For a justification that relates the force to the slope (rate of change) of the flux graph, e.g. $F\propto(d\Phi_B/dx_f)^2$, including that a flat flux graph means zero force. |
| | | **Total: 12 points** |

## Common mistakes (from Chief Reader commentary)
- Saying the induced current opposes the field or the flux, instead of the change in flux (CR 2010 Q3, CR 2022 Set 1 Q3).
- Naming "Lenz's law" or "right-hand rule" without showing how it applies (CR 2013 Q3, CR 2015 Q3).
- In the consistency part, treating the dissipated power (and so the drag force) as proportional to the emf rather than to its square (CR 2025 Q2, where few justified $P=\mathcal E^2/R$).
- Thinking that a loop sitting in a strong, constant field must have an induced current; constant flux induces nothing (CR 2022 Set 2).

## Typical errors
- Counting only one edge at $x_f=5s/2$ and getting $Bsv/R$.
- Concluding that the current is zero at $x_f=5s/2$ because the net flux is zero there.
- Drawing the Part D force as negative or switching sign where the flux slope changes sign; the force needed always points in $+x$, against the magnetic drag.
- Drawing equal slopes on the falling and final rising parts of the flux graph.
