# Unit 13 common mistakes (wrong → right)

## Flux
1. **Field times area near a wire.** ✗ $\Phi=\dfrac{\mu_0I}{2\pi d}\,ab$ (field at the near side × area) → ✓ $\int_d^{d+b}\dfrac{\mu_0I}{2\pi r}a\,dr=\dfrac{\mu_0Ia}{2\pi}\ln\dfrac{d+b}{d}$ (CR 2004 Q3, 2010 Q3, 2022 Set 1 Q3).
2. **Wrong integral.** ✗ integrate $B$ over $r$ and then also multiply by the area; or integrate over time → ✓ flux is an **area** integral, $d\Phi=B\,(a\,dr)$; emf is a **time derivative** of that (CR 2009 Q3, 2010 Q3, 2013 Q3).
3. **Angle.** ✗ $\Phi=BA\sin\theta$ with $\theta$ from the loop's plane mixed with $\theta$ from the normal → ✓ $BA\cos\theta$, $\theta$ between $\vec B$ and the **normal** (CR 2015 Q3, 2008 Q3).
4. **Area not in the field.** ✗ whole loop area $L^2$ while it is half-way into the field → ✓ only the part inside: $\Phi=BLx$ (CR 2012 Q3, 2014 Q2).

## Faraday's law
5. **Flux vs change in flux.** ✗ "Big flux, so big emf" → ✓ emf depends on $d\Phi/dt$. A loop sitting still in a strong constant field has $\mathcal E=0$ (CR 2022 Set 2 Q3).
6. **Graphing.** ✗ after the loop is fully inside a uniform field, a steady nonzero current → ✓ $\Phi$ is constant there, so $I=0$. Sketch $\Phi$, then its slope, then $\mathcal E$ (CR 2024 Set 1 & 2 Q3).
7. **Rotating coil.** ✗ emf largest when the coil faces the field (max flux) → ✓ emf is **zero** there and largest edge-on: $\mathcal E=NBA\omega\sin\omega t$ (CR 2025 Q2).
8. **Not a derivative.** ✗ $\mathcal E=\Delta(BA)/\Delta t$ when $B(t)$ is given as a function → ✓ differentiate: $B_0A\cos\omega t\to B_0A\omega\sin\omega t$ (CR 2021 Q3).
9. **$BLv$ is an emf, not a current.** ✗ $I=BLv$ → ✓ $\mathcal E=BLv$, $I=BLv/R$ (CR 2014 Q2).
10. **Ohm's law alone.** ✗ "derive $I$": $I=V/R$ with $V$ pulled from nowhere → ✓ start from $\mathcal E=-d\Phi/dt$, then $I=\mathcal E/R$. Watch the active length: two edges in the field can mean $2L$ (CR 2024 Set 1 Q3).
11. **Ampère instead of Faraday.** ✗ $\oint\vec B\cdot d\vec\ell$ to find an induced current → ✓ Faraday: changing flux → emf → current (CR 2014 Q2, 2023 Set 1 Q2).
12. **Double-counting $N$.** ✗ $\Phi$ already for $N$ turns, then $\mathcal E=N\,d\Phi/dt$ → ✓ use $N$ once.

## Lenz's law
13. **Opposes the field.** ✗ "induced $\vec B$ is opposite to $\vec B$" → ✓ it opposes the **change**: if flux is shrinking, the induced field points the **same** way as $\vec B$ (CR 2010 Q3, 2022 Set 1 Q3).
14. **Name-dropping.** ✗ "by Lenz's law / RHR, clockwise" → ✓ state: direction of $\vec B$, flux increasing or decreasing, induced field direction, then current direction (CR 2013 Q3, 2015 Q3, 2024 Set 1 Q3).
15. **Force direction on a rod.** ✗ force along $\vec v$, or flips when $\vec B$ flips → ✓ get $I$ by Lenz, then $\vec F=I\vec L\times\vec B$; it always opposes the motion, and flipping $\vec B$ flips $I$ too, so $\vec F$ is unchanged (CR 2023 Set 1 & 2 Q2).
16. **Falling rod.** ✗ only the magnetic force in $\Sigma F$ → ✓ $mg-\dfrac{B^2L^2v}{R}=m\dfrac{dv}{dt}$; terminal when they balance (CR 2012 Q3).
17. **v–t shape.** ✗ straight-line slowing for magnetic braking → ✓ $F\propto v$ gives an exponential curve. Also, velocity does not jump at a field boundary (CR 2023 Set 2 Q2).

## Inductors and LR circuits
18. **Open/short at the wrong time.** ✗ inductor is a wire just after closing → ✓ just after: carries its previous current (0 if off), acts like an **open** circuit; long after: a **wire**. (Capacitor is the reverse.) (CR 2008 Q2)
19. ✗ "Inductor blocks current, so no current anywhere" at $t=0$ → ✓ only the inductor's branch has $I=0$; parallel branches still carry current (CR 2008 Q2).
20. ✗ Long after, "the inductor takes all the current" as the reason → ✓ it is a zero-resistance path that shorts whatever is in parallel with it (topic of CR 2019 Set 1 Q2).
21. **Inductor voltage tracks $I$.** ✗ $\Delta V_L$ largest when $I$ is largest → ✓ $\Delta V_L=L\,dI/dt$: largest at $t=0$ of growth, zero at steady state.
22. **$\tau$ meaning.** ✗ $\tau$ = time to finish, or $\tau=RL$, or $\tau=RC$ → ✓ $\tau=L/R_{\text{eq}}$: 63% of final (growth) or 37% left (decay); ≈5$\tau$ to finish.
23. **Wrong $R$ in $\tau$.** ✗ use the same $R$ after the switch changes → ✓ $R_{\text{eq}}$ of the loop the inductor discharges through (may differ from charging).
24. **"Derive the DE" ≠ "solve it".** ✗ solve and give $I(t)$, or write it with disallowed variables → ✓ loop rule, rearrange to $dI/dt=\dots$, stop (CR 2024 Set 2 Q2).
25. **Graph shape.** ✗ resistor voltage in LR growth drawn concave up or decreasing → ✓ concave down, rising to an asymptote (label it) (CR 2024 Set 2 Q2).
26. **Voltmeter placement.** ✗ across the inductor to see a *rising* voltage → ✓ across a resistor ($\Delta V_R=IR$ rises) (CR 2024 Set 1 & 2 Q2).

## Energy and LC
27. **Power vs energy.** ✗ energy dissipated $=Pt$ when $\mathcal E$ changes, or $P=I^2R$ with the wrong current → ✓ $E=\int\dfrac{\mathcal E(t)^2}{R}dt$ (CR 2004 Q3, 2013 Q3, 2021 Q3, 2010 Q3).
28. ✗ $P\propto\mathcal E$ → ✓ $P=\mathcal E^2/R$: doubling the emf quadruples the power (CR 2025 Q2).
29. ✗ Inductor energy $LI$ or $\tfrac12LI$ → ✓ $\tfrac12LI^2$ (J).
30. **LC timing.** ✗ $I$ max when $q$ is max → ✓ $I$ max when $q=0$; quarter period apart. $\omega=1/\sqrt{LC}$ is angular frequency, $T=2\pi\sqrt{LC}$.
31. **Units.** ✗ mH or µF left unconverted; "milli" = $10^6$ → ✓ $10^{-3}$ H, $10^{-6}$ F (CR 2011 Q2).
32. **Out of scope.** ✗ spending time on mutual inductance or deriving $c$ → ✓ neither is assessed (CED 13.2 boundary; 13.4 is self-inductance only).
