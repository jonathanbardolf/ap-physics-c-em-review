# u10-wp-04 — Solution

**Setup.** Joined conductors end at the **same potential** (charge moves until there is no potential difference to push it). Total charge is conserved: $q_A+q_B=4Q-2Q=2Q$. Far apart, each sphere's potential is just $kq/R$ from its own charge.

## (a)
$$\frac{kq_A}{R}=\frac{kq_B}{3R}\ \Rightarrow\ q_B=3q_A;\qquad q_A+3q_A=2Q$$
$$\boxed{q_A=+\tfrac12Q,\qquad q_B=+\tfrac32Q}$$
Charge splits in proportion to radius, not equally. Sphere B changes sign.

## (b)
$$V=\frac{kq_A}{R}=\boxed{\frac{kQ}{2R}}\qquad(\text{check: }\tfrac{k(3Q/2)}{3R}=\tfrac{kQ}{2R}\ ✓)$$

## (c)
$$E_A=\frac{kq_A}{R^2}=\frac{kQ}{2R^2},\qquad E_B=\frac{kq_B}{(3R)^2}=\frac{kQ}{6R^2}\quad\Rightarrow\quad\boxed{\frac{E_A}{E_B}=3}$$
Since $E=\sigma/\varepsilon_0$ just outside a conductor, $\boxed{\sigma_A=3\sigma_B}$: the **smaller sphere** has the larger surface density (with equal $V$, $E=V/R$, so $E\propto1/R$). This is why sharp points discharge first.

## (d)
Sphere A goes from $+4Q$ to $+\tfrac12Q$: $\boxed{\tfrac72Q}$ of charge passes through the wire. Initially $V_A=\dfrac{4kQ}{R}>0$ and $V_B=\dfrac{k(-2Q)}{3R}<0$. Positive charge would move from high to low potential (A → B), so **electrons move from B to A** (low to high potential). That makes A less positive and B less negative, then positive, until the potentials match.

## (e)
Each isolated sphere stores $U=\dfrac{q^2}{2C}=\dfrac{kq^2}{2R_{\text{sphere}}}$ (since an isolated sphere has $V=kq/R$, its capacitance is $C=q/V=R/k=4\pi\varepsilon_0R$, so $U=q^2/2C=kq^2/2R$).
$$U_i=\frac{k(4Q)^2}{2R}+\frac{k(2Q)^2}{2(3R)}=\frac{8kQ^2}{R}+\frac{2kQ^2}{3R}=\frac{26kQ^2}{3R}$$
$$U_f=\tfrac12(q_A+q_B)V=\tfrac12(2Q)\frac{kQ}{2R}=\frac{kQ^2}{2R}$$
$$\boxed{\Delta E_{\text{other}}=U_i-U_f=\frac{49kQ^2}{6R}}$$

**Units check.** $kQ/R$: V ✓; $kQ^2/R$: (N·m²/C²)(C²)/m = N·m = J ✓.
**Limiting case.** If B were tiny ($R_B\to0$), $q_B\to0$: all charge stays on A, consistent with $q\propto R$. ✓ If the spheres were identical, each would get $Q$ (half the total), the familiar touching-spheres result. ✓

> **Points a reader would look for**
> - Equal potentials (not equal charges) and charge conservation, solved together.
> - $V=kq/R$ for each isolated sphere.
> - $E\propto q/R^2\propto1/R$ at equal $V$; smaller sphere has larger $\sigma$.
> - Electron flow from low to high potential (B → A), with the initial potentials stated.
> - Energy lost = $U_i-U_f$, both computed with $q^2/2C$ (the electrostatic energy stored in the spheres is not conserved by itself: the difference leaves as thermal energy and radiation).
