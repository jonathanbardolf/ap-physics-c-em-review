# Unit 10: Derivations

Recipe for every capacitor: **assume $\pm Q$ → Gauss's law for $E$ in the gap → $\Delta V=\int_{\text{inner}}^{\text{outer}}E\,dr$ (magnitude) → $C=Q/\Delta V$.** Readers reward starting from $C=Q/\Delta V$ and Gauss's law, not a memorized result (CR 2025 Q1). Checked with SymPy. Series/parallel **combinations** of capacitors are CED Topic 11.8 (see Unit 11), not derived here.

![Three capacitor geometries with their Gaussian surfaces: pillbox with one cap inside the positive plate; Gaussian sphere of radius r between concentric spheres a and b; Gaussian cylinder of radius r between coaxial cylinders a and b](figures/u10-deriv-capacitor_geometries.svg)

## u10-deriv-parallel-plate — parallel-plate capacitor
1. Charge sits on the inner faces, $\sigma=Q/A$. Pillbox: flux only through the gap cap, $EA_{\text{cap}}=\sigma A_{\text{cap}}/\varepsilon_0$, so $E=\sigma/\varepsilon_0=Q/(\varepsilon_0A)$. (Or superpose two sheets: $\sigma/2\varepsilon_0+\sigma/2\varepsilon_0$ between, $0$ outside.)
2. $E$ uniform: $\Delta V=Ed=Qd/(\varepsilon_0A)$.
3. $$\boxed{C=\dfrac{\varepsilon_0A}{d}}$$
- Units: $\mathrm{C^2/(N\,m^2)}\cdot\mathrm{m^2/m}=\mathrm{C^2/(N\,m)}=\mathrm{C/V}=\mathrm F$. ✓
- Limit: $d\to0$ gives $C\to\infty$ (no voltage needed to hold charge); $C\propto A$ like adding capacitors in parallel. ✓

## u10-deriv-spherical-cap — concentric spherical capacitor
Inner sphere radius $a$ ($+Q$), outer shell radius $b$ ($-Q$).
1. Gaussian sphere, $a<r<b$ (spherical symmetry: $E$ radial, constant on the sphere): $E\,4\pi r^2=Q/\varepsilon_0\Rightarrow E=\dfrac{Q}{4\pi\varepsilon_0r^2}$.
2. $\Delta V=V_a-V_b=\displaystyle\int_a^b\frac{Q\,dr}{4\pi\varepsilon_0r^2}=\frac{Q}{4\pi\varepsilon_0}\left(\frac1a-\frac1b\right)=\frac{Q}{4\pi\varepsilon_0}\frac{b-a}{ab}>0$.
3. $$\boxed{C=4\pi\varepsilon_0\dfrac{ab}{b-a}}$$
- Units: $\varepsilon_0\times$ length → F. ✓
- Limit $b\to\infty$: $C\to4\pi\varepsilon_0a$ (isolated sphere, $V=kQ/a$). ✓
- Limit thin gap $b=a+d$, $d\ll a$: $C\approx4\pi\varepsilon_0a^2/d=\varepsilon_0A/d$ with $A=4\pi a^2$ (parallel plate). ✓

## u10-deriv-cylindrical-cap — coaxial cylindrical capacitor
Inner conductor radius $a$ ($+Q$), outer shell radius $b$ ($-Q$), length $L\gg b$, $\lambda=Q/L$.
1. Gaussian cylinder radius $r$, length $L$, $a<r<b$; flux only through the curved side (no end-cap flux): $E\,2\pi rL=Q/\varepsilon_0\Rightarrow E=\dfrac{Q}{2\pi\varepsilon_0Lr}$.
2. $\Delta V=V_a-V_b=\displaystyle\int_a^b\frac{Q\,dr}{2\pi\varepsilon_0Lr}=\frac{Q}{2\pi\varepsilon_0L}\ln\frac ba$. Since $b>a$, $\ln(b/a)>0$. ✓
3. $$\boxed{C=\dfrac{2\pi\varepsilon_0L}{\ln(b/a)}}\qquad\text{with dielectric filling the gap: }C=\dfrac{2\pi\kappa\varepsilon_0L}{\ln(b/a)}$$
- Units: $\varepsilon_0\times$ length → F. ✓
- Limit thin gap $b=a+d$: $\ln(1+d/a)\approx d/a$, so $C\approx\varepsilon_0(2\pi aL)/d=\varepsilon_0A/d$. ✓
- Sign check: writing $\ln(a/b)$ gives $C<0$, impossible → you integrated in the wrong direction.
- Dielectric fills the gap (2025 Q1B): $E\to E/\kappa$ everywhere in the gap, so $\Delta V\to\Delta V/\kappa$ and $C=\kappa C_0$. Do **not** plug $A=2\pi rL$, $d=b-a$ into $\kappa\varepsilon_0A/d$.

![E versus r for a charged coaxial capacitor: zero inside the inner conductor, Q/(2 pi eps0 L r) between a and b, zero outside, with jumps at both surfaces](figures/u10-deriv-coax_E-vs-r.svg)

## u10-deriv-energy — energy stored, $U=\tfrac12Q\Delta V$, $u=\tfrac12\varepsilon_0E^2$
1. Move $dq$ from the $-$ plate to the $+$ plate when the capacitor already holds $q$: $dW=\Delta V(q)\,dq=(q/C)\,dq$.
2. $U=\displaystyle\int_0^Q\frac qC\,dq=\frac{Q^2}{2C}$. With $Q=C\Delta V$:
$$\boxed{U_C=\tfrac12Q\Delta V=\tfrac12C\Delta V^2=\dfrac{Q^2}{2C}}$$
   Factor $\tfrac12$: the average voltage during charging is half the final one.
3. Energy density (parallel plate): $U=\tfrac12\dfrac{\varepsilon_0A}{d}(Ed)^2=\tfrac12\varepsilon_0E^2(Ad)$, volume $Ad$:
$$\boxed{u_E=\tfrac12\varepsilon_0E^2}$$
- Units: $\mathrm{C^2/(N\,m^2)}\cdot\mathrm{N^2/C^2}=\mathrm{N/m^2}=\mathrm{J/m^3}$. ✓
- Check: $\int\tfrac12\varepsilon_0E^2\,dV$ over the gap of the spherical ($dV=4\pi r^2dr$) and cylindrical ($dV=2\pi rL\,dr$) capacitors gives exactly $Q^2/2C$ (SymPy). ✓

## u10-deriv-dielectric-partial — slab in series, slab in parallel, metal slab
*Beyond-CED extension:* CED 10.4 treats dielectrics qualitatively (a full fill multiplies $C$ by $\kappa$); quantitative partial fills are enrichment and use series/parallel ideas from 11.8.
Plates area $A$, gap $d$, free charge $\pm Q$ ($\sigma=Q/A$). In a dielectric $E=\sigma/(\kappa\varepsilon_0)$.

![Partial fills: (a) slab of thickness t over the full area acts in series; (b) slab filling the full gap over area A1 acts in parallel with air over A2; (c) uncharged metal slab of thickness t with induced charges on its faces](figures/u10-deriv-dielectric_fills.svg)

**(a) Slab, thickness $t$, covering the full area (series).**
1. Air region: $E_0=\sigma/\varepsilon_0$ over $d-t$; slab: $\sigma/(\kappa\varepsilon_0)$ over $t$.
2. $\Delta V=\dfrac{\sigma}{\varepsilon_0}\left(d-t+\dfrac t\kappa\right)$ (same as $\frac{\varepsilon_0A}{d-t}$ in series with $\frac{\kappa\varepsilon_0A}{t}$). Position of the slab in the gap doesn't matter.
3. $$\boxed{C=\dfrac{\varepsilon_0A}{d-t+t/\kappa}}$$
- Limits: $t=d\Rightarrow\kappa\varepsilon_0A/d$; $t=0$ or $\kappa=1\Rightarrow\varepsilon_0A/d$. ✓

**(b) Slab filling the full gap over area $A_1$, air over $A_2=A-A_1$ (parallel).** Both parts share the same $\Delta V$ (same two plates), so $E=\Delta V/d$ is the **same** in both parts; only $\sigma$ differs.
$$\boxed{C=\dfrac{\varepsilon_0(\kappa A_1+A_2)}{d}}\qquad(A_1=A/2:\ C=\tfrac{(\kappa+1)}2\dfrac{\varepsilon_0A}{d})$$
- Limit: $A_1=A\Rightarrow\kappa\varepsilon_0A/d$. ✓

**(c) Uncharged metal slab, thickness $t$, full area.** $E=0$ inside the metal (induced $\mp Q$ on its faces); field $\sigma/\varepsilon_0$ only in the remaining gap $d-t$, wherever the slab sits.
$$\boxed{C=\dfrac{\varepsilon_0A}{d-t}}$$
- Limit: equals (a) with $\kappa\to\infty$. ✓ $t\to d$: $C\to\infty$ (short). ✓

## u10-deriv-concentric-shells — induced charges on conducting shells
Point charge $q$ at centre; conducting shell $a<r<b$ with net charge $Q_s$.
1. Gaussian sphere inside the metal: $E=0\Rightarrow q_{\text{enc}}=0\Rightarrow Q_{\text{inner}}=-q$.
2. Charge conservation: $Q_{\text{outer}}=Q_s-Q_{\text{inner}}=Q_s+q$.
3. Fields: $r<a$: $kq/r^2$; $a<r<b$: $0$; $r>b$: $k(q+Q_s)/r^2$.
$$\boxed{Q_{\text{inner}}=-q,\qquad Q_{\text{outer}}=Q_s+q}$$
4. **Grounded** shell: grounding sets $V(b)=0$. Let the shell's *new* net charge be $Q_s'$; then $V(b)=k(q+Q_s')/b=0\Rightarrow Q_s'=-q$ (charge flows up from ground; the original $Q_s$ no longer matters). So $Q_{\text{outer}}=Q_s'+q=0$ and $Q_{\text{inner}}=-q$ is unchanged.
- Limit: $q=0$ gives no inner charge and $Q_s$ all on the outer surface (excess charge on the outside). ✓
- Units: all terms are charges. ✓

## u10-deriv-spheres-wire — two spheres connected by a wire
Spheres radii $R_1$, $R_2$, far apart (each acts like an isolated sphere), joined by a thin wire, total charge $Q$.
1. Equal potential: $\dfrac{kq_1}{R_1}=\dfrac{kq_2}{R_2}$. Conservation: $q_1+q_2=Q$.
2. $$\boxed{q_1=\dfrac{R_1Q}{R_1+R_2},\quad q_2=\dfrac{R_2Q}{R_1+R_2},\quad\dfrac{\sigma_1}{\sigma_2}=\dfrac{R_2}{R_1}}$$
3. Common potential $V=kQ/(R_1+R_2)$; surface field $E=\sigma/\varepsilon_0$ is larger on the smaller sphere.
- Limit: $R_1=R_2\Rightarrow q_1=q_2=Q/2$. ✓ $R_2\to\infty$ (Earth/ground) $\Rightarrow q_1\to0$. ✓

**Same idea for two capacitors joined plate-to-plate (CR 2023 Q3):** charged $C$ (charge $Q_0$) connected to uncharged $2C$ (like-polarity plates joined: positive to positive, negative to negative): equal $\Delta V$ plus conservation gives $Q_0/3$ and $2Q_0/3$; stored energy falls to $U_i/3$ (the rest is dissipated in the wires/resistors).
