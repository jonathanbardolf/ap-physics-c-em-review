# u10-wp-09 — Solution and scoring guideline

**Question 4: Qualitative/Quantitative Translation (QQT) — 8 points**

## Worked solution

**A.** $\boxed{V_2<V_1}$. Before grounding, the shell's inner surface carries $-Q$ and its outer surface $+Q$ (the shell is neutral). Between the sphere and the shell, a Gaussian sphere encloses $+Q$ both before and after grounding, so the field there, and therefore the potential difference between sphere and shell, does not change. What changes is the shell's own potential: before, its outer $+Q$ makes a field outside, so the shell is above zero; after grounding, the outer $+Q$ flows to ground and the shell is at zero. The sphere is a fixed potential difference above the shell, so the sphere's potential drops by the same amount.

**B.** Gaussian sphere of radius $r$, $a<r<2a$: $E(4\pi r^2)=Q/\varepsilon_0$, so $E=\dfrac{Q}{4\pi\varepsilon_0r^2}$.
$$\Delta V=\left|-\int_a^{2a}\vec E\cdot d\vec r\right|=\int_a^{2a}\frac{Q}{4\pi\varepsilon_0r^2}dr=\frac{Q}{4\pi\varepsilon_0}\left(\frac1a-\frac1{2a}\right)=\frac{Q}{8\pi\varepsilon_0a}$$
$$C=\frac{Q}{\Delta V}\quad\Rightarrow\quad\boxed{C=8\pi\varepsilon_0a}$$

**C.** $\boxed{\text{Consistent.}}$ After grounding, the shell is at $V=0$, so the sphere's potential equals $\Delta V$: $V_2=\dfrac QC=\dfrac{Q}{8\pi\varepsilon_0a}$. Before grounding, the shell was at $\dfrac{Q}{4\pi\varepsilon_0(2a)}$ (outer $+Q$ seen from outside), so $V_1=\dfrac{Q}{8\pi\varepsilon_0a}+\dfrac{Q}{8\pi\varepsilon_0a}=\dfrac{Q}{4\pi\varepsilon_0a}$. The student's $V_2$ is half of $V_1$, so $V_2<V_1$, as claimed in Part A.

**Units check.** $\varepsilon_0a$: (F/m)(m) = F ✓.
**Limiting case.** General shell radius $b$: $C=\dfrac{4\pi\varepsilon_0ab}{b-a}$; $b\to\infty$ gives the isolated sphere $4\pi\varepsilon_0a$, and then $V_1=V_2$ because the outer charge is infinitely far away ✓.

## Scoring guideline

| Part | Point | Criterion |
|---|---|---|
| A | A1 | For indicating $V_2<V_1$. |
| | A2 | For indicating that the field (or charge enclosed, or potential difference) between the sphere and the shell is unchanged by grounding. |
| | A3 | For indicating that grounding brings the shell's potential to zero (or removes the charge on the shell's outer surface), lowering the potential of the sphere. |
| B | B1 | For a multistep derivation that includes $\oint\vec E\cdot d\vec A=\dfrac{q_{\text{enc}}}{\varepsilon_0}$ or $\Delta V=-\displaystyle\int\vec E\cdot d\vec r$. *Scoring note: vector notation is not required.* |
| | B2 | For an integral of $\dfrac{Q}{4\pi\varepsilon_0r^2}$ with limits $a$ and $2a$. *Scoring note: the order of the limits is not considered.* |
| | B3 | For a correct expression, $C=8\pi\varepsilon_0a$ (or $\dfrac{4\pi\varepsilon_0a(2a)}{2a-a}$). |
| C | C1 | For indicating that the student's value is consistent with Part A. *Scoring note: earned for consistency with an incorrect Part A claim if the comparison in C2 supports it.* |
| | C2 | For a comparison showing $\dfrac QC$ is less than the potential before grounding (e.g. $V_1=\dfrac{Q}{4\pi\varepsilon_0a}$, or $V_1=\dfrac QC+\dfrac{Q}{4\pi\varepsilon_0(2a)}$). |
| | | **Total: 8 points** |

**Example response for A:** "Grounding only changes the outside of the shell. Inside, the charge enclosed between the sphere and shell is still $+Q$, so the field and the potential difference between them stay the same. Before grounding the shell's outer surface had $+Q$, which put the shell above zero; grounding brings the shell to zero, so the sphere, which stays the same amount above the shell, ends up at a lower potential."

## Common mistakes (drawn from Chief Reader commentary)
- "Grounding removes all the shell's charge" — the inner $-Q$ stays; only the outer $+Q$ leaves (V = 0, not Q = 0).
- Saying "$E=0$ inside a conductor so $V=0$"; the sphere is an equipotential at a nonzero value.
- Justifications in Part A that only restate the claim; readers want the cause (field between unchanged, shell potential drops). Recent CR reports note that justifications often lack the needed physical link.
- Integrals done in one leap with the limits not shown, or $\ln$ appearing from using a cylindrical field (2025 CR).
- $C=\varepsilon_0A/d$ with $A=4\pi a^2$, $d=a$: the parallel-plate trap in spherical form.
