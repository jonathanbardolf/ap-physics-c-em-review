# u09-wp-01 — Solution

**Setup.** Potential is a **scalar**: add $kq_i/r_i$ for each charge, keeping the sign of each charge. No components, no directions. Distances: $A$ is $0.30$ m from $q_1$ and $\sqrt{0.40^2+0.30^2}=0.50$ m from $q_2$; $B$ is $0.50$ m from $q_1$ and $0.30$ m from $q_2$.

## (a)
$$V_A=k\left(\frac{q_1}{r_{1A}}+\frac{q_2}{r_{2A}}\right)=(8.99\times10^9)\left(\frac{3.0\times10^{-9}}{0.30}+\frac{-2.0\times10^{-9}}{0.50}\right)=(8.99\times10^9)(6.0\times10^{-9})$$
$$\boxed{V_A=53.9\ \text{V}}$$
$$V_B=(8.99\times10^9)\left(\frac{3.0\times10^{-9}}{0.50}+\frac{-2.0\times10^{-9}}{0.30}\right)=(8.99\times10^9)(-6.67\times10^{-10})\quad\Rightarrow\quad\boxed{V_B=-5.99\ \text{V}}$$

## (b)
"Slowly" means $\Delta K=0$, so all the work done by the agent goes into the system's potential energy: $W_{\text{ext}}=\Delta U=q_3(V_B-V_A)$.

**(i)**
$$W_{\text{ext}}=(5.0\times10^{-9})(-5.99-53.9)\quad\Rightarrow\quad\boxed{W_{\text{ext}}=-3.0\times10^{-7}\ \text{J}}$$
Negative: the positive charge "wants" to go toward lower potential, so the agent has to hold it back.

**(ii)** $W_{\text{field}}=-\Delta U=-q_3\,\Delta V$, so $\boxed{W_{\text{field}}=+3.0\times10^{-7}\ \text{J}}$. (The two works add to $\Delta K=0$.)

## (c)
**(i)** $V=0$ where $\dfrac{3.0}{|x|}=\dfrac{2.0}{|x-0.40|}$ (nC and m; $k$ cancels).
- Between the charges ($0<x<0.40$): $3(0.40-x)=2x\Rightarrow\boxed{x=0.24\ \text{m}}$.
- To the right ($x>0.40$): $3(x-0.40)=2x\Rightarrow\boxed{x=1.20\ \text{m}}$.
- To the left ($x<0$) the point is always closer to the larger charge $q_1$, so $V>0$ everywhere there: no solution (algebra gives $3(0.40+|x|)=2|x|$, i.e. $|x|<0$).

**(ii)** $\boxed{\text{No, }\vec E\neq0\text{ at }x=0.24\ \text{m}.}$ Between the charges, $q_1$'s field points away from it ($+x$) and $q_2$'s field points toward it (also $+x$). Two fields in the same direction cannot cancel. $V=0$ only says the *sum of the potentials* is zero; the field depends on how $V$ *changes* with position, and here $V$ is falling steeply from $+$ (near $q_1$) to $-$ (near $q_2$).

**Units check.** $(\text{N·m}^2/\text{C}^2)(\text{C}/\text{m})=\text{N·m/C}=\text{J/C}=\text{V}$; $\text{C}\cdot\text{V}=\text{J}$. ✓
**Limiting case.** If $q_2\to0$, $V_A\to kq_1/0.30=89.9$ V and the zero points move off to infinity (no negative charge to cancel). If $|q_2|=|q_1|$, the right-hand zero point goes to infinity ($3(x-0.4)=3x$ has no solution) and the middle one moves to the midpoint $x=0.20$ m. ✓

> **Points a reader would look for**
> - Scalar sum with signs kept; correct distance $0.50$ m for the "far" charge.
> - $W_{\text{ext}}=q\,\Delta V$ with $\Delta V=V_{\text{final}}-V_{\text{initial}}$ (order matters), and $W_{\text{field}}=-q\,\Delta V$.
> - Both $V=0$ positions; the region $x<0$ ruled out with a reason.
> - $V=0$ does **not** imply $E=0$, argued from field directions.
