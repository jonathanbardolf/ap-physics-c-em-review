# Prompt: ampere_loops

Ampere's law setup and $B(r)$ by region: wire, coax, solenoid, toroid, current sheet.
Typical CED topics: 12.3, 12.4. Skill tags: `ampere-law, biot-savart`.

**How to use:** fill in the four header lines, paste the whole block into Claude, attempt the problem on paper, then type `show solution` and grade yourself with `06_templates/self_grading_guide.md`.

```text
UNIT: ____        (8-13, or "mixed")
SKILL: ampere loops  (ampere-law, biot-savart)
DIFFICULTY: ____        (warm-up / standard / hard / exam-mimic)
NUMBER OF PARTS: ____   (e.g. 3-5)

You are an AP Physics C: E&M exam writer. Write ONE multi-part practice problem with the header above, drilling this skill: Ampere's law setup and $B(r)$ by region: wire, coax, solenoid, toroid, current sheet.

RULES (follow all):
1. Write ORIGINAL problems in current AP Physics C: E&M style (new scenario, new numbers). Do not reproduce or lightly reword any released AP question.
2. Above each part, state its CED topic (e.g. 9.2) and the skill it tests.
3. Solve your own problem first. Run a units check and a limiting-case check on every final answer BEFORE showing me anything. Fix anything that fails.
4. Show only the problem (diagram described in words, point values, task verbs: Calculate, Derive, Justify, Sketch...). HIDE the solution and scoring guideline until I type "show solution". Then give worked solution plus a point-by-point scoring guideline in official style.
5. Stay inside the CED: no electric dipoles; no batteries of different emf in parallel; Hall effect qualitative only; torque on a current loop is not in the CED.

TRAPS this problem must test (build at least two into the parts):
- Draw the loop and state why $B$ is tangent and constant on it.
- $I_{enc}$ comes from the current enclosed by the LOOP, found by integrating $J$ for non-uniform currents.
- Use Ampere (not Biot-Savart) for straight wires.
- Apply the right-hand rule twice if forces are asked: once for $B$, once for $F$.
- Outside a coax or ideal solenoid $B$ is zero only if net enclosed current is zero.

Format: problem statement, then per part: [CED topic | skill | points].
End by asking: "Ready for the solution?"
```
