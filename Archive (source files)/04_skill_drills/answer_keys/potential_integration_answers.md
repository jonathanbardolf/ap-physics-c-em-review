# Answers: Potential by integration, region by region

Drill: [../potential_integration.md](../potential_integration.md) · Checked with SymPy.

**1.** $r>R$: $V = -\int_\infty^r \dfrac{kQ}{r'^2}dr' = \boxed{kQ/r}$.
$r<R$: $E=0$, so there is nothing more to add: $V = V(R) - \int_R^r 0\,dr' = \boxed{kQ/R}$ (constant).

**2.** (a) $r>c$: $Q_{enc}=0$, so $E=0$ all the way in from infinity and $\boxed{V=0}$. Inside the shell metal, $E=0$ too, so still $\boxed{V=0}$.
(b) $V(r) = V(b) - \int_b^r \dfrac{kQ}{r'^2}dr' = \boxed{kQ\Big(\dfrac1r - \dfrac1b\Big)}$.
At $r=a$: $8.99\times10^9 (3.0\times10^{-9})\big(\tfrac{1}{0.02} - \tfrac{1}{0.05}\big) = \boxed{809\ \text{V}}$ (about 810 V).
(c) Sketch: flat at 809 V for $r<2$ cm, then a curve falling to 0 at $r=5$ cm, then flat at 0. There are no breaks anywhere.

![E(r) and V(r) for Problem 2: E jumps at a and b; V is flat at 809 V inside the sphere, falls to 0 at b, flat at 0 beyond](../figures/potential_integration_ans_p2.svg)

(d) $E=0$ means $V$ is **constant** there, not zero; the constant is the surface value, 809 V.

**3.** (a) Start from the surface value $kQ/R$ and integrate the inside field $kQr/R^3$:
$$V(r) = \frac{kQ}{R} - \int_R^r \frac{kQr'}{R^3}dr' = \boxed{\frac{kQ(3R^2 - r^2)}{2R^3}}$$
(b) $V(0) = \tfrac32\,kQ/R = 1.5(719\ \text{V}) = \boxed{1.08\ \text{kV}}$. $V(R/2) = \tfrac{11}{8}\,kQ/R = \boxed{989\ \text{V}}$.
Limit check: at $r=R$ the formula gives $kQ/R$ ✓, the same as the outside formula.

**4.** (a) $E\propto 1/r$, so $\int^\infty dr/r = \ln r$ grows without limit. The potential difference to infinity is infinite. (The charge itself also extends to infinity.)
(b) $V(r) = 0 - \int_b^r \dfrac{\lambda}{2\pi\varepsilon_0 r'}dr' = \boxed{\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{b}{r}}$.
(c) $V(a)-V(3a) = 2k\lambda\ln 3 = 2(8.99\times10^9)(2.0\times10^{-9})(1.099) = \boxed{39.5\ \text{V}}$.

**5.** (a) $V(R) = -\int_\infty^R \dfrac{\rho_0R^3}{4\varepsilon_0 r^2}dr = \boxed{\dfrac{\rho_0R^2}{4\varepsilon_0}}$.
(b) $V(0) = V(R) - \int_R^0 \dfrac{\rho_0 r^2}{4\varepsilon_0R}dr = \dfrac{\rho_0R^2}{4\varepsilon_0} + \dfrac{\rho_0R^2}{12\varepsilon_0} = \boxed{\dfrac{\rho_0R^2}{3\varepsilon_0}}$.
Watch the limits: going from $R$ inward to $0$, the integral is negative, so $V$ rises toward the centre. That fits, since $E$ points outward.

**6.** (a) The shell is neutral, but $+q$ is on its outer surface, so outside it looks like a point charge: $r>b$: $\boxed{V = kq/r}$. In the metal, $E=0$: $\boxed{V = kq/b}$.
(b) $V(r) = \dfrac{kq}{b} - \int_a^r\dfrac{kq}{r'^2}dr' = \boxed{kq\Big(\dfrac1r - \dfrac1a + \dfrac1b\Big)}$. At $a/2$: $\boxed{kq\Big(\dfrac1a + \dfrac1b\Big)}$.
(c) The induced charges ($-q$ at $r=a$, $+q$ at $r=b$) also add to the potential inside. Each induced shell produces zero field inside it (Gauss's law), and the field is also zero inside the conductor's material, but their potentials still add: they contribute the constant $-kq/a + kq/b$. Equivalently, the integral must pass through every region from infinity, including the shell.
