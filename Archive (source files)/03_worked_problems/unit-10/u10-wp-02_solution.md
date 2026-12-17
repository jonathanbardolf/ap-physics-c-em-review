# u10-wp-02 — Solution

**Setup.** Battery connected, so $\Delta V=12.0$ V is fixed. $A=(0.120\ \text{m})^2=1.44\times10^{-2}\ \text{m}^2$, $d=1.50\times10^{-3}$ m. Between large close plates the field is uniform: $E=\sigma/\varepsilon_0=\Delta V/d$.

## (a)
$$C=\frac{\varepsilon_0A}{d}=\frac{(8.85\times10^{-12})(1.44\times10^{-2})}{1.50\times10^{-3}}=\boxed{8.50\times10^{-11}\ \text{F}=85.0\ \text{pF}}$$
$$Q=C\Delta V=(8.50\times10^{-11})(12.0)=\boxed{1.02\times10^{-9}\ \text{C}},\qquad \sigma=\frac QA=\boxed{7.08\times10^{-8}\ \text{C/m}^2}$$

## (b)
$$E=\frac{\Delta V}{d}=\frac{12.0}{1.50\times10^{-3}}=\boxed{8.00\times10^{3}\ \text{V/m}}\quad(\text{check: }\sigma/\varepsilon_0=8.00\times10^3\ \text{V/m ✓})$$
$$u=\tfrac12\varepsilon_0E^2=\tfrac12(8.85\times10^{-12})(8.00\times10^3)^2=\boxed{2.83\times10^{-4}\ \text{J/m}^3}$$
The field fills the volume $Ad=2.16\times10^{-5}\ \text{m}^3$ uniformly:
$$U=u\,Ad=(2.83\times10^{-4})(2.16\times10^{-5})=\boxed{6.12\times10^{-9}\ \text{J}}$$
Check: $\tfrac12Q\Delta V=\tfrac12(1.02\times10^{-9})(12.0)=6.12\times10^{-9}$ J ✓. (Algebraically, $\tfrac12\varepsilon_0E^2\cdot Ad=\tfrac12\frac{\varepsilon_0A}{d}(Ed)^2=\tfrac12C\Delta V^2$.)

## (c)
The force on the negative electron is opposite $\vec E$; $\vec E$ points from $+$ to $-$ plate, so the electron is pushed **toward the positive (top) plate**. The force is constant, so the motion is projectile-like: constant $v_0$ along the plates, constant acceleration across them.
$$a=\frac{eE}{m_e}=\frac{(1.60\times10^{-19})(8.00\times10^3)}{9.11\times10^{-31}}=1.41\times10^{15}\ \text{m/s}^2$$
It must move $d/2=7.5\times10^{-4}$ m sideways: $\tfrac12at^2=d/2\Rightarrow t=\sqrt{d/a}=\sqrt{\dfrac{1.50\times10^{-3}}{1.41\times10^{15}}}=1.03\times10^{-9}$ s.
$$x=v_0t=(2.0\times10^7)(1.03\times10^{-9})=\boxed{2.1\times10^{-2}\ \text{m}\approx2.1\ \text{cm from the entrance edge, on the positive plate}}$$
Since $2.1\ \text{cm}<12.0$ cm, it does strike the plate.

**Units check.** $\varepsilon_0A/d$: $\text{C}^2/(\text{N·m}^2)\cdot\text{m}=\text{C}^2/(\text{N·m})=\text{C/V}=$ F ✓; $\varepsilon_0E^2$: $\text{C}^2/(\text{N·m}^2)\cdot\text{N}^2/\text{C}^2=\text{N/m}^2=\text{J/m}^3$ ✓.
**Limiting case.** If $\Delta V\to0$, $a\to0$ and $x\to\infty$: the electron passes straight through. ✓ Doubling $d$ at fixed $\Delta V$ halves $E$ and $a$ and doubles the needed sideways distance, so $t$ and $x$ grow by 2. ✓

> **Points a reader would look for**
> - $C=\varepsilon_0A/d$ with $A$ in m$^2$ and $d$ in m.
> - $E=\Delta V/d$ (or $\sigma/\varepsilon_0$, not $\sigma/2\varepsilon_0$).
> - $u=\tfrac12\varepsilon_0E^2$ times the volume between the plates agrees with $\tfrac12Q\Delta V$.
> - Electron force opposite $\vec E$; constant acceleration across, constant velocity along; uses $d/2$, not $d$.
