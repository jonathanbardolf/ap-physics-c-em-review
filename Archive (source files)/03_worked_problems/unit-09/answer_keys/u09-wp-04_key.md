# Answer key — u09-wp-04 (three concentric shells, net charge zero)

Enclosed charge: $0$ for $r<R$; $+Q$ for $R<r<2R$; $+Q-2Q=-Q$ for $2R<r<3R$; $0$ for $r>3R$.

## (a) Gauss's law, $E_r=Q_{enc}/(4\pi\varepsilon_0r^2)$
| Region | $E_r$ |
|---|---|
| $r<R$ | $\boxed{0}$ |
| $R<r<2R$ | $\boxed{+kQ/r^2}$ |
| $2R<r<3R$ | $\boxed{-kQ/r^2}$ |
| $r>3R$ | $\boxed{0}$ |

## (b) $V(r)=-\int_\infty^rE_r\,dr'$ (continuous at each shell)
| Region | $V(r)$ |
|---|---|
| $r>3R$ | $\boxed{0}$ |
| $2R<r<3R$ | $\boxed{kQ\left(\dfrac1{3R}-\dfrac1r\right)}$ |
| $R<r<2R$ | $\boxed{kQ\left(\dfrac1r-\dfrac2{3R}\right)}$ |
| $r<R$ | $\boxed{\dfrac{kQ}{3R}}$ (constant) |

Check values: $V(3R)=0$, $V(2R)=-kQ/6R$, $V(R)=kQ/3R$ from both sides.

## (c) Graphs
![V(r) and E_r(r) for the three shells, 0 to 4R](../figures/u09-wp-04_key_c.svg)

Key features: $V$ is continuous, flat at $kQ/3R$ inside, falls to a minimum $-kQ/6R$ at $2R$, rises to $0$ at $3R$, then stays $0$. $E_r$ is $0$ inside $R$, jumps to $+kQ/R^2$ just outside $R$ (falls to $+kQ/4R^2$), jumps to $-kQ/4R^2$ just outside $2R$ (to $-kQ/9R^2$ at $3R$), then $0$ for $r>3R$. Each jump has magnitude $\sigma/\varepsilon_0$.

## (d) Where $V=0$
- $\boxed{\mathbf{r=1.5R}}$: $V=0$ but $E_r=kQ/(2.25R^2)=\tfrac49kQ/R^2\neq0$.
- $\boxed{\mathbf{\text{all }r\ge3R}}$ (the outer shell and everywhere outside it): $V=0$ and $E=0$ outside the outer shell (on the shell itself $E$ is discontinuous: $0$ outside, $-kQ/9R^2$ inside).
- No other zeros: $V$ is a nonzero constant for $r<R$ and $V<0$ for $1.5R<r<3R$.

## (e) Proton, released at $r=R^+$
(i) $\tfrac12m_pv^2=e(V_R-V_{2R})=e\,\dfrac{kQ}{2R}$ $\Rightarrow$ $$\boxed{\mathbf{v_{2R}=\sqrt{\frac{kQe}{m_pR}}}}$$
(ii) It reaches $3R$ since $\tfrac12m_pv^2$ at $2R$ ($=ekQ/2R$) exceeds the barrier $e\,kQ/6R$ between $2R$ and $3R$. Energy conservation to infinity: $\tfrac12m_pv^2=e(V_R-0)=\dfrac{ekQ}{3R}$ $\Rightarrow$ $$\boxed{\mathbf{v_\infty=\sqrt{\frac{2kQe}{3m_pR}}}}$$
