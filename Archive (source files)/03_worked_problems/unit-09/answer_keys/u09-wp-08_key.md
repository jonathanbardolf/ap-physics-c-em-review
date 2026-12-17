# Answer key — u09-wp-08 (QQT, 8 points)

## Part A
$\boxed{\mathbf{v_2=v_1}}$. Energy conservation: $\tfrac12mv^2=q\,V(O)$. Every bit of arc charge is a distance $R$ from $O$, so $V(O)=kQ/R$ for the semicircle and the quarter circle alike. Same $V(O)$, same speed.

## Part B
$K_f=q(V_O-V_\infty)$, $V_O=V_{arc}+V_{rod}$.
- $V_{arc}=kQ/R$
- $V_{rod}=\int_R^{R+L}\frac{k(Q/L)\,dx}{x}=\dfrac{kQ}{L}\ln\dfrac{R+L}{R}$

$$\boxed{\mathbf{v_3=\sqrt{\dfrac{qQ}{2\pi\varepsilon_0m}\left[\dfrac1R+\dfrac1L\ln\!\left(1+\dfrac LR\right)\right]}}}$$

## Part C
$\boxed{\mathbf{v_4<v_3}}$. The rod term is $f(L)=\frac{1}{L}\ln(1+L/R)$, which decreases as $L$ increases ($\ln(1+2x)<2\ln(1+x)$ since $(1+x)^2>1+2x$). Same charge spread farther out gives smaller $V(O)$; the arc term is unchanged.

## Points table (8)
| Part | Point | Criterion |
|---|---|---|
| A | A1 | $v_2=v_1$ |
| A | A2 | relates speed (KE) to potential at $O$ (energy conservation) |
| A | A3 | all charge at distance $R$ in both, so $V(O)$ equal |
| B | B1 | starts from energy conservation / $\Delta K=-q\Delta V$ |
| B | B2 | correct integral for the rod ($\int dx/x$ with $\lambda=Q/L$), plus arc $kQ/R$, summed as scalars |
| B | B3 | correct final expression for $v_3$ |
| C | C1 | $v_4<v_3$ |
| C | C2 | justification via the $L$-dependence of the log term in B (rod potential at $O$ decreases) |
