# Unit 9: Electric Potential — derivations

Only what the exam asks. Each: setup → steps → units → limit check. $k=1/4\pi\varepsilon_0$. All results checked with SymPy (SymPy).

**Two routes to $V$.** (1) $V=k\int dq/r$ when you know the charges (rods, rings, arcs). (2) $\Delta V=-\int\vec E\cdot d\vec r$ when Gauss's law already gave $E$ (spheres, cylinders). CR reports: on rod problems, route 1 earns the points; route 2 with a "constant" point-charge field does not (CR 2024 Set 1 Q1, Set 2 Q1).

---

### u09-deriv-point-charge — $V$ of a point charge from $-\int\vec E\cdot d\vec r$
1. Reference $V(\infty)=0$. Path: radially in from $\infty$ to $r$; $\vec E=\dfrac{kq}{s^2}\hat r$, $d\vec r=\hat r\,ds$, so $\vec E\cdot d\vec r=\dfrac{kq}{s^2}ds$.
2. $V(r)-0=-\displaystyle\int_\infty^r\frac{kq}{s^2}\,ds=-\Big[-\frac{kq}{s}\Big]_\infty^r=\boxed{\mathbf{\dfrac{kq}{r}}}$
3. Sign sense: walking in against the field of a $+q$ raises $V$. ✓ (The minus sign and the reversed limits both matter: do not drop either.)
- Units: (N·m²/C²)(C)/m = N·m/C = J/C = V ✓. Limit: $r\to\infty$ gives $V\to0$ ✓.

### u09-deriv-system-energy — potential energy of a system of point charges
1. Assemble slowly from infinity ($\Delta K=0$, so $W_{\text{ext}}=\Delta U$). Bring $q_1$: no other charges, $W_1=0$.
2. Bring $q_2$ to $r_{12}$: $W_2=q_2V_1=kq_1q_2/r_{12}$.
3. Bring $q_3$: $W_3=q_3(V_1+V_2)=kq_1q_3/r_{13}+kq_2q_3/r_{23}$.
4. Total: $\boxed{\mathbf{U=\sum_{i<j}\dfrac{kq_iq_j}{r_{ij}}}}$ — one term per pair; order of assembly does not matter.
- Units: $kq^2/r$ → N·m = J ✓. Limit: move one charge to $\infty$ and every term containing it vanishes ✓.

### u09-deriv-solid-sphere — $V(r)$ for a uniformly charged insulating sphere ($Q$, $R$)
Fields (Gauss, unit 8): $E=kQ/r^2$ for $r\ge R$; $E=kQr/R^3$ for $r<R$.
1. Outside ($r\ge R$): same integral as a point charge, $V=\boxed{\mathbf{kQ/r}}$.
2. Inside: start from $\infty$, cross region 1 to $R$, then region 2 to $r$:
$$V(r)=-\int_\infty^R\frac{kQ}{s^2}ds-\int_R^r\frac{kQs}{R^3}ds=\frac{kQ}{R}+\frac{kQ}{2R^3}(R^2-r^2)=\boxed{\mathbf{\dfrac{kQ}{2R^3}\left(3R^2-r^2\right)}}$$
- Units: $kQ/R$ → V ✓. Checks: at $r=R$ both pieces give $kQ/R$ (continuous) ✓; $V(0)=\tfrac32kQ/R$ (maximum, since $E$ points outward) ✓; $-dV/dr=kQr/R^3$ recovers the inside field ✓.

### u09-deriv-nested-shells — two concentric thin shells, $q_1$ at $a$, $q_2$ at $b$ ($a<b$)
Fields: $r>b$: $E=k(q_1+q_2)/r^2$; $a<r<b$: $E=kq_1/r^2$; $r<a$: $E=0$.
1. $r>b$: $V=\boxed{\mathbf{k(q_1+q_2)/r}}$.
2. $a<r<b$: $V(r)=V(b)-\displaystyle\int_b^r\frac{kq_1}{s^2}ds=\frac{k(q_1+q_2)}{b}+kq_1\Big(\frac1r-\frac1b\Big)=\boxed{\mathbf{\dfrac{kq_1}{r}+\dfrac{kq_2}{b}}}$
3. $r<a$ (**zero-field region**): $\Delta V=-\int0\,dr=0$, so $V$ stays at its value at $a$: $V=\boxed{\mathbf{\dfrac{kq_1}{a}+\dfrac{kq_2}{b}}}$ — constant, **not zero**.
- Shortcut check: each shell contributes $kq/r$ outside itself and $kq/(\text{its radius})$ inside itself; superpose ✓. Limit: $q_2=-q_1$ gives $V(a)-V(b)=kq_1\left(\frac1a-\frac1b\right)$, the spherical-capacitor $\Delta V$ (unit 10) ✓. Units ✓.
- Same pattern for conductors: inside the metal $E=0$, so $V$ is flat across the metal. Sketch check: $V(r)$ pieces must join (continuous); vertical dashed lines mark region boundaries, not asymptotes (CR 2022 Set 1 & Set 2 Q1).

### u09-deriv-line-charge — $\Delta V$ near an infinite line/cylinder ($\lambda$)
1. Gauss: $E=\dfrac{\lambda}{2\pi\varepsilon_0 r}$ outside. $V(\infty)=0$ fails (the integral diverges), so use a difference.
2. $V(b)-V(a)=-\displaystyle\int_a^b\frac{\lambda}{2\pi\varepsilon_0s}ds=\boxed{\mathbf{-\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{b}{a}}}$
- Sign: $b>a$, $\lambda>0$ → $V(b)<V(a)$ (farther is lower) ✓. Limit: $b=a$ gives 0 ✓. Units: C/m ÷ C²/(N·m²) = N·m/C = V ✓. Write the integral first and keep $r$ as the variable; substitute limits at the end (CR 2025 Q1).

### u09-deriv-ring-axis — ring ($Q$, $R$) on its axis, plus semicircular arc at center
1. Every $dq$ is at distance $\sqrt{x^2+R^2}$ from the point. $V$ is a scalar: no components.
2. $V=k\displaystyle\int\frac{dq}{\sqrt{x^2+R^2}}=\boxed{\mathbf{\dfrac{kQ}{\sqrt{x^2+R^2}}}}$
3. $E_x=-\dfrac{dV}{dx}=\dfrac{kQx}{(x^2+R^2)^{3/2}}$.
- Limits: $x\gg R$ → $kQ/x$ ✓; $x=0$ → $V=kQ/R$ but $E=0$ (V nonzero where E is zero) ✓.
- **Arc at its center** (any fraction of a circle, total charge $Q$, radius $R$): every $dq$ is at distance $R$, so $V=\boxed{\mathbf{kQ/R}}$ (same as a full ring).
- Disk on axis is **outside** the CED calculus list; skip unless a problem walks you through it.

### u09-deriv-rod — finite rod (length $L$, uniform $\lambda=Q/L$)
![Rod setups: (a) P on the rod's line a distance d before the near end, element dq at u, distance d+u; (b) P at height y on the perpendicular bisector, element dq at u, distance square root of u squared plus y squared](figures/u09-deriv-rod_setup.svg)

**(a) Collinear point**, distance $d$ beyond one end. Put the near end at the origin, rod along $+u$, point at $u=-d$. Element $dq=\lambda\,du$ at distance $d+u$.
$$V=k\lambda\int_0^L\frac{du}{d+u}=k\lambda\big[\ln(d+u)\big]_0^L=\boxed{\mathbf{k\lambda\ln\dfrac{d+L}{d}}}$$
- Limit: $d\gg L$: $\ln(1+L/d)\approx L/d$ → $kQ/d$ (point charge) ✓. Units: $k\lambda$ → V; log is dimensionless ✓.

**(b) Perpendicular bisector**, distance $y$ from the center. Rod on $-L/2\le u\le L/2$; distance $\sqrt{u^2+y^2}$.
$$V=k\lambda\int_{-L/2}^{L/2}\frac{du}{\sqrt{u^2+y^2}}=\boxed{\mathbf{2k\lambda\ln\!\left(\dfrac{L/2+\sqrt{L^2/4+y^2}}{y}\right)}}$$
(uses $\int du/\sqrt{u^2+y^2}=\ln(u+\sqrt{u^2+y^2})$, not on the sheet.)
- Limit: $y\gg L$ → $kQ/y$ ✓. Then $E_y=-dV/dy=\dfrac{k\lambda L}{y\sqrt{y^2+L^2/4}}$, matching the unit 8 result ✓.

### u09-deriv-E-from-V — field from $V(x)$, including graphs
1. Along $x$: $dV=-E_x\,dx$ ⇒ $E_x=-dV/dx$. On a graph: $E_x=-(\text{slope})$.
2. Example graph: $V$ rises linearly 0 → 40 V over $0\le x\le2.0$ cm, is flat at 40 V for $2\le x\le4$ cm, falls linearly to 0 by $x=5$ cm, then stays at 0.
   - $0$–$2$ cm: slope $=40/0.020=2000$ V/m ⇒ $\boxed{\mathbf{E_x=-2.0\times10^3\ V/m}}$ (points $-x$).
   - $2$–$4$ cm: slope 0 ⇒ $E_x=0$ (even though $V=40$ V).
   - $4$–$5$ cm: slope $=-40/0.010$ ⇒ $\boxed{\mathbf{E_x=+4.0\times10^3\ V/m}}$.

![Top: V(x) rises from 0 to 40 V over 0 to 2 cm, is flat to 4 cm, falls to 0 at 5 cm, then flat. Bottom: E_x is -2000 V/m, then 0, then +4000 V/m, then 0](figures/u09-deriv-E-from-V_graph.svg)
- Units: V/m = N/C ✓. Check: $\vec E$ points from high to low $V$ in every region ✓. Convert cm → m before dividing.
- Equipotential map: pick the two isolines bracketing the point, $|E|\approx|\Delta V|/\Delta s$ (use the grid scale), direction $\perp$ isolines toward lower $V$.

### u09-deriv-energy-conservation — charge moving through a potential difference
1. Only electric forces: $K_i+qV_i=K_f+qV_f$ ⇒ $\Delta K=-q\,\Delta V$.
2. From rest: $\tfrac12mv^2=-q\,\Delta V$ ⇒ $\boxed{\mathbf{v=\sqrt{2|q\,\Delta V|/m}}}$ (needs $q\,\Delta V<0$).
3. Example: charge $q$ (mass $m$) released from rest at $r_0$ from a fixed like charge $Q$:
$$\tfrac12mv^2=kqQ\Big(\frac1{r_0}-\frac1r\Big)\ \Rightarrow\ \boxed{\mathbf{v(r)=\sqrt{\dfrac{2kqQ}{m}\Big(\dfrac1{r_0}-\dfrac1r\Big)}}}$$
- Units: $\sqrt{\text{J/kg}}$ = m/s ✓. Limits: $r=r_0$ → $v=0$ ✓; $r\to\infty$ → $v=\sqrt{2kqQ/(mr_0)}$, finite ✓.
- If both charges are free, add momentum conservation: $m_1v_1=m_2v_2$.
