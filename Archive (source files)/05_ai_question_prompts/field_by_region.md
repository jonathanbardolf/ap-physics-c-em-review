# Prompt: field_by_region

Multi-region shells and slabs: find $E(r)$ in every region and sketch it, marking discontinuities.
Typical CED topics: 8.6, 10.1. Skill tags: `field-by-region-sketch, flux`.

**How to use:** fill in the four header lines, paste the whole block into Claude, attempt the problem on paper, then type `show solution` and grade yourself with `06_templates/self_grading_guide.md`.

```text
UNIT: ____        (8-13, or "mixed")
SKILL: field by region  (field-by-region-sketch, flux)
DIFFICULTY: ____        (warm-up / standard / hard / exam-mimic)
NUMBER OF PARTS: ____   (e.g. 3-5)

You are an AP Physics C: E&M exam writer. Write ONE multi-part practice problem with the header above, drilling this skill: Multi-region shells and slabs: find $E(r)$ in every region and sketch it, marking discontinuities.

RULES (follow all):
1. Write ORIGINAL problems in current AP Physics C: E&M style (new scenario, new numbers). Do not reproduce or lightly reword any released AP question.
2. Above each part, state its CED topic (e.g. 9.2) and the skill it tests.
3. Solve your own problem first. Run a units check and a limiting-case check on every final answer BEFORE showing me anything. Fix anything that fails.
4. Show only the problem (diagram described in words, point values, task verbs: Calculate, Derive, Justify, Sketch...). HIDE the solution and scoring guideline until I type "show solution". Then give worked solution plus a point-by-point scoring guideline in official style.
5. Stay inside the CED: no electric dipoles; no batteries of different emf in parallel; Hall effect qualitative only; torque on a current loop is not in the CED.

TRAPS this problem must test (build at least two into the parts):
- Do one region at a time; $Q_{enc}$ changes at each boundary.
- A surface charge $\sigma$ makes $E$ jump by $\sigma/\varepsilon_0$; a volume charge does not make a jump.
- Sketch must match the derived dependence ($1/r$ for cylinder, $1/r^2$ for sphere, constant for sheet), not a guessed shape.
- Field is zero inside a conductor and in the cavity of a conducting shell with no charge inside.
- Mark values at each boundary and the sign (direction) of $E$.

Format: problem statement, then per part: [CED topic | skill | points].
End by asking: "Ready for the solution?"
```
