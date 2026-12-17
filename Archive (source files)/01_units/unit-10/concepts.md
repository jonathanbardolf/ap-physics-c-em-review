# Unit 10: Conductors and Capacitors (concepts)

MCQ weight 10–15%. Full derivations: [derivations.md](derivations.md). Traps: [common_mistakes.md](common_mistakes.md).

## 10.1 Electrostatics with Conductors
**Focus question:** Where does charge sit on a conductor in equilibrium, and what is the field inside it?
- Electrons in a conductor move freely, so they keep moving until the force on them is zero: **$E=0$ inside the conducting material** (in equilibrium, reached almost instantly).
- $E=0$ inside means $\Delta V=-\int\vec E\cdot d\vec r=0$: **the whole conductor is one equipotential**.
- Gauss's law on a surface just inside the metal gives $q_{\text{enc}}=0$, so **all excess charge is on surfaces**.
- Just outside, $\vec E$ is **perpendicular to the surface**, $E=\sigma/\varepsilon_0$ (a tangential part would push charge along the surface). $\sigma$ is largest at sharp points.
- A neutral conductor in an external field **polarizes** (+ on one side, − on the other) and stays an equipotential. A closed shell **shields** its cavity from outside fields.

![Point charge +q inside a conducting shell: neutral shell has -q on the inner surface and +q on the outer; grounded shell has -q inner and zero outer](figures/u10-notes_shell-charges.svg)

**Example A: point charge $+q$ at the centre of a neutral conducting shell (radii $a<b$).** A Gaussian sphere inside the metal ($a<r<b$) has $E=0$, so it encloses zero net charge: the inner surface must carry $-q$. The shell is neutral, so the outer surface carries $+q$.
$$\boxed{Q_{\text{inner}}=-q,\qquad Q_{\text{outer}}=Q_{\text{shell}}+q}$$

**Example B: field just outside a conductor.** Pillbox with one cap in the metal ($E=0$), one cap outside; only the outside cap has flux: $EA=\sigma A/\varepsilon_0$.
$$\boxed{E=\dfrac{\sigma}{\varepsilon_0}}\quad(\text{not }\sigma/2\varepsilon_0\text{, which is an isolated thin sheet})$$

## 10.2 Redistribution of Charge Between Conductors
**Focus question:** When conductors touch (or are joined by a wire, or grounded), where does charge go?
- Charge flows until **every connected conductor is at the same potential**. Total charge is conserved.
- **Ground** = a zero-potential reservoir that supplies or absorbs any charge. Grounding fixes $V=0$; it does **not** force $Q=0$.
- Charge by induction: hold a charge near a conductor, ground it, break the ground, then remove the charge: the conductor keeps a charge opposite to the nearby one.
- Why: charge only moves when there is a potential difference to drive it, so "equal $V$" is the end state.

**Example A: spheres $R_1$, $R_2$ far apart, joined by a wire, total charge $Q$.** Equal $V$: $kq_1/R_1=kq_2/R_2$ with $q_1+q_2=Q$.
$$\boxed{q_1=\dfrac{R_1}{R_1+R_2}Q,\qquad \dfrac{\sigma_1}{\sigma_2}=\dfrac{R_2}{R_1}}$$
The smaller sphere holds less charge but has the larger $\sigma$ and surface field (why points discharge).

**Example B: grounded outer shell around $+q$.** $V_{\text{shell}}=0$ requires zero charge on the outer surface (a nonzero outer charge would give $V=kQ_{\text{outer}}/b\neq0$); the inner surface still holds $-q$.
$$\boxed{Q_{\text{shell, net}}=-q\neq0}$$

## 10.3 Capacitors
**Focus question:** How much charge does a pair of conductors store per volt, and where is the energy?
- Capacitor = two conductors with $+Q$ and $-Q$. $\boxed{C=Q/\Delta V}$ depends **only on geometry and the material between the plates**, not on $Q$ or $\Delta V$.
- Recipe for any $C$: assume $\pm Q$ → $E$ by Gauss → $\Delta V=\int E\,dr$ (use magnitudes, from $+$ to $-$) → $C=Q/\Delta V$.
- Parallel plates: uniform $E=Q/(\varepsilon_0A)$ between plates (edges ignored), so a charge between them moves like a projectile (constant acceleration $qE/m$).
- Energy = work to move charge from one plate to the other: $U_C=\tfrac12Q\Delta V=\tfrac12C\Delta V^2=\dfrac{Q^2}{2C}$. It is stored in the field, $u=\tfrac12\varepsilon_0E^2$.
- Combining capacitors in series/parallel is Topic 11.8 (Unit 11 notes).
- **Isolated** (battery removed) → $Q$ fixed. **Connected** to a battery → $\Delta V$ fixed. Decide this first in every problem.
- Boundary: quantitative work only for parallel-plate, concentric spherical and coaxial cylindrical capacitors.

**Example A: isolated parallel-plate capacitor, separation doubled.** $Q$ fixed; $C\to C/2$; $E=Q/\varepsilon_0A$ unchanged; $\Delta V=Ed$ doubles; $U=Q^2/2C$ doubles (you did work pulling the attracting plates apart).
$$\boxed{U_f=2U_i}$$

**Example B: same, but battery still connected.** $\Delta V$ fixed; $C\to C/2$, $Q\to Q/2$, $E=\Delta V/d$ halves.
$$\boxed{U_f=\tfrac12U_i}$$

## 10.4 Dielectrics
**Focus question:** What does filling the gap with an insulator do to $C$, $Q$, $\Delta V$, $E$ and $U$?
- An insulator's charges can't flow but its molecules **polarize**; the bound surface charges make a field **opposite** to the applied one, so the net field is reduced.
- $\kappa=\varepsilon/\varepsilon_0\ge1$. Filling the whole gap: $\boxed{C=\kappa C_0}$. For an isolated capacitor $\kappa=E_0/E$.
- Partial fills (beyond-CED extension; CED 10.4 is qualitative): slab spanning the full area but part of the gap = **series**; slab filling the full gap but part of the area = **parallel**. A metal slab is the $\kappa\to\infty$ limit (gap effectively shrinks by its thickness).

| Fill gap with $\kappa$ | $C$ | $Q$ | $\Delta V$ | $E$ | $U$ |
|---|---|---|---|---|---|
| Isolated ($Q$ fixed) | $\times\kappa$ | same | $\div\kappa$ | $\div\kappa$ | $\div\kappa$ |
| Battery ($\Delta V$ fixed) | $\times\kappa$ | $\times\kappa$ | same | **same** ($=\Delta V/d$) | $\times\kappa$ |

**Example A: isolated capacitor ($Q_0$, $C_0$), dielectric inserted.** $Q$ can't change; $U=Q^2/2C$.
$$\boxed{U=\dfrac{U_0}{\kappa}}\quad(\text{the field pulls the slab in; energy goes to that work})$$

**Example B (extension): slab of thickness $t<d$, full area.** Two capacitors in series (air gap $d-t$, dielectric $t$):
$$\boxed{C=\dfrac{\varepsilon_0A}{d-t+t/\kappa}}\quad(t=d\Rightarrow\kappa\varepsilon_0A/d;\ \kappa\to\infty\Rightarrow\varepsilon_0A/(d-t))$$
