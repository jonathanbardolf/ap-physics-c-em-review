# Answer key — u09-wp-06 (rho ∝ r sphere inside a neutralizing shell)

## (a)
$Q=\int_0^R\rho_0\frac rR\,4\pi r^2dr$ $\Rightarrow$ $$\boxed{\mathbf{Q=\pi\rho_0R^3}}$$

## (b) Gauss, spherical symmetry
- $r<R$: $q_{enc}=\frac{4\pi\rho_0}{R}\frac{r^4}{4}=\frac{\pi\rho_0r^4}{R}$ $\Rightarrow$ $\boxed{\mathbf{E=\dfrac{\rho_0r^2}{4\varepsilon_0R}}}$
- $R<r<2R$: $q_{enc}=Q$ $\Rightarrow$ $\boxed{\mathbf{E=\dfrac{\rho_0R^3}{4\varepsilon_0r^2}}}$
- $r>2R$: $q_{enc}=Q-Q=0$ $\Rightarrow$ $\boxed{\mathbf{E=0}}$

## (c) $V(r)=-\int_\infty^r E\,dr$
- $r\ge 2R$: $V=0$
- $R\le r\le2R$: $V=\dfrac{\rho_0R^3}{4\varepsilon_0}\left(\dfrac1r-\dfrac1{2R}\right)=\dfrac{\rho_0R^2(2R-r)}{8\varepsilon_0 r}$; $V(R)=\dfrac{\rho_0R^2}{8\varepsilon_0}$
- $r\le R$: $V=\dfrac{\rho_0R^2}{8\varepsilon_0}+\dfrac{\rho_0(R^3-r^3)}{12\varepsilon_0R}=\dfrac{\rho_0(5R^3-2r^3)}{24\varepsilon_0R}$

$$\boxed{\mathbf{V(0)=\dfrac{5\rho_0R^2}{24\varepsilon_0}}}$$

## (d) Graph
![V(r) and E(r)](../figures/u09-wp-06_key_d.svg)

Values: $V(0)=5/24$, $V(R)=1/8$, $V(2R)=0$ (units $\rho_0R^2/\varepsilon_0$); flat at $r=0$, steepest at $r=R$ (kink in slope), then zero for $r>2R$.

## (e)
Inner edge of shell is at $V=0$. $\Delta U=(-q)(V(0)-0)$, so $K=qV(0)$:
$$\boxed{\mathbf{v=\sqrt{\dfrac{5q\rho_0R^2}{12\varepsilon_0m}}}}$$
(The field between $R$ and $2R$ points outward, so the force on $-q$ is inward: it speeds up. $E=0$ beyond $2R$.)

## (f)
(i) **Greater than.** Same $Q$, but the uniform sphere has more charge near the center; positive charge closer to the center point contributes more potential there (shell contributions are identical).

(ii) Uniform sphere: $V(0)=\frac{3kQ}{2R}-\frac{kQ}{2R}=\frac{kQ}{R}$, $Q=\pi\rho_0R^3$:
$$\boxed{\mathbf{V_{unif}(0)=\dfrac{\rho_0R^2}{4\varepsilon_0}=\dfrac{6}{24}\dfrac{\rho_0R^2}{\varepsilon_0}}}$$
which is $6/5$ of the nonuniform value: greater, consistent with (i).
