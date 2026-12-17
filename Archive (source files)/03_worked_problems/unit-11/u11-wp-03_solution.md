# u11-wp-03 — Solution

**Setup.** This network is not a series–parallel combination ($R_5$ joins the middles of two paths), so equivalent-resistance shortcuts fail and Kirchhoff's rules are needed. Take $V_b=0$, so $V_a=12$ V.

## (a)
$\boxed{\text{From c to d.}}$ With $R_5$ removed, each side is a simple voltage divider. Path a–c–b: the 12 V drop is shared $2:4$, so $R_1$ takes 4 V and $V_c=8$ V. Path a–d–b: shared $4:2$, so $R_3$ takes 8 V and $V_d=4$ V. Point c is at a higher potential than d, so when $R_5$ is connected, current flows from c to d (it will narrow the difference, but cannot reverse it).

## (b)
Unknowns: $I_1$ (a→c), $I_3$ (a→d), $I_5$ (c→d). Junction rule gives the rest: $I_2=I_1-I_5$ (c→b), $I_4=I_3+I_5$ (d→b).

Loop a–c–b–battery: $\ 12-2I_1-4(I_1-I_5)=0$
Loop a–d–b–battery: $\ 12-4I_3-2(I_3+I_5)=0$
Loop a–c–d–a: $\ -2I_1-4I_5+4I_3=0$

Solving (or, equivalently, node equations for $V_c$ and $V_d$):
$$V_c=7.2\ \text{V},\qquad V_d=4.8\ \text{V}$$
$$\boxed{I_1=2.4\ \text{A},\quad I_2=1.8\ \text{A},\quad I_3=1.8\ \text{A},\quad I_4=2.4\ \text{A},\quad I_5=0.60\ \text{A (c→d)}}$$
Check junction c: $2.4=1.8+0.6$ ✓; junction d: $1.8+0.6=2.4$ ✓; loop a–c–d–b: $12-2(2.4)-4(0.6)-2(2.4)=0$ ✓.

## (c)
Battery current $I=I_1+I_3=4.2$ A.
$$\boxed{R_{eq}=\frac{12\ \text{V}}{4.2\ \text{A}}=2.86\ \Omega\ \left(=\tfrac{20}{7}\ \Omega\right)},\qquad \boxed{P=I\mathcal E=50.4\ \text{W}}$$
Check: $\sum I^2R=2(2.4^2)(2)+2(1.8^2)(4)+(0.6^2)(4)=23.04+25.92+1.44=50.4$ W ✓.

## (d)
$I_5=0$ when $V_c=V_d$ with $R_5$ present, which is the same as with it removed: the two dividers must match, $\dfrac{R_1}{R_2}=\dfrac{R_3}{R_4}$:
$$\frac{2.0}{4.0}=\frac{4.0}{R_4}\ \Rightarrow\ \boxed{R_4=8.0\ \Omega}$$
(Then $V_c=V_d=8$ V.)

**Units check.** V/Ω = A; V·A = W ✓.
**Limiting cases.** $R_5\to0$: c and d merge, $R_{eq}=(2\parallel4)+(4\parallel2)=2.67\ \Omega$. $R_5\to\infty$: two 6 Ω paths in parallel, $R_{eq}=3.0\ \Omega$. Our $2.86\ \Omega$ lies between ✓ (checked numerically in the script).

> **Points a reader would look for**
> - Direction in (a) from a potential comparison, not "current takes the easier path".
> - Junction rule used to cut unknowns; loop equations with consistent signs (drop of $IR$ when going along the assumed current).
> - Numerical currents that satisfy every junction.
> - Balance condition stated as equal potentials at c and d.
