# u12-wp-02 — Solution

**Setup.** Each long wire alone has a field found from Ampère's law with a circle of radius $r$ centred on the wire: $B(2\pi r)=\mu_0I$, so $B=\dfrac{\mu_0I}{2\pi r}$, circling the wire (right thumb along $I$). Out-of-page current → counterclockwise field lines; into-page current → clockwise. The net field is the **vector** sum.

## (a)
Wire 1 (out of page, counterclockwise): at $P$, to the right of the wire, the field points **$+y$**.
Wire 2 (into page, clockwise): at $P$, to the left of the wire, the field also points **$+y$**.
$$B_1=\frac{\mu_0I_1}{2\pi(0.040)}=\frac{(4\pi\times10^{-7})(6.0)}{2\pi(0.040)}=3.0\times10^{-5}\ \text{T},\qquad B_2=\frac{(4\pi\times10^{-7})(2.0)}{2\pi(0.040)}=1.0\times10^{-5}\ \text{T}$$
Same direction, so they add: $\boxed{B_P=4.0\times10^{-5}\ \text{T, in the }+y\text{-direction}}$.

## (b)
**Right of wire 2.** Between the wires the two fields point the same way (part a), so they cannot cancel. Outside the pair, the fields point opposite ways. To cancel, the point must be closer to the *smaller* current, so that $1/r$ makes up for $I_2<I_1$: that is to the right of wire 2. (To the left of wire 1 the larger current is also closer, so wire 1 always wins there.)

At distance $x'$ to the right of wire 2:
$$\frac{\mu_0(6.0)}{2\pi(0.080+x')}=\frac{\mu_0(2.0)}{2\pi x'}\ \Rightarrow\ 6.0x'=2.0(0.080+x')\ \Rightarrow\ x'=0.040\ \text{m}$$
$$\boxed{x=0.12\ \text{m}=12\ \text{cm}}$$

## (c)
Wire 2 sits in wire 1's field $B_1(0.080\ \text{m})$; the force on length $\ell$ is $F=I_2\ell B_1$:
$$\frac{F}{\ell}=\frac{\mu_0I_1I_2}{2\pi d}=\frac{(4\pi\times10^{-7})(6.0)(2.0)}{2\pi(0.080)}\ \Rightarrow\ \boxed{\frac{F}{\ell}=3.0\times10^{-5}\ \text{N/m, in the }+x\text{-direction (away from wire 1)}}$$
Direction check: at wire 2, wire 1's field is $+y$; $I_2\vec\ell\times\vec B\propto(-\hat z)\times\hat y=+\hat x$. Antiparallel currents repel ✓. By Newton's third law wire 2 pushes wire 1 with the same $3.0\times10^{-5}$ N/m toward $-x$, even though the currents differ.

**Units check.** $\dfrac{\text{T}\cdot\text{m/A}\cdot\text{A}}{\text{m}}=\text{T}$ ✓; $\dfrac{\text{T}\cdot\text{m}}{\text{A}}\cdot\dfrac{\text{A}^2}{\text{m}}=\text{T}\cdot\text{A}=\text{N/m}$ ✓.
**Limiting case.** If $I_2=I_1$, the zero-field condition $\frac{I_1}{d+x'}=\frac{I_1}{x'}$ has no solution: equal, opposite currents never cancel at a finite point on the axis ✓.

> **Points a reader would look for**
> - Each wire's field direction at $P$ stated *before* adding (CR 2025 Q4 noted that justifications skipped this).
> - Same-direction fields between antiparallel currents, so the magnitudes add.
> - Zero point: outside the pair, closer to the smaller current, with a reason.
> - Force direction from $I\vec\ell\times\vec B$ and "antiparallel repel".
