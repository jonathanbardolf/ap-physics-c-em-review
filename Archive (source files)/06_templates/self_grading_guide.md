# Self-grading guide

How to score your own FRQ against an official scoring guideline. Be a strict reader: grade only what is **written**, not what you meant.

## 1. Procedure
1. Finish the problem first, in pen, in the suggested time (MR 20-25 min, TBR 25-30, LAB 25-30, QQT 15-20).
2. Open the guideline. Go **part by part, point by point**: each row says "For ...". Mark each point earned or not, with a different colour from your work.
3. Write the total, then log every lost point in `error_log.md` with a skill tag and error type.
4. Redo any part where you lost 2+ points, solution closed, a few days later.

## 2. What earns points
| Point type | Earned by | Not earned by |
|---|---|---|
| **Setup / principle** | Starting from a fundamental law or an equation on the reference sheet, e.g. $\varepsilon=-d\Phi/dt$, $\oint\vec E\cdot d\vec A=Q_{enc}/\varepsilon_0$, $\Delta V=-\int\vec E\cdot d\vec r$ | Ohm's law alone for an induction derivation: a derivation with no fundamental equation earns nothing (2024 set 1 CR note) |
| **Substitution** | Putting the given expression or numbers into the written equation, with the integral written before $E$ is substituted | Writing a sheet formula and jumping to the answer; keeping limits as unnamed letters (2022 set 1, 2025 Q1 A(ii)) |
| **Algebra / steps** | Separate, visible steps ("multistep derivation"); variables cancelled in view | Giving a memorized result for a "derive" or "calculate" part |
| **Final answer** | Correct expression or number, with **units** and the requested form (symbols given in the problem only) | Right number with no or wrong units (the most common loss in 2023 and 2024 reports) |
| **Graph / sketch** | Shape matching your own derived dependence, labelled axes with quantity and unit, marked values and asymptotes | Linear sketch for $1/r$; axes with only "ohms"; scales fitted to data points |

## 3. "Justify" rubrics
A justification point needs **both** a claim and a reason from a principle (Gauss, Lenz, $\Delta V$ fixed, $P=\varepsilon^2/R$).
- Restating the claim ("so it is larger") earns nothing.
- Lenz: "opposes the **change in flux**" earns; "opposes the field" does not (2022 set 1 CR note).
- Consistency ("do the graph and the equation agree?"): name the dependence ($P\propto\varepsilon^2$, not $\propto\varepsilon$) and compare it to the sketch (2025 Q2 D).
- Capacitor claims need what is held fixed ($Q$ or $\Delta V$) stated first.
- Direction answers need the reasoning chain (which plate is positive, which way charge flows).

## 4. Consistency and carry-forward
- If an earlier part is wrong, a later part that uses your wrong value **correctly** can still earn its points; some guidelines say so explicitly (e.g. a sketch consistent with an incorrect $U\propto x^n$ expression).
- Check this honestly: your later work must really follow from your earlier answer, and not just resemble the right one.
- Sketches are graded against **your** expression when the guideline allows; against the official one when it says "consistent with the derived dependence" for a given result.

## 5. Common reasons points are denied
- No units, or wrong units; forgot a conversion (nC to C).
- Limits of integration missing, or $r$ replaced by $R_1$ in the integrand.
- Wrote the memorized generic solution when the prompt said "write the differential equation, do not solve" (2023 set 1).
- Used one data point instead of the slope of the best-fit line; slope points not marked ON the line (2022 set 1, 2023 set 1).
- Used the parallel-plate formula for a cylindrical capacitor (2025 Q1 B).
- Sign or direction missing: the answer says "magnitude" but not direction, or a Lenz answer with no step chain.
- Diagram without the explanation: the point is for the conclusion, not the picture.

Sources: the 2022-2025 Chief Reader reports; scoring style from `03_worked_problems/unit-10/u10-wp-08_solution.md`.
