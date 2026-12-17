# Unit 13 formula sheet

"Sheet?" = printed on the official reference sheet (`00_course_framework/equation_sheet_notes.md`). Anything marked **no**: memorize or re-derive (see `derivations.md`).

| Formula | Sheet? | Use when | Don't use when |
|---|---|---|---|
| $\Phi_B=\displaystyle\int\vec B\cdot d\vec A$ | yes | any flux; non-uniform $B$ (e.g. near a wire, $dA=a\,dr$) | — |
| $\Phi_B=BA\cos\theta$ | no (special case) | uniform $B$, flat loop; $\theta$ from the **normal**; $A$ = area actually in the field | $B$ varies over the loop |
| $\mathcal E=\displaystyle\oint\vec E\cdot d\vec\ell=-\dfrac{d\Phi_B}{dt}$ | yes | any induced emf; minus sign = Lenz (direction) | constant flux (emf is 0, however big $\Phi$ is) |
| $\lvert\mathcal E\rvert=N\left\lvert\dfrac{d\Phi_B}{dt}\right\rvert$ | yes | coil of $N$ turns; $\Phi_B$ through **one** turn | — (don't put $N$ in twice) |
| $\mathcal E=B\ell v$ | no | straight rod $\perp\vec B$ and $\perp\vec v$ | rod at an angle (use the perpendicular parts) or non-uniform $B$ |
| $I=\mathcal E/R$, $F=I\ell B=\dfrac{B^2\ell^2v}{R}$ | no | braking force on a rod/loop edge in the field | segments outside the field (no force) |
| $v_T=\dfrac{F_{\text{applied}}R}{B^2\ell^2}$; $v=v_T(1-e^{-t/\tau_m})$, $\tau_m=\dfrac{mR}{B^2\ell^2}$ | no | pushed or falling rod on rails | rod coasting: $v=v_0e^{-t/\tau_m}$ |
| $\mathcal E=NBA\omega\sin\omega t$ | no | coil rotating in uniform $B$ | — ($\mathcal E=0$ where $\Phi$ is max) |
| $\vec F_B=\displaystyle\int I\,(d\vec\ell\times\vec B)$ | yes | force on the induced current | — |
| $L_{\text{sol}}=\dfrac{\mu_{\text{core}}N^2A}{\ell}$ | yes | long solenoid | short coils, toroids (use $L=N\Phi/I$) |
| $L=\dfrac{N\Phi_B}{I}$ | no | inductance of any geometry from its flux | — |
| $\mathcal E=-L\dfrac{dI}{dt}$ | yes | voltage across an inductor | steady current ($\Delta V_L=0$, it is a wire) |
| $U_L=\tfrac12LI^2$ | yes | energy stored; energy delivered to $R$ in decay | — |
| $u_B=\dfrac{B^2}{2\mu_0}$ | no | energy density in a field | — |
| $\mathcal E=IR+L\dfrac{dI}{dt}$ | no (CED derived) | series LR loop rule | — |
| $\tau=\dfrac{L}{R_{\text{eq}}}$ | yes | LR time constant; $R_{\text{eq}}$ = resistance in the inductor's loop | RC ($\tau=RC$) |
| $I=\dfrac{\mathcal E}{R}(1-e^{-t/\tau})$; $I=I_0e^{-t/\tau}$ | no | growth from 0; decay with battery removed | circuits where the inductor sees different $R$ before/after (recompute $\tau$) |
| $\dfrac{d^2q}{dt^2}=-\dfrac{q}{LC}$, $\omega=\dfrac{1}{\sqrt{LC}}$ | $\omega$ yes | ideal LC | any resistance present |
| $T=2\pi\sqrt{LC}$ | no ($T=2\pi/\omega$ is) | LC period | — |
| $\tfrac12LI^2+\dfrac{q^2}{2C}=\dfrac{Q_0^2}{2C}$; $I_{\max}=\dfrac{Q_0}{\sqrt{LC}}$ | no | max current in LC | — |

Constants (on sheet): $\mu_0=4\pi\times10^{-7}$ T·m/A. Units: Wb = T·m²; H = V·s/A; $L/R$ in s; $\sqrt{LC}$ in s.
Time-constant facts: at $t=\tau$, growth is 63% of final, decay is 37% of initial; after $\approx5\tau$, steady state.
Out of scope: mutual inductance; deriving $c=1/\sqrt{\varepsilon_0\mu_0}$ (know the statement only).
