# External Courses and Certifications

Canonical manual tracker for external courses, selected study scopes and credentials. [Workflow and status definitions](README.md) · [Credential privacy](certificates/README.md) · [Internal roadmap](../ROADMAP.md).

**Initial state:** every course and unit is `Not Started`; no credential is recorded. The first intended external objective is **C01, Hugging Face AI Agents, Units 0–1 plus the Fundamentals certificate**. No course has been started on the learner's behalf. Full C01 completion is later work in the same course record.

The Lab remains at **Experiment 30 COMPLETE; Phase 04 experiments COMPLETE; current target Phase 05 — Local Models & Inference**. These recommendations are a parallel activity, not a competing curriculum. Existing ML/DL/Transformer experiments do not require taking the introductory courses again.

## Reading and Maintaining This Tracker

- **Course statuses:** `Not Started`, `In Progress`, `Completed`, `On Hold`. At most one main Core course is `In Progress`; zero is allowed.
- **Priority:** `Essential` = selected support for the professional path; `Optional` = reinforcement/alternative, not a prerequisite; `Later` = specialization only when relevant. Even Essential can be studied selectively; no external course is a gate for the next internal phase.
- **Credential availability:** `Free certificate`, `Free badge`, `Free certificate and badge`, `Paid certificate`, `Cohort-dependent`, `No certificate`, `To verify`. This describes the provider offering, not an earned award. A badge is not automatically a formal certification.
- **Credential column:** `Not obtained` until an actual award is recorded in [Earned credentials](#earned-credentials). Course completion and credential receipt are independent. Do not change SQLite or catalog course statuses when editing this file.
- **Order:** C01–C07 is the recommended main sequence with the scope/timing below. S IDs are optional selections at their mapped phase, not another compulsory sequence; F IDs are deferred. Stable IDs do not change when priorities change.
- **ZERO EXTRA COST:** access free material only. Paid APIs, subscriptions, GPUs, hosted deployments and trials are excluded; use local/free alternatives or reading-only scope. Selected reading is not proof of full-course completion. Recheck issuance rules and runtime requirements before starting.

## A. Core Learning Path

Each linked title is the official course URL. Area, phase mapping and reason appear in the timing column to keep one canonical row per course.

| Order / ID | Course (official URL) | Provider | Area / roadmap timing and selected scope | Priority | Status | Credential availability | Credential |
|---|---|---|---|---|---|---|---|
| 1 / C01 | [AI Agents Course](https://huggingface.co/learn/agents-course/en/unit0/introduction) | Hugging Face | Agent concepts, 10–12: Units 0–1 now as introductory parallel learning; frameworks, agentic RAG and final assignment later | Essential | Not Started | Free certificate | Not obtained |
| 2 / C02 | [LLM Course](https://huggingface.co/learn/llm-course/en/chapter1/1) | Hugging Face | 05–06: selected Transformers/tokenizer/model-use sections; 14 adaptation later. Reuse existing theory rather than redo it | Essential | Not Started | To verify | Not obtained |
| 3 / C03 | [N8N101 — Essentials: Your First Workflows](https://learn.n8n.io/courses/course-v1:n8n%2BN8N101%2B2026H2/about) | n8n Academy | 07: triggers, executions and data flow; use local/self-hosted practice | Essential | Not Started | Free certificate and badge | Not obtained |
| 4 / C04 | [N8N102 — Integrations: APIs & Connected Workflows](https://learn.n8n.io/courses/course-v1:n8n%2BN8N102%2B2026H2/about) | n8n Academy | 07: APIs, webhooks and reliable integrations, after C03 | Essential | Not Started | Free certificate and badge | Not obtained |
| 5 / C05 | [N8N103 — In Practice: AI, Testing & Best Practices](https://learn.n8n.io/courses/course-v1:n8n%2BN8N103%2B2026H2/about) | n8n Academy | 07/12: workflow testing now when relevant; agent/tool/memory sections after the corresponding fundamentals | Essential | Not Started | Free certificate and badge | Not obtained |
| 6 / C06 | [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) | DataTalks.Club | 08–09/17: selected retrieval, RAG, evaluation and monitoring; self-paced free material, no hosted service required | Essential | Not Started | Cohort-dependent | Not obtained |
| 7 / C07 | [MCP Course](https://huggingface.co/learn/mcp-course/en/unit0/introduction) | Hugging Face | 11: protocol concepts and local tools after the internal tool/agent primitives; C01 advanced units alongside 10–12 | Essential | Not Started | Free certificate | Not obtained |

LangChain/LangGraph study at 12 uses S08/S09 as optional deepening after the from-scratch version. C01 is not duplicated as a second advanced course. Learning value, not completing this entire table, determines the next selection.

### First Five Learning Milestones

1. C01 Unit 0 — onboarding and choose the free study path; do not enroll or create accounts automatically.
2. C01 Unit 1 — agent fundamentals and the required quiz; target the provider's 80% threshold.
3. C01 Fundamentals certificate — claim only after eligibility; record only after actual issuance. This is not completion of the full Agents Course.
4. C02 — selected practical LLM sections alongside internal Phases 05–06, without repeating completed Transformer experiments.
5. C03 — n8n Essentials alongside Phase 07, then C04 Integrations. C05 follows when its workflow/agent prerequisites are understood.

After that, select C06 at RAG, resume the remaining C01 units at 10–12, use C07 at 11 and optional S08/S09 at 12. F01 Context Course stays later. This timing is guidance, not a schedule or new phase order.

## B. Supplementary Courses

Optional reinforcement or alternatives at the relevant phase. Introductory ML/DL courses are not prerequisites for moving forward from the completed Lab experiments. Use a single selected course rather than all alternatives covering the same concept.

| ID | Course (official URL) | Provider | Area / phase and reason | Priority | Status | Credential availability | Credential |
|---|---|---|---|---|---|---|---|
| S01 | [Intro to Machine Learning](https://www.kaggle.com/learn/intro-to-machine-learning) | Kaggle | 01 supplement: validation and tree-model refresher | Optional | Not Started | To verify | Not obtained |
| S02 | [Intermediate Machine Learning](https://www.kaggle.com/learn/intermediate-machine-learning) | Kaggle | 01 supplement: preprocessing, pipelines, validation and boosting | Optional | Not Started | To verify | Not obtained |
| S03 | [Intro to Deep Learning](https://www.kaggle.com/learn/intro-to-deep-learning) | Kaggle | 02–03 reinforcement; its Keras examples do not change the Lab's PyTorch focus | Optional | Not Started | To verify | Not obtained |
| S04 | [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) | Google | 01 supplement: metrics, data and model selection | Optional | Not Started | Free badge | Not obtained |
| S05 | [CS50's Introduction to Artificial Intelligence with Python](https://cs50.harvard.edu/ai/) | Harvard / CS50 | 01/10: search, uncertainty and broader AI foundations | Optional | Not Started | Free certificate | Not obtained |
| S06 | [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) | Andrej Karpathy | 02/04: selective from-scratch review; much overlaps completed experiments | Optional | Not Started | To verify | Not obtained |
| S07 | [Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) | PyTorch | 02–04: tensor/autograd/data-loading reference | Optional | Not Started | To verify | Not obtained |
| S08 | [Introduction to LangChain: Build AI Agents with Python](https://academy.langchain.com/courses/foundation-introduction-to-langchain-python) | LangChain Academy | 12: framework comparison after internal agent/RAG primitives | Optional | Not Started | To verify | Not obtained |
| S09 | [Introduction to LangGraph — Python](https://academy.langchain.com/courses/intro-to-langgraph) | LangChain Academy | 12: state, memory and human approval after a minimal loop | Optional | Not Started | To verify | Not obtained |
| S10 | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | Microsoft | 10–12: alternative agent explanations; read cloud examples without activating services | Optional | Not Started | To verify | Not obtained |
| S11 | [LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/) | The Full Stack | 06/09/15/17: architecture, evaluation and application lectures; older material may need API updates | Optional | Not Started | To verify | Not obtained |
| S12 | [5-Day Gen AI Intensive Course with Google](https://www.kaggle.com/learn-guide/5-day-genai) | Google / Kaggle | 06/08–09/14: selected archived material; no paid API practice | Optional | Not Started | To verify | Not obtained |
| S13 | [5-Day AI Agents Intensive Course with Google](https://www.kaggle.com/learn-guide/5-day-agents) | Google / Kaggle | 10–12/17: alternative agent/evaluation overview; recheck the edition, assessment and runtime cost | Optional | Not Started | To verify | Not obtained |
| S14 | [QS101 — n8n Quickstart](https://learn.n8n.io/courses/course-v1:n8n%2BQS101%2B2026H2/about) | n8n Academy | 07: short orientation if needed before Essentials; not a duplicate Academy-wide course | Optional | Not Started | Free certificate and badge | Not obtained |
| S15 | [Claude Code 101](https://academy.claude.com/courses/claude-code-101) | Anthropic / Claude Academy | 10–12: coding-agent workflow comparison; free reading only if tool execution needs paid access | Optional | Not Started | To verify | Not obtained |
| S16 | [Claude Code in action](https://academy.claude.com/courses/claude-code-in-action) | Anthropic / Claude Academy | 10–12: controlled automation and verification; optional after S15 or equivalent knowledge | Optional | Not Started | To verify | Not obtained |
| S17 | [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) | Anthropic / Claude Academy | 11: alternative MCP explanation; select instead of duplicating C07 unnecessarily | Optional | Not Started | To verify | Not obtained |
| S18 | [Model Context Protocol: Advanced topics](https://academy.claude.com/courses/model-context-protocol-advanced-topics) | Anthropic / Claude Academy | 11–12: deeper protocol study after fundamentals | Optional | Not Started | To verify | Not obtained |
| S19 | [Introduction to evals](https://academy.claude.com/courses/introduction-to-evals) | Anthropic / Claude Academy | 06/09–12/17: evaluation concepts; use local model equivalents or read-only scope where examples call paid APIs | Optional | Not Started | To verify | Not obtained |

## C. Future Specializations

Later options, not immediate prerequisites. Inspect local hardware and genuinely free runtime feasibility before attempting practical work.

| ID | Course (official URL) | Provider | Area / phase and timing | Priority | Status | Credential availability | Credential |
|---|---|---|---|---|---|---|---|
| F01 | [Context Course](https://huggingface.co/learn/context-course/en/unit0/introduction) | Hugging Face | 10–12/17 later: skills, MCP, plugins, subagents and context management after fundamentals | Later | Not Started | To verify | Not obtained |
| F02 | [a smol course — fine-tuning](https://huggingface.co/learn/smol-course/en/unit0/1) | Hugging Face | 14: instruction tuning, alignment and evaluation; no paid GPU/PRO requirement accepted | Later | Not Started | Free certificate | Not obtained |
| F03 | [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) | DataTalks.Club | 15–17: experiment/model lifecycle, monitoring and reproducibility; local/free study only | Later | Not Started | Cohort-dependent | Not obtained |

### Resource Review Queue — Not Course Records

These are broad collections, not specific completed or enrolled courses. They have no course progress or assumed credential. When selecting an exact course, check for an existing row and create one only if needed.

| Resource | Intended use | Selection / certification |
|---|---|---|
| [Codex for Builders](https://academy.openai.com/public/clubs/builders-etkn1/tags/codex-for-builders-6a1f09c4a9f06c84af305c74) — OpenAI Academy | Later coding-workflow reference, 10–12/15; curated collection, not a single self-paced course | To verify for an exact selected event/course. Access and completion certificates of other bootcamps do not transfer to this collection |
| [Self-Paced Training](https://www.nvidia.com/en-us/training/self-paced-courses/) — NVIDIA DLI | 05/16–17 later GPU/CUDA/inference training | Select an explicitly free named course; catalog contains both free and paid options and only selected offerings award credentials |
| [Course catalog](https://www.deeplearning.ai/courses/) — DeepLearning.AI | Later Transformers, RAG, embeddings, agents or evaluation reinforcement | To verify: public fetch returned 403. No exact course, price or certificate selected; no trial/subscription authorized |

## C01 — Hugging Face AI Agents Unit Tracker

One course record: **C01 in the Core table**. The table below tracks its units and award milestones, not separate courses. **Short-term intended scope: Unit 0 → Unit 1 → Fundamentals certificate.** All later frameworks, use cases and final work remain deferred until the matching internal phases. Completing this short scope does not complete C01 as a full course.

| Unit / milestone | Topic | Status | Official link | Notes |
|---|---|---|---|---|
| Unit 0 | Onboarding | Not Started | [Introduction](https://huggingface.co/learn/agents-course/en/unit0/introduction) | First intended step; read requirements and choose free study scope |
| Unit 1 | Agent Fundamentals | Not Started | [Introduction to Agents](https://huggingface.co/learn/agents-course/en/unit1/introduction) | Tools, actions and observations; study and quiz before claiming a credential |
| Certificate of Fundamentals | Unit 1 assessment and issuance | Not Started | [Get your certificate](https://huggingface.co/learn/agents-course/en/unit1/get-your-certificate) | Not obtained; provider specifies Unit 1 plus 80% on the quiz |
| Unit 2.1 | smolagents | Not Started | [Module](https://huggingface.co/learn/agents-course/en/unit2/smolagents/introduction) | Later, 10–12; evaluate local/free execution first |
| Unit 2.2 | LlamaIndex | Not Started | [Module](https://huggingface.co/learn/agents-course/en/unit2/llama-index/introduction) | Later, after internal retrieval and agent primitives |
| Unit 2.3 | LangGraph | Not Started | [Module](https://huggingface.co/learn/agents-course/en/unit2/langgraph/introduction) | Later framework study, not a prerequisite for Phase 05 |
| Unit 3 | Agentic RAG use case | Not Started | [Module](https://huggingface.co/learn/agents-course/en/unit3/agentic-rag/introduction) | Later, after RAG and bounded loops |
| Unit 4 | Final project / assignment | Not Started | [Final unit](https://huggingface.co/learn/agents-course/en/unit4/introduction) | Later benchmark-based assessment; no implementation now |
| Final Course Certificate | Final assessment and issuance | Not Started | [Claim certificate](https://huggingface.co/learn/agents-course/en/unit4/get-your-certificate) | Not obtained; distinct from Fundamentals |
| Bonus Unit 1 | Function-calling fine-tuning | Not Started | [Module](https://huggingface.co/learn/agents-course/en/bonus-unit1/introduction) | Optional later specialization |
| Bonus Unit 2 | Agent observability and evaluation | Not Started | [Module](https://huggingface.co/learn/agents-course/en/bonus-unit2/introduction) | Optional later evaluation study |
| Bonus Unit 3 | Agents in games | Not Started | [Module](https://huggingface.co/learn/agents-course/en/bonus-unit3/introduction) | Optional; not part of the immediate objective |

### C01 Certification Requirements — Checked 2026-11-30

The [English course introduction](https://huggingface.co/learn/agents-course/en/unit0/introduction) states that certification is free and has no deadline. The [Fundamentals award page](https://huggingface.co/learn/agents-course/en/unit1/get-your-certificate) specifies completing Unit 1 and passing 80% of its final quiz. Award eligibility is not proof of receipt.

For the final award, the introduction lists Unit 1, a use-case assignment and the final challenge. The [Unit 4 introduction](https://huggingface.co/learn/agents-course/en/unit4/introduction) specifies a benchmark score of 30% or higher, while the [claim page](https://huggingface.co/learn/agents-course/en/unit4/get-your-certificate) says above 30%. Recheck this boundary and the live submission requirements when reached; do not treat a Fundamentals certificate as a final-course certificate. No final award or earned date is recorded here.

### C01 Manual Notes

- Selected scope / next lesson: Units 0–1 are intended; study has not begun.
- Started date: —
- Unit evidence / quiz result: —
- Scope completed / learner confirmation: —
- Fundamentals credential reference: Not obtained.
- Final credential reference: Not obtained.

## Provider Verification and Credential Findings

**Read-only check: 2026-11-30, official English provider pages only.** An accessible landing page confirms neither enrollment nor a free practical runtime. No durations or future deadlines are assumed. Recheck before study or claiming an award.

| Records | What was verified / what remains uncertain |
|---|---|
| C01 | English syllabus and linked unit pages opened. Fundamentals and final credentials are separate; rules and final-score wording discrepancy are recorded above |
| C02 | Free course text verified. The [introduction FAQ](https://huggingface.co/learn/llm-course/en/chapter1/1) says no course certification, but the navigation now lists a chapter certification exam. `To verify` avoids inferring a whole-course certificate from a chapter item |
| C03–C05, S14 | [n8n education page](https://n8n.io/education/) and individual course pages opened: free courses with completion certificate and verifiable badge. These are completion awards, not the separate formal certification exam. Use the current links from the education page if the edition-specific URLs change |
| C06 | Official repository verifies free material and cohort-only certification: final project, peer review of three projects and cohort deadlines. Self-paced study is not eligible for its cohort certificate; no live cohort selected |
| C07 | [English introduction](https://huggingface.co/learn/mcp-course/en/unit0/introduction) verifies free certification: Unit 1 fundamentals, use-case Units 2–3 for completion. Its pace text refers to a deadline without establishing a current date; timing must be rechecked |
| S01–S03 | Official user-supplied Kaggle URLs opened, but public pages returned no readable lesson/credential text. Course names also appear in official indexed pages; current assessment and free-certificate issuance remain `To verify` |
| S04 | [Google help](https://support.google.com/machinelearningeducation/answer/7652596?hl=en) confirms module badges at 80% on a module quiz and no formal course certification |
| S05 | [CS50 certificate page](https://cs50.harvard.edu/ai/certificate/) confirms a free CS50 certificate after at least 70% on each project. The separate edX verified-certificate route is excluded from this zero-cost plan |
| S06–S07, S10–S11 | Author/provider pages or official repositories opened and course identity/materials confirmed. No award requirement was established in the checked material; availability remains `To verify`, not an invented certificate |
| S08–S09 | Official Academy syllabus pages opened and course names verified. Current credential cost/issuance requirements remain `To verify`; free course access does not establish free certification. Cloud/API examples do not authorize spending |
| S12–S13 | Official Kaggle learning-guide URLs opened but returned no readable content. Edition, free runtime and current badge/certificate eligibility remain `To verify`; old cohort/capstone awards are not assumed available retrospectively |
| S15–S19 | Current [Claude Academy index](https://academy.claude.com/courses) and individual courses opened. They list completion badges. Public issuance/cost conditions were not established, so availability remains `To verify`. Older Skilljar entry point returned 403; use the linked current official pages. Paid product/API practice is outside this plan |
| F01 | Official current name is **Context Course**, focused on code-agent context. The page lists two certificate levels and quizzes; free issuance and current capstone availability remain `To verify`. A configured code agent may introduce runtime costs, so choose a genuinely free route or reading-only scope |
| F02 | [smol-course introduction](https://huggingface.co/learn/smol-course/en/unit0/1) confirms free certification: Unit 1 fundamentals, all units plus final project for completion. Its suggested GPU/PRO access is not a requirement accepted by this Lab; reassess practical feasibility locally |
| F03 | Official repository verifies free materials and a certificate tied to the graded final project during a live cohort. No cohort selected or award assumed |
| Review queue | NVIDIA and OpenAI collection pages opened; neither is a single chosen course. DeepLearning.AI catalog fetch blocked (403). Review exact offering, cost and credential terms before promoting any item into a course row |

## Catalog Relationship and Deduplication

The Cockpit already has `hf-agents-course` → C01, `hf-llm-course` → C02, `n8n-learning` → the C03–C05/S14 family, and `langchain-learn` → shared documentation relevant to S08–S09. Preserve those IDs, URLs and concept relationships. Their links include Spanish HF entry points and broader learning hubs; this tracker supplies the official English or exact course pages without changing them or duplicating mutable progress in JSON.

No new course backend or per-course curriculum nodes are needed. The existing document registry exposes this file. Read-only viewing does not update either course progress or concept mastery. The parent [README workflow](README.md#manual-workflow) describes how to edit this single file manually.

## Earned Credentials

**None recorded.** Every course row remains `Not obtained`. There are no fabricated dates, IDs, issuers or personal credential URLs. If a real award is received, add its record below and link the appropriate course or milestone to it. Preserve the distinction between Fundamentals, final-course awards and badges.

Use this empty template only after an actual award; it is not an earned record:

```text
Course ID:
Completed scope:
Credential title / type:
Issuing organization:
Date earned (YYYY-MM-DD):
Official public credential URL (if available and publication approved):
Official verification URL (if available and publication approved):
Optional ignored local file path:
Publication approval (if any):
```

For public Markdown, leave private identifiers/URLs blank and note that evidence is held locally. See [certificate handling](certificates/README.md). Updating a credential here never changes SQLite mastery or marks unrelated course units complete.
