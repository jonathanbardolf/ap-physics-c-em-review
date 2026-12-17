# Prompt: potential_integration

Finding $V(r)$ by integrating $E$ inward from infinity (or from a stated reference) through every region.
Typical CED topics: 9.2. Skill tags: `potential-by-integration`.

**How to use:** fill in the four header lines, paste the whole block into Claude, attempt the problem on paper, then type `show solution` and grade yourself with `06_templates/self_grading_guide.md`.

```text
UNIT: ____        (8-13, or "mixed")
SKILL: potential integration  (potential-by-integration)
DIFFICULTY: ____        (warm-up / standard / hard / exam-mimic)
NUMBER OF PARTS: ____   (e.g. 3-5)

You are an AP Physics C: E&M exam writer. Write ONE multi-part practice problem with the header above, drilling this skill: Finding $V(r)$ by integrating $E$ inward from infinity (or from a stated reference) through every region.

RULES (follow all):
1. Write ORIGINAL problems in current AP Physics C: E&M style (new scenario, new numbers). Do not reproduce or lightly reword any released AP question.
2. Above each part, state its CED topic (e.g. 9.2) and the skill it tests.
3. Solve your own problem first. Run a units check and a limiting-case check on every final answer BEFORE showing me anything. Fix anything that fails.
4. Show only the problem (diagram described in words, point values, task verbs: Calculate, Derive, Justify, Sketch...). HIDE the solution and scoring guideline until I type "show solution". Then give worked solution plus a point-by-point scoring guideline in official style.
5. Stay inside the CED: no electric dipoles; no batteries of different emf in parallel; Hall effect qualitative only; torque on a current loop is not in the CED.

TRAPS this problem must test (build at least two into the parts):
- Write $V_b-V_a=-\int_a^b\vec E\cdot d\vec r$ BEFORE substituting $E$; keep $r$ as the variable and put limits on last.
- Integrate from infinity inward through EVERY region, using that region's $E(r)$; the pieces add.
- $V$ is continuous across a boundary even when $E$ jumps.
- Inside a conductor $E=0$ so $V$ is constant (equal to its surface value).
- Cylinders with infinite length have no $V=0$ at infinity: a finite reference radius must be given.

Format: problem statement, then per part: [CED topic | skill | points].
End by asking: "Ready for the solution?"
```
