# u10-wp-03 — Solution

**Key idea.** A conductor is one equipotential, so its potential equals the potential at its centre. At the centre, every surface charge element $dq$ is the same distance $R$ away, so the surface charge contributes $\int k\,dq/R=kQ_{\text{sphere}}/R$ **whatever its distribution**.

## (a)
The sphere **polarizes**: electrons are pulled toward the bead, leaving negative charge on the near side and an equal positive charge on the far side; the net charge stays zero. $\boxed{E=0\text{ at }O}$ (and everywhere inside the metal): the induced charges arrange themselves to cancel the bead's field inside.

## (b)
$$V_{\text{sphere}}=V(O)=\frac{kq}{D}+\frac{kQ_{\text{sphere}}}{R}=\frac{(8.99\times10^9)(6.0\times10^{-9})}{0.300}+0=\boxed{1.8\times10^{2}\ \text{V}}$$

## (c)
Grounding fixes $V_{\text{sphere}}=0$ (it does **not** force $Q=0$):
$$0=\frac{kq}{D}+\frac{kQ'}{R}\quad\Rightarrow\quad Q'=-q\frac RD=-(6.0\ \text{nC})\frac{10.0}{30.0}=\boxed{-2.0\ \text{nC}}$$
The sphere was at $+180$ V, above ground, so **electrons flow from ground onto the sphere** (about $1.2\times10^{10}$ of them).

## (d)
With S open, the $-2.0$ nC has nowhere to go: $\boxed{Q=-2.0\ \text{nC}}$. Once the bead is far away, nothing outside favours any side, so the charge spreads **uniformly** over the surface. Just outside:
$$E=\frac{k|Q|}{R^2}=\frac{(8.99\times10^9)(2.0\times10^{-9})}{(0.100)^2}=\boxed{1.8\times10^{3}\ \text{N/C, directed toward the centre}}$$

## (e)
$\boxed{Q=0.}$ While S is closed, the sphere's potential is held at zero. With the bead gone, $V=0$ requires $kQ/R=0$, so the $-2.0$ nC flows back to ground before S is opened. Order matters: break the ground connection first, then remove the inducing charge.

**Units check.** $kq/D$: (N·m²/C²)(C)/m = N·m/C = V ✓. $Q'=-qR/D$ is a charge times a ratio of lengths ✓.
**Limiting cases.** $D\to\infty$: $Q'\to0$, no induction ✓. $D\to R$ (bead at the surface): $Q'\to-q$, the sphere fully cancels the bead, as when the bead sits right against the metal ✓.

> **Points a reader would look for**
> - $E=0$ inside the conductor; polarization with zero net charge.
> - Potential of a conductor = potential at its centre; surface-charge term $kQ/R$ regardless of distribution.
> - Grounding means $V=0$, giving $Q'=-qR/D\neq0$.
> - Direction of electron flow from the sign of $V$ before grounding.
> - Final charge uniform; $E=k|Q|/R^2$ inward; order of steps in (e).
