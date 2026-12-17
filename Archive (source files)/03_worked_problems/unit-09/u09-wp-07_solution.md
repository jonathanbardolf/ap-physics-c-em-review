# u09-wp-07 — Solution

**Setup.** The potential energy belongs to the **system**: $U=\sum_{\text{pairs}}kq_iq_j/r_{ij}$, each pair counted once. Here there are three pairs: 1–2 and 2–3 at distance $d$, 1–3 at distance $2d$. With only electric forces acting and the spheres starting from rest, $K_f=U_i-U_f$ (energy conservation). Momentum is conserved only when nothing external holds any sphere.

## (a)
Work to assemble = final $U$ (starting from $U=0$ when all are far apart; brought in slowly, $\Delta K=0$):
$$W=k\frac{q^2}{d}+k\frac{q^2}{d}+k\frac{q^2}{2d}\quad\Rightarrow\quad\boxed{W=U_0=\frac{5kq^2}{2d}=\frac{5q^2}{8\pi\varepsilon_0d}}$$
(One at a time: bring Sphere 2: $0$. Bring Sphere 3: $kq^2/d$. Bring Sphere 1: $kq^2/d+kq^2/2d$. Same total.)

## (b)
By symmetry Spheres 1 and 3 move outward with equal speeds. Far away, every pair is far apart, so $U_f=0$. The fixed Sphere 2 does no work (it does not move):
$$2\cdot\tfrac12mv^2=\frac{5kq^2}{2d}\quad\Rightarrow\quad\boxed{v=\sqrt{\frac{5kq^2}{2md}}}$$

## (c)
**(i)** $\boxed{\text{No.}}$ At the start the forces on Sphere 2 from Spheres 1 and 3 are equal and opposite. Spheres 1 and 3 then move outward symmetrically (mirror images), so they stay equal distances from Sphere 2 and the net force on it stays zero. It starts at rest, so it stays at rest. (Consistent with momentum conservation: total momentum stays zero with $p_1=-p_3$.)

**(ii)** $\boxed{\text{Equal.}}$ Sphere 2 never moves, so the situation is exactly the same as in (b): the same $U_i$ turns into the kinetic energy of Spheres 1 and 3 only, shared equally.

## (d)
Only the pairs involving Sphere 3 change. Initially those pairs have $kq^2/d+kq^2/(2d)=\dfrac{3kq^2}{2d}$.

**(i)** At $x=3d$ Sphere 3 is $3d$ from Sphere 2 and $4d$ from Sphere 1: $\dfrac{kq^2}{3d}+\dfrac{kq^2}{4d}=\dfrac{7kq^2}{12d}$.
$$\tfrac12mv^2=\frac{3kq^2}{2d}-\frac{7kq^2}{12d}=\frac{11kq^2}{12d}\quad\Rightarrow\quad\boxed{v_{3d}=\sqrt{\frac{11kq^2}{6md}}}$$

**(ii)** Far away those pair energies are zero:
$$\tfrac12mv^2=\frac{3kq^2}{2d}\quad\Rightarrow\quad\boxed{v_\infty=\sqrt{\frac{3kq^2}{md}}}$$

## (e)
New initial energy: pairs 1–2 and 2–3 are now unlike charges.
$$U_i=-\frac{kq^2}{d}-\frac{kq^2}{d}+\frac{kq^2}{2d}=-\frac{3kq^2}{2d}<0,\qquad K_i=0$$
So the total energy is $E=-\dfrac{3kq^2}{2d}<0$. If Spheres 1 and 3 ended very far from Sphere 2 every pair energy would be $\approx0$, so $E=K_f\ge0$. Energy is conserved, so $E$ cannot go from negative to zero or positive: **the claim is impossible**. The system is bound. (In fact each outer sphere feels a net pull toward the center, $kq^2/d^2-kq^2/4d^2>0$, so they stay bound to Sphere 2.)

**Units check.** $kq^2/d$: $(\text{N·m}^2/\text{C}^2)(\text{C}^2)/\text{m}=\text{N·m}=\text{J}$ ✓; $\sqrt{\text{J/kg}}=\text{m/s}$ ✓.
**Limiting cases.** As $x\to\infty$ in (d)(i)-type reasoning, $\tfrac12mv^2=\dfrac{3kq^2}{2d}-kq^2\left(\dfrac1{x}+\dfrac1{x+d}\right)\to\dfrac{3kq^2}{2d}$, matching (d)(ii) ✓. If Sphere 1 were removed, (d)(ii) would become $\tfrac12mv^2=kq^2/d$, the two-charge result ✓.

> **Points a reader would look for**
> - All three pairs counted once each, with the $2d$ pair included.
> - Work to assemble equated to the final system potential energy.
> - Correct "who moves" accounting: kinetic energy shared by the released spheres only; fixed spheres do no work.
> - Symmetry (and momentum) argument for Sphere 2 staying at rest.
> - Only the pairs that change are used in (d).
> - Bound-system argument: negative total energy cannot reach a state with all $U=0$ and $K\ge0$.
