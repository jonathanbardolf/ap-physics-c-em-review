# u10-wp-07 — Solution

## (a)
**Gaussian surface:** a coaxial cylinder of radius $r$ ($a<r<b$) and length $\ell$. By symmetry $\vec E$ is radial and has the same magnitude on the curved side; the end caps carry no flux ($\vec E\perp d\vec A$ there).
$$\oint\vec E\cdot d\vec A=\frac{q_{\text{enc}}}{\varepsilon_0}\ \Rightarrow\ E(2\pi r\ell)=\frac{\lambda\ell}{\varepsilon_0}\ \Rightarrow\ \boxed{E=\frac{\lambda}{2\pi\varepsilon_0r}}$$
$$\Delta V=\left|-\int_a^b\vec E\cdot d\vec r\right|=\int_a^b\frac{\lambda}{2\pi\varepsilon_0r}\,dr=\boxed{\frac{\lambda}{2\pi\varepsilon_0}\ln\frac ba}$$
$$\frac{C_0}{\ell}=\frac{\lambda}{\Delta V}=\boxed{\frac{2\pi\varepsilon_0}{\ln(b/a)}}$$

## (b)
Filling the whole gap multiplies $C$ by $\kappa$ (for fixed $\lambda$ the field and $\Delta V$ fall by $\kappa$):
$$\frac C\ell=\frac{2\pi\kappa\varepsilon_0}{\ln(b/a)}=\frac{2\pi(2.25)(8.85\times10^{-12})}{\ln(1.47/0.45)}=\frac{1.25\times10^{-10}}{1.184}=\boxed{1.06\times10^{-10}\ \text{F/m}\approx106\ \text{pF/m}}$$
(Real RG-58 coax is about 100 pF/m.)
The classmate's formula gives $\dfrac{2.25(8.85\times10^{-12})(2\pi)(4.5\times10^{-4})}{1.02\times10^{-3}}=\boxed{5.5\times10^{-11}\ \text{F/m}}$, about half the true value. $C=\kappa\varepsilon_0A/d$ assumes a **uniform** field between flat plates of equal area. Here $E\propto1/r$ and the surfaces have different areas, so the field must be found with Gauss's law and integrated. (This was the most common error on the 2025 exam's cylindrical-capacitor question.)

## (c)
With the dielectric, $E=\dfrac{\lambda}{2\pi\kappa\varepsilon_0r}$ and $u=\tfrac12\kappa\varepsilon_0E^2$. Shell volume $dV=2\pi r\ell\,dr$:
$$U(a\to s)=\int_a^s\frac12\kappa\varepsilon_0\frac{\lambda^2}{4\pi^2\kappa^2\varepsilon_0^2r^2}\,2\pi r\ell\,dr=\frac{\lambda^2\ell}{4\pi\kappa\varepsilon_0}\ln\frac sa$$
$$\frac{U(a\to\sqrt{ab})}{U(a\to b)}=\frac{\ln(\sqrt{ab}/a)}{\ln(b/a)}=\frac{\tfrac12\ln(b/a)}{\ln(b/a)}=\boxed{\tfrac12}$$
Check: $U(a\to b)=\dfrac{\lambda^2\ell}{4\pi\kappa\varepsilon_0}\ln\dfrac ba=\dfrac{(\lambda\ell)^2}{2C}$ ✓. Here $\sqrt{ab}=0.81$ mm: half the energy sits in the inner third of the gap, where the field is strongest.

## (d)
(i) The field is largest at $r=a$: $E_{\max}=\dfrac{\lambda}{2\pi\kappa\varepsilon_0a}$, so $\lambda_{\max}=2\pi\kappa\varepsilon_0aE_{\max}$ and
$$\Delta V_{\max}=\frac{\lambda_{\max}}{2\pi\kappa\varepsilon_0}\ln\frac ba=E_{\max}\,a\ln\frac ba=(2.0\times10^7)(4.5\times10^{-4})(1.184)=\boxed{1.1\times10^{4}\ \text{V}}$$
(ii) Maximize $f(a)=a\ln(b/a)$: $f'(a)=\ln(b/a)-1=0$ ⇒ $\boxed{a=b/e}$ ($f''=-1/a<0$, a maximum). Then $\Delta V_{\max}=E_{\max}\dfrac be=\dfrac{(2.0\times10^7)(1.47\times10^{-3})}{2.718}=\boxed{1.08\times10^{4}\ \text{V}}$, only 1.5% above (i): $a=0.45$ mm is close to $b/e=0.54$ mm. (A thinner core concentrates the field; a thicker core leaves too little gap.)

## (e) Extension
Gauss's law still gives the field of the free charge, reduced by $\kappa$ where the dielectric is: $E=\dfrac{\lambda}{2\pi\kappa\varepsilon_0r}$ for $a<r<c$, $E=\dfrac{\lambda}{2\pi\varepsilon_0r}$ for $c<r<b$. Integrate across both:
$$\Delta V=\frac{\lambda}{2\pi\varepsilon_0}\left[\frac1\kappa\ln\frac ca+\ln\frac bc\right]\ \Rightarrow\ \boxed{\frac C\ell=\frac{2\pi\varepsilon_0}{\dfrac1\kappa\ln\dfrac ca+\ln\dfrac bc}}$$
$$\frac C\ell=\frac{2\pi(8.85\times10^{-12})}{0.798/2.25+0.385}=\frac{5.56\times10^{-11}}{0.740}=\boxed{7.5\times10^{-11}\ \text{F/m}}$$
It lies between the air value ($47$ pF/m) and the full-fill value ($106$ pF/m), as it must. The field jumps up by a factor $\kappa$ crossing $r=c$ outward.

**Units check.** $\varepsilon_0$ in F/m, logs dimensionless ⇒ F/m ✓. $E_{\max}a$: (V/m)(m) = V ✓.
**Limiting cases.** $b=a+d$ with $d\ll a$: $\ln(b/a)\approx d/a$, so $C/\ell\to\kappa\varepsilon_0(2\pi a)/d$, the parallel-plate result. So the classmate's formula is right only for a thin gap. ✓ In (e), $c\to b$ gives the full-fill answer and $c\to a$ gives the air answer ✓.

> **Points a reader would look for**
> - Gaussian cylinder: lateral area $2\pi r\ell$, caps no flux, $q_{\text{enc}}=\lambda\ell$ at the inner conductor.
> - $\Delta V$ from $\int E\,dr$ with $r$ kept as the variable and limits $a\to b$; positive $\ln(b/a)$.
> - $C=Q/\Delta V$, then $\times\kappa$; parallel-plate formula rejected with a reason.
> - Energy by integrating $u$ over cylindrical shells.
> - Breakdown at $r=a$ (largest field); optimization by differentiating.
