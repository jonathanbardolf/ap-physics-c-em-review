# Drill: Partly filled capacitors (dielectric and metal slabs)

**Skill tags:** **dielectric-partial-fill** (primary), isolated-vs-connected, limiting-case-check · **CED:** 10.3, 10.4 (**extension:** partial fills go beyond the 10.4 statements, which cover a full dielectric only; the same ideas still apply) · **Time:** ~15 min · Answers: [answer_keys/dielectric_partial_fill_answers.md](answer_keys/dielectric_partial_fill_answers.md)

**What this drill trains:** turning a partly filled gap into capacitors in series (layers stacked across the gap) or in parallel (pieces side by side).
A metal slab is the $\kappa\to\infty$ limit: it simply removes its thickness from the gap.

$C_0 = \varepsilon_0A/d$ is the empty (air) capacitor. $\varepsilon_0 = 8.85\times10^{-12}\ \text{F/m}$.

![Four parallel-plate setups. A: dielectric kappa fills the lower half of the gap (layer d/2) with air above. B: dielectric fills the left half of the plate area across the full gap. C: metal slab of thickness t in a gap d, plate area A. D: left half of the area filled with kappa1; right half has a kappa2 layer of thickness d/2 with air above](figures/dielectric_partial_fill_setups.svg)

---

**1.** A dielectric with $\kappa$ fills the whole gap. Give $C$ in terms of $C_0$.

**2.** (Setup A) A layer with $\kappa$ fills half the gap. Is this series or parallel? Derive $C$ in terms of $\kappa$ and $C_0$, then evaluate for $\kappa = 3$.

**3.** (Setup B) The dielectric fills half the plate area across the full gap. Series or parallel? Derive $C$ and evaluate for $\kappa = 3$.

**4.** (Setup C) The plates have $A = 0.020\ \text{m}^2$ and $d = 4.0$ mm. A metal slab with $t = 1.0$ mm is placed in the gap, parallel to the plates.
(a) Calculate $C$ with and without the slab.
(b) Does it matter how close the slab is to one plate? Explain briefly.

**5.** Take your answer to Problem 2 and let $\kappa\to\infty$, then let $\kappa\to1$. Explain why each limit makes physical sense.

**6.** (Setup A, isolated) The capacitor holds $Q = 6.0$ nC with $A = 0.010\ \text{m}^2$, $d = 2.0$ mm and $\kappa = 4.0$. It is not connected to anything.
(a) Find $E$ in the air and in the dielectric.
(b) Find $\Delta V$ across the plates, then $C$.

**7.** (Setup D) Derive $C$ in terms of $\kappa_1$, $\kappa_2$ and $C_0$, then evaluate for $\kappa_1 = 3$, $\kappa_2 = 2$.

**8.** (Quick check.) (Setup B, connected) The capacitor stays connected to a battery $\Delta V$ while the dielectric is slid in to fill half the area.
(a) Compare $E$ in the dielectric half and in the air half.
(b) Compare the free charge density on the plate over the dielectric half and over the air half.
(c) Does charge flow out of or into the battery?
