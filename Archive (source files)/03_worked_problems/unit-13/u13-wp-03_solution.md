# u13-wp-03 — Solution

**Setup.** The wire's field at distance $x$ is $B=\mu_0I/2\pi x$ (Ampère's law). It varies across the loop, so the flux must be found by integration over thin strips parallel to the wire, each of area $dA=a\,dx$, on which $B$ is constant. Axes: $+x$ right, $+y$ up, $+z$ out of the page.

## (a)
Right-hand rule: thumb along $+y$, fingers curl into the page on the right side. $\boxed{\vec B\ \text{into the page}\ (\otimes)}$ everywhere in the loop.

## (b)
$$\Phi_B=\int\vec B\cdot d\vec A=\int_d^{d+b}\frac{\mu_0I}{2\pi x}\,a\,dx\ \Rightarrow\ \boxed{\Phi_B=\frac{\mu_0Ia}{2\pi}\ln\frac{d+b}{d}}$$
At $d=0.050$ m: $\Phi_B=(2\times10^{-7})(20)(0.30)\ln3\ \Rightarrow\ \boxed{\Phi_B=1.3\times10^{-6}\ \text{Wb}}$ (into the page).

## (c)
**(i)** Only $d$ changes, with $dd/dt=v$. Chain rule:
$$|\mathcal E|=\left|\frac{d\Phi_B}{dt}\right|=\frac{\mu_0Ia}{2\pi}\left|\frac{1}{d+b}-\frac1d\right|v\ \Rightarrow\ \boxed{|\mathcal E|=\frac{\mu_0Iabv}{2\pi d(d+b)}}$$
**(ii)** A rod of length $a$ moving at $v$ perpendicular to a field $B$ has emf $Bav$. The near side (field $\mu_0I/2\pi d$) and the far side (field $\mu_0I/2\pi(d+b)$) both push charge toward $+y$ ($\vec v\times\vec B=\hat x\times(-\hat z)=+\hat y$), so around the loop their emfs oppose and the net is the difference:
$$|\mathcal E|=\frac{\mu_0Iav}{2\pi}\left(\frac1d-\frac{1}{d+b}\right)=\frac{\mu_0Iabv}{2\pi d(d+b)}\ \checkmark$$
On the short sides $\vec v\times\vec B$ is along $y$, perpendicular to those sides, so they contribute nothing.

**(iii)** $$|\mathcal E|=\frac{(2\times10^{-7})(20)(0.30)(0.10)(2.0)}{(0.050)(0.150)}=3.2\times10^{-5}\ \text{V},\qquad I_{\text{ind}}=\frac{|\mathcal E|}{R}\ \Rightarrow\ \boxed{I_{\text{ind}}=1.6\times10^{-3}\ \text{A, clockwise}}$$
Justification: the flux is into the page and **decreasing**, because the loop moves to where the field is weaker. The induced field opposes the decrease, so it points into the page inside the loop, which requires a clockwise current. (Consistent with (ii): the near side wins, pushing current up the near side, i.e. up the left side — clockwise.)

## (d)
**(i)** Clockwise current: up the near (left) side, down the far side. Force on the near side: $I\,a\hat y\times(-B\hat z)=-IaB\,\hat x$, toward the wire. The far side carries the opposite current in a weaker field, so its force is away from the wire but smaller. The forces on the short sides cancel. Net:
$$F=I_{\text{ind}}a\frac{\mu_0I}{2\pi}\left(\frac1d-\frac1{d+b}\right)=(1.6\times10^{-3})(0.30)(2\times10^{-7})(20)(13.3)\ \Rightarrow\ \boxed{F=2.6\times10^{-8}\ \text{N, toward the wire}}$$
This opposes the motion, as Lenz's law requires.

**(ii)** $P_{\text{ext}}=Fv=(2.56\times10^{-8})(2.0)=5.1\times10^{-8}$ W, and $I_{\text{ind}}^2R=(1.6\times10^{-3})^2(0.020)=5.1\times10^{-8}$ W ✓. In symbols, $F=I_{\text{ind}}\mathcal E/v$, so $Fv=I_{\text{ind}}\mathcal E=I_{\text{ind}}^2R$.

**Units check.** $\dfrac{\text{T·m/A}\cdot\text{A}\cdot\text{m}^2\cdot\text{m/s}}{\text{m}^2}=\text{T·m}^2/\text{s}=\text{V}$ ✓.
**Limiting cases.** $b\ll d$: $|\mathcal E|\to\dfrac{\mu_0Iab\,v}{2\pi d^2}=A\,v\left|\dfrac{dB}{dx}\right|$, the result for a small loop ✓. $d\to\infty$: emf $\to0$ because the field becomes uniform across the loop ✓.

> **Points a reader would look for**
> - Flux by integration with $dA=a\,dx$ and $B(x)$ inside the integral, not $B\times$ area (CR 2004 Q3, 2010 Q3, 2022 Set 1 Q3).
> - Emf from the **time** derivative of the flux, using $dd/dt=v$ (CR 2010 Q3: integrating over time instead of area, or the reverse).
> - Lenz justification naming the flux direction and that it **decreases** (CR 2022 Set 1 Q3: field vs flux).
> - Net force as the difference of the two long-side forces, directed toward the wire.
