# u12-wp-05 — Solution

**Setup.** $\vec F=q\vec E+q\vec v\times\vec B$: the electric and magnetic forces act independently and add as vectors. Axes: $+x$ right, $+y$ up, $+z$ out of the page; $\vec B=-B\hat z$ in both regions.

## (a)
- **Electric force: down.** The top plate is positive, so $\vec E$ points from top to bottom ($-y$); a positive ion is pushed along $\vec E$.
- **Magnetic force: up.** $q\vec v\times\vec B=q\,vB\,(\hat x\times(-\hat z))=+q\,vB\,\hat y$.

The forces point in opposite directions, so for one particular speed they cancel.

## (b)
$$E=\frac{\Delta V}{d}=\frac{600}{0.010}=6.0\times10^4\ \text{V/m},\qquad qE=qvB\ \Rightarrow\ v=\frac{E}{B}=\frac{6.0\times10^4}{0.15}\ \Rightarrow\ \boxed{v=4.0\times10^5\ \text{m/s}}$$
Both forces are proportional to $q$, and mass never enters the balance (the net force is zero, so there is no acceleration for $m$ to resist). The selector picks a **speed**, not a mass.

## (c)
In the spectrometer the ion moves on a semicircle of radius $r=mv/eB$ and lands a diameter $D=2r$ from $S$:
$$D_6=\frac{2(6.015)(1.661\times10^{-27})(4.0\times10^5)}{(1.60\times10^{-19})(0.15)}\ \Rightarrow\ \boxed{D_6=0.333\ \text{m}}$$
$$D_7=\frac{2(7.016)(1.661\times10^{-27})(4.0\times10^5)}{(1.60\times10^{-19})(0.15)}\ \Rightarrow\ \boxed{D_7=0.388\ \text{m}}$$
$$\boxed{\Delta D=0.055\ \text{m}=5.5\ \text{cm}}$$
(The force at $S$ is $+y$, so both curve upward onto the plate, as drawn.)

## (d)
$\boxed{\text{Toward the top plate.}}$ The electric force $qE$ does not depend on speed, but the magnetic force $qvB$ grows with $v$. For $v>E/B$ the upward magnetic force is larger than the downward electric force, so the net force is up.

## (e) Extension (beyond CED 12.1–12.4; qualitative)
$\boxed{\text{The bottom edge is at the higher potential.}}$
- The electrons drift in the $-x$-direction (opposite the current). $\vec F=(-e)(-v_d\hat x)\times(-B\hat z)=(-e)(-v_dB\,\hat y)=+ev_dB\,\hat y$: electrons are pushed **up**.
- Electrons pile up on the top edge (negative); the bottom edge is left with a shortage of electrons (positive). So the bottom edge is at the higher potential.
- The separated charge makes a transverse electric field (from bottom to top) that pushes electrons back down. The build-up stops when that electric force balances the magnetic force on the drifting electrons, $eE_H=ev_dB$. After that, electrons drift straight along the strip. This transverse potential difference is the Hall effect; its sign tells you the sign of the carriers (positive carriers would make the top edge higher).

**Units check.** $\dfrac{\text{V/m}}{\text{T}}=\dfrac{\text{N/C}}{\text{N}/(\text{A}\cdot\text{m})}=\dfrac{\text{A}\cdot\text{m}}{\text{C}}=\text{m/s}$ ✓.
**Limiting case.** $D\propto m$: $D_7/D_6=7.016/6.015=1.166$, and $0.388/0.333=1.165$ ✓. Equal masses would land on the same spot.

> **Points a reader would look for**
> - Both force directions found separately, then balanced: $qE=qvB$.
> - Mass and charge cancel in the selector; the spectrometer separates by $m$ because $r\propto m$.
> - Faster ion: the magnetic force depends on $v$, the electric force does not.
> - Hall effect: carriers deflected sideways, charge builds up until the electric force balances the magnetic force; sign of the carriers sets which edge is higher.
