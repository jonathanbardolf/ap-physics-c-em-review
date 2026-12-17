# u13-wp-08 — Solution and scoring guideline

**Question 1: Mathematical Routines (MR) — 10 points**

## Worked solution

**A.** With $S$ in position 1, the loop is battery → $R$ → $S$ → $L$ → back to the battery. Going around it in the direction of the current, the battery raises the potential by $\mathcal E$, the resistor drops it by $IR$, and the inductor drops it by $L\,dI/dt$ (the current is growing):
$$\boxed{\mathcal E-IR-L\frac{dI}{dt}=0}$$

**B.** After a long time $dI/dt=0$, so the inductor has no potential difference and $I_0=\mathcal E/R$. Moving $S$ to position 2 leaves a loop with only $L$ and $C$: no resistance, so the total energy stays constant. The capacitor's potential difference is greatest when its charge is greatest, which is when the current is momentarily zero and all the energy is in the capacitor:
$$U_{L,\text{initial}}=U_{C,\max}\ \Rightarrow\ \tfrac12LI_0^2=\tfrac12C\,\Delta V_{\max}^2$$
$$\tfrac12L\left(\frac{\mathcal E}{R}\right)^2=\tfrac12C\,\Delta V_{\max}^2\ \Rightarrow\ \boxed{\Delta V_{\max}=\frac{\mathcal E}{R}\sqrt{\frac LC}}$$
(Alternative: $L\,d^2q/dt^2=-q/C$ gives $q=Q_{\max}\sin\omega t$ with $\omega=1/\sqrt{LC}$; $dq/dt=\mathcal E/R$ at $t=0$ gives $Q_{\max}=(\mathcal E/R)\sqrt{LC}$, and $\Delta V_{\max}=Q_{\max}/C$.)

**C.** The inductor's current cannot jump, so $I_L(0)=\mathcal E/R$. The charge oscillates as $q=Q_{\max}\sin\omega t$, so $I_L=dq/dt=\dfrac{\mathcal E}{R}\cos\left(\dfrac{2\pi t}{T}\right)$: a cosine that starts at $+\mathcal E/R$, is zero at $T/4$ and $3T/4$ (capacitor fully charged, one polarity then the other), reaches $-\mathcal E/R$ at $T/2$, and returns to $+\mathcal E/R$ at $T$.

![Solution: cosine curve starting at +E/R at t = 0, crossing zero at T/4, minimum -E/R at T/2, zero at 3T/4, back to +E/R at T](figures/u13-wp-08_IL-vs-t_solution.svg)

**D.** **New $\Delta V_{\max}$ < original $\Delta V_{\max}$.** Part B gives $\Delta V_{\max}\propto1/\sqrt C$, with $\mathcal E$, $R$ and $L$ unchanged. Multiplying $C$ by 4 divides $\Delta V_{\max}$ by $\sqrt4=2$. Physically, the same stored energy $\tfrac12L(\mathcal E/R)^2$ is shared into a larger capacitance, which needs a smaller potential difference to hold it.

**Units check.** $\dfrac{\text{V}}{\Omega}\sqrt{\dfrac{\text{H}}{\text{F}}}=\text{A}\cdot\Omega=\text{V}$, since $\sqrt{\text{H/F}}=\sqrt{(\text{V·s/A})/(\text{A·s/V})}=\text{V/A}$ ✓.
**Limiting cases.** $R\to\infty$: no current builds up, $\Delta V_{\max}\to0$ ✓. $L\to0$: no stored energy, $\Delta V_{\max}\to0$ ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For a loop-rule equation that includes a term $IR$ and a term $L\,dI/dt$, along with $\mathcal E$. |
| | A2 | For correct relative signs, e.g. $\mathcal E-IR-L\,dI/dt=0$ or an equivalent form such as $dI/dt=(\mathcal E-IR)/L$. |
| B | B1 | For identifying the inductor current at $t=0$ as $\mathcal E/R$, with reasoning that the inductor has no potential difference (or $dI/dt=0$) after a long time. |
| | B2 | For a statement of energy conservation in the $LC$ loop, e.g. $\tfrac12LI^2=\tfrac12C\Delta V^2$ or $\tfrac12LI^2=Q^2/2C$, or for the differential equation $L\,d^2q/dt^2=-q/C$ with its solution. |
| | B3 | For substituting $\mathcal E/R$ for the current into the energy (or equivalent) equation. |
| | B4 | For a correct answer, $\Delta V_{\max}=\dfrac{\mathcal E}{R}\sqrt{L/C}$, or an equivalent expression. Scoring note: an answer consistent with an incorrect current from B1 may earn this point only if it has the correct dependence on $L$ and $C$. |
| C | C1 | For a sketch that starts at $+\mathcal E/R$ with zero slope at $t=0$ and is a smooth, sinusoidal-looking curve. |
| | C2 | For a curve that crosses zero at $T/4$ and $3T/4$ and reaches $-\mathcal E/R$ at $T/2$, returning to $+\mathcal E/R$ at $T$. |
| D | D1 | For selecting "New $\Delta V_{\max}$ < original $\Delta V_{\max}$." |
| | D2 | For a justification that refers to the inverse dependence of $\Delta V_{\max}$ on $\sqrt C$ in the Part B expression (e.g., it becomes half as large). Scoring note: the justification point can be earned with an incorrect Part B expression if it is consistent with that expression. |
| | | **Total: 10 points** |

## Common mistakes (from Chief Reader commentary)
- Confusing inductor and capacitor behavior, for example concluding that no current flows once the inductor "blocks" it (CR 2008 Q2).
- Writing a final expression without the requested derivation (CR 2012 Q3).

## Typical errors
- Assuming the inductor current jumps when the switch moves, or justifying the long-time behavior with "the inductor takes all the current" instead of stating that its potential difference is zero because the current is no longer changing.
- Using $Q=C\mathcal E$ for the capacitor's charge, as if the battery charged it directly. The battery is not in the $LC$ loop.
- Sketching a decaying exponential in Part C. With no resistance in the loop the oscillation does not decay.
- Starting the Part C curve at zero, which would require the inductor current to jump at $t=0$.
- Saying the period changes and concluding $\Delta V_{\max}$ "increases because it takes longer"; the period does double ($T\propto\sqrt C$), but that is not what the question asks.
