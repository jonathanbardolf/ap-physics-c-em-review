# Answer key: u13-wp-06 (Rod sliding down inclined rails in a vertical field)

**(a)** Flux through the circuit is $B\times$(horizontal projection of the loop area); sliding a distance $dx$ along the slope changes that projection by $L\cos\theta\,dx$. So $\mathcal E=d\Phi/dt=\boxed{\mathbf{BLv\cos\theta}}$. (Equivalently, only the component of $\vec v$ perpendicular to $\vec B$, $v\cos\theta$, counts.)

**(b)** Velocity is $(\cos\theta,-\sin\theta,0)$, $\vec B=B\hat y$: $\vec v\times\vec B=Bv\cos\theta\,\hat z$. Current in rod: $\boxed{\mathbf{\text{out of the page}}}$ ($+z$). Force $I\vec L\times\vec B\propto\hat z\times\hat y=-\hat x$: $\boxed{\mathbf{\text{horizontal, to the left}}}$ (it has a component up the slope, $F\cos\theta$). The force grows with $v$ and opposes the motion (Lenz), so net acceleration falls below $g\sin\theta$.

**(c)(i)** $I=BLv\cos\theta/R$, force component along slope $=BIL\cos\theta$:
$$\boxed{\mathbf{m\frac{dv}{dt}=mg\sin\theta-\frac{B^2L^2\cos^2\theta}{R}\,v}}$$
**(c)(ii)** $v_T=\dfrac{mgR\sin\theta}{B^2L^2\cos^2\theta}=\boxed{\mathbf{3.3\ m/s}}$ (3.267).
**(c)(iii)** $v=v_T(1-e^{-t/\tau})$, $\tau=\dfrac{mR}{B^2L^2\cos^2\theta}=\boxed{\mathbf{0.67\ s}}$.

**(d)(i)** $0.9=1-e^{-t/\tau}\Rightarrow t=\tau\ln10=\boxed{\mathbf{1.5\ s}}$. Distance $x=v_T[t-\tau(1-e^{-t/\tau})]=v_T\tau(\ln10-0.9)=\boxed{\mathbf{3.1\ m}}$ along the slope (3.05).
**(d)(ii)** Energy: $mg\,x\sin\theta-\tfrac12m(0.9v_T)^2=2.99-0.86=\boxed{\mathbf{2.1\ J}}$ (SymPy integral of $\mathcal E^2/R$ gives 2.129 J).

**(e)** At $v_T$: $P_g=mg\sin\theta\,v_T$. $P_R=\mathcal E^2/R=B^2L^2v_T^2\cos^2\theta/R=v_T\,(mg\sin\theta)$ using $v_T$ from (c)(ii). They are **equal** (both 3.2 W).

**(f)** $\boxed{\mathbf{\text{Smaller}}}$. A perpendicular field gives $\mathcal E=BLv$ and a force $B^2L^2v/R$ fully along the slope, i.e. a larger drag for the same $v$ (no $\cos^2\theta$ factor): $v_T=mgR\sin\theta/(B^2L^2)=2.45$ m/s.
