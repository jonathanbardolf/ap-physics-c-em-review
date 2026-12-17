# u09-wp-05 — Solution

**Setup.** Three map-reading rules: (1) $\vec E$ is perpendicular to the equipotentials; (2) it points toward **lower** potential; (3) its magnitude is about $|\Delta V|/\Delta s$, where $\Delta s$ is the perpendicular distance between neighbouring lines, so crowded lines mean a strong field.

## (a)
![The same map with red arrows: at A pointing almost straight up (away from the positive object), at B pointing in +x toward the negative object, at D pointing straight down toward the negative object; a green double arrow marks the 1.2 cm gap between the 1200 V and 900 V lines at C](figures/u09-wp-05_map_solution.svg)

- $A$: perpendicular to the $600$ V line, pointing **outward, away from the $+$ object** (nearly $+y$), toward the $300$ V region.
- $B$: perpendicular to the $900$ V line, pointing in the **$+x$ direction** (from the $1200$ V side toward the $600$ V side).
- $D$: perpendicular to the $0$ V circle, pointing **inward toward the $-$ object** (here straight down, $-y$), toward the $-300$ V line.

## (b)
$\boxed{E_B>E_C>E_A}$. Measure the spacing of the lines on either side of each point:
- at $B$, the $1200$ V and $600$ V lines cross the $x$-axis at about $-0.6$ cm and $+0.7$ cm: $600$ V in about $1.3$ cm;
- at $C$, the $1200$ V and $900$ V lines are about $1.2$ cm apart: $300$ V in $1.2$ cm;
- at $A$ (on the $600$ V line), the $900$ V line is about $2$ cm below, so the $900$ to $600$ V step spans about $2$ cm, and the lines only spread farther apart beyond $A$: the lines are far apart.

Volts per centimetre: $B\approx460$, $C\approx250$, $A\approx150$ or less (the $300$ V step takes about $2$ cm, and the spacing keeps growing outward).

## (c)
Along the $x$-axis near $C$, the $1200$ V line is at $x\approx-8.0$ cm and the $900$ V line at $x\approx-9.2$ cm:
$$|E_C|\approx\frac{|\Delta V|}{\Delta s}=\frac{300\ \text{V}}{0.012\ \text{m}}\quad\Rightarrow\quad\boxed{|E_C|\approx2.5\times10^{4}\ \text{V/m},\ \text{directed in }-x}$$
(away from the $+$ object, toward lower $V$). Any value from about $2.0\times10^4$ to $3.0\times10^4$ V/m is a reasonable reading. (The charges behind this map give $2.4\times10^4$ V/m exactly.)

## (d)
**(i)** $W_{\text{field}}=-\Delta U=-q\,(V_D-V_B)=-(-e)(0-900\ \text{V})$
$$\boxed{W_{\text{field}}=-900\ \text{eV}=-1.44\times10^{-16}\ \text{J}}$$
Negative: an electron "wants" to go to **higher** potential, and $D$ is lower than $B$, so the field opposes this move.

**(ii)** $\boxed{\text{No.}}$ The electric force is conservative: the work it does depends only on the potentials at the start and end points, $W=-q\,(V_D-V_B)$, not on the path between them.

## (e)
The proton moves toward lower $V$ (away from the $+$ object). Energy conservation, from $1200$ V to $600$ V:
$$\tfrac12m_pv^2=-e\,\Delta V=e(1200-600)\ \text{V}=9.6\times10^{-17}\ \text{J}$$
$$v=\sqrt{\frac{2(9.6\times10^{-17})}{1.67\times10^{-27}}}\quad\Rightarrow\quad\boxed{v\approx3.4\times10^{5}\ \text{m/s}}$$
The path it follows does not matter, only the potential difference.

**Units check.** V/m = N/C ✓; $\text{C}\cdot\text{V}=\text{J}$ ✓; $\sqrt{\text{J/kg}}=\text{m/s}$ ✓.
**Limiting case.** Moving along a single equipotential ($\Delta V=0$) would give zero work and no change in speed, which is why there is no field component along an equipotential. ✓

> **Points a reader would look for**
> - Arrows perpendicular to the lines **and** toward lower $V$.
> - Ranking justified by the spacing of the lines, not by distance from a charge.
> - $|E|\approx\Delta V/\Delta s$ with $\Delta s$ in metres and measured perpendicular to the lines.
> - Signs: $q=-e$ for the electron, $\Delta V=V_{\text{final}}-V_{\text{initial}}$.
> - Path independence stated as a property of a conservative field.
