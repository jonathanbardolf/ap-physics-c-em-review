# Unit 9: Electric Potential — common mistakes

Format: ✗ wrong → ✓ right. "CR" = Chief Reader / student-performance report.

## Integrating $E$ to get $V$
1. **Skipping the zero-field region.** ✗ Inside a shell of radius $R$, "$E=0$ so $V=0$." → ✓ $E=0$ means $V$ is *constant*: $V=kQ/R$ everywhere inside. Same across conducting metal: $V$ does not change through a conducting shell (CR 2018 Q1).
2. **Integrating from infinity with one formula.** ✗ $V(r)=-\int_\infty^r kQs/R^3\,ds$ for a point inside a solid sphere (diverges). → ✓ Split at $R$: $-\int_\infty^R kQ/s^2\,ds-\int_R^r kQs/R^3\,ds$.
3. **Sign error in $-\int\vec E\cdot d\vec r$.** ✗ $V(r)=+\int_\infty^r kq/s^2\,ds=-kq/r$ for a positive charge. → ✓ Keep the minus: $V=-\int_\infty^r kq/s^2\,ds=+kq/r$. Sanity test: moving against $\vec E$ must raise $V$.
4. **Flipping limits and the sign twice/zero times.** ✗ Writing $\int_r^\infty$ *and* keeping the minus. → ✓ $-\int_\infty^r=+\int_r^\infty$; pick one form.
5. **Field substituted as a constant.** ✗ $V=-E\,\Delta r$ with $E=kQ/r^2$ "evaluated at the rod." → ✓ $E$ varies with position; integrate, or use $V=k\int dq/r$ (CR 2024 Set 2 Q1). If you only know $V$ at points, use those values directly (CR 2010 Q1).
6. **Limits or variable wrong.** ✗ Replacing the variable $r$ with $R_1$ inside the integrand, or leaving limits as $a,b$. → ✓ Write the integral, substitute $E(r)$ (with the variable $r$, not an earlier $E(2R)$ value) **before** integrating, then plug the actual limits (CR 2025 Q1; CR 2022 Set 1 Q1; CR 2013 Q1).
7. **$V(\infty)=0$ for an infinite line.** ✗ $V=k\lambda\ln r$ "with zero at infinity." → ✓ Only differences: $V_b-V_a=-\frac{\lambda}{2\pi\varepsilon_0}\ln\frac ba$.
8. **Wrong start point for a finite $\Delta V$.** ✗ Asked for $V(R)-V(4R)$, integrating from $\infty$ or through the conductor's $E$. → ✓ Integrate only from $R$ to $4R$ with the field in *that* region (CR 2022 Set 1 Q1).
9. **Stopping at the formula.** ✗ Writing "$\Delta V=-\int\vec E\cdot d\vec r$" and nothing else, or numbers without evaluated limits. → ✓ Substitute, integrate, evaluate (CR 2019 Set 2 Q2; CR 2022 Set 2 Q1).
10. **Broken $V(r)$ sketch.** ✗ Separate pieces that don't meet; dashed region lines drawn as asymptotes. → ✓ $V$ is continuous; only its slope can jump (CR 2022 Set 1 & Set 2 Q1). See [figure](figures/u09-notes_V-and-E-vs-r.svg).

## Scalar $V$ vs vector $\vec E$
11. **Superposing $V$ as a vector.** ✗ Splitting $kq/r$ from each charge into $x$ and $y$ parts. → ✓ $V$ is a scalar: $V=k\sum q_i/r_i$ with signs, no components.
12. **Superposing $E$ as a scalar.** ✗ $E$ at the midpoint of $+q,+q$ is $2kq/d^2$. → ✓ Vectors cancel: $E=0$ there, while $V=2kq/d\ne0$.
13. **"$V=0$ so $E=0$" (or reverse).** ✗ Midpoint of $+q$ and $-q$ ($d$ apart) has $V=0$, so no field. → ✓ $E=-dV/dx$ depends on the slope; that midpoint has $V=0$ but $E=2\cdot kq/(d/2)^2=8kq/d^2$, toward $-q$.
14. **Dropping signs in $V$ or $U$.** ✗ $V=k|q|/r$ for a negative charge. → ✓ $V=kq/r$ with $q<0$ gives $V<0$.
15. **Ring/rod by components when you wanted $V$.** ✗ Projecting $dV$ onto the axis ($\cos\theta$ factor). → ✓ No projection for $V$; that is only for $\vec E$.

## Reading $E$ from $V$
16. **Slope sign.** ✗ $V$ increases with $x$, so $E$ points $+x$. → ✓ $E_x=-dV/dx$: $E$ points toward *lower* $V$ ($-x$). Given $V(r)$ piecewise, differentiate each region separately (CR 2009 Q1).
17. **Units on a graph.** ✗ $40\ \text{V}/2\ \text{cm}=20$ V/m. → ✓ $40/0.020=2.0\times10^3$ V/m. Read the grid scale (CR 2024 Set 1 & Set 2 Q1).
18. **Far-away isolines.** ✗ Using $\Delta V/\Delta s$ between isolines far from the point. → ✓ Use the two isolines bracketing the point (CR 2024 Set 2 Q1).
19. **Equipotentials parallel to $\vec E$.** ✗ Charge released on an isoline moves along it. → ✓ Force is $\perp$ isolines, toward lower $V$ for $+q$ (CR 2024 Set 1 & Set 2 Q1).

## Energy
20. **Missing pairs or double-counting.** ✗ Four charges: four terms, or all 12 ordered $(i,j)$ terms (double-counts). → ✓ Six pairs, each once.
21. **Sign of $q$ in $\Delta U=q\,\Delta V$.** ✗ Electron moving to higher $V$ gains $U$. → ✓ $q=-e$, $\Delta V>0$ ⇒ $\Delta U<0$, so it speeds up.
22. **Work by field vs by agent.** ✗ $W_{\text{field}}=q\,\Delta V$. → ✓ $W_{\text{field}}=-q\,\Delta V$; $W_{\text{ext}}=+q\,\Delta V$ for a slow move.
23. **Not using proportionality.** ✗ Recomputing from scratch. → ✓ Half the $\Delta V$ means half the work; along an isoline, zero work (CR 2024 Set 1 & Set 2 Q1).
24. **Kinematics in a non-uniform field.** ✗ $v^2=2ad$ with $a=qE/m$ near a point charge. → ✓ Energy conservation; $a$ is not constant (CR 2008 Q1; CR 2010 Q1).
25. **Both charges free.** ✗ All of $\Delta U$ goes to one particle. → ✓ Split $K$ using momentum conservation.
26. **Units.** ✗ Answering $V$ in J, or nC left unconverted. → ✓ V = J/C; $1\ \text{nC}=10^{-9}$ C (nC→C slip: CR 2024 Set 1 & Set 2 Q1).
27. **Reverse-engineering a "show that".** ✗ Choosing an integrand that yields the given $\ln$. → ✓ Start from $V=k\int dq/r$, state $dq=\lambda\,dx$ and $r$, then integrate (CR 2024 Set 1 Q1).
