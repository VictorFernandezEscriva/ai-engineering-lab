# External Learning

External courses complement the Lab's theory, code walkthroughs and controlled experiments. Select lessons that address a real gap rather than repeating completed foundations or collecting credentials for their own sake.

**Start with the [External Courses and Certifications tracker](COURSES.md).** It is the only place to edit external course progress, unit progress and earned-credential records, and to see which course is active. Hugging Face AI Agents Units 0–1 are the first intended external milestone, not a claim that study has begun.

The internal position remains **Experiment 30 COMPLETE; Phase 04 experiments COMPLETE; current target Phase 05 — Local Models & Inference**. An introductory external course can run in parallel without moving that target. Only one main Core Learning Path course should be `In Progress` at a time; zero is allowed.

## Sources of Truth

| Source | Responsibility |
|---|---|
| [ROADMAP.md](../ROADMAP.md) | Ordered internal curriculum, 17 phases |
| [topics/](../topics/) | Theory, runnable experiments and their evidence |
| [Learning Cockpit](../tools/learning_cockpit/README.md) / local SQLite | Personal concept mastery and learning evidence |
| [catalog.json](../tools/learning_cockpit/catalog/catalog.json) | Curriculum relationships and selected resource links; no mutable course statuses |
| [COURSES.md](COURSES.md) | Canonical external course list, recommended timing, manual progress and credential records |
| [certificates/README.md](certificates/README.md) | Credential handling instructions and optional private local-file conventions |

Existing resource IDs and links in the catalog remain intact. A course's English provider URL in the tracker is its study entry point, not a new curriculum node. Broad learning hubs are review resources, not precisely defined courses. The Cockpit links to the tracker through its existing document registry; it does not synchronize progress.

**Course Completed ≠ Concept Validated. Concept Practiced ≠ External course completed.** Updating one never updates the other. An internal experiment can be complete while its related course is `Not Started`.

## Course Statuses

Use exactly these values for courses and unit/milestone progress:

| Status | Meaning |
|---|---|
| Not Started | Study has not begun |
| In Progress | Actively studying |
| Completed | Provider requirements are met or the learner explicitly confirms completion of the recorded scope |
| On Hold | Intentionally paused |

A unit milestone can be completed while its parent course remains `In Progress` or `On Hold`. Selected lessons do not establish full-course completion. If the learner explicitly confirms only a selected scope, record that scope and date; never present it as a provider-certified full course. Completing a quiz does not mean a credential has been issued.

## Manual Workflow

1. Choose the next course in `COURSES.md`, check its current official requirements and confirm a zero-extra-cost study route.
2. Set its course row to `In Progress` only when study actually begins. If another main Core course is active, put it `On Hold` first.
3. Follow the official lessons; update the relevant unit rows. For courses without a unit tracker, add a small subsection in the same file only when useful.
4. Record scope and evidence in the course notes. Mark `Completed` only when the completion rule above is met; otherwise leave it active or paused.
5. Independently record a credential **only after it is actually issued**, using the template in `COURSES.md`. Prefer the provider's public credential/verification URL. Record local files only when necessary, following the [privacy rules](certificates/README.md).
6. Choose the next main course. No script, enrollment automation or database query is needed.

To add a course, first search `COURSES.md` by provider, title and URL. Add one stable ID and one canonical course row in the appropriate category, with status `Not Started`, phase mapping, priority and official URL. Put optional units below that same record, not into duplicate course rows. If only a provider catalog is known, add it to the resource-review queue until a specific course is selected. Check credential cost separately; use `To verify` when uncertain.

## Credentials and Cost

Availability and ownership are separate: `Free certificate` means offered, not earned. The tracker defines controlled availability values and starts every credential link as `Not obtained`. Its earned-credentials section is intentionally empty. A course can be completed with no certificate obtained.

**ZERO EXTRA COST:** prefer free official materials and local execution. A free lesson may demonstrate paid APIs, subscriptions, cloud GPUs or trials; do not activate them. Use a genuinely free/local alternative or study the explanation only. If this prevents meeting a provider's completion/credential requirements, record partial scope and leave the credential unearned. Do not spend money to finish a course or unlock a badge.

Recheck provider names, links, prerequisites, assessment rules and cost when starting; the tracker records the date and limits of the initial read-only verification. Never enroll, sign in, purchase or publish credentials on the learner's behalf.
