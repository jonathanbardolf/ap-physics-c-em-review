# Unit 12: Magnetic Fields and Electromagnetism (concepts)

Quick reference. Full derivations: `derivations.md`. Traps: `common_mistakes.md`. $\otimes$ = into the page, $\odot$ = out of the page. $\mu_0=4\pi\times10^{-7}$ T·m/A; 1 T = 1 N/(A·m).

## 12.1 Magnetic Fields
**Focus question:** What makes a magnetic field, and what does it do to magnets and materials?
- $\vec B$ is a vector field that pushes on **moving** charges, currents and magnetic materials. Sources are dipoles (spinning/circulating charge), never monopoles: a broken magnet gives two magnets.
- Field lines are closed loops: out of N, into S outside a magnet, S → N inside. So $\oint\vec B\cdot d\vec A=0$ through **any** closed surface (Gauss's law for magnetism, Maxwell's 2nd equation).
- A dipole (compass, current loop) in $\vec B$ twists to line up with the field. Like poles repel, unlike attract; a dipole's field weakens with distance. Earth ≈ a dipole.
- Materials: ferromagnets (Fe, Ni, Co) align domains and can stay magnetized; paramagnets (Al, Ti, Mg) align weakly, then lose it; every material is weakly diamagnetic (opposes $\vec B$). Permeability measures how much a material magnetizes; vacuum has the constant $\mu_0$, matter's $\mu$ is not a constant.
- *Extension (not CED-named):* a loop with $N$ turns, current $I$, area $A$ has $\mu=NIA$ (normal by the right-hand curl), and $\tau=\mu B\sin\theta$ turns it toward alignment.

**Example A: Closed box around the N end of a bar magnet; 3.0 mWb leaves through the five faces in the air.** The magnet itself passes through the sixth face, and inside the magnet $\vec B$ runs S → N, into the box. Lines are closed, so $\oint\vec B\cdot d\vec A=0$.
$$\Phi_6+3.0\text{ mWb}=0\quad\Rightarrow\quad\boxed{\Phi_6=-3.0\text{ mWb (flux enters through the magnet)}}$$

## 12.2 Magnetism and Moving Charges
**Focus question:** What force does $\vec B$ put on a moving charge, and what field does the charge make?
- $\vec F_B=q\,\vec v\times\vec B$, size $|q|vB\sin\theta$. Right hand for $+q$; **flip it for $-q$**. No force if $v=0$ or $\vec v\parallel\vec B$.
- $\vec F_B\perp\vec v$ always, so it **does no work**: speed and KE stay constant; only the direction changes.
- $\vec v\perp$ uniform $\vec B$ → circle: $|q|vB=mv^2/r$ gives $r=mv/|q|B$, $T=2\pi m/|q|B$ (period independent of speed). A $\vec v$ component along $\vec B$ makes a helix. (Circular motion is not named in the CED; it is Newton's 2nd law applied to 12.2.B.)
- $\vec E$ and $\vec B$ act independently: $\vec F=q\vec E+q\vec v\times\vec B$. Crossed fields pass undeflected only the speed $v=E/B$ (velocity selector).
- Hall effect (CED: describe it): in a current-carrying strip in $\vec B$, carriers are pushed to one side; the separated charge makes a transverse $\Delta V$. Its sign tells you the carriers' sign.
- A moving charge makes $\vec B\perp$ both $\vec v$ and $\vec r$, largest when $\vec v\perp\vec r$, zero straight ahead or behind.

![Positive charge moving +x in a field into the page: force +y, counterclockwise circle of radius mv/|q|B; a negative charge would circle clockwise](figures/u12-notes_charge-paths.svg)

**Example A: Proton, $v=2.0\times10^6$ m/s, $\perp B=0.50$ T.** Magnetic force is the centripetal force.
$$r=\frac{mv}{eB}=\frac{(1.67\times10^{-27})(2.0\times10^6)}{(1.60\times10^{-19})(0.50)}\quad\Rightarrow\quad\boxed{r\approx4.2\text{ cm}}$$
**Example B: Electron moving $+x$, $\vec B$ along $+z$.** $\hat x\times\hat z=-\hat y$, then flip for $-e$.
$$\boxed{\vec F_B\text{ along }+\hat y,\ \ |F|=evB}$$

## 12.3 Magnetic Fields of Current-Carrying Wires and the Biot–Savart Law
**Focus question:** What field does a current make, and what force does a field put on a current?
- Biot–Savart: $d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\vec\ell\times\hat r}{r^2}$, $\hat r$ from the element to the point. Vector integral: cancel by symmetry first.
- $\vec B$ circles **around** a wire (right thumb along $I$, fingers curl with $\vec B$); never along, toward or away from it.
- CED boundary: compute only on the perpendicular bisector of a straight segment, on a loop's axis, or at the centre of an arc. Straight leads aimed at the point add zero ($d\vec\ell\parallel\hat r$).
- Force on a wire: $\vec F=\int I\,d\vec\ell\times\vec B$; straight wire in uniform $\vec B$: $F=ILB\sin\theta$. Any wire in uniform $\vec B$ feels the same force as the straight wire joining its ends; a closed loop in uniform $\vec B$ feels zero net force.
- Parallel currents attract, antiparallel repel: $F/\ell=\mu_0I_1I_2/2\pi d$.

**Example A: Semicircle of radius $R$ with straight leads; field at the centre.** Leads point at the centre (zero); every arc element is $\perp\hat r$ at distance $R$, and its contribution is the same: $B=\frac{\mu_0I}{4\pi R^2}(\pi R)$.
$$\boxed{B=\frac{\mu_0I}{4R}}\qquad(\text{full loop: }\mu_0I/2R)$$
**Example B: Two long parallel wires 4.0 cm apart, 10 A each, same direction.** Each sits in the other's field $\mu_0I/2\pi d$.
$$\frac{F}{\ell}=\frac{(4\pi\times10^{-7})(10)(10)}{2\pi(0.040)}\quad\Rightarrow\quad\boxed{5.0\times10^{-4}\text{ N/m, attractive}}$$

## 12.4 Ampère's Law
**Focus question:** When can symmetry give $B$ without integrating over the source?
- $\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$ around **any** closed loop; it solves for $B$ only where $B$ is constant and tangent along the loop (CED boundary: long straight wires, long solenoids, slabs and cylinders carrying current density).
- Wire → circle; solenoid → rectangle, one side inside; slab → rectangle straddling it. $I_{\text{enc}}=\int\vec J\cdot d\vec A$ ($dA=2\pi r\,dr$) when $J$ varies; currents in opposite directions subtract.
- Results: wire outside $\mu_0I/2\pi r$; uniform wire inside $\mu_0Ir/2\pi R^2$; solenoid inside $\mu_0nI$ ($n$ = turns per metre), outside ≈ 0. Net field from several sources: add vectors.
- Maxwell's 4th equation adds $\mu_0\varepsilon_0\,d\Phi_E/dt$: a changing $\vec E$ also makes $\vec B$. Qualitative only (CED boundary).

![B(r): uniform-J wire rises like r then falls like 1/r; J proportional to r rises like r^2; coax rises, falls like 1/r, drops to zero at the outer surface](figures/u12-notes_B-vs-r.svg)

**Example A: Long wire, radius $R$, uniform $J$, current $I$; field inside.** Circle of radius $r<R$, coaxial: $B$ same everywhere on it and tangent; encloses fraction $r^2/R^2$.
$$B(2\pi r)=\mu_0I\frac{r^2}{R^2}\quad\Rightarrow\quad\boxed{B=\frac{\mu_0Ir}{2\pi R^2}}$$
**Example B: Solenoid, 2000 turns/m, 3.0 A.**
$$B=\mu_0nI=(4\pi\times10^{-7})(2000)(3.0)\quad\Rightarrow\quad\boxed{B\approx7.5\times10^{-3}\text{ T}}$$
