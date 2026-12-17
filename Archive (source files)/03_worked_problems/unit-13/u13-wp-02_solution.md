# u13-wp-02 — Solution

**Setup.** For a long solenoid $B=\mu_0nI=\mu_0NI/\ell$ inside, so the flux through all $N$ turns is $N\Phi_B=N(\mu_0NI/\ell)A$ and $L=N\Phi_B/I=\mu_{\text{core}}N^2A/\ell$. Area $A=\pi r^2=\pi(0.020)^2=1.257\times10^{-3}$ m².

## (a)
$$L=\frac{\mu_0N^2A}{\ell}=\frac{(4\pi\times10^{-7})(800)^2(1.257\times10^{-3})}{0.40}\ \Rightarrow\ \boxed{L=2.5\times10^{-3}\ \text{H}=2.5\ \text{mH}}$$

## (b)
**(i)** $U_L=\tfrac12LI^2=\tfrac12(2.53\times10^{-3})(3.0)^2\ \Rightarrow\ \boxed{U_L=1.1\times10^{-2}\ \text{J}}$

Check with the field energy: $B=\mu_0NI/\ell=7.54\times10^{-3}$ T, $u=B^2/2\mu_0$, times volume $A\ell$, gives $0.0114$ J ✓.

**(ii)** $$|\mathcal E|=L\left|\frac{dI}{dt}\right|=(2.53\times10^{-3})\frac{3.0}{5.0\times10^{-3}}\ \Rightarrow\ \boxed{|\mathcal E|=1.5\ \text{V}}$$
$\boxed{\text{Same direction as the current.}}$ The current is decreasing, so the flux through the solenoid's own turns is decreasing. The induced emf opposes that change, so it tries to keep the current going: it acts in the direction of the current.

## (c)
**(i)** No resistance, so energy is conserved. All of the inductor's energy is in the capacitor when the capacitor's charge is largest (and the current is zero):
$$\tfrac12LI_0^2=\tfrac12C\,\Delta V_{\max}^2\ \Rightarrow\ \Delta V_{\max}=I_0\sqrt{\frac LC}=3.0\sqrt{\frac{2.53\times10^{-3}}{50\times10^{-6}}}\ \Rightarrow\ \boxed{\Delta V_{\max}=21\ \text{V}}$$
**(ii)** The circuit oscillates with $\omega=1/\sqrt{LC}=2.81\times10^3$ rad/s. The current starts at its maximum, so the charge is largest a quarter period later:
$$t=\frac T4=\frac{\pi}{2\omega}=\frac{\pi}{2}\sqrt{LC}\ \Rightarrow\ \boxed{t=5.6\times10^{-4}\ \text{s}=0.56\ \text{ms}}$$

## (d)
$L\propto\mu_{\text{core}}$: $\boxed{L=400(2.53\times10^{-3})=1.0\ \text{H}}$

**Units check.** $\dfrac{\text{T·m/A}\cdot\text{m}^2}{\text{m}}=\dfrac{\text{Wb}}{\text{A}}=\text{H}$ ✓; $\text{A}\sqrt{\text{H/F}}=\text{A}\cdot\Omega=\text{V}$ ✓; $\sqrt{\text{H·F}}=\text{s}$ ✓.
**Limiting cases.** Larger $C$: smaller $\Delta V_{\max}$ and longer time to reach it ✓. $N\to2N$ quadruples $L$, since both $B$ and the number of turns double ✓.

> **Points a reader would look for**
> - $L=\mu_0N^2A/\ell$ with $A=\pi r^2$ (not $2\pi r$) and $N$ squared.
> - $|\mathcal E|=L\,|dI/dt|$ with ms converted to s; direction from "opposes the change in current".
> - Energy conservation $\tfrac12LI^2=\tfrac12C\Delta V^2$, not $Q=C\mathcal E$ from some battery.
> - Quarter period from $\omega=1/\sqrt{LC}$, and $T=2\pi/\omega$ (not $1/\omega$).
