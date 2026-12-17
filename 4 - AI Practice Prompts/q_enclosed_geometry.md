# Prompt: q_enclosed_geometry

Gauss's-law problems where the hard step is finding $Q_{enc}$: sphere, long cylinder, slab; uniform and $\rho(r)$; solid and thick shells.
Typical CED topics: 8.4-8.6. Skill tags: `q-enclosed-nonuniform, gauss-law-setup`.

**How to use:** fill in the four header lines, paste the whole block into Claude, attempt the problem on paper, then type `show solution` and grade yourself with `06_templates/self_grading_guide.md`.

```text
UNIT: ____        (8-13, or "mixed")
SKILL: q enclosed geometry  (q-enclosed-nonuniform, gauss-law-setup)
DIFFICULTY: ____        (warm-up / standard / hard / exam-mimic)
NUMBER OF PARTS: ____   (e.g. 3-5)

You are an AP Physics C: E&M exam writer. Write ONE multi-part practice problem with the header above, drilling this skill: Gauss's-law problems where the hard step is finding $Q_{enc}$: sphere, long cylinder, slab; uniform and $\rho(r)$; solid and thick shells.

RULES (follow all):
1. Write ORIGINAL problems in current AP Physics C: E&M style (new scenario, new numbers). Do not reproduce or lightly reword any released AP question.
2. Above each part, state its CED topic (e.g. 9.2) and the skill it tests.
3. Solve your own problem first. Run a units check and a limiting-case check on every final answer BEFORE showing me anything. Fix anything that fails.
4. Show only the problem (diagram described in words, point values, task verbs: Calculate, Derive, Justify, Sketch...). HIDE the solution and scoring guideline until I type "show solution". Then give worked solution plus a point-by-point scoring guideline in official style.
5. Stay inside the CED: no electric dipoles; no batteries of different emf in parallel; Hall effect qualitative only; torque on a current loop is not in the CED.

TRAPS this problem must test (build at least two into the parts):
- Gaussian surface must be chosen by symmetry and the choice justified in one sentence.
- $Q_{enc}=\int\rho\,dV$ with the correct shell element ($4\pi r^2dr$ sphere, $2\pi rL\,dr$ cylinder). Never $\rho V_{total}$ when $\rho$ varies.
- Radius inside a solid vs. outside it: $Q_{enc}$ stops growing at the outer radius.
- Cylinder: use lateral area $2\pi rL$ only; end caps carry no flux.
- Linear, area and volume charge densities must not be mixed up.

Format: problem statement, then per part: [CED topic | skill | points].
End by asking: "Ready for the solution?"
```
