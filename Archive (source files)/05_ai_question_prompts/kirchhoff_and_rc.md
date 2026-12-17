# Prompt: kirchhoff_and_rc

Multi-loop circuits and RC charge/discharge, including writing (not solving) the differential equation.
Typical CED topics: 11.5-11.8. Skill tags: `kirchhoff, rc-circuit, differential-equation, circuit-power`.

**How to use:** fill in the four header lines, paste the whole block into Claude, attempt the problem on paper, then type `show solution` and grade yourself with `06_templates/self_grading_guide.md`.

```text
UNIT: ____        (8-13, or "mixed")
SKILL: kirchhoff and rc  (kirchhoff, rc-circuit, differential-equation, circuit-power)
DIFFICULTY: ____        (warm-up / standard / hard / exam-mimic)
NUMBER OF PARTS: ____   (e.g. 3-5)

You are an AP Physics C: E&M exam writer. Write ONE multi-part practice problem with the header above, drilling this skill: Multi-loop circuits and RC charge/discharge, including writing (not solving) the differential equation.

RULES (follow all):
1. Write ORIGINAL problems in current AP Physics C: E&M style (new scenario, new numbers). Do not reproduce or lightly reword any released AP question.
2. Above each part, state its CED topic (e.g. 9.2) and the skill it tests.
3. Solve your own problem first. Run a units check and a limiting-case check on every final answer BEFORE showing me anything. Fix anything that fails.
4. Show only the problem (diagram described in words, point values, task verbs: Calculate, Derive, Justify, Sketch...). HIDE the solution and scoring guideline until I type "show solution". Then give worked solution plus a point-by-point scoring guideline in official style.
5. Stay inside the CED: no electric dipoles; no batteries of different emf in parallel; Hall effect qualitative only; torque on a current loop is not in the CED.

TRAPS this problem must test (build at least two into the parts):
- Start with the loop rule, then Ohm's law, to get the differential equation; do not quote the memorized solution if asked only to write it.
- Check $t=0$ (capacitor = wire) and $t\to\infty$ (capacitor = open circuit) behaviour.
- Sign conventions: write the direction you traverse and stay consistent.
- Discharging: the battery is out of the circuit, so charging parameters do not change the discharge curve.
- Slope of a linearized plot depends on $RC$ or $\tau$. Only one emf per branch set: no different-emf batteries in parallel.

Format: problem statement, then per part: [CED topic | skill | points].
End by asking: "Ready for the solution?"
```
