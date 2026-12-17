# Answer key — u09-wp-03 (rod with $\lambda=\alpha x$)

## (a)
$Q=\int_0^L\alpha x\,dx$ $\Rightarrow$ $$\boxed{\mathbf{Q=\tfrac12\alpha L^2}}$$

## (b)
$V=k\int dq/r$: every bit of charge contributes positively and the same total $Q$ is used, so $V$ is larger the closer the charge sits to $P$. The $\lambda=\alpha x$ rod puts more of its charge at large $x$ (farther from $P$) than the uniform rod.
$$\boxed{\mathbf{V_P\ (\text{this rod})<V_P\ (\text{uniform rod})}}$$

## (c)
$dq=\alpha x\,dx$, distance from $dq$ to $P$ is $x+d$:
$$V_P=k\alpha\int_0^L\frac{x\,dx}{x+d}=k\alpha\int_0^L\Big(1-\frac{d}{x+d}\Big)dx$$
$$\boxed{\mathbf{V_P=\frac{\alpha}{4\pi\varepsilon_0}\left[L-d\ln\!\frac{L+d}{d}\right]}}$$
Limit $d\gg L$: $\ln(1+L/d)=\frac Ld-\frac{L^2}{2d^2}+\frac{L^3}{3d^3}-\dots$, so
$V_P\to k\alpha\big[\frac{L^2}{2d}-\frac{L^3}{3d^2}\big]\to \dfrac{k\alpha L^2}{2d}=\dfrac{kQ}{d}$ (point charge), as expected.

## (d)
$V_P$ depends on the position $x_P=-d$ of $P$; $E_x=-\partial V/\partial x_P=+\partial V/\partial d$:
$$\boxed{\mathbf{E_x=\frac{\alpha}{4\pi\varepsilon_0}\left[\frac{L}{L+d}-\ln\!\frac{L+d}{d}\right]}}$$
This is negative (since $\ln(1+u)>u/(1+u)$ for $u>0$), so the field points in $\boxed{\mathbf{-x}}$, away from the positively charged rod. (Check $d\gg L$: $E_x\to-kQ/d^2$.)

## (e) $L=0.20$ m, $\alpha=5.0\times10^{-7}$ C/m$^2$, $d=0.10$ m
(i) $k\alpha=4.495\times10^{3}$ V/m. $V_P=4495\,[0.20-0.10\ln3]$ $\Rightarrow$ $\boxed{\mathbf{V_P=4.05\times10^{2}\ V}}$

Uniform rod: $Q=\tfrac12\alpha L^2=1.0\times10^{-8}$ C, $V_{uni}=\dfrac{kQ}{L}\ln\dfrac{L+d}{d}$ $\Rightarrow$ $\boxed{\mathbf{V_{uni}=4.94\times10^{2}\ V}}$

$405<494$ V, in agreement with (b).

(ii) $qV_P=\tfrac12mv^2$ with $m=1.0\times10^{-4}$ kg, $q=2.0\times10^{-9}$ C: $v=\sqrt{2(2.0\times10^{-9})(405.2)/10^{-4}}$
$$\boxed{\mathbf{v=0.127\ m/s}}$$
