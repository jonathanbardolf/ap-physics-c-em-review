# Answers: Magnetic forces and the right-hand rule

Drill: [../magnetic_forces_rhr.md](../magnetic_forces_rhr.md) · Checked with SymPy.

Method every time: point your fingers along $\vec v$ (or $I\vec L$), curl them toward $\vec B$, and your thumb gives $\vec v\times\vec B$. Then flip the result if the charge is negative. Unit-vector check: $\hat x\times\hat y = \hat z$, $\hat y\times\hat z = \hat x$, $\hat z\times\hat x = \hat y$.

**1.**
- A: $\hat x\times(-\hat z) = +\hat y$, and the proton is positive, so the force is $\boxed{+y \text{ (up the page)}}$.
- B: $\hat y\times\hat z = +\hat x$. The electron is negative, so flip it: $\boxed{-x \text{ (left)}}$.
- C: $\vec v\parallel\vec B$, so $\vec v\times\vec B = 0$: $\boxed{\text{zero}}$.
- D: $\hat x\times\hat y = +\hat z$: $\boxed{\text{out of the page}}$.

**2.** (a) $qvB = mv^2/r$, so $r = \dfrac{mv}{qB} = \dfrac{(1.67\times10^{-27})(2.0\times10^5)}{(1.60\times10^{-19})(0.050)} = \boxed{4.2\ \text{cm}}$.
$T = \dfrac{2\pi m}{qB} = \boxed{1.3\ \mu\text{s}}$. It does not depend on speed.
(b) At the start the force is $+y$, so the proton turns left as it moves right: $\boxed{\text{counterclockwise}}$.
(c) $r_e = r_p\,(m_e/m_p) = \boxed{23\ \mu\text{m}}$. The force starts $-y$, so it goes $\boxed{\text{clockwise}}$.
(d) $\boxed{W = 0}$. $\vec F\perp\vec v$ at every instant, so the speed and kinetic energy stay constant. Only the direction changes.

**3.** The magnetic force must be up and equal to $mg$: $ILB = mg$, so
$I = \dfrac{(0.030)(9.8)}{(0.20)(0.25)} = \boxed{5.9\ \text{A}}$.
Direction: we need $\hat L\times(-\hat z) = +\hat y$, which holds for $\hat L = +\hat x$. So the current flows $\boxed{P \to Q}$ (to the right).

**4.** (a) $\hat x\times(-\hat z) = +\hat y$, so the magnetic force is $\boxed{\text{toward the top plate}}$. The electric force must point down, so $\vec E$ points down and the $\boxed{\text{top plate is positive}}$.
$qE = qvB$, so $E = vB = (2.0\times10^5)(0.20) = \boxed{4.0\times10^4\ \text{V/m}}$.
(b) $\boxed{\text{Yes}}$. Both forces reverse for a negative charge (magnetic now down, electric now up), and their sizes are still equal because $v = E/B$ does not involve $q$ or $m$.
(c) $qvB$ grows with $v$ but $qE$ does not, so the magnetic force wins: $\boxed{\text{toward the top plate}}$.

**5.** (a) Point the right thumb up along $I_1$. On the right side of wire 1 the fingers go into the page.
$B_1 = \dfrac{\mu_0I_1}{2\pi d} = \dfrac{(4\pi\times10^{-7})(10)}{2\pi(0.040)} = \boxed{5.0\times10^{-5}\ \text{T, into the page}}$.
(b) $\dfrac{F}{L} = I_2B_1 = \boxed{2.5\times10^{-4}\ \text{N/m}}$. Direction: $(-\hat y)\times(-\hat z) = +\hat x$, so it points $\boxed{\text{away from wire 1 (+}x)}$.
(c) By Newton's third law, $\boxed{2.5\times10^{-4}\ \text{N/m toward }-x}$, away from wire 2. You get the same answer by using $B_2$ at wire 1. Antiparallel currents repel.
(d) Parallel currents attract: both forces reverse (toward each other), and the size stays the same.

**6.** Use the rule: antiparallel currents repel, parallel currents attract.
- Wire 1 ($2I$ ⊙) on wire 2 (⊗): they repel, so the push on wire 2 is $+x$, of size $\dfrac{\mu_0(2I)I}{2\pi d}$.
- Wire 3 ($I$ ⊙) on wire 2: they repel, so the push on wire 2 is $-x$, of size $\dfrac{\mu_0I^2}{2\pi(2d)}$.

Net: $\dfrac{\mu_0I^2}{2\pi d}\left(2 - \tfrac12\right) = \dfrac{3\mu_0I^2}{4\pi d} = \dfrac{3(10^{-7})(16)}{0.020} = \boxed{2.4\times10^{-4}\ \text{N/m in the }+x\text{ direction}}$.

**7.** (a) Electrons drift opposite to $I$, so $\vec v = -x$. Then $\vec v\times\vec B = (-\hat x)\times(-\hat z) = -\hat y$, and flipping for negative charge gives a force $+y$. Electrons pile up on the top edge, so the $\boxed{\text{bottom edge is at the higher potential}}$.
(b) Positive carriers drift $+x$, and $\hat x\times(-\hat z) = +\hat y$, so they also pile up on top. Then the $\boxed{\text{top edge is at the higher potential}}$. The sign of the voltage across the strip tells you the sign of the carriers.
(c) The charge on the edges makes an electric field across the strip, and its force on the carriers is opposite to the magnetic force. Charge builds up until the two forces balance. After that, the carriers drift straight along the strip.

**8.** $v_\perp = v\sin30° = 1.5\times10^6$ m/s, $v_\parallel = v\cos30° = 2.6\times10^6$ m/s.
(a) $r = \dfrac{m_ev_\perp}{eB} = \dfrac{(9.11\times10^{-31})(1.5\times10^6)}{(1.60\times10^{-19})(2.0\times10^{-3})} = \boxed{4.3\ \text{mm}}$. $T = \dfrac{2\pi m_e}{eB} = \boxed{18\ \text{ns}}$.
(b) Pitch $= v_\parallel T = (2.6\times10^6)(1.79\times10^{-8}) = \boxed{4.6\ \text{cm}}$. Only $v_\perp$ sets the radius, and only $v_\parallel$ sets the pitch.
(c) At $t=0$: $\hat x\times\hat z = -\hat y$, flipped for the electron gives $+\hat y$. Moving $+x$ and pushed toward $+y$, it turns left: $\boxed{\text{counterclockwise}}$ when $\vec B$ points toward you. (A proton would go clockwise.)
