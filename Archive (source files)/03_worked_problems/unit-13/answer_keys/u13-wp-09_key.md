# Answer key: u13-wp-09 (Loop crossing two field regions), TBR, 12 points

**Part A** Flux (into page +), loop spans $x_f-s$ to $x_f$. Piecewise: $0$ for $x_f<0$; $Bs\,x_f$ for $0$ to $s$; $+Bs^2$ for $s$ to $2s$; $Bs(5s-2x_f)$ for $2s$ to $3s$ (crossing zero at $2.5s$); $-Bs(4s-x_f)$ for $3s$ to $4s$; $0$ beyond $4s$.

![Flux vs x_f: ramps up to +Bs^2 at s, flat to 2s, falls linearly through zero at 2.5s to -Bs^2 at 3s, rises back to 0 at 4s](../figures/u13-wp-09_key_a.svg)

**Part B**
- $x_f=s/2$: into-page flux increasing, so induced field out of page: $\boxed{\mathbf{counterclockwise}}$.
- $x_f=3s/2$: flux constant: $\boxed{\mathbf{no\ current}}$.
- $x_f=5s/2$: into-page flux decreasing (heading negative), so induced field into page: $\boxed{\mathbf{clockwise}}$.

**Part C** $|\mathcal E|=|d\Phi_B/dt|$. Here $\Phi=Bs(5s-2x_f)$, $dx_f/dt=v$, so $|\mathcal E|=2Bsv$ (the two edges' motional emfs add), $I=\mathcal E/R=\boxed{\mathbf{\dfrac{2Bsv}{R}}}$.

**Part D** Magnetic force on each edge in a field: $BIs$, opposing motion. $0<x_f<s$: one edge, $I=Bsv/R$, $F=B^2s^2v/R$. $s$ to $2s$: $0$. $2s$ to $3s$: $I=2Bsv/R$, two edges, $F=4B^2s^2v/R$. $3s$ to $4s$: one edge, $F=B^2s^2v/R$. Zero elsewhere.

![Force vs x_f: B^2s^2v/R from 0 to s, zero from s to 2s, 4B^2s^2v/R from 2s to 3s, B^2s^2v/R from 3s to 4s, zero elsewhere](../figures/u13-wp-09_key_d.svg)

**Part E** $\boxed{\mathbf{\text{Consistent}}}$. $F=\dfrac{(d\Phi/dx_f)^2\,v}{R}$, so force depends on the slope magnitude of the flux graph: slopes $Bs,\ 0,\ 2Bs,\ Bs$ give force ratios $1:0:4:1$, matching Part D.

| Part | Points | Scoring |
|---|---|---|
| A | 3 | 1 correct linear rise 0 to $+Bs^2$; 1 flat segment $s$ to $2s$ and sign change through zero at $2.5s$ to $-Bs^2$ at $3s$ (steeper slope); 1 return to 0 at $4s$, zero outside, continuous |
| B | 3 | 1 each position (correct direction), with flux-change justification |
| C | 2 | 1 uses $\mathcal E=|d\Phi/dt|$ or $BLv$ for both edges; 1 correct $2Bsv/R$ |
| D | 2 | 1 correct shape/values 1 : 0 : 4 : 1 ordering; 1 correct zero outside and magnitudes labeled |
| E | 2 | 1 "consistent"; 1 force related to slope of the flux graph |
| Total | 12 | |
