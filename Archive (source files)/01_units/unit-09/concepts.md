# Unit 9: Electric Potential — concepts

CED 9.1–9.3 · MCQ 10–20% · Full steps: [derivations.md](derivations.md) · Traps: [common_mistakes.md](common_mistakes.md)

## 9.1 Electric Potential Energy
**Focus question:** How much energy is stored in an arrangement of charges?
- $U_E$ belongs to the **system**, not to one charge: it is the external work needed to bring the charges in from infinity ($U=0$ there).
- Two charges: $U_E=k\dfrac{q_1q_2}{r}$. **Keep the signs**: like charges $U>0$, opposite charges $U<0$ (bound).
- Many charges: add $kq_iq_j/r_{ij}$ over every **pair**, each pair once ($N$ charges → $N(N-1)/2$ terms).
- Why $1/r$ and not $1/r^2$: $U$ is the work integral of a $1/r^2$ force.

**Example A: three equal charges $q$ at the corners of an equilateral triangle of side $s$.** Three pairs, all the same distance apart, all positive products.
$$U=3\cdot\frac{kq^2}{s}\quad\Rightarrow\quad\boxed{\mathbf{U=\dfrac{3kq^2}{s}}}$$

**Example B: square of side $s$, charges alternating $+q,-q$ around it.** Four sides are unlike pairs at $s$; two diagonals are like pairs at $\sqrt2\,s$.
$$U=4\left(-\frac{kq^2}{s}\right)+2\left(\frac{kq^2}{\sqrt2\,s}\right)\quad\Rightarrow\quad\boxed{\mathbf{U=\dfrac{kq^2}{s}\left(\sqrt2-4\right)}}$$
Negative: you would have to do positive work to pull this arrangement apart.

## 9.2 Electric Potential
**Focus question:** What is the "energy per charge" at a point, and how is it tied to $\vec E$?
- $V=U_E/q_{\text{test}}$, a property of the **location** (V = J/C). Reference $V(\infty)=0$ unless the charge extends to infinity.
- From charges (a **scalar** sum, no components): $V=\dfrac{kq}{r}$, $V=k\sum\dfrac{q_i}{r_i}$, $V=k\displaystyle\int\dfrac{dq}{r}$.
- From the field: $\Delta V=V_b-V_a=-\displaystyle\int_a^b\vec E\cdot d\vec r$. Integrate in from $\infty$ **region by region**; where $E=0$, $V$ is constant (not zero).
- From $V$ back to the field: $E_x=-\dfrac{dV}{dx}$. $E$ = negative **slope** of $V(x)$; it points downhill in $V$.
- Equipotentials are $\perp\vec E$; no field component along one, so moving a charge along it costs zero work. Close spacing = strong field: $|E|\approx|\Delta V|/\Delta s$.
- Calculus scope (CED p. 44): infinite wire/cylinder, ring on axis, arc at center, finite rod (collinear or perpendicular bisector), plus $-\int\vec E\cdot d\vec r$ with Gauss fields. Disk on axis is **not** listed; electric dipoles ($\vec p$, torque) are not in the CED. Batteries make $\Delta V$ by chemistry.

**Example A: thin ring (radius $R$, charge $Q$), point on its axis at distance $x$.** Every $dq$ is the same distance $\sqrt{x^2+R^2}$ from the point, and $V$ is a scalar, so nothing cancels and nothing needs components.
$$V=k\int\frac{dq}{\sqrt{x^2+R^2}}=\frac{k}{\sqrt{x^2+R^2}}\int dq\quad\Rightarrow\quad\boxed{\mathbf{V=\dfrac{kQ}{\sqrt{x^2+R^2}}}}$$
Then $E_x=-dV/dx=kQx/(x^2+R^2)^{3/2}$, the Unit 8 result with far less work. Check: $x\gg R$ gives $kQ/x$ (point charge).

**Example B: uniformly charged solid sphere ($Q$, $R$), potential at the center.** Start at $\infty$; outside, $E=kQ/r^2$ gives $V(R)=kQ/R$. Inside, Gauss gives $E=kQr/R^3$; keep integrating inward from $R$ to $0$.
$$V(0)=\frac{kQ}{R}-\int_R^0\frac{kQr}{R^3}\,dr=\frac{kQ}{R}+\frac{kQ}{2R}\quad\Rightarrow\quad\boxed{\mathbf{V(0)=\dfrac{3kQ}{2R}}}$$
$V$ keeps rising inward because $E$ still points outward inside.

![E(r) and V(r) for a uniform insulating sphere (E rises linearly then falls as 1/r squared; V is a smooth hill peaking at 3kQ/2R) and for a conducting sphere or thin shell (E is zero inside then jumps; V is flat at kQ/R inside); V never jumps](figures/u09-notes_V-and-E-vs-r.svg)

## 9.3 Conservation of Electric Energy
**Focus question:** How fast is a charge going after it moves through a potential difference?
- $\Delta U_E=q\,\Delta V$. With only electric forces: $\Delta K+q\,\Delta V=0$.
- Positive charges speed up toward **lower** $V$; negative charges toward **higher** $V$. Both lose $U$.
- Slow move by an agent ($\Delta K=0$): $W_{\text{ext}}=q\,\Delta V$; work by the field $W_{\text{field}}=-q\,\Delta V$.
- Why energy, not kinematics: $E$ varies with position, so $a$ is not constant. Energy needs only the endpoints.
- Two free charges released together: use energy **and** momentum conservation. $1\ \text{eV}=1.60\times10^{-19}$ J.

**Example A: electron from rest through a 100 V potential difference (toward higher $V$).** $q=-e$, $\Delta V=+100$ V, so $\Delta U=-e(100\ \text{V})<0$ and $K$ rises by the same amount.
$$\tfrac12m_ev^2=e\,\Delta V\ \Rightarrow\ v=\sqrt{\frac{2(1.60\times10^{-19})(100)}{9.11\times10^{-31}}}\quad\Rightarrow\quad\boxed{\mathbf{v\approx5.9\times10^{6}\ m/s}}$$
Check: $v\ll c$, so the classical $K$ is fine.

**Skill tags:** `potential-by-integration`, `field-by-integration`, `field-by-region-sketch`, `equipotentials`, `potential-energy-conservation`, `graph-translation`, `limiting-case-check`.
