# Prompt: conductors_and_grounding

Induced surface charges on shells and cavities, grounding, and connecting conductors with a wire.
Typical CED topics: 10.1, 10.2. Skill tags: `conductor-shielding, grounding, charge-redistribution`.

**How to use:** fill in the four header lines, paste the whole block into Claude, attempt the problem on paper, then type `show solution` and grade yourself with `06_templates/self_grading_guide.md`.

```text
UNIT: ____        (8-13, or "mixed")
SKILL: conductors and grounding  (conductor-shielding, grounding, charge-redistribution)
DIFFICULTY: ____        (warm-up / standard / hard / exam-mimic)
NUMBER OF PARTS: ____   (e.g. 3-5)

You are an AP Physics C: E&M exam writer. Write ONE multi-part practice problem with the header above, drilling this skill: Induced surface charges on shells and cavities, grounding, and connecting conductors with a wire.

RULES (follow all):
1. Write ORIGINAL problems in current AP Physics C: E&M style (new scenario, new numbers). Do not reproduce or lightly reword any released AP question.
2. Above each part, state its CED topic (e.g. 9.2) and the skill it tests.
3. Solve your own problem first. Run a units check and a limiting-case check on every final answer BEFORE showing me anything. Fix anything that fails.
4. Show only the problem (diagram described in words, point values, task verbs: Calculate, Derive, Justify, Sketch...). HIDE the solution and scoring guideline until I type "show solution". Then give worked solution plus a point-by-point scoring guideline in official style.
5. Stay inside the CED: no electric dipoles; no batteries of different emf in parallel; Hall effect qualitative only; torque on a current loop is not in the CED.

TRAPS this problem must test (build at least two into the parts):
- Charge inside a cavity induces equal and opposite charge on the cavity wall; the rest goes on the outer surface.
- Grounding sets $V=0$, NOT $Q=0$.
- Wire-connected conductors reach equal $V$, not equal $Q$ ($Q_1/C_1=Q_2/C_2$; total $Q$ conserved if isolated).
- $E=0$ inside the conducting material; use Gauss to find induced charge.
- Use spheres only for redistribution numbers ($V=kQ/R$); far apart so they do not disturb each other.

Format: problem statement, then per part: [CED topic | skill | points].
End by asking: "Ready for the solution?"
```
