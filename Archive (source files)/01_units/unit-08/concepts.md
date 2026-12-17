# Unit 8: Electric Charges, Fields, and Gauss's Law (concepts)

Quick reference. Full derivations: `derivations.md`. Traps: `common_mistakes.md`.

## 8.1 Electric Charge and Electric Force
**Focus question:** How hard, and which way, do two charges push or pull on each other?
- Charge is a signed scalar, quantized in units of $e=1.60\times10^{-19}$ C (electron $-e$, proton $+e$).
- Coulomb: $|\vec F_E|=k\dfrac{|q_1q_2|}{r^2}$, along the line joining them; like repel, unlike attract. Get the direction from the signs, not from the formula.
- Several charges: add force **vectors** (components). Exam limit: ≤4 charges unless highly symmetric.
- Gravity is always attractive and far weaker charge-for-mass; it wins at large scales only because big objects are nearly neutral.
- Permittivity $\varepsilon$ measures how easily a material polarizes; vacuum has $\varepsilon_0$.

**Example A: $+q$ at the origin, $+q$ at $x=d$, $-q$ at $x=2d$; net force on the middle charge.** Both neighbours push/pull it toward $+x$ (left one repels, right one attracts), so the magnitudes add.
$$F=\frac{kq^2}{d^2}+\frac{kq^2}{d^2}\quad\Rightarrow\quad \boxed{\vec F=\dfrac{2kq^2}{d^2}\,\hat x}$$

## 8.2 Conservation of Electric Charge and the Process of Charging
**Focus question:** How can an object's charge change, and what stays fixed?
- Net charge of a system changes only by transfer across its boundary (usually electrons). Friction and contact transfer charge.
- Induction/polarization rearranges charge *without* changing the net charge; it happens in neutral objects too. Why a neutral object is attracted: the induced opposite charge sits closer than the like charge, so attraction beats repulsion.
- Grounding connects an object to a huge neutral reservoir (Earth); charge flows until the object is at Earth's potential, which does **not** mean it ends neutral (details in Unit 10).

**Example A: Charged rod near a neutral conducting sphere, sphere briefly grounded, ground removed, then rod removed.** Ground supplies charge opposite to the rod's while the rod holds it there; once isolated, that charge is trapped.
$$\boxed{\text{sphere ends with charge opposite in sign to the rod}}$$

## 8.3 Electric Fields
**Focus question:** What does a charge do to the space around it?
- Definition: $\vec E=\vec F/q$ for a small positive test charge; units N/C (= V/m). Then $\vec F=q\vec E$ for any charge.
- Point charge: $E=\dfrac{k|q|}{r^2}$, away from $+$, toward $-$. Net field is a vector sum.
- Field lines: start on $+$, end on $-$, never cross; denser lines = stronger field.
- Conductor in equilibrium: $E=0$ inside, excess charge on the surface, $\vec E\perp$ surface just outside. Why: any interior field would push free charges until it is cancelled.
- Insulator: charge stays where placed (inside and on the surface), so the interior field can be nonzero.
- Outside any spherically symmetric charge, $E$ is the point-charge field of the total $Q$ at the centre.

**Example A: Electron released from rest in uniform $E$ between plates, distance $d$.** Constant force, so constant acceleration, opposite to $\vec E$ because $q<0$.
$$a=\frac{eE}{m_e},\qquad v^2=2ad\quad\Rightarrow\quad\boxed{v=\sqrt{\dfrac{2eEd}{m_e}}}$$

## 8.4 Electric Fields of Charge Distributions
**Focus question:** How do you get $\vec E$ from a continuous object?
- Chop into $dq$ ($\lambda\,dx$, $\sigma\,dA$, $\rho\,dV$), each a point charge: $\vec E=k\displaystyle\int\frac{dq}{r^2}\hat r$. This is a **vector** integral.
- Use symmetry first: decide which components cancel, then integrate only the surviving one (e.g. multiply by $\cos\theta$).
- In scope for calculus (CED boundary): infinite wire/cylinder off axis; thin ring on its axis; semicircular arc (or part) at its centre; finite rod at a collinear point or on its perpendicular bisector. A disk on its axis is **not** on the list.
- Always check limits: far away it must look like $kQ/r^2$.

**Example A: Ring, radius $R$, charge $Q$, point on axis at $x$.** Every $dq$ is the same distance $\sqrt{x^2+R^2}$; perpendicular parts cancel by symmetry, axial parts carry $\cos\theta=x/\sqrt{x^2+R^2}$.
$$E_x=\int\frac{k\,dq}{x^2+R^2}\cdot\frac{x}{\sqrt{x^2+R^2}}\quad\Rightarrow\quad\boxed{E_x=\dfrac{kQx}{(x^2+R^2)^{3/2}}}$$
**Example B: Rod, length $L$, charge $Q$, point on its line at distance $d$ past one end.** No components cancel (all $dq$ push the same way), so integrate the magnitude: $E=\int_d^{d+L}\frac{k\lambda\,ds}{s^2}$.
$$\boxed{E=\dfrac{kQ}{d(d+L)}}\qquad(\to kQ/d^2\text{ for }d\gg L)$$

## 8.5 Electric Flux
**Focus question:** How much field "passes through" a surface?
- Uniform $\vec E$, flat area: $\Phi_E=\vec E\cdot\vec A=EA\cos\theta$, $\theta$ measured from the area **normal**. Units N·m²/C.
- General: $\Phi_E=\int\vec E\cdot d\vec A$. On a closed surface $d\vec A$ points **outward**: field leaving is $+$, entering is $-$.
- Field parallel to a surface gives zero flux through it.

**Example A: Uniform $E$ along $+x$; closed cube of side $s$.** In through one face, out through the opposite one, zero through the four side faces.
$$\Phi=-Es^2+Es^2+0\quad\Rightarrow\quad\boxed{\Phi_{\text{net}}=0}\quad(\text{no charge inside})$$

## 8.6 Gauss's Law
**Focus question:** When does symmetry let you find $E$ without integrating over the source?
- $\displaystyle\oint\vec E\cdot d\vec A=\frac{q_{\text{enc}}}{\varepsilon_0}$ for **any** closed surface; it is Maxwell's first equation. Total flux does not depend on the surface's size or shape, only on $q_{\text{enc}}$.
- It *solves* for $E$ only with spherical, cylindrical or planar symmetry (CED boundary): pick a surface where $E$ is constant and $\perp$ (or $\parallel$) to each piece, so $\oint\to E\cdot(\text{area})$.
- Sphere $\to$ concentric sphere ($4\pi r^2$); line/cylinder $\to$ coaxial cylinder (curved side $2\pi rL$ only, caps 0); plane $\to$ pillbox through the sheet.
- Non-uniform $\rho$: $q_{\text{enc}}=\int\rho\,dV$, with $dV=4\pi r^2dr$ (sphere) or $2\pi rL\,dr$ (cylinder).
- Sheet of charge alone: $\sigma/2\varepsilon_0$ (flux leaves both faces). Just outside a conductor: $\sigma/\varepsilon_0$ (no field inside the metal).

**Example A: Solid sphere, radius $R$, $\rho=Ar$; field inside.** Spherical symmetry, so a concentric Gaussian sphere of radius $r<R$ has constant radial $E$.
$$q_{\text{enc}}=\int_0^r As\,4\pi s^2ds=\pi Ar^4,\quad E\,4\pi r^2=\frac{\pi Ar^4}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\dfrac{Ar^2}{4\varepsilon_0}}$$
**Example B: Long uniform cylinder, radius $R$, density $\rho$; field inside.** Coaxial Gaussian cylinder, radius $r$, length $L$; only the curved side carries flux.
$$E\,(2\pi rL)=\frac{\rho\,\pi r^2L}{\varepsilon_0}\quad\Rightarrow\quad\boxed{E=\dfrac{\rho r}{2\varepsilon_0}}\qquad(\text{grows like }r\text{, not }r^2)$$

![E(r) by region: uniform sphere rises like r then falls like 1/r^2; rho=Ar sphere rises like r^2; uniform cylinder rises like r then falls like 1/r; conducting sphere is zero inside then jumps to kQ/R^2](figures/u08-notes_E-vs-r.svg)
