# u09-wp-02 — Solution

**Setup.** When $V$ depends only on $x$, the field has only an $x$-component, $E_x=-\dfrac{dV}{dx}$: the field points "downhill" in $V$. For the motion, energy conservation $\Delta K=-q\,\Delta V$ gives speeds without needing the (non-constant) acceleration.

## (a)
$$E_x=-\frac{dV}{dx}=-\frac{d}{dx}\left(bx^2-cx\right)\quad\Rightarrow\quad\boxed{E_x(x)=c-2bx}$$
Numerically, $E_x=240-800x$ (V/m, with $x$ in m).

## (b)
**(i)** $c-2bx=0\Rightarrow x=\dfrac{c}{2b}=\dfrac{240}{800}\quad\Rightarrow\quad\boxed{x=0.30\ \text{m}}$ (the minimum of $V$, where $V=-36$ V).

**(ii)** $\vec F=e\vec E$ for a proton, same direction as $\vec E$.
- $x=0.10$ m: $E_x=240-80=+160$ V/m $\Rightarrow\ \boxed{\text{force toward }+x}$.
- $x=0.50$ m: $E_x=240-400=-160$ V/m $\Rightarrow\ \boxed{\text{force toward }-x}$.

Both forces point toward $x=0.30$ m, the bottom of the potential "valley" for a positive charge.

## (c)
**(i)** The proton speeds up while it moves to lower $V$ and slows down after it passes the minimum, so its maximum speed is at $\boxed{x=0.30\ \text{m}}$. With $V(0)=0$ and $V(0.30)=400(0.09)-240(0.30)=-36$ V:
$$\tfrac12m_pv^2=-e\,\Delta V=-(1.60\times10^{-19})(-36-0)=5.76\times10^{-18}\ \text{J}$$
$$v=\sqrt{\frac{2(5.76\times10^{-18})}{1.67\times10^{-27}}}\quad\Rightarrow\quad\boxed{v_{\max}=8.3\times10^{4}\ \text{m/s}}$$

**(ii)** $K=0$ again where $V$ returns to its starting value $0$: $bx^2-cx=0\Rightarrow x=c/b=\boxed{0.60\ \text{m}}$. There the force points $-x$ (part b), so the proton turns around and moves back to $x=0$, stops, and repeats: it **oscillates between $x=0$ and $x=0.60$ m** (the force is linear in $x-0.30$ m, so the motion is simple harmonic about $x=0.30$ m). Note that $V(x)$ is given only for $x\ge0$: $x=0$ is the edge of the region, and the turn-around there assumes the same $V(x)$ also holds just past it.

**Units check.** $\dfrac{d}{dx}(\text{V/m}^2\cdot\text{m}^2)=\text{V/m}$ ✓; $\sqrt{\text{J/kg}}=\text{m/s}$ ✓.
**Limiting case.** If $b\to0$, $V=-cx$ is a uniform field $E_x=c$ with no turning point (the proton keeps accelerating): our turning point $c/b\to\infty$. ✓ An electron released at $x=0$ would instead be pushed toward $-x$, out of the region: the valley for a proton is a hill for an electron.

> **Points a reader would look for**
> - The negative sign in $E_x=-dV/dx$ and a correct derivative.
> - Force on a positive charge along $\vec E$; directions argued from the sign of $E_x$.
> - Energy conservation with $\Delta V$ read from $V(x)$, not $F=ma$ with constant $a$.
> - Turning point where $V$ equals the starting value.
