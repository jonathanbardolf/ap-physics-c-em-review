# AP Physics C: Electricity & Magnetism Review Database

**Printable PDFs:** see `PDFs/` — problems and answers are in separate files.

Created by **Jonathan Bardolf** ([@jonathanbardolf](https://github.com/jonathanbardolf)) · [github.com/jonathanbardolf/ap-physics-c-em-review](https://github.com/jonathanbardolf/ap-physics-c-em-review)

Unofficial, student-made review for the current CED (Units 8-13). **Problems are the core**: the notes are deliberately short, and doing problems is how you learn. Read a page of notes, then go solve.

## 1. What this is

- 60 original worked problems (10 per unit, easy to exam-mimic), each with a full solution and, for the hardest, a scoring guideline in the official style.
- Short unit notes, 12 skill drills, copy-paste AI prompts for endless fresh practice, and an index of every released FRQ part (1998-2026) sorted by topic.
- Everything is tagged with CED topic numbers (8.1 to 13.6) and skill tags, so you can find what you are weak at.

## 2. Folder map

| Folder / file | What is in it |
|---|---|
| [00_course_framework/](00_course_framework/) | [exam format](00_course_framework/exam_format.md), [CED topic list](00_course_framework/CED_topic_list.md), [equation sheet notes](00_course_framework/equation_sheet_notes.md), [old-to-new crosswalk](00_course_framework/old_to_new_crosswalk.md), the [official equation sheet (PDF)](00_course_framework/AP_Physics_C_EM_equation_sheet_OFFICIAL.pdf) |
| [01_units/](01_units/) | One folder per unit (`unit-08` to `unit-13`): `concepts`, `formula_sheet`, `common_mistakes`, `derivations`, `resources` (free links) |
| [02_past_frqs/](02_past_frqs/) | [frq_index.md](02_past_frqs/frq_index.md) (every released part, tagged), [frq_index.csv](02_past_frqs/frq_index.csv), and [by_topic/](02_past_frqs/by_topic/) pages |
| [03_worked_problems/](03_worked_problems/) | 10 problems per unit, in tiers. Start at each unit's `README.md` |
| [04_skill_drills/](04_skill_drills/) | 12 short drills on the skills that cost the most points (list below) |
| [05_ai_question_prompts/](05_ai_question_prompts/) | [Prompts](05_ai_question_prompts/README.md) to paste into an AI for new problems, grading, or a timed mock exam |
| [06_templates/](06_templates/) | [self_grading_guide.md](06_templates/self_grading_guide.md) and [error_log.md](06_templates/error_log.md) |
| [07_verification_log.md](07_verification_log.md) | Who checked what, and what was fixed |

**Unit notes and problems:**

| Unit | Notes | Problems |
|---|---|---|
| 8 Electric Charges, Fields, Gauss's Law | [unit-08](01_units/unit-08/) | [problems](03_worked_problems/unit-08/README.md) |
| 9 Electric Potential | [unit-09](01_units/unit-09/) | [problems](03_worked_problems/unit-09/README.md) |
| 10 Conductors and Capacitors | [unit-10](01_units/unit-10/) | [problems](03_worked_problems/unit-10/README.md) |
| 11 Electric Circuits | [unit-11](01_units/unit-11/) | [problems](03_worked_problems/unit-11/README.md) |
| 12 Magnetic Fields and Electromagnetism | [unit-12](01_units/unit-12/) | [problems](03_worked_problems/unit-12/README.md) |
| 13 Electromagnetic Induction | [unit-13](01_units/unit-13/) | [problems](03_worked_problems/unit-13/README.md) |

**The 12 skill drills** (the matching AI prompt for each is in `05_ai_question_prompts/`). Each is 6–8 short problems (about 15–30 min), easy → hard, with answers in `04_skill_drills/answer_keys/`.

| Group | Drill · answers | AI prompt |
|---|---|---|
| Electrostatics (U8-10) | [q_enclosed_geometry](04_skill_drills/q_enclosed_geometry.md) · [answers](04_skill_drills/answer_keys/q_enclosed_geometry_answers.md) | [prompt](05_ai_question_prompts/q_enclosed_geometry.md) |
| Electrostatics | [field_by_region](04_skill_drills/field_by_region.md) · [answers](04_skill_drills/answer_keys/field_by_region_answers.md) | [prompt](05_ai_question_prompts/field_by_region.md) |
| Electrostatics | [potential_integration](04_skill_drills/potential_integration.md) · [answers](04_skill_drills/answer_keys/potential_integration_answers.md) | [prompt](05_ai_question_prompts/potential_integration.md) |
| Electrostatics | [conductors_and_grounding](04_skill_drills/conductors_and_grounding.md) · [answers](04_skill_drills/answer_keys/conductors_and_grounding_answers.md) | [prompt](05_ai_question_prompts/conductors_and_grounding.md) |
| Electrostatics | [isolated_vs_connected](04_skill_drills/isolated_vs_connected.md) · [answers](04_skill_drills/answer_keys/isolated_vs_connected_answers.md) | [prompt](05_ai_question_prompts/isolated_vs_connected.md) |
| Electrostatics | [dielectric_partial_fill](04_skill_drills/dielectric_partial_fill.md) · [answers](04_skill_drills/answer_keys/dielectric_partial_fill_answers.md) | [prompt](05_ai_question_prompts/dielectric_partial_fill.md) |
| Electrostatics | [linearization](04_skill_drills/linearization.md) · [answers](04_skill_drills/answer_keys/linearization_answers.md) | [prompt](05_ai_question_prompts/linearization.md) |
| Electrostatics | [qualitative_justification](04_skill_drills/qualitative_justification.md) · [answers](04_skill_drills/answer_keys/qualitative_justification_answers.md) | [prompt](05_ai_question_prompts/qualitative_justification.md) |
| Circuits (U11) | [kirchhoff_and_rc](04_skill_drills/kirchhoff_and_rc.md) · [answers](04_skill_drills/answer_keys/kirchhoff_and_rc_answers.md) | [prompt](05_ai_question_prompts/kirchhoff_and_rc.md) |
| Magnetism (U12) | [ampere_loops](04_skill_drills/ampere_loops.md) · [answers](04_skill_drills/answer_keys/ampere_loops_answers.md) | [prompt](05_ai_question_prompts/ampere_loops.md) |
| Magnetism (U12) | [magnetic_forces_rhr](04_skill_drills/magnetic_forces_rhr.md) · [answers](04_skill_drills/answer_keys/magnetic_forces_rhr_answers.md) | [prompt](05_ai_question_prompts/magnetic_forces_rhr.md) |
| Induction (U13) | [lenz_and_motional_emf](04_skill_drills/lenz_and_motional_emf.md) · [answers](04_skill_drills/answer_keys/lenz_and_motional_emf_answers.md) | [prompt](05_ai_question_prompts/lenz_and_motional_emf.md) |

## 3. How to use it: the study loop

1. **Notes (10 min).** Open the unit's `concepts.md` and `formula_sheet.md`. Skim `common_mistakes.md`. `derivations.md` has the exam-level derivations; `resources.md` lists free videos and readings. Do not try to memorize it all.
2. **Worked problems, by tier.** Try each problem cold on paper, then open the solution. Each unit's problem README also links an independent answer key (`answer_keys/`) to compare your final answers against.

   | Problems | Tier | Purpose |
   |---|---|---|
   | 01-02 | Warm-up | Get the idea and the equations moving |
   | 03-05 | Standard | The bread-and-butter exam skills |
   | 06-07 | Hard | Non-uniform charge, multi-step, "justify" |
   | 08-10 | Exam-mimic | One MR (10 pts), one TBR (12 pts), one LAB (10 pts), with scoring guidelines |

3. **Self-grade** against the solution using [self_grading_guide.md](06_templates/self_grading_guide.md). Be strict: no points for the right idea in the wrong place.
4. **Error log.** Write every lost point in [error_log.md](06_templates/error_log.md): topic, skill tag, what went wrong.
5. **Targeted drill.** Pick the drill that matches your most common skill tag (section 5).
6. **Fresh practice.** Paste the matching [AI prompt](05_ai_question_prompts/README.md) to get new problems, then `grade_my_work` to mark them.
7. **Real FRQs.** Find past parts by topic in [02_past_frqs/by_topic/](02_past_frqs/by_topic/) and open the official PDF through the links in [frq_index.md](02_past_frqs/frq_index.md). Finish with timed sets from [exam_simulator](05_ai_question_prompts/exam_simulator.md).

## 4. Study plans

**How the plans are weighted.** MCQ weighting by unit is 8: 15-25%, 9: 10-20%, 10: 10-15%, 11: 15-25%, 12: 10-20%, 13: 10-20% (see [exam_format.md](00_course_framework/exam_format.md)). In past FRQs the most-tested topics are **11.8 RC circuits (83 parts), 13.2 induction (62), 8.6 Gauss's law (59)**, then 12.4 Ampere's law (34), 13.3 (32), 11.5 (29). The thinnest topics are **11.7, 9.1, 11.1, 12.1, 10.2** (1-3 parts each): learn them quickly, do not over-invest. Units 8, 11 and 13 get the most time in both plans.

### 2-week cram (about 2 hours a day)

| Day | Focus | Do |
|---|---|---|
| 1 | U8 (8.1-8.4) | Notes, problems 01-05, drill q_enclosed_geometry |
| 2 | U8 Gauss (8.5-8.6) | Problems 06-08, drill field_by_region, log errors |
| 3 | U9 (9.1-9.3, thin: 9.1) | Notes, problems 01-06, drill potential_integration |
| 4 | U10 (10.1-10.4) | Problems 01-07, drills conductors_and_grounding, isolated_vs_connected |
| 5 | U8-10 exam-mimic | U8 08-10, U9 08, U10 08; grade strictly; 8.6 past FRQs |
| 6 | U11 circuits (11.1-11.7) | Notes, problems 01-05, drill kirchhoff_and_rc (11.7, 11.1 are quick) |
| 7 | U11 RC (11.8, most tested) | Problems 06-10, write the differential equation by hand 3 times |
| 8 | U12 (12.1-12.3) | Notes, problems 01-05, drill magnetic_forces_rhr |
| 9 | U12 Ampere (12.4) | Problems 06-10, drill ampere_loops |
| 10 | U13 (13.1-13.3, most tested) | Notes, problems 01-07, drill lenz_and_motional_emf |
| 11 | U13 inductors (13.4-13.6) | Problems 08-10, past FRQs for 13.2 and 13.5 |
| 12 | Past FRQs | 11.8, 13.2, 8.6 by topic; redo error-log items |
| 13 | Timed mock | Full [exam_simulator](05_ai_question_prompts/exam_simulator.md): 42 MCQ in 85 min, 4 FRQ in 95 min; grade it |
| 14 | Weak spots and rest | Re-read error log, one drill per top error, equation-sheet review, sleep |

### 8-week plan (about 4-5 hours a week)

| Week | Focus | Do |
|---|---|---|
| 1 | U8 fields and Gauss (heavy, 8.6 most tested) | Notes, problems 01-07, drills q_enclosed_geometry, field_by_region |
| 2 | U8 exam-mimic + U9 | U8 08-10; U9 problems 01-07; drill potential_integration |
| 3 | U9 finish + U10 | U9 08-10; U10 problems 01-07; drills conductors_and_grounding, isolated_vs_connected, dielectric_partial_fill |
| 4 | U10 finish + U11 start | U10 08-10; U11 problems 01-05; drill kirchhoff_and_rc |
| 5 | U11 RC (11.8 most tested) | U11 06-10; past FRQs for 11.8; midpoint self-test |
| 6 | U12 | Notes, problems 01-10; drills magnetic_forces_rhr, ampere_loops; past FRQs for 12.4 |
| 7 | U13 (13.2 most tested) | Notes, problems 01-10; drill lenz_and_motional_emf; past FRQs for 13.2, 13.3, 13.5 |
| 8 | Review and mocks | Two timed mocks with [exam_simulator](05_ai_question_prompts/exam_simulator.md); error-log drills; linearization and qualitative_justification drills; equation-sheet review |

## 5. Skill vocabulary

Every problem and FRQ part is tagged with these. The tags in your [error log](06_templates/error_log.md) show where to drill.

| Tag | Meaning |
|---|---|
| coulomb-superposition | Vector sum of forces/fields from point charges |
| field-by-integration | E or V of a continuous distribution by integrating dq |
| gauss-law-setup | Choose the Gaussian surface by symmetry and justify it |
| q-enclosed-nonuniform | Q_enc = ∫ρ dV (or λ, σ) for ρ(r) |
| field-by-region-sketch | E(r) or V(r) across regions; graphs, discontinuities |
| flux | Electric/magnetic flux through a surface |
| potential-by-integration | V = −∫E·dr, region by region, from a reference |
| potential-energy-conservation | Energy conservation for charges in fields/potentials |
| equipotentials | Field lines vs equipotentials, E = −dV/dx |
| conductor-shielding | E = 0 inside conductors, induced charges, cavities |
| grounding | Grounding sets V = 0, not Q = 0 |
| charge-redistribution | Wired conductors reach equal V |
| capacitance-derivation | C = Q/ΔV from geometry |
| isolated-vs-connected | Q fixed vs ΔV fixed when C changes |
| dielectric-partial-fill | Slabs, series/parallel models, κ effects |
| capacitor-energy | U = ½QΔV, energy density, work to change C |
| current-density-resistivity | J, drift, R = ρL/A, non-uniform resistors |
| kirchhoff | Loop and junction rules, equivalent resistance |
| circuit-power | P = IΔV, brightness ranking, dissipation |
| rc-circuit | Charging/discharging, DE, τ, t = 0 and t → ∞ |
| magnetic-force-charge | F = qv×B, circular/helical motion, velocity selector |
| magnetic-force-current | F = ∫I dl×B on wires |
| biot-savart | B from current elements (arc, loop axis, segment) |
| ampere-law | Ampere's law setup and B by region |
| faraday-lenz | EMF from changing flux; Lenz direction |
| motional-emf | Moving rods/loops, EMF = BLv, retarding force |
| inductance | L from geometry, EMF = −L dI/dt, inductor energy |
| rl-circuit | LR growth/decay, DE, τ = L/R |
| lc-circuit | LC oscillation, energy exchange, ω = 1/√(LC) |
| linearization-graph | Choose axes to linearize; slope/intercept meaning |
| experimental-design | Procedure, measured quantities, controls, error sources |
| qualitative-justification | "Justify" reasoning a rubric rewards |
| limiting-case-check | Check an answer in a limit or special case |
| graph-translation | Move between graphs, diagrams and equations |
| differential-equation | First-order DEs (RC, RL, motional braking) |

## 6. Exam at a glance

Details: [exam_format.md](00_course_framework/exam_format.md).

| Section | Format | Weight | Time |
|---|---|---|---|
| I | 42 multiple-choice | 50% | 85 min |
| II | 4 free-response | 50% | 95 min |

Total 3 hours; a four-function, scientific or graphing calculator is allowed on both sections.

| FRQ type | Points | Suggested time |
|---|---|---|
| Mathematical Routines (MR) | 10 | 20-25 min |
| Translation Between Representations (TBR) | 12 | 25-30 min |
| Experimental Design and Analysis (LAB) | 10 | 25-30 min |
| Qualitative/Quantitative Translation (QQT) | 8 | 15-20 min |

**Equation sheet.** You get the official sheet on the exam: [AP_Physics_C_EM_equation_sheet_OFFICIAL.pdf](00_course_framework/AP_Physics_C_EM_equation_sheet_OFFICIAL.pdf). It is a reminder list, not a toolbox. **What is NOT on it** (fields of lines and sheets, the RC and RL solutions, many geometry results you must memorize or derive in under a minute): see [equation_sheet_notes.md](00_course_framework/equation_sheet_notes.md), Part B.

## 7. How it was built and verified

- Notes, problems and drills were written with AI assistance.
- Every problem was solved independently by a separate checker, who also wrote the answer key and checked numbers with SymPy.
- Exam-mimic problems copy the current FRQ format and point values, but all stems are original.
- Issues found and how they were fixed are in [07_verification_log.md](07_verification_log.md). Still, an error may remain: if your answer disagrees with a key, re-derive before trusting either.

## 8. Sharing

| Share it? | What |
|---|---|
| Yes | This whole folder |
| Optional, link instead | `02_past_frqs/_local_pdfs/`: official College Board PDFs, free on AP Central; the links in `frq_index.md` already point to them |

## 9. Copyright note

AP® is a registered trademark of the College Board, which was not involved in producing this resource and does not endorse it. Past FRQ questions are not reproduced here; they are only indexed and linked to their official sources. All worked problems are original.

**AI use disclosure.** Built by Jonathan Bardolf with Claude (Anthropic). I steered the project throughout and supplied a corpus of my own class notes and other human-made study materials. Working from that, the official AP Course and Exam Description, and released past AP exams, Claude wrote the notes and original problems, and separate AI checker agents independently re-solved and verified every problem. I reviewed the results; errors are possible, so report any you find.

**License.** The original material here (notes, problems, solutions, keys, drills, prompts, figures) is © Jonathan Bardolf, licensed [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): share and adapt it freely for non-commercial use, as long as you credit *Jonathan Bardolf (github.com/jonathanbardolf)* and link the license. Official College Board PDFs (past exams, scoring guidelines, CED, equation sheet) are not covered and remain College Board property.
