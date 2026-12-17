# Unit 12 formula sheet

"Sheet?" = printed on the official reference sheet (`00_course_framework/equation_sheet_notes.md`). Anything marked **no**: memorize or re-derive (see `derivations.md`).

| Formula | Sheet? | Use when | Don't use when |
|---|---|---|---|
| $\displaystyle\oint\vec B\cdot d\vec A=0$ | yes | any closed surface: flux in = flux out | finding $B$ (it's a constraint, not a solver) |
| $\vec F_B=q\,\vec v\times\vec B$ | yes | moving point charge; $\lvert F\rvert=\lvert q\rvert vB\sin\theta$ | charge at rest ($F=0$); flip direction for $q<0$ |
| $\vec F=q\vec E+q\vec v\times\vec B$ | no | both fields present: forces add independently | — |
| $r=\dfrac{mv}{\lvert q\rvert B}$, $T=\dfrac{2\pi m}{\lvert q\rvert B}$ | no | $\vec v\perp$ uniform $\vec B$ (derive from $\lvert q\rvert vB=mv^2/r$) | $\vec v$ has a component along $\vec B$ (use $v_\perp$; helix) |
| $v=E/B$ | no | velocity selector: crossed fields, no deflection | fields not perpendicular |
| $\Delta V_H=v_dBw$ | no | Hall effect, only if a problem asks (CED: qualitative) | — |
| $d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\vec\ell\times\hat r}{r^2}$ | yes | segment bisector, loop axis, arc centre (CED list) | symmetric cases Ampère does faster (long wire, solenoid) |
| $\vec B=\dfrac{\mu_0}{4\pi}\dfrac{q\,\vec v\times\hat r}{r^2}$ | no | field of one moving charge (direction questions) | — |
| $\vec F=\displaystyle\int I\,d\vec\ell\times\vec B$; straight: $F=ILB\sin\theta$ | yes (integral) | force on wires; any shape in uniform $B$: use the end-to-end vector | $B$ varies along the wire (integrate) |
| $\dfrac{F}{\ell}=\dfrac{\mu_0I_1I_2}{2\pi d}$ | no | long parallel wires; same direction attract | short or non-parallel wires |
| $\tau=\mu B\sin\theta$, $\mu=NIA$ | no (extension) | torque on a loop in uniform $B$ | net **force** on a loop in uniform $B$ (it's 0) |
| $\displaystyle\oint\vec B\cdot d\vec\ell=\mu_0I_{\text{enc}}$ | yes | long wire, solenoid, slab, cylinder, coax | finite wires, loops, arcs (true but useless) |
| $I_{\text{enc}}=\displaystyle\int\vec J\cdot d\vec A$, $dA=2\pi r\,dr$ | yes (Unit 11) | non-uniform $J(r)$ | uniform $J$ (just $J\times$area) |
| Long wire: $B=\dfrac{\mu_0I}{2\pi r}$ | no (CED derived eq.) | outside any long straight wire | inside the wire; near the ends of a short wire |
| Inside uniform wire: $B=\dfrac{\mu_0Ir}{2\pi R^2}$ | no | $r<R$, uniform $J$ | non-uniform $J$ (redo $I_{\text{enc}}$) |
| Solenoid: $B=\mu_0nI$ | yes | inside a long solenoid; $n$ = turns per **metre** | outside ($\approx0$), near the ends; $N$ in place of $n$ |
| Loop centre $\dfrac{\mu_0I}{2R}$; arc $\dfrac{\mu_0I\phi}{4\pi R}$ | no (centre is a CED derived eq.) | at the centre only; $\phi$ in radians | off-centre points |
| Loop axis: $B=\dfrac{\mu_0IR^2}{2(x^2+R^2)^{3/2}}$ | no | on the axis only | off axis |
| Segment bisector: $B=\dfrac{\mu_0IL}{4\pi y\sqrt{y^2+L^2/4}}$ | no | finite straight wire, perpendicular bisector | other points (not in scope) |
| Slab: $\mu_0Jx$ inside, $\mu_0Jh$ outside; sheet $\mu_0K/2$ | no | wide flat conductor with uniform $J$ | narrow strips |
| Toroid: $B=\dfrac{\mu_0NI}{2\pi r}$ | no (extension) | inside the core | outside the core ($B=0$) |

Constant (on sheet): $\mu_0=4\pi\times10^{-7}$ T·m/A. Units: 1 T = 1 N/(A·m) = 1 N·s/(C·m).
Integral **not** on the sheet: $\int\frac{dx}{(x^2+a^2)^{3/2}}=\frac{x}{a^2\sqrt{x^2+a^2}}$ (segment bisector).
