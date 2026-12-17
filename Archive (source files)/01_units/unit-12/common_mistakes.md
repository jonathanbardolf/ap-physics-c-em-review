# Unit 12 common mistakes (wrong → right)

## Directions and right-hand rules
1. **Negative charge.** Electron moving $+x$, $\vec B$ along $+z$: ✗ force along $-y$ (from $\hat x\times\hat z$) → ✓ $+y$; do the right-hand rule, then **flip for $q<0$**. A charged particle problem where many forgot the particle was negative (CR 2019 Set 2 Q3).
2. **Field along the wire.** ✗ $\vec B$ of a wire points along $I$, or radially away → ✓ $\vec B$ circles around the wire (thumb along $I$, fingers curl); it has no component along, toward or away from the wire.
3. **Two rules, two steps.** ✗ "by the right-hand rule, the force is up" → ✓ first get $\vec B$ at the location (curl rule), then the force ($\vec v\times\vec B$ or $I\vec L\times\vec B$), and say which way each points (CR 2025 Q4: justifications that skipped the field directions lost credit).
4. ✗ Field direction drawn as a curved line far from the point → ✓ draw the tangent arrow **at** the point (CR 2011 Q3).
5. **Solenoid direction.** ✗ describing the coil's winding → ✓ curl right fingers with the **current**; thumb gives $\vec B$ inside (CR 2019 Set 1 Q3).
6. **Superposing two wires.** ✗ adding the two $B$ magnitudes (or subtracting them) without checking directions → ✓ find each wire's $\vec B$ direction at the point; antiparallel currents give fields in the **same** direction between the wires; perpendicular fields add as $\sqrt{B_1^2+B_2^2}$, not $B_1+B_2$ (CR 2025 Q4; CR 2018 Q3).
7. ✗ Parallel currents repel → ✓ parallel currents **attract**, antiparallel repel (opposite of "like charges repel").
8. ✗ "Magnetic force" and "magnetic field" used interchangeably → ✓ $\vec B$ is a field (T); $\vec F_B$ is a force (N) on something in it (CR 2018 Q3).

## Magnetic force on charges
9. ✗ A charge at rest in $\vec B$ feels a magnetic force → ✓ $F_B=0$ for $v=0$; a stationary charge moves only if there is an $\vec E$ (CR 2011 Q3).
10. **No work.** ✗ $\vec B$ speeds the particle up or changes its KE → ✓ $\vec F_B\perp\vec v$, so $W=0$ and speed is constant; only direction changes.
11. ✗ "The path curves" → ✓ say **circular** (uniform $\vec B$, $\vec v\perp\vec B$) or semicircular in a half-space (CR 2019 Set 2 Q3).
12. ✗ Speed taken as given when it comes from acceleration → ✓ start from energy, $|q|\Delta V=\frac12mv^2$, then $|q|vB=mv^2/r$; carry the algebra to the end (CR 2019 Set 2 Q3).
13. ✗ Period depends on speed → ✓ $T=2\pi m/|q|B$; faster particles make bigger circles in the same time.
14. ✗ Using $v$ instead of $v_\perp$ when $\vec v$ is tilted to $\vec B$ → ✓ $r=mv_\perp/|q|B$; $v_\parallel$ is unchanged (helix).
15. ✗ Hall voltage from a memorized formula → ✓ CED wants the idea: carriers deflect sideways, charge builds up until $qE_H=qv_dB$.

## Force and torque on wires
16. ✗ $F=ILB$ for a wire at angle $\theta$ to $\vec B$ → ✓ $F=ILB\sin\theta$; zero for a wire parallel to $\vec B$.
17. ✗ Net force on a closed loop in uniform $\vec B$ is nonzero → ✓ $\vec F=0$; only a torque (or a force if $B$ is non-uniform).
18. ✗ Semicircular wire: integrate the magnitude $\int IB\,d\ell=\pi RIB$ → ✓ components cancel; uniform $B$ gives $I(2R)B$ (end-to-end chord).

## Biot–Savart
19. ✗ Trying Ampère's law for a loop, arc or finite segment → ✓ no symmetric Amperian loop exists; use Biot–Savart (CR 2008 Q3).
20. ✗ Arc element $r\,d\theta$ or wrong distance ($R/2$, $R$ for the wrong arc) → ✓ $d\ell=R\,d\theta$ with $R$ the arc's own radius (CR 2008 Q3).
21. ✗ Straight leads add to $B$ at the arc's centre → ✓ $d\vec\ell\parallel\hat r$ there, so they add 0.
22. ✗ Loop axis: integrate $dB$ as a scalar → ✓ keep only the axial part, $dB\cdot R/r$; scalar integration gives $\mu_0IR/2r^2$, wrong.
23. ✗ Biot–Savart for a long straight wire on an exam → ✓ Ampère is faster and readers prefer it; students rarely finish Biot–Savart (CR 2025 Q4).

## Ampère's law
24. **Whole current inside.** Inside a uniform wire: ✗ $B\,2\pi r=\mu_0I$ → ✓ $I_{\text{enc}}=I\,r^2/R^2$, so $B=\mu_0Ir/2\pi R^2$ (CR 2011 Q3).
25. **Non-uniform $J$.** $J=\alpha r$: ✗ $I_{\text{enc}}=\alpha r\cdot\pi r^2$ → ✓ $\int_0^r\alpha s\,2\pi s\,ds=\frac23\pi\alpha r^3$.
26. ✗ Applying Ampère without enough symmetry (finite wire, square loop, a loop entering a field) → ✓ only long wires, long solenoids, slabs, cylinders (CR 2014 Q2; CR 2023 Set 1 Q2: Ampère confused with Faraday).
27. ✗ Not evaluating the line integral, or treating it as a surface integral → ✓ $\oint\vec B\cdot d\vec\ell=B\cdot2\pi r$ (circle) or $B\ell$ (one side of a rectangle) (CR 2011 Q3; CR 2019 Set 1 Q3).
28. ✗ Using $2\pi R$ (a fixed radius) or a loop around the wrong wire, $I_{\text{enc}}=2I$ → ✓ circle of radius $r$ through the field point, around the wire you're finding $B$ for (CR 2025 Q4).
29. ✗ No Amperian loop drawn for the solenoid → ✓ rectangle, one long side inside along the axis, one outside (CR 2019 Set 1 Q3).
30. ✗ $B=\mu_0NI$ for a solenoid → ✓ $\mu_0nI$, $n=N/\ell$ turns per metre (CR 2022 Set 2 Q3).
31. ✗ Coax outside: $B=\mu_0I/2\pi r$ → ✓ equal and opposite currents: $I_{\text{enc}}=0$, $B=0$.
32. ✗ $\oint\vec B\cdot d\vec\ell=0$ means $B=0$ on the loop → ✓ it means $I_{\text{enc}}=0$; $B$ itself can be nonzero (e.g. a loop beside a wire).
33. ✗ Toroid field outside the core $\ne0$ / toroid on the CED list → ✓ $B=0$ outside; toroid is an extension, not a named CED shape.

## Labs (Ampère / solenoid data)
34. ✗ Slope from data points off the best-fit line → ✓ use two points on the line; a nonzero intercept (e.g. Earth's field) doesn't change the slope (CR 2011 Q3; CR 2017 Q3; CR 2019 Set 1 Q3).
