# u11-wp-06 — Solution

**Setup.** When the cross-section or the resistivity changes along the current's path, cut the resistor into thin pieces that the current crosses one after another. Each piece has $dR=\rho\,d\ell/A$, with $d\ell$ along the current and $A$ perpendicular to it. The pieces are in series (the same current crosses each), so $R=\int dR$.

## (a)
A slice at $x$ of thickness $dx$ has radius $r(x)=a+\dfrac{(b-a)x}{L}$, so $dR=\dfrac{\rho\,dx}{\pi r(x)^2}$.
$$R=\int_0^L\frac{\rho\,dx}{\pi\left[a+(b-a)x/L\right]^2}=\frac{\rho L}{\pi(b-a)}\left[\frac{1}{a}-\frac{1}{b}\right]\ \Rightarrow\ \boxed{R=\frac{\rho L}{\pi ab}}$$
(substitute $u=r(x)$, $dx=\frac{L}{b-a}du$.) **Cylinder check:** $b=a$ gives $R=\rho L/(\pi a^2)=\rho L/A$ ✓. (The answer is finite as $b\to a$, even though the intermediate form has $b-a$ in a denominator.)

## (b)
$$R=\frac{(1.5\times10^{-3})(0.040)}{\pi(1.0\times10^{-3})(2.0\times10^{-3})}=9.5\ \Omega$$
(i) $\boxed{I=\dfrac{6.0}{9.55}=0.63\ \text{A}},\quad \boxed{P=I\Delta V=3.8\ \text{W}}$.
(ii) $E=\rho J=\rho I/(\pi r^2)$:
$$\boxed{E_{\text{narrow}}=\frac{(1.5\times10^{-3})(0.628)}{\pi(1.0\times10^{-3})^2}=3.0\times10^{2}\ \text{V/m}},\qquad \boxed{E_{\text{wide}}=75\ \text{V/m}}$$
(iii) $\dfrac{dP}{dx}=I^2\dfrac{dR}{dx}=\dfrac{I^2\rho}{\pi r^2}$: same current everywhere, so it is greatest where the radius is smallest, **at the narrow end**. Ratio $\boxed{(b/a)^2=4}$. The narrow end runs hottest.

## (c)
A thin shell between $r$ and $r+dr$: current crosses thickness $dr$ through area $A=2\pi rL$.
$$R=\int_a^b\frac{\rho(r)\,dr}{2\pi rL}=\int_a^b\frac{\rho_0 r/a}{2\pi rL}\,dr\ \Rightarrow\ \boxed{R=\frac{\rho_0(b-a)}{2\pi aL}}$$
**Check:** a thin shell $b=a+t$ ($t\ll a$) has $\rho\approx\rho_0$, $A\approx2\pi aL$, and gives $R=\rho_0t/(2\pi aL)=\rho t/A$ ✓.

## (d)
The same total current $I$ crosses every cylindrical surface, so $J(r)=\dfrac{I}{2\pi rL}$ (outward). Then
$$E(r)=\rho(r)J(r)=\frac{\rho_0r}{a}\cdot\frac{I}{2\pi rL}=\boxed{\frac{\rho_0I}{2\pi aL}\ \text{(independent of }r)}$$
The growth of $\rho$ exactly cancels the spreading of $J$. With a uniform radial field, $V$ drops linearly with $r$: $V(r)=E\,(b-r)$, a straight line from $V(a)=\Delta V$ at $r=a$ down to $0$ at $r=b$.

![V(r) for the shell: a straight line falling from Delta V at r = a to 0 at r = b, with constant slope -E](figures/u11-wp-06_V-vs-r_solution.svg)

## (e)
$$\boxed{R=\frac{(2.0)(0.020)}{2\pi(0.010)(0.10)}=6.4\ \Omega},\qquad \boxed{E=\frac{\Delta V}{b-a}=\frac{12}{0.020}=6.0\times10^{2}\ \text{V/m}}$$
(Same as $\rho_0I/(2\pi aL)$ with $I=12/6.37=1.88$ A ✓.)

**Units check.** $\Omega\cdot\text{m}\cdot\text{m}/\text{m}^2=\Omega$ ✓ for both (a) and (c).
**Limiting cases.** (a) $b=a$ → $\rho L/A$; (c) thin shell → $\rho t/A$; and for comparison a uniform-$\rho_0$ shell would give $\rho_0\ln(b/a)/(2\pi L)=3.5\ \Omega$, less than 6.4 Ω, as it must be since our $\rho\ge\rho_0$ everywhere ✓.

> **Points a reader would look for**
> - $dR=\rho\,d\ell/A$ with $d\ell$ *along* the current and $A$ *perpendicular* to it ($2\pi rL$ for radial flow, not $\pi r^2$).
> - Slices added in series because the same current crosses each.
> - Correct $r(x)$ for the cone and correct integration limits.
> - Limit checks (cylinder, thin shell).
> - $E=\rho J$ with the local $\rho$ and $J$.
