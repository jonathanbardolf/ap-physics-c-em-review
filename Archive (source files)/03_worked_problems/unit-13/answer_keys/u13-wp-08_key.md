# Answer key: u13-wp-08 (Inductor that charges a capacitor), MR, 10 points

**Part A** Loop rule: $\boxed{\mathbf{\mathcal E-IR-L\,\dfrac{dI}{dt}=0}}$

**Part B** Long time in position 1: $dI/dt=0$, so $I_0=\mathcal E/R$. After the switch moves, the L-C loop conserves energy (no resistance, battery out of the loop). Starting principle: $U=\tfrac12LI^2+\tfrac12C(\Delta V)^2$ = constant. Capacitor uncharged at $t=0$; at maximum $\Delta V$ the current is zero:
$$\tfrac12L\left(\tfrac{\mathcal E}{R}\right)^2=\tfrac12C\,\Delta V_{\max}^2\ \Rightarrow\ \boxed{\mathbf{\Delta V_{\max}=\frac{\mathcal E}{R}\sqrt{\frac LC}}}$$

**Part C** $I_L=\dfrac{\mathcal E}{R}\cos\omega t$, $\omega=2\pi/T$: starts at $+\mathcal E/R$ with zero slope, zero at $T/4$, $-\mathcal E/R$ at $T/2$, zero at $3T/4$, $+\mathcal E/R$ at $T$.

![Inductor current: cosine from +E/R, through zero at T/4, minimum -E/R at T/2, zero at 3T/4, back to +E/R at T](../figures/u13-wp-08_key_c.svg)

**Part D** $\boxed{\mathbf{\text{New }\Delta V_{\max}<\text{original}}}$. $\Delta V_{\max}\propto1/\sqrt C$, so $C\to4C$ halves it. The same energy $\tfrac12LI_0^2$ is stored on a larger capacitor.

| Part | Points | Scoring |
|---|---|---|
| A | 2 | 1 for a loop-rule equation with $\mathcal E$, $IR$, $L\,dI/dt$ terms; 1 for correct signs |
| B | 4 | 1 starting principle/equation; 1 $I_0=\mathcal E/R$; 1 energy conservation with $\tfrac12LI_0^2$ and $\tfrac12C\Delta V^2$; 1 correct final expression |
| C | 2 | 1 sinusoid starting at $+\mathcal E/R$ with zero slope; 1 correct zeros/minimum at $T/4,T/2,3T/4$ and amplitude $\mathcal E/R$ |
| D | 2 | 1 "less"; 1 justification using $\Delta V_{\max}\propto C^{-1/2}$ |
| Total | 10 | |
