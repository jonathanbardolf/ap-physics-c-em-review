# u10-wp-06 — Answer key (checker's independent solution)

## (a) Case 1 (S open, thin shell neutral)
| Surface | Charge |
|---|---|
| thin shell, inside (r = R) | **$\boxed{-q}$** |
| thin shell, outside (r = R) | **$\boxed{+q}$** |
| thick shell, r = 2R | **$\boxed{-q}$** |
| thick shell, r = 3R | **$\boxed{+6q}$** |

Steps: Gaussian sphere inside each metal has E = 0, so it encloses zero. Thick shell net +5q gives 5q − (−q) = +6q outside.

## (b) $\boxed{V_{\text{thin}}=\dfrac{5kq}{2R}}$
$V(3R)=k(6q)/3R=2kq/R$; metal is an equipotential, so $V(2R)=2kq/R$; then $V(R)=2kq/R+\int_R^{2R}kq/r^2\,dr=2kq/R+kq/2R$.

## (c) $\boxed{Q_1=-3q}$
Surfaces: $-q$, $q+Q_1$, $-(q+Q_1)$, $6q+Q_1$. Set $V(R)=0$: $k(6q+Q_1)/3R + k(q+Q_1)/2R=0 \Rightarrow 15q+5Q_1=0$.
Final surface charges: $-q$, $-2q$ (thin); $+2q$, $+3q$ (thick).

## (d) $E_r$ (Case 2)
| Region | $E_r$ |
|---|---|
| $r<R$ | $\boxed{+kq/r^2}$ |
| $R<r<2R$ | $\boxed{-2kq/r^2}$ |
| $2R<r<3R$ | $\boxed{0}$ |
| $r>3R$ | $\boxed{+3kq/r^2}$ |

![Correct E_r vs r graph for Case 2](figures/u10-wp-06_key_d.svg)

## (e)
Grounding sets $V=0$, not $Q=0$. In Case 1 the neutral thin shell sits at $5kq/2R>0$ (set by the surrounding +q and +5q), so negative charge ($-3q$) must flow up from ground until $V=0$.
