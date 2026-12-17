# Unit 12 derivations (exam-expected only)

Scope: CED 12.3 boundary (Biot–Savart only on a segment's perpendicular bisector, a loop's axis, an arc's centre) and 12.4 boundary (Ampère only for long wires, long solenoids, current-carrying slabs and cylinders). Items marked *extension* are standard applications that the CED does not name. All results checked with SymPy.

---
## u12-deriv-charge-in-B: circular motion, velocity selector, Hall voltage
Charge $q$, mass $m$, speed $v\perp$ uniform $\vec B$.
1. $\vec F_B\perp\vec v$, constant size $|q|vB$ → uniform circular motion (no work, so $v$ is constant).
2. Newton's 2nd law, centripetal: $|q|vB=\dfrac{mv^2}{r}$ $\Rightarrow\ \boxed{r=\dfrac{mv}{|q|B}}$, $\boxed{T=\dfrac{2\pi r}{v}=\dfrac{2\pi m}{|q|B}}$.
3. Crossed $\vec E$ and $\vec B$, forces opposite: no deflection when $qE=qvB$ $\Rightarrow\ \boxed{v=E/B}$ (independent of $q$ and $m$).
4. *Extension (CED treats Hall qualitatively):* carriers drift at $v_d$ in a strip of width $w$; charge piles up on one edge until $qE_H=qv_dB$, so $\Delta V_H=E_Hw=\boxed{v_dBw}$.
- Units: $mv/qB$ = (kg·m/s)/(C·N/(A·m)) = (kg·m/s)/(N·s/m) = m ✓.
- Limit: $B\to0\Rightarrow r\to\infty$ (straight line) ✓. Faster particle → bigger circle, same $T$.
- If the charge enters after accelerating from rest through $\Delta V$: $\frac12mv^2=|q|\Delta V$ first, then $r=\frac1B\sqrt{2m\Delta V/|q|}$.

## u12-deriv-force-on-wire: force on a current, and between parallel wires
1. Charge $dq$ in length $d\ell$ moving at $v_d$: $dq\,\vec v_d=I\,d\vec\ell$, so $d\vec F=I\,d\vec\ell\times\vec B$ and $\vec F=\int I\,d\vec\ell\times\vec B$.
2. Straight wire, uniform $\vec B$: $\boxed{F=ILB\sin\theta}$, direction $\vec L\times\vec B$.
3. Any shape in **uniform** $\vec B$: $\int d\vec\ell$ = vector from start to end, so $\vec F=I\vec L_{\text{ends}}\times\vec B$. Semicircle of radius $R$, $\vec B\perp$ its plane: $\boxed{F=I(2R)B}$. Closed loop: $\vec F=0$.
4. Parallel wires distance $d$: wire 2 sits in $B_1=\mu_0I_1/2\pi d$, perpendicular to it: $\boxed{\dfrac{F}{\ell}=\dfrac{\mu_0I_1I_2}{2\pi d}}$, attractive if currents are parallel.
- Units: $ILB$ = A·m·N/(A·m) = N ✓. Limit: $\theta=0$ (wire along $\vec B$) gives $F=0$ ✓.

## u12-deriv-loop-torque: torque on a current loop (*extension*)
Rectangle $a\times b$, current $I$, in uniform $\vec B$; the normal $\hat n$ makes angle $\theta$ with $\vec B$; axis of rotation through the centre, parallel to sides $a$.
1. Net force is zero (closed loop). The two sides of length $a$ ($\perp\vec B$) each feel $F=IaB$, in opposite directions.
2. Lever arm of each is $\frac b2\sin\theta$: $\tau=2\,(IaB)\frac b2\sin\theta=IabB\sin\theta$.
$$\boxed{\tau=\mu B\sin\theta,\qquad \vec\tau=\vec\mu\times\vec B,\qquad \mu=NIA}$$
- Units: A·m²·T = N·m ✓. Limits: $\theta=0$ (aligned) gives $\tau=0$, stable, which is CED 12.1.B.2 "dipoles align with $\vec B$" ✓; maximum at $90^\circ$.

---
## Biot–Savart recipe (what a reader rewards)
![Biot–Savart setups: (a) straight segment with point P on the perpendicular bisector, all dB out of page; (b) arc of angle phi with radial leads, B at centre out of page; (c) loop axis with dB perpendicular to r and its axial component](figures/u12-deriv-biot_setups.svg)

1. Pick $d\vec\ell$ and write $r$ in the integration variable. 2. Get the direction of $d\vec\ell\times\hat r$; state which components cancel. 3. $|d\vec\ell\times\hat r|=d\ell\sin\theta$ (angle between $d\vec\ell$ and $\hat r$). 4. Integrate, then units + a limit.

## u12-deriv-bs-segment: straight segment, perpendicular bisector
Wire along $x\in[-L/2,L/2]$, current $+x$; P at distance $y$ (figure a).
1. Every $d\vec\ell\times\hat r$ points out of the page ($\odot$), so magnitudes add.
2. $\sin\theta=y/r$, $r=\sqrt{x^2+y^2}$: $dB=\dfrac{\mu_0I}{4\pi}\dfrac{y\,dx}{(x^2+y^2)^{3/2}}$.
3. $B=\dfrac{\mu_0Iy}{4\pi}\left[\dfrac{x}{y^2\sqrt{x^2+y^2}}\right]_{-L/2}^{L/2}$
$$\boxed{B=\frac{\mu_0IL}{4\pi y\sqrt{y^2+L^2/4}}}$$
- Units: $\mu_0I/\text{m}$ = T ✓. Limit $L\to\infty$: $\boxed{B=\mu_0I/2\pi y}$, the long-wire result (matches Ampère) ✓.

## u12-deriv-bs-arc: arc at its centre
Arc of radius $R$, angle $\phi$ (radians), current $I$ (figure b).
1. $d\vec\ell\perp\hat r$ everywhere ($\sin\theta=1$), all at distance $R$, all $d\vec B$ the same direction ($\odot$ for counterclockwise $I$).
2. Radial leads: $d\vec\ell\parallel\hat r$, so they add 0.
$$B=\frac{\mu_0I}{4\pi R^2}\int_0^{\phi}R\,d\theta'\quad\Rightarrow\quad\boxed{B=\frac{\mu_0I\phi}{4\pi R}}$$
- Full loop $\phi=2\pi$: $\boxed{B=\mu_0I/2R}$ (CED derived equation) ✓; semicircle $\mu_0I/4R$. Units T ✓.

## u12-deriv-bs-loop-axis: circular loop, on its axis
Loop radius $R$, P on the axis at distance $x$ (figure c).
1. Each $d\vec\ell\perp\hat r$, distance $r=\sqrt{x^2+R^2}$, so $dB=\dfrac{\mu_0I\,d\ell}{4\pi r^2}$.
2. $d\vec B\perp\vec r$; components $\perp$ the axis cancel in opposite pairs. Keep $dB_x=dB\cdot\dfrac{R}{r}$.
3. $r$ is constant around the loop and $\oint d\ell=2\pi R$:
$$B_x=\frac{\mu_0I}{4\pi}\frac{R}{r^3}(2\pi R)\quad\Rightarrow\quad\boxed{B=\frac{\mu_0IR^2}{2(x^2+R^2)^{3/2}}}$$
- Limits: $x=0$ gives $\mu_0I/2R$ ✓; $x\gg R$ gives $\mu_0IR^2/2x^3\propto1/x^3$ (dipole falloff, CED 12.1.B.1.iv) ✓.
- Note the axial factor is $R/r$ (not $x/r$ as for the charged ring's $E$): $d\vec B$ is perpendicular to $\vec r$.

---
## Ampère's-law recipe
![Amperian loops: circle of radius r around a wire; two circles in a coaxial cable (inside the core, outside everything); rectangle with one side inside a solenoid](figures/u12-deriv-amperian_loops.svg)

1. State the symmetry and that $B$ is tangent and constant on the loop (or $\perp$ / zero on some sides). 2. Evaluate $\oint\vec B\cdot d\vec\ell$ as $B\times$(length). 3. Find $I_{\text{enc}}$ (integrate $J$ if it varies; opposite currents subtract). 4. Solve. 5. Units + a limit.

## u12-deriv-ampere-wire: long straight wire, radius $R$, current $I$
Loop: coaxial circle radius $r$; $\oint\vec B\cdot d\vec\ell=B\,2\pi r$.
- **Outside ($r\ge R$):** $I_{\text{enc}}=I$ $\Rightarrow\ \boxed{B=\dfrac{\mu_0I}{2\pi r}}$.
- **Inside, uniform $J$:** $I_{\text{enc}}=I\dfrac{\pi r^2}{\pi R^2}$ $\Rightarrow\ \boxed{B=\dfrac{\mu_0Ir}{2\pi R^2}}$.
- **Inside, $J=\alpha r$:** $I_{\text{enc}}=\int_0^r\alpha s\,(2\pi s\,ds)=\frac23\pi\alpha r^3$ $\Rightarrow\ \boxed{B=\dfrac{\mu_0\alpha r^2}{3}}$; total $I=\frac23\pi\alpha R^3$.
- **Hollow tube $a<r<b$, total current $I$ uniform over the wall:** $I_{\text{enc}}=I\dfrac{r^2-a^2}{b^2-a^2}$.
  - $r<a$: $I_{\text{enc}}=0\Rightarrow B=0$.
  - $a<r<b$: $\boxed{B=\dfrac{\mu_0I}{2\pi r}\,\dfrac{r^2-a^2}{b^2-a^2}}$.
  - $r>b$: $I_{\text{enc}}=I\Rightarrow\boxed{B=\dfrac{\mu_0I}{2\pi r}}$. At $r=b$ the middle formula reduces to this ✓ and at $r=a$ it is $0$ ✓.
- Units: $\alpha$ is A/m³, so $\mu_0\alpha r^2$ = (T·m/A)(A/m³)(m²) = T ✓.
- Limit: inside and outside agree at $r=R$ in each case ($B$ is continuous) ✓.

## u12-deriv-ampere-coax: coaxial cable
Solid core radius $a$ carries $I$ (uniform); thin or thick shell $b<r<c$ carries $I$ back.
- $r<a$: $\mu_0Ir/2\pi a^2$. $a<r<b$: $\boxed{\mu_0I/2\pi r}$ (only the core enclosed).
- $b<r<c$ (uniform shell): $I_{\text{enc}}=I-I\dfrac{r^2-b^2}{c^2-b^2}$ $\Rightarrow\ B=\dfrac{\mu_0I}{2\pi r}\dfrac{c^2-r^2}{c^2-b^2}$.
- $r>c$: $I_{\text{enc}}=I-I=0$ $\Rightarrow\ \boxed{B=0}$ (why coax doesn't leak field).
- Limits: shell formula gives $\mu_0I/2\pi b$ at $r=b$ and 0 at $r=c$ ✓.

## u12-deriv-ampere-solenoid: long ideal solenoid
$n$ turns per metre, current $I$. Long-solenoid assumption: $\vec B$ inside is uniform and along the axis, $B\approx0$ outside.
1. Rectangle, side $\ell$ inside along the axis, opposite side outside (figure c).
2. Inside side: $B\ell$. Outside side: 0 ($B\approx0$). Two short sides: $\vec B\perp d\vec\ell$ inside, $B=0$ outside → 0.
3. $I_{\text{enc}}=(n\ell)I$: $B\ell=\mu_0n\ell I\ \Rightarrow\ \boxed{B=\mu_0nI}$.
- Independent of where the inside side sits → uniform field ✓. Units: (T·m/A)(1/m)(A) = T ✓. Direction: right hand curls with $I$, thumb gives $\vec B$.
- *Extension (not CED-named), toroid* with $N$ turns: circle of radius $r$ inside the core encloses $NI$: $B=\mu_0NI/2\pi r$; for a large toroid $N/2\pi r=n$, recovering $\mu_0nI$ ✓.

## u12-deriv-ampere-slab: current-carrying slab (CED-named)
Slab of thickness $2h$ (infinite in $y,z$), uniform $J$ along $+z$, midplane $x=0$. Symmetry argument: split the slab into thin filaments along $z$. A filament at displacement $(\Delta x,\Delta y)$ from the filament *to* the field point gives $d\vec B\propto\hat z\times(\Delta x\,\hat x+\Delta y\,\hat y)=\Delta x\,\hat y-\Delta y\,\hat x$. So (i) $B_z=0$ (no $\hat z$ term); (ii) $B_x=0$, because filaments at $+\Delta y$ and $-\Delta y$ have equal $\Delta x$ and give opposite $x$ components that cancel; (iii) $B_y$ has the sign of $\Delta x$ for every filament, so at a point with $x>0$ the net effect is $+\hat y$ (outside every filament has $\Delta x>0$; inside, filaments on either side of the point cancel in mirror pairs and the surplus on the $x=0$ side wins) and $\vec B=+B\hat y$; on the $x<0$ side $\vec B=-B\hat y$ (thumb along $+z$, fingers curl toward $+y$ at $+x$). By mirror symmetry $B(-x)=B(x)$ in size.
1. Rectangle in the $xy$-plane, length $\ell$ along $y$, sides at $\pm x$; the sides along $x$ are $\perp\vec B$ → 0.
2. $\oint\vec B\cdot d\vec\ell=2B\ell$; $I_{\text{enc}}=J(2x)\ell$ inside, $J(2h)\ell$ outside.
$$\boxed{B=\mu_0Jx\ \ (|x|<h)},\qquad \boxed{B=\mu_0Jh\ \ (|x|\ge h,\ \text{independent of distance})}$$
- Limit: thin sheet with current per width $K=2hJ$: $B=\mu_0K/2$ ✓ (the magnetic twin of $\sigma/2\varepsilon_0$). Units T ✓.
