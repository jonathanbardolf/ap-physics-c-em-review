# Answers: Ampère's-law loops

Drill: [../ampere_loops.md](../ampere_loops.md) · Checked with SymPy.

![Answer sketches for Problems 4, 5, 7 and 8](../figures/ampere_loops_ans_sketches.svg)

**1.** (a) Use a circle of radius $2.0$ cm centred on the wire, in a plane perpendicular to it. Every point on the circle is the same distance from the wire, so $B$ has the same size everywhere on it. $\vec B$ circles the wire, so it is tangent to the loop. Then $\oint\vec B\cdot d\vec\ell = B(2\pi r)$:
$B = \dfrac{\mu_0I}{2\pi r} = \dfrac{(4\pi\times10^{-7})(5.0)}{2\pi(0.020)} = \boxed{5.0\times10^{-5}\ \text{T}}$.
(b) Square: it encloses the wire, so $\oint = \mu_0I = \boxed{6.3\times10^{-6}\ \text{T·m}}$, whatever the loop's shape.
Off-centre circle: it encloses no current, so $\oint = \boxed{0}$. But $B$ is **not** zero on it (about $20\ \mu$T). The contributions from opposite sides of the circle cancel in the integral.

**2.** Curl the fingers along the arrow (CCW), and the thumb points out of the page, so ⊙ counts as $+$.
$\oint\vec B\cdot d\vec\ell = \mu_0(+4.0 - 6.0) = \boxed{-2.5\times10^{-6}\ \text{T·m}}$.
The $3.0$ A wire **does** change $\vec B$ at points on the loop, but it adds **nothing** to the integral, because it is not enclosed.

**3.** (a) Take a rectangle with long sides of length $\ell$ parallel to the axis, one inside and one outside. Outside, $B\approx0$. On the short sides, $\vec B\perp d\vec\ell$ (inside) or $B=0$ (outside). The rectangle encloses $n\ell$ turns:
$B\ell = \mu_0 n\ell I$, so $B = \mu_0nI = (4\pi\times10^{-7})(2000)(1.5) = \boxed{3.8\times10^{-3}\ \text{T}}$.
A rectangle entirely inside encloses no current. So $B_1\ell - B_2\ell = 0$, which means $B$ is the same at any distance from the axis: the field inside is **uniform**.
(b) Use a circle of radius $r$ inside the core. It encloses $N$ wires, each carrying $I$ the same way: $B(2\pi r) = \mu_0NI$, so $B = \mu_0NI/2\pi r$.
$B(10\ \text{cm}) = \boxed{2.0\times10^{-3}\ \text{T}}$, $B(15\ \text{cm}) = \boxed{1.3\times10^{-3}\ \text{T}}$.
Hole: a circle there encloses no current, so $\boxed{B=0}$. Outside: the circle encloses $N$ wires going one way and $N$ going back, so $I_{enc}=0$ and $\boxed{B=0}$.

**4.** Inside: $I_{enc} = I r^2/R^2$, so $B = \dfrac{\mu_0Ir}{2\pi R^2}$. Outside: $B = \dfrac{\mu_0I}{2\pi r}$.
$B(1.0\ \text{mm}) = \boxed{4.0\times10^{-4}\ \text{T}}$, $B(2.0\ \text{mm}) = \boxed{8.0\times10^{-4}\ \text{T}}$, $B(4.0\ \text{mm}) = \boxed{4.0\times10^{-4}\ \text{T}}$.
$\boxed{r = R/2 \text{ and } r = 2R \text{ have the same } B}$. In general $r_{in}r_{out} = R^2$ gives equal fields. Sketch: a straight line up to the peak at $R$, then a $1/r$ curve, with no jump.

**5.** Take CCW as positive.
(a) $r<a$: $\boxed{B = \dfrac{\mu_0Ir}{2\pi a^2}}$ CCW. $a<r<b$: $\boxed{B = \dfrac{\mu_0I}{2\pi r}}$ CCW. $r>b$: $I_{enc} = I - 2I = -I$, so $\boxed{B = \dfrac{\mu_0I}{2\pi r}}$ **clockwise**.
(b) At $Q$ (on $+x$), CCW points $\boxed{+y}$. At $P$ the net current is into the page, so $\vec B$ is CW and points $\boxed{-y}$.
(c) The shell would have to carry $\boxed{I \text{ into the page}}$, so that $I_{enc} = 0$ outside.
Typical error: assuming $B=0$ outside every coax.

**6.** (a) Pair each strip of current at $+x'$ with one at $-x'$. Their $x$-components of $\vec B$ cancel and their $y$-components add, so $\vec B$ is along $\pm y$. At $x=0$ the slab is the same on both sides, so the two halves cancel and $B=0$. Also $\vec B(-x) = -\vec B(x)$.
Loop: a rectangle in the $xy$-plane, with sides of length $\ell$ parallel to $y$ at $+x$ and $-x$, and sides parallel to $x$. On the $x$-sides $\vec B\perp d\vec\ell$, so they give nothing. Both $y$-sides give $+B\ell$.
(b) $|x|<d$: $2B\ell = \mu_0J(2x\ell)$, so $\boxed{B = \mu_0J|x|}$. $|x|>d$: the loop encloses the full thickness, so $2B\ell = \mu_0J(2d\ell)$ and $\boxed{B = \mu_0Jd}$, which is uniform.
(c) The current is out of the page, so $\vec B$ goes CCW around it: $\boxed{+y \text{ for } x>d,\ -y \text{ for } x<-d}$. This is the same right-hand rule as for a wire at the origin.
(d) $B = (4\pi\times10^{-7})(2.0\times10^6)(1.0\times10^{-3}) = \boxed{2.5\times10^{-3}\ \text{T}}$.

**7.** (a) $I_{enc} = \displaystyle\int_0^r J_0\left(1-\frac{s}{R}\right)2\pi s\,ds = \boxed{2\pi J_0\left(\frac{r^2}{2} - \frac{r^3}{3R}\right)}$. At $r = R$: $\boxed{I = \dfrac{\pi J_0R^2}{3}}$.
(b) Inside: $B(2\pi r) = \mu_0I_{enc}$, so $\boxed{B = \mu_0J_0\left(\dfrac{r}{2} - \dfrac{r^2}{3R}\right)}$. Outside: $\boxed{B = \dfrac{\mu_0J_0R^2}{6r}}$.
(c) $\dfrac{dB}{dr} = \mu_0J_0\left(\dfrac12 - \dfrac{2r}{3R}\right) = 0$ at $r = 3R/4$, which is less than $R$.
$B_{max} = \boxed{\dfrac{3\mu_0J_0R}{16}}$. Compare $B(R) = \dfrac{\mu_0J_0R}{6}$, so $B_{max}/B(R) = 9/8$. The field peaks inside because the outer layers carry little current but spread it around a longer circle.

**8.** (a) Shell current inside radius $r$: $\displaystyle\int_a^r\frac{\alpha}{s}2\pi s\,ds = 2\pi\alpha(r-a)$. For $B=0$ outside, the total shell current must cancel $I$: $2\pi\alpha(b-a) = I$, so
$\boxed{\alpha = \dfrac{I}{2\pi(b-a)}}$, in $\boxed{\text{A/m}}$ ($J$ is in A/m² and $r$ in m).
(b) Take CCW (around ⊙) as positive.
- $r<a$: $\boxed{B = \dfrac{\mu_0I}{2\pi r}}$ CCW
- $a<r<b$: $I_{enc} = I - I\dfrac{r-a}{b-a} = I\dfrac{b-r}{b-a}$, so $\boxed{B = \dfrac{\mu_0I(b-r)}{2\pi r(b-a)}}$ CCW
- $r>b$: $\boxed{B = 0}$

(c) See sketch. $B$ is **continuous** at both $a$ and $b$. The shell's current is spread through a volume, with no current sheet on either surface, so $I_{enc}$ changes smoothly. Only a surface current would make $B$ jump.
