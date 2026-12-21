# Professional capabilities and technology tiers

Reference for curriculum enrichment of Phases 05–17 and planned supplementary Applied ML extensions to Phase 01. It does not add phases or reopen completed core experiments. Everything here is a **curriculum target**; nothing implies the learner already has the skill. ZERO EXTRA COST applies: enterprise and cloud services are studied from documentation and mapped to concepts, never activated.

Target roles: AI Engineer, LLM Engineer, RAG Engineer, AI Agent Engineer, AI Automation Engineer, AI Solutions Engineer, Cloud AI Engineer, AI Solutions Architect. Main direction: **AI Automation & Agentic Systems Engineer** with strong Core AI foundations.

## Two complementary directions

| Direction | Meaning | Evidence that counts |
|---|---|---|
| **AI Engineer** | Builds and operates AI-enabled systems: models, prompts and context, RAG, tools, agents, evaluation, backend integration, reliability, security, observability. | Verified experiments with baselines, evaluation results and documented failure modes. |
| **AI-Forward Developer** | Uses AI assistants and agents across the software lifecycle (requirements, design, implementation, tests, review, debugging, documentation, security review, delivery) and **remains responsible for architecture, correctness, tests, security and delivery**. | Bounded real changes documented with requirement, design decisions, AI assistance, human corrections, tests and security review. |

They overlap in agent context, tool permissions, evaluation, security and delivery discipline. They are not the same: using a coding assistant does not by itself make anyone experienced in AI Engineering, and building AI systems does not guarantee disciplined AI-assisted development. The aim is engineering judgment, not dependence on a particular assistant. Both are curriculum targets; no capability is claimed until evidenced.

Mapping is lightweight and cross-cutting: catalog node `xc.ai_assisted_development` and capability `ai_forward_development` (Phases 10 and 17), plus capability `context_engineering` (Phases 06 and 10). No track, phase or role entry was added.

## Technology tiers

| Tier | Meaning | Cockpit representation |
|---|---|---|
| `hands-on` | We will practice it | `technologies` entry; a node only when it teaches a distinct concept |
| `compare` | Study its abstraction against a baseline we built | `technologies` entry |
| `awareness` | Know what problem it solves and when it appears | `technologies` entry |
| `enterprise-mapping` | A managed / Microsoft service mapped onto a generic concept | `technologies` entry; no paid use |

The machine-readable registry is `technologies` in `tools/learning_cockpit/catalog/catalog.json`; it is validated against known nodes.

## Technologies by phase

| Phase | Hands-on | Compare / awareness | Enterprise mapping |
|---|---|---|---|
| 01 supplements (outside ordered route) | Random Forest, XGBoost or one equivalent boosting implementation; scikit-learn first | LightGBM, CatBoost, Optuna (later), SHAP, statsmodels | — |
| 02–04 | PyTorch remains the primary DL framework | TensorFlow awareness only | — |
| 05 | Ollama, llama.cpp / GGUF | vLLM (serving), LiteLLM (gateway) | — |
| 06 | Pydantic, JSON Schema, OpenAI-compatible HTTP | DSPy (later) | Azure OpenAI, Microsoft Foundry endpoints |
| 07 | n8n, OpenAPI, Playwright (fallback only) | OAuth2 / OIDC | Copilot Studio |
| 08 | BM25 baseline, FAISS / pgvector options, OpenSearch (later, local Docker) | Qdrant, Elasticsearch (comparison / ecosystem awareness) | Azure AI Search |
| 09 | from-scratch local RAG; reuse the local OpenSearch ranking baseline | LlamaIndex, Elasticsearch | Azure AI Search |
| 10 | agent loop from scratch | — | — |
| 11 | MCP | A2A (awareness-to-practice), AG-UI (awareness) | — |
| 12 | LangChain, LangGraph, n8n AI, Microsoft Agent Framework | PydanticAI, LlamaIndex workflows, OpenAI Agents SDK, CrewAI; AutoGen / Semantic Kernel (historical) | Microsoft Foundry, Copilot Studio |
| 15 | FastAPI, Pydantic, PostgreSQL, Apache Airflow (future local DAG) | Redis, RabbitMQ, Kafka (concepts) | Service Bus, Event Grid |
| 16 | Docker, Docker Compose | Kubernetes fundamentals, Helm (awareness) | AKS, Container Apps |
| 17 | Git, GitHub Actions (concepts), MLflow (local classical-ML tracking first); Airflow reference from 15 | OpenTelemetry (concepts) | Azure Monitor, Application Insights, Entra ID, Key Vault |

## Client discovery to delivered solution

An AI professional also has to find the real problem with the client, judge whether AI fits, agree on measurable success, deliver the whole product (data, model or prompt, backend, client, deployment) and keep it running. Capability `client_discovery_to_delivery` links the existing nodes for problem framing, process decomposition, rules vs AI, solution architecture, human approval, security and delivery. The full lifecycle and the AI-specific study points are in the [ROADMAP](../ROADMAP.md#client-discovery-to-delivered-solution). Practice uses fictional or synthetic clients only; nothing here claims client or production experience.


## Technology categories

Keep these distinct; awareness of a name is not practical mastery, and nothing here requires a paid API.

| Category | Examples | Notes |
|---|---|---|
| Models and model families | GPT, Claude, Gemini, Llama | Not catalog technologies. Local open-weight models (e.g. Llama via Ollama / llama.cpp) are used hands-on; hosted families are compared conceptually (prompt migration, Phase 06). |
| Protocols and standards | MCP, A2A, OpenAPI, JSON Schema | Phase 11 and 06. MCP is a protocol, not a framework. |
| Libraries and frameworks | LangChain, LangGraph, LlamaIndex, Semantic Kernel, AutoGen, CrewAI | Phase 12. Priority: LangGraph hands-on, LangChain hands-on, LlamaIndex / CrewAI / AutoGen / Semantic Kernel compare or awareness. |
| Development assistants | GitHub Copilot, Claude Code, Codex-style agents | Registered once as `ai-coding-assistants` (compare); used within existing subscriptions. |
| Architectural patterns | RAG, function calling, tool use, agents | Concepts with catalog nodes, not products. RAG is a pattern, not a model. |


## Applied ML and Model Selection

**Planned supplementary concepts, not a reopened Phase 01.** The existing catalog supports them in its cross-cutting area, linked to the [ML topic scope](../topics/01_machine_learning/README.md#planned-applied-ml-extensions-supplementary). Phase 01 core stays complete; the ordered path, target `local.inference`, completed-through `llm.generation` and personal mastery remain unchanged.

The professional capability is **business problem → data characteristics → baseline → candidate approaches → evaluation metric → validation → compare → choose the simplest adequate solution**. Select among linear/logistic models, trees, Random Forest, gradient boosting, neural networks, LLMs, RAG and agents according to evidence. GenAI is not the default.

- **Problem and data:** classification, regression, predictive modeling, feature engineering, missing values, outliers, categorical variables, normalization/scaling, schema validation and data quality.
- **Reliable selection and explanation:** train/validation/test strategy, cross-validation, leakage, imbalance, baseline models, metric selection, manual/grid/random search, hyperparameter optimization, model comparison and interpretability; feature/permutation importance and local/global explanations.
- **Ensembles:** bagging, boosting, bias/variance, hyperparameters and tabular-data performance. Practice Random Forest and one boosting implementation; compare LightGBM and CatBoost without requiring mastery of all alternatives.
- **Forecasting:** time ordering, lag/rolling features, temporal splits, walk-forward validation, forecasting metrics and baseline forecasting; compare statsmodels with scikit-learn lag features and tree boosting.
- **Anomaly detection:** supervised vs unsupervised framing, Isolation Forest, distance/statistical baselines and rare-event precision/recall trade-offs; autoencoder concepts later.

Optuna follows manual/grid/random search and cross-validation; SHAP follows basic feature/permutation importance. Both are **compare** options with possible later practice, not prerequisites. No package is installed by adding metadata.

## Pipeline, Search and ML Lifecycle Capabilities

- **Phase 15 — Apache Airflow:** future hands-on Python-defined batch/data/ML orchestration: DAGs, scheduled jobs, dependencies, retries, backfills, task failure handling and monitoring. A bounded local extract → validate → transform → train/index → evaluate exercise is planned only. n8n addresses connector-oriented workflow/integration automation; it complements Airflow rather than being replaced by it.
- **Phases 08–09 — BM25 and OpenSearch:** inverted indexes, term frequency, inverse document frequency, document-length normalization, relevance scores, lexical/vector/hybrid retrieval, filters and reranking. OpenSearch is hands-on later using local Docker and a small corpus; Elasticsearch is comparison / ecosystem awareness. No managed search service is required.
- **Phase 17 — MLflow:** local classical-ML experiment tracking for parameters, metrics and artifacts, reproducibility, model versioning/registry, deployment lifecycle, monitoring, drift and rollback. Practice on a small baseline/model comparison before or alongside LLM/agent observability. Reference Phase 15 Airflow for task orchestration, not as a replacement for lifecycle tracking. No Databricks or paid hosting.

## Microsoft / Azure mapping (not a separate universe)

| Microsoft technology | Generic concept it maps to | Phases |
|---|---|---|
| Azure OpenAI | inference APIs, streaming, structured outputs, tool calling, tokens / context, rate limits, retries, authentication, deployments / versions; compare with OpenAI-style APIs, Ollama, local servers | 06 |
| Azure AI Search | BM25, vector retrieval, HNSW, hybrid search, semantic ranking, metadata filters, enterprise RAG, access control | 08–09 |
| Microsoft Copilot Studio | low-code agents, knowledge, tools / actions / connectors, workflow integration, conversation state, authentication / governance; **use it vs build custom Python agents** | 07, 12 |
| Microsoft Agent Framework | agents, tools, sessions / state, memory, middleware, workflows, MCP, human-in-the-loop, telemetry, hosting; successor to ideas from AutoGen and Semantic Kernel | 12 |
| Microsoft Foundry | model catalog, endpoints / deployments, agents / tools, evaluation, tracing, monitoring, governance | 06, 12, 17 |
| Azure Functions, App Service, Container Apps, AKS | serverless, web hosting, containers, Kubernetes | 15–17 |
| Storage, PostgreSQL / Cosmos DB | object storage, relational / document databases | 15 |
| Service Bus, Event Grid | message broker, event routing | 15 |
| Entra ID, Key Vault | identity / OIDC, secrets | 07, 16–17 |
| Azure Monitor, Application Insights | metrics, logs, tracing | 17 |

## Decision aids

- **Architecture:** plain function → deterministic workflow → LLM call → RAG → agent → multi-agent. Move on only when the previous level fails.
- **Integration:** prefer supported APIs before browser automation.
- **Adaptation:** change the context (RAG) before the prompt / program (DSPy) before the weights (fine-tuning).
- **Framework lens:** what abstraction, what it manages for me, what control I lose, how it handles state, tool execution, recovery, evaluation and observability.

## Awareness-only items

AG-UI and similar agent-to-UI protocols, legacy AutoGen and Semantic Kernel, CrewAI and Helm are recorded for vocabulary. Promote one only when a project or repeated market evidence justifies it.
