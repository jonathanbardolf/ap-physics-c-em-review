# Answer key: u08-wp-07 (cylinder with rho = C/r inside a neutralizing shell)

Independent solution; SymPy check.

**(a)** $[C]=[\rho][r]$ $\Rightarrow$ $\boxed{\text{C/m}^2}$

**(b)** Gaussian surface: coaxial cylinder, radius $r<a$, length $L$. $\vec E$ is radial by symmetry, so the end caps carry no flux and $|E|$ is the same everywhere on the curved side. Flux $=E\,2\pi rL$. $q_{enc}=\int_0^r (C/s)\,2\pi sL\,ds=2\pi CLr$.

$$\boxed{E=\dfrac{C}{\varepsilon_0}\ \text{(constant, radially outward)},\quad 0<r<a}$$

**(c)** **Disagree.** The enclosed charge goes to zero as $r$ (shell volume $\propto r$ cancels $1/r$ density), as fast as the Gaussian area $2\pi rL$; the ratio $E=C/\varepsilon_0$ stays finite.

**(d)** Net charge per length must vanish for $E=0$ outside: $2\pi Ca+\rho_s\pi(c^2-b^2)=0$.

$$\boxed{\rho_s=-\dfrac{2Ca}{c^2-b^2}\quad(\text{negative})}$$

**(e)**

$$\boxed{a<r<b:\quad E=\dfrac{Ca}{\varepsilon_0 r}}\qquad
\boxed{b<r<c:\quad E=\dfrac{Ca}{\varepsilon_0 r}\,\dfrac{c^2-r^2}{c^2-b^2}}$$

(both outward; second from $q_{enc}/L=2\pi Ca+\rho_s\pi(r^2-b^2)$.)

**(f)** For $b=2a$, $c=3a$: $E(a)=C/\varepsilon_0$, $E(b)=C/(2\varepsilon_0)$ (both sides of $b$), $E(c)=0$; shell region $E=C(9a^2-r^2)/(5\varepsilon_0 a r)$.

![E(r): flat at C/eps0 to a, falls as 1/r to C/(2 eps0) at 2a, then falls to 0 at 3a, zero beyond](figures/u08-wp-07_key_f.svg)
