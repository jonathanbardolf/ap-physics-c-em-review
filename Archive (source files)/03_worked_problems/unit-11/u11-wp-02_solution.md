# u11-wp-02 — Solution

**Setup.** C and D are in series (same current, nothing branches off between them): $12\ \Omega$. That branch is in parallel with B (both connect the same two nodes). The parallel group is in series with A. Brightness follows power.

## (a)
$$R_{\parallel}=\left(\frac{1}{6.0}+\frac{1}{12}\right)^{-1}=4.0\ \Omega,\qquad \boxed{R_{eq}=6.0+4.0=10\ \Omega},\qquad \boxed{I=\frac{12\ \text{V}}{10\ \Omega}=1.2\ \text{A}}$$

## (b)
All 1.2 A passes through A: $\Delta V_A=(1.2)(6.0)=7.2$ V. The parallel group gets $\Delta V_\parallel=(1.2)(4.0)=4.8$ V. Then $I_B=4.8/6.0=0.80$ A and $I_C=I_D=4.8/12=0.40$ A (check: $0.80+0.40=1.2$ A ✓).
$$P=I^2R:\quad \boxed{P_A=8.64\ \text{W},\quad P_B=3.84\ \text{W},\quad P_C=P_D=0.96\ \text{W}}$$
$$\boxed{A>B>C=D}$$

## (c)
**(i)** **A becomes dimmer; B becomes brighter.** Removing D opens the C–D branch, so there is one fewer path between the two nodes and the resistance of that part of the circuit rises (from $4\ \Omega$ to B's $6\ \Omega$). The total resistance rises, so the battery current, which all goes through A, falls: A is dimmer. With a smaller current, A takes a smaller share of the fixed 12 V, so the potential difference across B (12 V minus A's) increases: B is brighter. (C goes out.)

**(ii)** A and B are now in series: $I=12/12=1.0$ A, $\boxed{P_A=P_B=6.0\ \text{W}}$. A: 8.64 W → 6.0 W (dimmer) ✓. B: 3.84 W → 6.0 W (brighter) ✓.

**Units check.** $\text{A}^2\cdot\Omega=\text{A}\cdot\text{V}=\text{W}$ ✓. Energy check: total power $P=I\mathcal E=(1.2)(12)=14.4$ W $=8.64+3.84+0.96+0.96$ ✓.
**Limiting case.** If C–D had zero resistance, B would be shorted and A would get all 12 V; if C–D had infinite resistance (as in part c), B and A share 12 V equally. The original 4.8 V across B lies between 0 and 6 V. ✓

> **Points a reader would look for**
> - Correct identification of series (C, D) and parallel (B with C–D) groups.
> - Current through A equals battery current; voltage, not current, is shared equally across parallel branches.
> - Ranking with the tie C = D stated.
> - Part (c) justification chains: fewer paths → larger $R_{eq}$ → smaller battery current → A dimmer → larger $\Delta V_B$ → B brighter. "The current that went to D now goes to B" alone is incomplete.
