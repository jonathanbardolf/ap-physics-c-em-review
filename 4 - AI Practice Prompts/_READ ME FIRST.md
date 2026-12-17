# AI question prompts

Paste a prompt into Claude to get NEW practice. Every prompt makes the AI write original problems, label CED topics and skills, check its own work (units and a limiting case), and hide the solution until you type `show solution`.

**Use:** open a file, fill in `UNIT / SKILL / DIFFICULTY / NUMBER OF PARTS`, paste the code block, try the problem, ask for the solution, then grade yourself ([guide](../06_templates/self_grading_guide.md)) and log misses ([error log](../06_templates/error_log.md)).

## Skill drills
| File | For |
|---|---|
| [q_enclosed_geometry](q_enclosed_geometry.md) | $Q_{enc}$ for sphere, cylinder, slab, $\rho(r)$ |
| [field_by_region](field_by_region.md) | $E(r)$ across regions, sketch and jumps |
| [potential_integration](potential_integration.md) | $V(r)$ by integrating in from infinity |
| [conductors_and_grounding](conductors_and_grounding.md) | induced charge, grounding, wire connection |
| [isolated_vs_connected](isolated_vs_connected.md) | $Q$ fixed vs $\Delta V$ fixed |
| [dielectric_partial_fill](dielectric_partial_fill.md) | series/parallel slabs, metal slab |
| [linearization](linearization.md) | choose axes, slope and intercept |
| [qualitative_justification](qualitative_justification.md) | 'justify without equations' |
| [kirchhoff_and_rc](kirchhoff_and_rc.md) | multi-loop and RC, write the DE |
| [ampere_loops](ampere_loops.md) | Ampere's law $B$ by region |
| [magnetic_forces_rhr](magnetic_forces_rhr.md) | $q\vec v\times\vec B$, $I\vec L\times\vec B$, directions |
| [lenz_and_motional_emf](lenz_and_motional_emf.md) | Lenz direction, $\varepsilon=BLv$ |

## Whole-problem tools
| File | For |
|---|---|
| [full_frq_generator](full_frq_generator.md) | one original MR / TBR / LAB / QQT FRQ with an official-style scoring guideline |
| [grade_my_work](grade_my_work.md) | an AP-reader grade of your work, point by point, with the skill behind each lost point |
| [explain_it_differently](explain_it_differently.md) | re-teach one idea from first principles plus a check question |
| [exam_simulator](exam_simulator.md) | timed mixed set: 42 MCQ in 85 min, 4 FRQ in 95 min |

CED scope reminder (all prompts enforce it): no electric dipoles; no different-emf batteries in parallel; Hall effect qualitative only; torque on a current loop not in the CED.
