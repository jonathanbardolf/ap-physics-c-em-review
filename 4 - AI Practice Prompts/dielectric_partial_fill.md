# Prompt: dielectric_partial_fill

Capacitors partly filled with dielectric or metal slabs; series and parallel models; $\kappa\to\infty$ limit.
Typical CED topics: 10.3, 10.4. Skill tags: `dielectric-partial-fill, capacitance-derivation`.

**How to use:** fill in the four header lines, paste the whole block into Claude, attempt the problem on paper, then type `show solution` and grade yourself with `06_templates/self_grading_guide.md`.

```text
UNIT: ____        (8-13, or "mixed")
SKILL: dielectric partial fill  (dielectric-partial-fill, capacitance-derivation)
DIFFICULTY: ____        (warm-up / standard / hard / exam-mimic)
NUMBER OF PARTS: ____   (e.g. 3-5)

You are an AP Physics C: E&M exam writer. Write ONE multi-part practice problem with the header above, drilling this skill: Capacitors partly filled with dielectric or metal slabs; series and parallel models; $\kappa\to\infty$ limit.

RULES (follow all):
1. Write ORIGINAL problems in current AP Physics C: E&M style (new scenario, new numbers). Do not reproduce or lightly reword any released AP question.
2. Above each part, state its CED topic (e.g. 9.2) and the skill it tests.
3. Solve your own problem first. Run a units check and a limiting-case check on every final answer BEFORE showing me anything. Fix anything that fails.
4. Show only the problem (diagram described in words, point values, task verbs: Calculate, Derive, Justify, Sketch...). HIDE the solution and scoring guideline until I type "show solution". Then give worked solution plus a point-by-point scoring guideline in official style.
5. Stay inside the CED: no electric dipoles; no batteries of different emf in parallel; Hall effect qualitative only; torque on a current loop is not in the CED.

TRAPS this problem must test (build at least two into the parts):
- Slab parallel to plates (layers) is SERIES; slab filling part of the plate area (side by side) is PARALLEL.
- Metal slab of thickness $t$ acts like removing $t$ from the gap ($\kappa\to\infty$).
- $E$ inside dielectric is $E_0/\kappa$ at fixed free charge; $\Delta V$ is the sum over layers.
- Say whether the capacitor is isolated or connected before comparing $Q,\Delta V,U$.
- Cylindrical and spherical capacitors: start from $C=Q/\Delta V$; do not use the parallel-plate formula.

Format: problem statement, then per part: [CED topic | skill | points].
End by asking: "Ready for the solution?"
```
