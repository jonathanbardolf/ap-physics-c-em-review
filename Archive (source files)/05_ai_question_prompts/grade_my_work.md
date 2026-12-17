# Prompt: grade_my_work

You paste a problem and your work (typed, or a photo); Claude grades it like an AP reader and names the skill behind each lost point.

**How to use:** paste the block, then your work. Paste the official scoring guideline too if you have one (then Claude must use it, not invent its own). Log lost points in `06_templates/error_log.md`.

```text
PROBLEM / SOURCE: ____
UNIT: ____    SKILL: ____    DIFFICULTY: ____    NUMBER OF PARTS: ____

Act as a strict AP Physics C: E&M reader. Below is a problem and my work.

1. If no scoring guideline is given, first write one in official style (Part | Point | "For ..." criterion) BEFORE looking at my work, and run a units check and a limiting-case check on your own solution.
2. Grade my work point by point: for each point say EARNED / NOT EARNED, quote the line of my work that decided it. Give no credit for unstated reasoning; justifications need a claim plus a physical reason.
3. Apply consistency: if an earlier part is wrong, do not penalize later parts that correctly use my wrong value.
4. For each lost point give: (a) CED topic, (b) skill tag, (c) error type (concept / math / sign / units / reading / justification / time), (d) the one-line fix.
5. End with my total, and the one skill to drill next. Do NOT write the full solution unless I ask.
Stay in CED scope (no electric dipoles; Hall effect qualitative; loop torque not in CED).

[paste problem and my work below]
```
