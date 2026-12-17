# u09-wp-03 — Solution

**Setup.** A small piece of rod at position $x$, length $dx$, carries $dq=\lambda\,dx=\alpha x\,dx$ and is a distance $x+d$ from $P$. Potential is a scalar, so $V_P=k\displaystyle\int\frac{dq}{r}$ with no components. Reference: $V=0$ at infinity.

## (a)
$$Q=\int_0^L\lambda\,dx=\int_0^L\alpha x\,dx\quad\Rightarrow\quad\boxed{Q=\frac{\alpha L^2}{2}}$$

## (b)
$\boxed{V_P\ \text{(this rod)}<V_P\ \text{(uniform rod)}}$. Each bit of charge contributes $k\,dq/r$, so charge farther from $P$ contributes less. Both rods have the same total charge, but this rod puts more of it near the far end ($x\to L$) and less near $P$. Its charge is, on average, farther from $P$, so the sum $\sum k\,dq/r$ is smaller.

## (c)
$$V_P=k\int\frac{dq}{r}=k\int_0^L\frac{\alpha x\,dx}{x+d}=k\alpha\int_0^L\left(1-\frac{d}{x+d}\right)dx$$
$$\boxed{V_P=k\alpha\left[L-d\ln\!\left(1+\frac{L}{d}\right)\right]=\frac{\alpha}{4\pi\varepsilon_0}\left[L-d\ln\!\left(1+\frac{L}{d}\right)\right]}$$

**$d\gg L$:** with $u=L/d\ll1$, $\ln(1+u)\approx u-\tfrac12u^2$, so
$$V_P\approx k\alpha\left[L-d\left(\frac{L}{d}-\frac{L^2}{2d^2}\right)\right]=\frac{k\alpha L^2}{2d}=\frac{kQ}{d},$$
the potential of a point charge $Q$. ✓

## (d)
$V_P$ is the potential at the field point $x_P=-d$. As $d$ grows, $x_P$ decreases: $dx_P=-dd$. So
$$E_x=-\frac{dV}{dx_P}=+\frac{dV_P}{dd}=k\alpha\left[-\ln\!\left(1+\frac{L}{d}\right)+d\cdot\frac{L/d^2}{1+L/d}\right]$$
$$\boxed{E_x=-k\alpha\left[\ln\!\left(1+\frac{L}{d}\right)-\frac{L}{L+d}\right]}$$
The bracket is positive for every $L>0$ (since $\ln(1+u)>\dfrac{u}{1+u}$), so $E_x<0$: $\boxed{\vec E\text{ points in the }-x\text{ direction, away from the rod}}$, as it must for a positively charged rod.

*Check by direct integration:* $E_x=-\displaystyle\int_0^L\frac{k\alpha x\,dx}{(x+d)^2}=-k\alpha\left[\ln\frac{L+d}{d}+\frac{d}{L+d}-1\right]$, which is the same. ✓

## (e)
$k\alpha=(8.99\times10^9)(5.0\times10^{-7})=4.50\times10^{3}$ V/m, $Q=\alpha L^2/2=1.0\times10^{-8}$ C.

**(i)**
$$V_P=(4.50\times10^3)\left[0.20-0.10\ln3\right]=(4.50\times10^3)(0.0901)\quad\Rightarrow\quad\boxed{V_P=405\ \text{V}}$$
Uniform rod ($\lambda=Q/L$): $V=\dfrac{kQ}{L}\ln\!\left(1+\dfrac Ld\right)=\dfrac{(8.99\times10^9)(1.0\times10^{-8})}{0.20}\ln3\Rightarrow\boxed{V_{\text{uniform}}=494\ \text{V}}$.
$405\ \text{V}<494\ \text{V}$, as predicted in (b). ✓

**(ii)** The force on the bead points $-x$, away from the rod, so it moves off toward $V=0$. Energy conservation:
$$\tfrac12mv^2=q\,(V_P-0)\quad\Rightarrow\quad v=\sqrt{\frac{2(2.0\times10^{-9})(405)}{1.0\times10^{-4}}}\quad\Rightarrow\quad\boxed{v\approx0.13\ \text{m/s}}$$

**Units check.** $\alpha$ in C/m², so $k\alpha L$ is $(\text{N·m}^2/\text{C}^2)(\text{C/m}^2)(\text{m})=\text{N·m/C}=\text{V}$ ✓; $k\alpha$ alone is V/m, a field ✓.
**Limiting cases.** $d\gg L$ gives $kQ/d$ (part c) and $|E_x|\to kQ/d^2$ (expand the bracket: $\tfrac12u^2$ with $u=L/d$, times $k\alpha$, gives $k\alpha L^2/(2d^2)$) ✓. As $d\to0$, $V_P\to k\alpha L$ stays finite, because the charge density vanishes at the near end. ✓

> **Points a reader would look for**
> - $dq=\alpha x\,dx$ (not $\lambda L$ or $Q\,dx/L$) and distance $x+d$; limits $0$ to $L$.
> - Correct integration, including the $\ln$ term.
> - Point-charge limit shown, not just asserted.
> - $E_x=-dV/dx$ taken with respect to the **field-point** coordinate (sign handled), direction away from the rod.
> - Energy conservation with $V(\infty)=0$.
