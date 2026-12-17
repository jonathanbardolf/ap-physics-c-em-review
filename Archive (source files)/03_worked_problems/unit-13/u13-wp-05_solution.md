# u13-wp-05 — Solution

**Setup.** An inductor's current cannot change instantly (that would need an infinite emf). So just after a switch moves, $I_L$ keeps its old value. A long time later, $dI_L/dt=0$, so the ideal inductor has no potential difference across it and behaves like a wire. Let $I_1$ be the current in $R_1$, $I_2$ in $R_2$, $I_L$ in the inductor: $I_1=I_2+I_L$.

## (a)
Just after closing, $I_L=0$, so all current goes through $R_1$ and $R_2$ in series.
**(i)** $I_1=\dfrac{\mathcal E}{R_1+R_2}=\dfrac{24}{18}\ \Rightarrow\ \boxed{I_1=1.3\ \text{A}}$
**(ii)** The inductor is in parallel with $R_2$: $\Delta V_L=I_1R_2=(1.33)(12)\ \Rightarrow\ \boxed{\Delta V_L=16\ \text{V}}$
**(iii)** $\dfrac{dI_L}{dt}=\dfrac{\Delta V_L}{L}=\dfrac{16}{0.90}\ \Rightarrow\ \boxed{\dfrac{dI_L}{dt}=18\ \text{A/s}}$

## (b)
The inductor acts as a wire and short-circuits $R_2$:
$$\boxed{I_2=0},\qquad \boxed{I_1=I_L=\frac{\mathcal E}{R_1}=4.0\ \text{A}}$$

## (c)
**(i)** Outer loop (battery, $R_1$, inductor): $\ \mathcal E-I_1R_1-L\dfrac{dI_L}{dt}=0$.
Loop through $R_2$ and the inductor: $\ I_2R_2=L\dfrac{dI_L}{dt}$, so $I_1=I_L+\dfrac{L}{R_2}\dfrac{dI_L}{dt}$.
Substitute:
$$\mathcal E-R_1I_L-L\left(1+\frac{R_1}{R_2}\right)\frac{dI_L}{dt}=0\quad\Longleftrightarrow\quad \frac{\mathcal E}{R_1}-I_L=\frac{L}{R_{\text{eq}}}\frac{dI_L}{dt},\qquad R_{\text{eq}}=\frac{R_1R_2}{R_1+R_2}=4.0\ \Omega$$
**(ii)** With $I_L(0)=0$:
$$\boxed{I_L(t)=\frac{\mathcal E}{R_1}\left(1-e^{-t/\tau}\right)=4.0\left(1-e^{-t/\tau}\right)\ \text{A},\qquad \tau=\frac{L}{R_{\text{eq}}}=\frac{0.90}{4.0}=0.225\ \text{s}}$$
(The inductor "sees" $R_1$ and $R_2$ in parallel, as the Thévenin resistance with the battery replaced by a wire.)
Half the final value: $1-e^{-t/\tau}=\tfrac12\Rightarrow t=\tau\ln2\ \Rightarrow\ \boxed{t=0.16\ \text{s}}$
Check against (a)(iii): $dI_L/dt|_0=(4.0)/(0.225)=17.8$ A/s ✓.

## (d)
**(i)** Opening S removes the battery and $R_1$. The inductor current, $4.0$ A, cannot change instantly, so it now flows around the loop through $R_2$:
$$\Delta V_{R_2}=I_LR_2=(4.0)(12)\ \Rightarrow\ \boxed{\Delta V_{R_2}=48\ \text{V}}$$
This is **twice the battery's 24 V**. The inductor can produce whatever emf is needed to keep its current momentarily unchanged.
**(ii)** The decay loop contains only $L$ and $R_2$: $\boxed{\tau'=L/R_2=0.075\ \text{s}}$. All the stored energy ends up in $R_2$:
$$Q=\tfrac12LI_L^2=\tfrac12(0.90)(4.0)^2\ \Rightarrow\ \boxed{Q=7.2\ \text{J}}$$
**(iii)**

![Inductor current rises from 0 toward 4.0 A with time constant 0.225 s (2.53 A at t = tau), stays at 4.0 A, then after the switch is opened (switch opened at an arbitrary later time, here 1.5 s) decays to 0 with time constant 0.075 s; no jump in the current at either switching](figures/u13-wp-05_IL_solution.svg)

Key features: starts at 0 with a finite slope; approaches 4.0 A; **continuous** at the instant of opening (no jump); then a much faster exponential decay to 0.

**Units check.** H/Ω $=$ (V·s/A)/(V/A) $=$ s ✓.
**Limiting cases.** $R_2\to\infty$ (branch removed): $\tau\to L/R_1$, the simple series RL ✓. $R_2\to0$: the inductor is bypassed, $\tau\to0$ ✓.

> **Points a reader would look for**
> - $I_L=0$ just after closing, so $R_1$ and $R_2$ are in series; the inductor's $\Delta V$ equals that of $R_2$ (CR 2008 Q2: confusing inductor and capacitor behavior at $t=0$).
> - Long after: inductor as a zero-resistance wire that shorts $R_2$, not "no current anywhere" (CR 2008 Q2, 2019 Set 1).
> - Time constant uses the resistance seen by the inductor, which changes when the switch opens (CR 2017: $\tau$ depends on $R$).
> - Sketch: correct start, asymptote, continuity at the switching instant.
