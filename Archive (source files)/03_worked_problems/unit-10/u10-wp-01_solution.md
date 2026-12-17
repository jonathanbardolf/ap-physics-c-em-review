# u10-wp-01 — Solution

**Setup (Gaussian surface).** Take a closed surface that lies entirely *inside the metal* of the shell (any shape, e.g. a sphere of radius $r$ with $a<r<b$). In equilibrium $\vec E=0$ everywhere in the metal, so the flux through this surface is zero and $q_{\text{enc}}=0$.

## (a)
$q_{\text{enc}}=q+Q_{\text{inner}}=0$:
$$\boxed{Q_{\text{inner}}=-q=+2.0\ \mu\text{C}}$$
Charge conservation for the shell, $Q_{\text{inner}}+Q_{\text{outer}}=+5.0\ \mu$C:
$$\boxed{Q_{\text{outer}}=+5.0-2.0=+3.0\ \mu\text{C}}$$

## (b)
- **(i) Inner surface: not uniform.** The $+2.0\ \mu$C is attracted toward the off-centre negative bead, so it is denser on the part of the cavity wall nearest the bead. Its arrangement is exactly the one that makes the field of (bead + inner surface) zero everywhere in the metal and beyond.
- **(ii) Outer surface: uniform.** The bead and the inner-surface charge together produce zero field outside $r=a$ (the metal shields them). The outer charge therefore "sees" only itself on an isolated sphere, and the only equilibrium arrangement on a sphere with nothing else nearby is uniform.

## (c)
Outside, the field is that of the uniform outer charge, like a point charge $+3.0\ \mu$C at $O$:
$$E=\frac{kQ_{\text{outer}}}{r^2}=\frac{(8.99\times10^9)(3.0\times10^{-6})}{(0.100)^2}=\boxed{2.7\times10^{6}\ \text{N/C, radially outward}}$$
$$V_{\text{shell}}=\frac{kQ_{\text{outer}}}{b}=\frac{(8.99\times10^9)(3.0\times10^{-6})}{0.060}=\boxed{4.5\times10^{5}\ \text{V}}$$
(The bead's position does not matter: only the outer charge sets the field outside and the potential of the metal.)

## (d)
$\boxed{\text{Stays the same.}}$ When the bead touches the wall, its $-2.0\ \mu$C cancels the $+2.0\ \mu$C on the inner surface; the shell's net charge stays $+5.0-2.0=+3.0\ \mu$C, all on the outer surface. Removing the now-neutral bead changes nothing. The outer surface still holds $+3.0\ \mu$C uniformly, so $E$ at 10.0 cm is unchanged.

**Units check.** $(\text{N·m}^2/\text{C}^2)(\text{C})/\text{m}^2=\text{N/C}$; divided by m instead gives N·m/C $=$ V. ✓
**Limiting case.** If $q=0$, the inner surface carries nothing and all $+5.0\ \mu$C sits outside, as for any charged conductor. ✓ If $q$ sat at the centre, the inner charge would become uniform too, with the same totals. ✓

> **Points a reader would look for**
> - Gaussian surface inside the metal, $E=0\Rightarrow q_{\text{enc}}=0$, so $Q_{\text{inner}}=-q$ (independent of the shell's net charge).
> - Charge conservation for the outer surface.
> - Non-uniform inner charge (off-centre bead) vs uniform outer charge (shielding), each with a reason.
> - Field outside depends only on $Q_{\text{outer}}$; units on every number.
