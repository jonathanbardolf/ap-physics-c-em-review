# u11-wp-05 — Answer key

$\tau=RC=(20\ \text{k}\Omega)(50\ \mu\text{F})=1.0$ s

**(a)** $t=0$: capacitor acts like a wire: $\boxed{I_0=\mathcal E/R=0.45\ \text{mA}}$. $t\to\infty$: $\boxed{Q=C\mathcal E=450\ \mu\text{C}}$.

**(b)** Loop: $\mathcal E-IR-q/C=0$, $I=dq/dt$ → $\boxed{\mathcal E-R\,\dfrac{dq}{dt}-\dfrac qC=0}$. Separate variables: $\int_0^q\frac{dq'}{C\mathcal E-q'}=\int_0^t\frac{dt'}{RC}$ → $\boxed{q(t)=C\mathcal E\,(1-e^{-t/RC})}$.

**(c)** $\mathcal E(1-e^{-t/\tau})=6.0$ → $e^{-t/\tau}=1/3$ → $\boxed{t=\tau\ln3=1.1\ \text{s}}$.

**(d)** (i) $W_{bat}=Q\mathcal E=C\mathcal E^2=\boxed{4.05\times10^{-3}\ \text{J}}$; (ii) $U=\tfrac12C\mathcal E^2=\boxed{2.03\times10^{-3}\ \text{J}}$; (iii) $W-U=\boxed{2.03\times10^{-3}\ \text{J}}$ (= $\int I^2R\,dt$).

**(e)** $\tau'=(40\ \text{k}\Omega)(50\ \mu\text{F})=2.0$ s; $U=U_0e^{-2t/\tau'}=0.1U_0$ → $\boxed{t=\tfrac{\tau'}{2}\ln10=2.3\ \text{s}}$.
