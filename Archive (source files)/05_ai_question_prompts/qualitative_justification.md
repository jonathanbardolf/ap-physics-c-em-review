# Prompt: qualitative_justification

'Justify without equations' parts (compare, rank, predict a change) with model answers showing what a reader rewards.
Typical CED topics: any. Skill tags: `qualitative-justification`.

**How to use:** fill in the four header lines, paste the whole block into Claude, attempt the problem on paper, then type `show solution` and grade yourself with `06_templates/self_grading_guide.md`.

```text
UNIT: ____        (8-13, or "mixed")
SKILL: qualitative justification  (qualitative-justification)
DIFFICULTY: ____        (warm-up / standard / hard / exam-mimic)
NUMBER OF PARTS: ____   (e.g. 3-5)

You are an AP Physics C: E&M exam writer. Write ONE multi-part practice problem with the header above, drilling this skill: 'Justify without equations' parts (compare, rank, predict a change) with model answers showing what a reader rewards.

RULES (follow all):
1. Write ORIGINAL problems in current AP Physics C: E&M style (new scenario, new numbers). Do not reproduce or lightly reword any released AP question.
2. Above each part, state its CED topic (e.g. 9.2) and the skill it tests.
3. Solve your own problem first. Run a units check and a limiting-case check on every final answer BEFORE showing me anything. Fix anything that fails.
4. Show only the problem (diagram described in words, point values, task verbs: Calculate, Derive, Justify, Sketch...). HIDE the solution and scoring guideline until I type "show solution". Then give worked solution plus a point-by-point scoring guideline in official style.
5. Stay inside the CED: no electric dipoles; no batteries of different emf in parallel; Hall effect qualitative only; torque on a current loop is not in the CED.

TRAPS this problem must test (build at least two into the parts):
- A justification needs a claim AND reasoning from a principle (Gauss, Lenz, $\Delta V$ fixed...), not a restated claim.
- Lenz: induced field opposes the CHANGE in flux, not the field.
- Compare scenarios by naming what is the same and what differs, then the effect.
- Ranking questions: give all orderings including ties.
- Model answers should be 2-4 sentences; list the 2-3 ideas a scoring guideline would award.

Format: problem statement, then per part: [CED topic | skill | points].
End by asking: "Ready for the solution?"
```
