# Answer key: u08-wp-06 (charge thinning toward the surface)

Independent solution; SymPy check.

**(a)** $Q=\int_0^R\rho_0(1-s/R)\,4\pi s^2\,ds=4\pi\rho_0R^3\left(\tfrac13-\tfrac14\right)$

$$\boxed{Q=\dfrac{\pi\rho_0R^3}{3}}$$

**(b)** Concentric Gaussian sphere: $E(4\pi r^2)=q_{enc}/\varepsilon_0$, $q_{enc}=4\pi\rho_0\left(\tfrac{r^3}{3}-\tfrac{r^4}{4R}\right)$.

$$\boxed{E(r)=\dfrac{\rho_0}{\varepsilon_0}\left(\dfrac r3-\dfrac{r^2}{4R}\right)=\dfrac{\rho_0 r(4R-3r)}{12\varepsilon_0R},\quad r<R}$$

**(c)** $dE/dr=0 \Rightarrow \tfrac13-\tfrac{r}{2R}=0$.

$$\boxed{r_{max}=\dfrac{2R}{3},\qquad E_{max}=\dfrac{\rho_0R}{9\varepsilon_0}}$$

**(d)** $q_{enc}=Q$:

$$\boxed{E(r)=\dfrac{\rho_0R^3}{12\varepsilon_0r^2},\quad r>R}$$

At $r=R$ both give $\rho_0R/(12\varepsilon_0)$ (SymPy difference = 0).

**(e)**
- (i) **Greater.** Same $Q$, but the nonuniform sphere has more of it near the center, so a Gaussian sphere of radius $R/2$ encloses more charge; same area, so larger $E$.
- (ii) Uniform: $E_u=\rho_0 r/(12\varepsilon_0)$. At $R/2$: $E_{nu}=5\rho_0R/(48\varepsilon_0)$, $E_u=\rho_0R/(24\varepsilon_0)$.

$$\boxed{E_{nu}/E_u=5/2}$$

- (iii) **Yes, for every $r\ge R$** (they are equal at $r=R$ and everywhere outside), because both have the same $q_{enc}=Q$ and spherical symmetry. Not equal anywhere for $0<r<R$: $E_{nu}-E_u=\rho_0r(R-r)/(4\varepsilon_0R)>0$.

**(f)**

![E(r) for both spheres: nonuniform peaks at 2R/3 with value rho0 R/(9 eps0), uniform rises linearly; both equal rho0 R/(12 eps0) at R and share a 1/r^2 tail](figures/u08-wp-06_key_f.svg)
