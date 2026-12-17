# Answer key: u13-wp-05 (Closing and opening an RL circuit)

**(a)** At $t=0^+$, $I_L=0$, so $R_1$ and $R_2$ act in series.
(i) $I_{R_1}=24/18=\boxed{\mathbf{1.3\ A}}$. (ii) $\Delta V_L=\Delta V_{R_2}=(1.333)(12)=\boxed{\mathbf{16\ V}}$. (iii) $dI_L/dt=16/0.90=\boxed{\mathbf{18\ A/s}}$.

**(b)** The inductor is a wire and shorts $R_2$: $\boxed{\mathbf{I_{R_1}=4.0\ A,\ \ I_{R_2}=0,\ \ I_L=4.0\ A}}$.

**(c)(i)** Node voltage $V$ across the parallel pair: $V=L\,dI_L/dt$, $V=24-6(I_L+V/12)$, so $V=16-4I_L$ and
$$\boxed{\mathbf{0.90\,\frac{dI_L}{dt}=16-4I_L}}$$

**(c)(ii)** $\boxed{\mathbf{I_L=4.0\,(1-e^{-t/\tau})\ A,\ \ \tau=L/(R_1\|R_2)=0.225\ s}}$. $I_L=2.0$ A at $t=\tau\ln2=\boxed{\mathbf{0.16\ s}}$.

**(d)(i)** $I_L=4.0$ A is forced through $R_2$: $\Delta V_{R_2}=4.0\times12=\boxed{\mathbf{48\ V}}$, twice the battery emf. Current in $R_2$ reverses relative to before.

**(d)(ii)** $\tau'=L/R_2=\boxed{\mathbf{0.075\ s}}$. $Q=\tfrac12LI^2=\tfrac12(0.90)(4.0)^2=\boxed{\mathbf{7.2\ J}}$.

**(d)(iii)** Rise from 0 with initial slope 17.8 A/s toward 4.0 A, continuous (no jump) at the opening, then a faster decay to 0 with $\tau'=0.075$ s.

![Inductor current: exponential rise to 4.0 A with tau = 0.225 s, then continuous fast decay with tau = 0.075 s after the switch reopens](../figures/u13-wp-05_key_diii.svg)
