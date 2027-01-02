# ai-engineering-proof-hub

[![CI](https://github.com/lois4801/ai-engineering-proof-hub/actions/workflows/ci.yml/badge.svg)](https://github.com/lois4801/ai-engineering-proof-hub/actions/workflows/ci.yml)
![Domains](https://img.shields.io/badge/verified%20domains-12%2F12-34D399)
![Public PRs](https://img.shields.io/badge/merged%20public%20PRs-78-38BDF8)
![Python](https://img.shields.io/badge/python-3.10%2B-818CF8)
![Dependencies](https://img.shields.io/badge/runtime%20dependencies-0-2DD4BF)
![License](https://img.shields.io/badge/license-MIT-FBBF24)

**Jay Lois — Flagship 12-Domain Artificial Intelligence (AI), Machine Learning (ML), Forward Deployed Engineering (FDE), Generative AI (Gen AI), and Software Engineering (SWE) Technical Proof Dossier.**

Live Portfolio Hub: [engrjaylois.lodeeka.com](https://engrjaylois.lodeeka.com) · Interactive Skill-Proof Lab: [proof.lodeeka.com](https://proof.lodeeka.com) · Live Platform: [lodeeka.com](https://lodeeka.com/) · Agile Delivery Log: [engrjaylois.lodeeka.com/#agile-delivery](https://engrjaylois.lodeeka.com/#agile-delivery) · Sprint Board: [Notion Sprint Board](https://app.notion.com/p/4476084bf28d817cb4c4d323838fe22a)

---

## 1. What This Repository Is For (Plain English)

Hiring teams reviewing senior AI, ML, and Full-Stack engineers face a common problem: commercial production systems are private Intellectual Property (IP), so resumes often list impressive claims without clickable proof.

This **Technical Proof Dossier** solves that cleanly without exposing any private commercial source code:

1. **Clickable Live Systems**: Direct links to deployed production microservices and verification endpoints across the **Lodeeka** enterprise AI suite.
2. **Real Merged Pull Requests (PRs)**: This flagship repository and 17 open-source project repositories — **78 small, logically scoped Pull Requests** with green GitHub Actions Continuous Integration (CI) checks across Python 3.11 and 3.12.
3. **Empirical Benchmarks & Honest Scope Notes**: Every metric lists its exact automated test count, live benchmark result, and transparent scope boundary (for example, synthetic demonstration datasets, local Central Processing Unit (CPU) PyTorch training, self-issued Single Sign-On (SSO) protocol endpoints, and in-memory cache defaults).

---

## 2. Animated Visual Walkthrough

### Full 7-App + AI Gateway Ecosystem Flow

![Full 7-App + AI Gateway Ecosystem Flow](assets/lodeeka-ecosystem-flow.gif)

**What you are seeing:** Every incoming request first passes through **Wardline AI** (prompt-injection and cyber guardrails) and **Shieldra AI** (native Tesseract Optical Character Recognition (OCR) and mandatory pre-AI Personally Identifiable Information (PII) redaction) before entering the **Lodeeka AI Gateway**. Inside the Gateway, traffic hits a two-tier exact/semantic cosine cache, circuit-breaker failover, and a bounded 5-dimension Reflection/Reflexion self-critique loop. From there, requests route into **Wayline AI** (hybrid Retrieval-Augmented Generation (RAG) & agent protocols), **Locentra AI** (classical ML, GraphRAG & guarded Text-to-SQL), and **DealerOS** (.NET 8 Dealership Management System (DMS) modernization), with P1 safety recalls escalating live into **SLAGuard** (Service Level Agreement (SLA) timers & Human-in-the-Loop (HITL) approvals). **Trueline AI** continuously captures statistical evaluation metrics and OpenTelemetry traces, feeding verified telemetry into the **Jay Lois Portfolio Hub**.

### Agile & Scrum Sprint-to-Small-PR Delivery Loop

![Agile & Scrum Sprint-to-Small-PR Delivery Loop](assets/agile-scrum-pr-workflow.gif)

**What you are seeing:** This 6-stage Scrum delivery loop shows how features move from raw requirements to live software without giant, risky commits. Work begins in **Backlog Refinement** (user stories with explicit Acceptance Criteria) and **Sprint Planning** (numbered Sprint Goals tracked on the public Notion Sprint Board). Each deliverable is sliced into **Small Scoped Pull Requests** (Schema -> Core Engine -> CLI/Audit -> Documentation & Visuals), gated by **Automated CI & Test Suites** (Python 3.11/3.12 matrix + 2,200+ automated tests across live services), deployed to Railway with live smoke checks, and closed with a **Sprint Review & Retrospective** logged at `engrjaylois.lodeeka.com/#agile-delivery`. The bottom bar highlights the **Definition of Done (DoD)** checklist enforced before every release.

### Role-to-Proof Verification Decision Tree

![Role-to-Proof Verification Decision Tree](assets/recruiter-proof-decision-tree.gif)

**What you are seeing:** Technical recruiters and staff engineers can verify role fit in under a minute by picking their hiring track (**AI**, **ML**, **FDE**, **Gen AI**, or **SWE**) and following the highlighted path straight to the matching live verification endpoints, merged public Pull Request repositories, and empirical benchmarks. You can also generate any role-filtered table locally with `proof-hub matrix --role <TRACK>`.

---

## 3. Complete 12-Domain Technical Proof Dossier Matrix

Every row follows the same verifiable structure: **Job Description (JD) Requirement -> Plain-English Recruiter Summary -> Clickable Live URL & Verification Endpoints -> Verified Metric / Test Count -> Public PR-Proof Repo Link (+ Honest Scope Note)**.

| # | Domain & Role Tracks | Plain-English Recruiter Summary | Live URL & Verification Endpoints | Verified Metric / Test Count | Public PR-Proof Repo & Honest Scope Note |
| --- | --- | --- | --- | --- | --- |
| 1 | **Multi-Provider AI Gateway, Caching, Failover & Reflexion**<br>`AI, Gen AI, SWE` | Routes live AI traffic across providers with two-tier exact/semantic caching, automatic circuit-breaker failover, strict Bring Your Own Key (BYOK) isolation, and a bounded 5-dimension Reflection/Reflexion self-critique loop. | [Lodeeka AI Gateway](https://jay-lois-ai-gateway-production.up.railway.app/docs)<br>`/health`, `/api/gateway/complete`, `/api/gateway/reflexion`, `/api/gateway/reflexion/history`, `/api/cache/stats`, `/api/router/circuits` | **70/70** pytest; L1 exact + L2 semantic cosine cache (`0.92` threshold); strict BYOK zero-fallback; live Reflexion gain **`0.1975 -> 0.9792`** (`+0.7817` in 1 iteration). | [ai-engineering-proof-hub](https://github.com/lois4801/ai-engineering-proof-hub)<br>*Scope:* In-memory cache is active by default on Railway (no paid Redis instance provisioned; Redis activates automatically via `REDIS_URL`). |
| 2 | **Agentic Orchestration & Protocols (Plan-and-Execute, ReAct, MCP, A2A, AG-UI)**<br>`AI, FDE, Gen AI` | Implements open agent interoperability standards — Model Context Protocol (MCP), Agent-to-Agent (A2A) discovery & JSON-RPC, and Agent-User Interaction (AG-UI) event streaming — alongside stateful graph orchestration. | [Wayline AI](https://wayline.lodeeka.com) (`/.well-known/agent.json`, `/api/a2a/rpc`, `/api/agui/stream`)<br>[Lodeeka Platform](https://lodeeka.com/) | **1,048/1,048** pytest (Wayline) + **304/304** Vitest (LangGraph `StateGraph` + MCP tool governance); **`38.79 ms`** in-process p95 latency. | [prompt-guard-lite](https://github.com/lois4801/prompt-guard-lite)<br>*Scope:* Wayline A2A/AG-UI endpoints are publicly verifiable; the operations LangGraph Vitest suite is verified in its private repo. |
| 3 | **Hybrid Retrieval-Augmented Generation (RAG) & Grounded Retrieval**<br>`AI, ML, Gen AI` | Combines BM25 keyword precision with Term Frequency-Inverse Document Frequency (TF-IDF) cosine similarity and Reciprocal Rank Fusion (RRF) so answers remain grounded in verified documents across English and French queries. | [Wayline AI](https://wayline.lodeeka.com)<br>[DealerOS](https://jay-lois-dealeros-production.up.railway.app/overview) (`DealershipRagEngine`) | BM25 + TF-IDF cosine + RRF with bilingual EN/FR thresholds (Wayline); Cosine + BM25 `DealershipRagEngine` (DealerOS); **50-scenario** golden grounding evaluation suite. | [eval-metrics-lite](https://github.com/lois4801/eval-metrics-lite)<br>*Scope:* Retrieval indexes run over curated domain knowledge packs with deterministic grounded fallbacks for zero-credential verification. |
| 4 | **Statistical Evaluations, Human-Baseline Calibration, Drift & Observability**<br>`AI, ML, SWE` | Replaces subjective spot checks with auditable statistical release gates — measuring human-vs-judge agreement, score correlation, distribution drift, dataset contamination, and OpenTelemetry traces. | [Trueline AI](https://trueline.lodeeka.com)<br>`/api/evals/statistical`, `/api/evals/drift`, `/api/evals/contamination`, `/api/evals/human-baseline/summary`, `/api/otel/traces` | **297/297** pytest (Trueline) + **14/14** pytest (`eval-metrics-lite`); Wilson/bootstrap 95% CIs, `pass@k`, flakiness, PSI/KS/KL/Wasserstein drift, SPDX checks, **Cohen's Kappa `0.7954`**, **Pearson `0.966`**, **Spearman `0.9585`**, OpenTelemetry traces, `deepeval 4.3.7` / `ragas 0.4.4` compatibility. | [eval-metrics-lite](https://github.com/lois4801/eval-metrics-lite), [ai-observability-otel-langfuse-k8s](https://github.com/lois4801/ai-observability-otel-langfuse-k8s)<br>*Scope:* Live endpoints run deterministic statistical math; `deepeval 4.3.7` and `ragas 0.4.4` payload compatibility is verified in a local Python virtual environment. |
| 5 | **Privacy, Pre-AI PII Redaction, Prompt Injection Guardrails & Native Document OCR**<br>`AI, FDE, SWE` | Extracts text from uploaded PDFs and images with native Tesseract OCR, strips sensitive Personally Identifiable Information (PII) before any AI call, and scores prompt-injection risk in real time. | [Shieldra AI](https://shieldra.lodeeka.com) (`/api/intake/document-ocr`, redacted review queue)<br>[Wardline AI](https://wardline.lodeeka.com) | **359/359** pytest (Shieldra) + **52/52** pytest (Wardline) + **15/15** pytest (`pii-redaction-kit`); native `tesseract 5.5.0` OCR + `pypdf` multi-page extraction; mandatory pre-AI PII redaction; PIPEDA-aligned technical controls. | [pii-redaction-kit](https://github.com/lois4801/pii-redaction-kit), [prompt-guard-lite](https://github.com/lois4801/prompt-guard-lite)<br>*Scope:* Implements Personal Information Protection and Electronic Documents Act (PIPEDA)-aligned technical controls in software; no formal compliance certification is claimed. |
| 6 | **Classical Machine Learning (ML), Recommender Systems, GraphRAG & Guarded Text-to-SQL / dbt**<br>`ML, AI` | Ships tabular ML models, hybrid TF-IDF + Singular Value Decomposition (SVD) recommendations, knowledge-graph queries, SQL-injection-guarded analytics, and a tested `dbt-duckdb` transformation pipeline. | [Locentra AI](https://locentra.lodeeka.com)<br>`/api/ml/rank-leads`, `/api/ml/forecast`, `/api/ml/anomalies`, `/api/ml/recommend`, `/api/graphrag/query`, `/api/graphrag/cypher`, `/api/analytics/text-to-sql` | **147/147** pytest; **XGBoost ROC-AUC `0.7523`**; Ridge MAE `8.534` / RMSE `9.784`; IsolationForest anomalies; hybrid recommender (**Precision@3 `0.3423`**, **NDCG@3 `0.7077`**); guarded read-only SQLite (`DROP`/`DELETE` blocked HTTP 400); `dbt-duckdb` **12/12** build (3 models, 9 tests). | [eval-metrics-lite](https://github.com/lois4801/eval-metrics-lite), [classical-ml-ranking-forecasting-anomaly](https://github.com/lois4801/classical-ml-ranking-forecasting-anomaly)<br>*Scope:* Trained and benchmarked on synthetic demonstration data; GraphRAG runs in-memory with Cypher export rather than a hosted Neo4j cluster. |
| 7 | **PyTorch / Low-Rank Adaptation (LoRA) Fine-Tuning & Knowledge Distillation**<br>`ML, Gen AI` | Implements `LoRALinear` adapters from scratch in PyTorch with frozen base weights (~8% rank-8 trainable parameters), teacher-student Kullback-Leibler (KL) distillation, and exact checkpoint merge parity. | [Portfolio Hub (ML Track)](https://engrjaylois.lodeeka.com) | **23/23** pytest on CPU PyTorch (`lodeeka-lora-trainer`); ~8% rank-8 trainable params; validation loss improved **`4.31 -> 3.19`**; `.pt` checkpoint save/load & merge parity verified. | [ai-engineering-proof-hub](https://github.com/lois4801/ai-engineering-proof-hub), [pytorch-lora-llm-finetuning-lab](https://github.com/lois4801/pytorch-lora-llm-finetuning-lab)<br>*Scope:* Verified locally on CPU PyTorch rather than a hosted cloud GPU cluster. |
| 8 | **TypeScript Full-Stack, SLA Escalation, HITL Approval Queue & Visual Workflow Builder**<br>`SWE, AI, FDE` | Delivers a real-time Bun/Elysia/React operations console with P1/P2/P3 Service Level Agreement (SLA) timers, human approval queues, immutable SQLite audit logs, and a cycle-safe drag-and-drop workflow builder. | [SLAGuard](https://jay-lois-slaguard-production.up.railway.app/overview)<br>`/api/sla/summary`, `/api/approvals`, `/api/workflows`, `WS /ws/sla` | **123/123** `bun test` (**346** assertions); Bun + Elysia + React + Tailwind/Radix/shadcn; P1/P2/P3 SLA timers; immutable SQLite audit log; Kahn cycle-validated locked-by-default workflow builder. | [sla-escalation-kit](https://github.com/lois4801/sla-escalation-kit)<br>*Scope:* Live Railway instance persists operational state in SQLite with real-time WebSocket broadcasts. |
| 9 | **C# / .NET 8 Enterprise Modernization & Multi-Provider Abstractions**<br>`SWE, AI` | Modernizes legacy Dealership Management System (DMS) workflows on .NET 8 using a clean `IAiProvider` abstraction that escalates P1 safety recalls live into SLAGuard. | [DealerOS](https://jay-lois-dealeros-production.up.railway.app/overview)<br>`/overview`, `/health` | **93/93** `xUnit` tests on `.NET 8.0.34`; `IAiProvider` multi-provider adapter architecture; live cross-service P1 recall escalation to SLAGuard. | [sla-escalation-kit](https://github.com/lois4801/sla-escalation-kit)<br>*Scope:* Supports pluggable cloud enterprise language model adapters alongside a deterministic grounded-local adapter for zero-credential live testing. |
| 10 | **Enterprise Identity, Telephony & Event-Driven Integrations**<br>`FDE, SWE` | Implements Security Assertion Markup Language (SAML) 2.0, OpenID Connect (OIDC), and OAuth 2.0 On-Behalf-Of (OBO) protocol endpoints, pluggable telephony adapters, quality feedback ingestion, and Kafka/NATS Dead-Letter Queue (DLQ) adapters. | [Wayline AI](https://wayline.lodeeka.com) (`POST /api/feedback/quality`, SAML/OIDC/OBO)<br>[AI Gateway](https://jay-lois-ai-gateway-production.up.railway.app/docs) (`/health`) | Live SAML 2.0 / OIDC / OBO protocol endpoints + live `POST /api/feedback/quality` + Kafka/NATS event-bus & DLQ test coverage inside the **70/70** Gateway pytest suite. | [ai-engineering-proof-hub](https://github.com/lois4801/ai-engineering-proof-hub)<br>*Scope:* Identity endpoints are self-issued protocol implementations (no live paid Okta/Entra tenant); telephony and Kafka/NATS run in local fallback mode unless external credentials are configured. |
| 11 | **Production Load, Concurrency & Reliability Benchmarks**<br>`SWE, AI, FDE` | Proves empirical production throughput and tail latency with repeatable `k6` and `Locust` load benchmarks executed directly against live Railway deployments with zero errors. | [Lodeeka AI Gateway](https://jay-lois-ai-gateway-production.up.railway.app/docs) & [Wayline AI](https://wayline.lodeeka.com) | **`k6`**: **6,964 reqs, 125.05 RPS, p50 106.61 ms, p95 155.29 ms, p99 288.62 ms, 0.00% errors**.<br>**`Locust`**: **883 reqs, 44.15 RPS, p95 150 ms, 0.00% errors**. | [ai-engineering-proof-hub](https://github.com/lois4801/ai-engineering-proof-hub)<br>*Scope:* Executed against live single-region Railway production deployments under standard container limits. |
| 12 | **Clean Engineering Craft, Agile & Scrum Delivery, and Logical Pull Request Breakdowns**<br>`SWE, AI, ML, FDE, Gen AI` | Demonstrates inspectable engineering craft via 15 public GitHub repos shipped through 65 merged, logically scoped Pull Requests, green GitHub Actions CI, and a live Agile & Scrum Release Log. | [Agile Delivery & Release Log](https://engrjaylois.lodeeka.com/#agile-delivery)<br>[Public Notion Sprint Board](https://app.notion.com/p/4476084bf28d817cb4c4d323838fe22a) | **65 merged scoped PRs** across 15 public repos; green GitHub Actions CI (Python 3.11 & 3.12); **36/36** Portfolio Hub tests; **2,200+ automated tests** across live services. | [eval-metrics-lite](https://github.com/lois4801/eval-metrics-lite), [pii-redaction-kit](https://github.com/lois4801/pii-redaction-kit), [prompt-guard-lite](https://github.com/lois4801/prompt-guard-lite), [sla-escalation-kit](https://github.com/lois4801/sla-escalation-kit), [ai-engineering-proof-hub](https://github.com/lois4801/ai-engineering-proof-hub)<br>*Scope:* Core commercial Lodeeka apps stay private; generic helper packages and this dossier are open-sourced for live PR and CI inspection. |

---

## 4. Public Open-Source Pull Request (PR)-Proof Utility Suite

Each standalone package below extracts a generic, zero-private-IP building block used across the live Lodeeka suite and ships through **4 clean, logically scoped Pull Requests** (Schema -> Core Engine -> CLI/Audit -> Executive README & Animated GIFs):

| Public Repository | Applied in Live Lodeeka App(s) | Merged Scoped Pull Requests |
| --- | --- | --- |
| [**eval-metrics-lite**](https://github.com/lois4801/eval-metrics-lite) | **Trueline AI** & **Locentra AI** (statistical judge calibration & Top-K ranking math) | [PR #1](https://github.com/lois4801/eval-metrics-lite/pull/1) · [PR #2](https://github.com/lois4801/eval-metrics-lite/pull/2) · [PR #3](https://github.com/lois4801/eval-metrics-lite/pull/3) · [PR #4](https://github.com/lois4801/eval-metrics-lite/pull/4) |
| [**pii-redaction-kit**](https://github.com/lois4801/pii-redaction-kit) | **Shieldra AI** (pre-AI PII masking with Luhn verification & zero-leak compliance audit) | [PR #1](https://github.com/lois4801/pii-redaction-kit/pull/1) · [PR #2](https://github.com/lois4801/pii-redaction-kit/pull/2) · [PR #3](https://github.com/lois4801/pii-redaction-kit/pull/3) · [PR #4](https://github.com/lois4801/pii-redaction-kit/pull/4) |
| [**prompt-guard-lite**](https://github.com/lois4801/prompt-guard-lite) | **Wardline AI** & **Wayline AI** (weighted prompt-injection & unsafe-pattern risk scoring) | [PR #1](https://github.com/lois4801/prompt-guard-lite/pull/1) · [PR #2](https://github.com/lois4801/prompt-guard-lite/pull/2) · [PR #3](https://github.com/lois4801/prompt-guard-lite/pull/3) · [PR #4](https://github.com/lois4801/prompt-guard-lite/pull/4) |
| [**sla-escalation-kit**](https://github.com/lois4801/sla-escalation-kit) | **SLAGuard** & **DealerOS** (P1/P2/P3 SLA timers, breach prediction & HITL approval state machine) | [PR #1](https://github.com/lois4801/sla-escalation-kit/pull/1) · [PR #2](https://github.com/lois4801/sla-escalation-kit/pull/2) · [PR #3](https://github.com/lois4801/sla-escalation-kit/pull/3) · [PR #4](https://github.com/lois4801/sla-escalation-kit/pull/4) |

---


## Multi-Language Engineering Stack

Public flagship repositories across **7 production languages and infrastructure stacks** — click any native repo to inspect source code, CI workflows, and automated tests:

| Language / Stack | Native Flagship Repository | Verified Tests | Role Tracks |
| :--- | :--- | :--- | :--- |
| **Python 3.10+** | [**ai-systems-engineering-capstone-kit**](https://github.com/lois4801/ai-systems-engineering-capstone-kit) *(+ 33 Python repos)* | 37/37 pytest | AI, ML, Gen AI, Agentic, SWE, FDE |
| **TypeScript 5.7** | [**ts-agentic-streaming-sdk-kit**](https://github.com/lois4801/ts-agentic-streaming-sdk-kit) | 24/24 node:test | FDE, Agentic Systems, Full-Stack AI |
| **Go 1.22+** | [**go-ai-gateway-rate-limiter**](https://github.com/lois4801/go-ai-gateway-rate-limiter) | 21/21 go test -race | SWE, High-Throughput AI Infra |
| **Java 21 LTS** | [**java-enterprise-ai-workflow-engine**](https://github.com/lois4801/java-enterprise-ai-workflow-engine) | 24/24 JDK 21 + JUnit 5 | Enterprise SWE, FDE, Regulated Systems |
| **C# / .NET 8** | [**dotnet-ai-adapter-kit**](https://github.com/lois4801/dotnet-ai-adapter-kit) | 13/13 dotnet test | Enterprise SWE, FDE |
| **SQL / dbt** | [**sql-dbt-data-quality-kit**](https://github.com/lois4801/sql-dbt-data-quality-kit) | 22/22 pytest + dbt | Analytics, Data & AI Engineering |
| **Terraform HCL** | [**multicloud-ai-terraform-iac**](https://github.com/lois4801/multicloud-ai-terraform-iac) | 24/24 pytest + HCL | Multi-Cloud Infra & FinOps |

---

## 4A. Complete 44-Repo Master Index

This index lists all **44 public proof repositories** under lois4801, with live links and verified test counts. GitHub Actions Continuous Integration (CI) on main was checked and passing for each repository.

| # | Public repository | Language | What a reviewer can study | Live mapping | Verified tests | GitHub Actions CI on main |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [**ai-engineering-proof-hub**](https://github.com/lois4801/ai-engineering-proof-hub) | Python | Flagship index mapping hiring requirements to live systems and public Pull Request proof | Portfolio Hub | 15/15 pytest | Passing |
| 2 | [**eval-metrics-lite**](https://github.com/lois4801/eval-metrics-lite) | Python | Statistical evaluation and ranking math: Cohen's Kappa, Pearson, Spearman, Wilson intervals, Precision@K, NDCG@K | Trueline AI and Locentra AI | 22/22 pytest | Passing |
| 3 | [**pii-redaction-kit**](https://github.com/lois4801/pii-redaction-kit) | Python | Pre-AI Personal Information (PII) detection, Luhn-checked card masking, and zero-leak audit summaries | Shieldra AI | 23/23 pytest | Passing |
| 4 | [**prompt-guard-lite**](https://github.com/lois4801/prompt-guard-lite) | Python | Prompt-injection and unsafe-pattern risk scoring with ALLOW / WARN / BLOCK verdicts | Wardline AI and Wayline AI | 24/24 pytest | Passing |
| 5 | [**sla-escalation-kit**](https://github.com/lois4801/sla-escalation-kit) | Python | Service Level Agreement (SLA) timers, breach prediction, and human-approval routing | SLAGuard and DealerOS | 22/22 pytest | Passing |
| 6 | [**hybrid-rag-graphrag-sql-kit**](https://github.com/lois4801/hybrid-rag-graphrag-sql-kit) | Python | Hybrid retrieval with BM25, TF-IDF cosine similarity, Reciprocal Rank Fusion, and grounded SQL answers | Wayline AI and Locentra AI | 22/22 pytest | Passing |
| 7 | [**llm-gateway-cache-reflexion-kit**](https://github.com/lois4801/llm-gateway-cache-reflexion-kit) | Python | Multi-provider gateway routing, exact and semantic caching, failover, and a bounded Reflexion loop | Lodeeka AI Gateway | 22/22 pytest | Passing |
| 8 | [**agent-protocol-a2a-agui-kit**](https://github.com/lois4801/agent-protocol-a2a-agui-kit) | Python | Agent-to-Agent (A2A) discovery, JSON-RPC, and Agent-User Interaction (AG-UI) event streaming | Wayline AI and SLAGuard | 22/22 pytest | Passing |
| 9 | [**pytorch-lora-tabular-ml-kit**](https://github.com/lois4801/pytorch-lora-tabular-ml-kit) | Python | PyTorch Low-Rank Adaptation (LoRA) training on synthetic tabular data with evaluation checks | Locentra AI | 22/22 pytest | Passing |
| 10 | [**enterprise-sso-ocr-pipeline-kit**](https://github.com/lois4801/enterprise-sso-ocr-pipeline-kit) | Python | Self-issued enterprise identity checks and native document Optical Character Recognition (OCR) pipeline | Wayline AI and Shieldra AI | 22/22 pytest | Passing |
| 11 | [**ai-load-benchmark-kit**](https://github.com/lois4801/ai-load-benchmark-kit) | Python | k6 and Locust load benchmarking with a Service Level Objective (SLO) error-budget Continuous Integration gate | Lodeeka AI Gateway and Wayline AI | 22/22 pytest | Passing |
| 12 | [**dotnet-ai-adapter-kit**](https://github.com/lois4801/dotnet-ai-adapter-kit) | C# / .NET 8 | C# / .NET 8 provider adapter, retry and circuit-breaker routing, grounded local fallback, and escalation hook | DealerOS | 13/13 xUnit | Passing |
| 13 | [**sql-dbt-data-quality-kit**](https://github.com/lois4801/sql-dbt-data-quality-kit) | SQL / dbt | SQL extract-load-transform runner, six data-quality gates, and dbt staging and mart schema tests | Locentra AI | 22/22 pytest | Passing |
| 14 | [**realtime-voice-geospatial-kit**](https://github.com/lois4801/realtime-voice-geospatial-kit) | Python | WebSocket session memory, bilingual English/French disambiguation, and Haversine nearest-branch routing | Wayline AI | 22/22 pytest | Passing |
| 15 | [**multitenant-rls-finops-k8s-kit**](https://github.com/lois4801/multitenant-rls-finops-k8s-kit) | Python | PostgreSQL row-level security checks, FinOps budget kill-switch, dead-letter handling, and Kubernetes/Helm manifests | Lodeeka Platform | 22/22 pytest | Passing |
| 16 | [**safety-kpi-compliance-bi**](https://github.com/lois4801/safety-kpi-compliance-bi) | Python | Synthetic safety Key Performance Indicators (KPIs): Total Recordable Incident Rate (TRIR), Days Away, Restricted or Transferred (DART), contractor compliance, leadership rollups, and Power BI Data Analysis Expressions (DAX) | Standalone synthetic project | 23/23 pytest | Passing |
| 17 | [**data-quality-profiling-ml**](https://github.com/lois4801/data-quality-profiling-ml) | Python | Automated data profiling, Data Quality (DQ) rules, and synthetic wine quality classification with NumPy, SciPy, Matplotlib, and scikit-learn | Standalone synthetic project | 22/22 pytest | Passing |
| 18 | [**executive-bi-financial-analytics**](https://github.com/lois4801/executive-bi-financial-analytics) | Python | Synthetic executive and mortgage analytics: Loan-to-Value (LTV) by income, process bottlenecks, and Tableau, Power BI, and Looker Studio schemas | Standalone synthetic project | 22/22 pytest | Passing |
| 19 | [**mcp-server-otel-tracing**](https://github.com/lois4801/mcp-server-otel-tracing) | Python | Secured Model Context Protocol (MCP) server: JSON-RPC 2.0 tool, resource, and prompt registry, scoped bearer permission checks, untrusted-output sanitization, bounded agent loop with Human-in-the-Loop (HITL) approval, OpenTelemetry (OTel) Generative AI (GenAI) tracing, and structured output repair | Standalone synthetic project | 23/23 pytest | Passing |
| 20 | [**onnx-model-serving-quantization**](https://github.com/lois4801/onnx-model-serving-quantization) | Python | Model serving and inference optimization: Open Neural Network Exchange (ONNX)-style export, FP32 vs. FP16 vs. INT8 Post-Training Quantization (PTQ) comparison, dynamic micro-batching, and throughput vs. p50/p95/p99 latency benchmarks | Standalone synthetic project | 24/24 pytest | Passing |
| 21 | [**mlops-feature-registry-ab-experimentation**](https://github.com/lois4801/mlops-feature-registry-ab-experimentation) | Python | Machine Learning Operations (MLOps) lifecycle: point-in-time Feature Store, Model Registry with lineage and rollback, Population Stability Index (PSI) drift and shadow evaluation, and A/B statistics including Sample Ratio Mismatch (SRM) and Controlled-experiment Using Pre-Experiment Data (CUPED) | Standalone synthetic project | 24/24 pytest | Passing |
| 22 | [**fde-enterprise-cdc-webhook-sync**](https://github.com/lois4801/fde-enterprise-cdc-webhook-sync) | Python | Forward Deployed Engineering (FDE) webhook and Change-Data-Capture (CDC) integration: HMAC-SHA256 verification, idempotency, Dead-Letter Queue (DLQ) replay, schema-drift adapters, Customer Relationship Management (CRM) / Enterprise Resource Planning (ERP) reconciliation, Architecture Decision Records (ADRs), and a zero-downtime cutover runbook | Standalone synthetic project | 23/23 pytest | Passing |
| 23 | [**ai-governance-nist-uae-arabic**](https://github.com/lois4801/ai-governance-nist-uae-arabic) | Python | Artificial Intelligence (AI) governance: automated Model Cards and Data Sheets, NIST AI Risk Management Framework (RMF) coverage, European Union (EU) AI Act risk tiers, Canadian Personal Information Protection and Electronic Documents Act (PIPEDA) and United Arab Emirates (UAE) Personal Data Protection Law (PDPL) data residency checks, and bilingual Arabic + English Personal Information (PII) redaction and grounding | Standalone synthetic project | 23/23 pytest | Passing |
| 24 | [**multicloud-ai-terraform-iac**](https://github.com/lois4801/multicloud-ai-terraform-iac) | Terraform HCL | Multi-cloud Infrastructure-as-Code (IaC): Terraform modules for Amazon Web Services (AWS) ECS Fargate, Microsoft Azure UAE North Container Apps, and Google Cloud Platform (GCP) Cloud Run, plus a Python policy and Financial Operations (FinOps) validator | Standalone synthetic project | 24/24 pytest | Passing |
| 25 | [**distributed-rate-limiter-idempotency-kit**](https://github.com/lois4801/distributed-rate-limiter-idempotency-kit) | Python | Software Engineering (SWE) distributed resilience: token-bucket & sliding-window rate limiters, transactional outbox, idempotency-key store, ETag optimistic concurrency control, circuit breaker with full-jitter backoff, and opaque cursor pagination | Standalone synthetic project | 25/25 pytest | Passing |
| 26 | [**genai-structured-evals-promptops-kit**](https://github.com/lois4801/genai-structured-evals-promptops-kit) | Python | Generative AI (Gen AI) PromptOps & evals: versioned prompt registry with semantic diffing, JSON Schema structured-output validator & deterministic repair loop, debiased pairwise LLM-as-a-Judge with Cohen's Kappa, and golden-set regression CI gate | Standalone synthetic project | 23/23 pytest | Passing |
| 27 | [**agentic-state-graph-sandbox-kit**](https://github.com/lois4801/agentic-state-graph-sandbox-kit) | Python | Agentic Systems orchestration & sandboxing: durable checkpointing DAG state graph with replay, supervisor-worker delegation, episodic/semantic memory compaction, capability-scoped tool sandbox with prompt-injection taint tracking, and trajectory evaluator | Standalone synthetic project | 23/23 pytest | Passing |
| 28 | [**ai-retrieval-reranker-context-kit**](https://github.com/lois4801/ai-retrieval-reranker-context-kit) | Python | AI Engineering retrieval & context: multi-table LSH approximate vector index, Okapi BM25 + dense Reciprocal Rank Fusion (RRF), pairwise reranker, token-budget context packer with citation grounding verification, and Recall@K / MRR / NDCG@K suite | Standalone synthetic project | 20/20 pytest | Passing |
| 29 | [**ml-calibration-forecasting-pipeline-kit**](https://github.com/lois4801/ml-calibration-forecasting-pipeline-kit) | Python | Machine Learning (ML) calibration & forecasting: Platt scaling, PAVA isotonic calibration, ECE & Brier score, split conformal prediction intervals, leak-free walk-forward time-series splits, Holt linear forecasting, anomaly detection, and SHA-256 artifact manifests | Standalone synthetic project | 20/20 pytest | Passing |
| 30 | [**fde-customer-onboarding-diagnostics-kit**](https://github.com/lois4801/fde-customer-onboarding-diagnostics-kit) | Python | Forward Deployed Engineering (FDE) onboarding & diagnostics: declarative deployment spec validator, pre-flight environment/TLS/schema/quota diagnostics CLI, synthetic anonymizer, schema-migration dry-run diff engine, and go-live readiness scorecard | Standalone synthetic project | 20/20 pytest | Passing |
| 31 | [**ai-systems-engineering-capstone-kit**](https://github.com/lois4801/ai-systems-engineering-capstone-kit) | Python | Unified 6-role capstone toolkit: consistent hashing, Raft leader election, canary SLO rollback (SWE); bandits, MMR, IPW/DiD/uplift (ML); DPO curation, speculative decoding, multimodal routing (Gen AI); streaming PII guardrail, model tiering, active learning (AI); beam tree planner, DOM grounding, swarm quorum (Agentic); ROI modeler, blameless postmortems, QBR scorecards (FDE) | Standalone synthetic project | 37/37 pytest | Passing |
| 32 | [**ai-observability-otel-langfuse-k8s**](https://github.com/lois4801/ai-observability-otel-langfuse-k8s) | Python | AI observability: OpenTelemetry Generative AI (GenAI) semantic conventions, privacy-safe tracing, Langfuse-compatible tracing and cost telemetry, Prometheus metrics, and Kubernetes Helm and Kustomize deployment blueprints. *Scope:* Validated deployment blueprint with simulated local inference; no production Kubernetes cluster is claimed. | Standalone validated blueprint | 31/31 pytest | [Passing](https://github.com/lois4801/ai-observability-otel-langfuse-k8s/actions/runs/53211926766) |
| 33 | [**pytorch-lora-llm-finetuning-lab**](https://github.com/lois4801/pytorch-lora-llm-finetuning-lab) | Python | PyTorch Low-Rank Adaptation (LoRA), Int8 QLoRA-style adapters, knowledge distillation, adapter merge/unmerge parity, reproducible CPU benchmarks, Command-Line Interface (CLI), and Docker. *Scope:* Compact causal language models trained on CPU using deterministic synthetic sequences; Int8 QLoRA uses int8 base weights with FP32 adapters, not bitsandbytes NF4. | Standalone synthetic project | 41/41 pytest | [Passing](https://github.com/lois4801/pytorch-lora-llm-finetuning-lab/actions/runs/53212459666) |
| 34 | [**classical-ml-ranking-forecasting-anomaly**](https://github.com/lois4801/classical-ml-ranking-forecasting-anomaly) | Python | Classical Machine Learning (ML): pairwise ranking, ensemble time-series forecasting, anomaly detection, statistical drift monitoring using Population Stability Index (PSI), Kolmogorov-Smirnov (KS) test and Jensen-Shannon (JS) divergence, FastAPI, benchmark CLI, and Docker. *Scope:* Benchmarks use seeded synthetic datasets; the FastAPI service runs locally or in Docker. | Standalone synthetic project | 24/24 pytest | [Passing](https://github.com/lois4801/classical-ml-ranking-forecasting-anomaly/actions/runs/53213385783) |
| 35 | [**ts-agentic-streaming-sdk-kit**](https://github.com/lois4801/ts-agentic-streaming-sdk-kit) | TypeScript | TypeScript agentic streaming SDK: chunk-safe Server-Sent Events (SSE) and NDJSON parsing, incremental Personal Information (PII) redaction, allowlisted Human-in-the-Loop (HITL) tool dispatch, circuit breaker, and bounded session memory | Standalone synthetic project | 24/24 node:test | Passing |
| 36 | [**go-ai-gateway-rate-limiter**](https://github.com/lois4801/go-ai-gateway-rate-limiter) | Go | Go AI gateway infrastructure: race-free sharded token-bucket and sliding-window rate limiters, weighted failover routing, payload-verified idempotency middleware, and JSON telemetry | Standalone synthetic project | 21/21 go test -race | Passing |
| 37 | [**java-enterprise-ai-workflow-engine**](https://github.com/lois4801/java-enterprise-ai-workflow-engine) | Java 21 | Java 21 enterprise AI workflow engine: immutable directed acyclic graph (DAG) Saga orchestration with rollback compensation, tenant role-based access control (RBAC), SHA-256 tamper-evident audit ledger, and Service Level Agreement (SLA) escalation evaluation | Standalone synthetic project | 24/24 Java 21 | Passing |
| 38 | [**multimodal-langgraph-vector-hub**](https://github.com/lois4801/multimodal-langgraph-vector-hub) | Python | Unified PDF, HTML, image, and audio perception into native FAISS + Pinecone/Weaviate/Azure AI Search adapters, LangGraph, HF/PEFT LoRA, and RAGAS/DeepEval gates | [Skill-Proof Lab](https://proof.lodeeka.com) | 30/30 pytest | Passing |
| 39 | [**graphql-enterprise-ai-gateway**](https://github.com/lois4801/graphql-enterprise-ai-gateway) | Python | Strawberry GraphQL + FastAPI Queries, Mutations, and WebSocket Subscriptions with DataLoader batching (16 -> 2), depth/cost/RBAC guards, and 8-stage Jenkinsfile | [Skill-Proof Lab](https://proof.lodeeka.com) | 32/32 pytest | Passing |
| 40 | [**ml-explainability-fairness-lab**](https://github.com/lois4801/ml-explainability-fairness-lab) | Python | Real SHAP global/local attributions (< 3e-14 additivity error), LIME surrogate explanations, and before/after fairness mitigation (80% rule 0.186 -> 0.837 PASS) | [Skill-Proof Lab](https://proof.lodeeka.com) | 32/32 pytest | Passing |
| 41 | [**agentic-code-repair-studio**](https://github.com/lois4801/agentic-code-repair-studio) | Python | AI coding agents and agentic developer tools: Abstract Syntax Tree (AST) symbol graph with BM25 code search (0.692 ms average), AST-aware unified-diff patch synthesizer (0.637 ms average), sandboxed test-fix loop with rollback (8/8 repairs, 100% repair rate, 87.5% pass@1, 1.25 average iterations), and an AST safety gate (100% pass), plus TypeScript, Go, Java 21, C11, C#/.NET 8, and SQLite SQL ports | Standalone synthetic project | 31/31 pytest | Passing |
| 42 | [**event-streaming-broker-mesh**](https://github.com/lois4801/event-streaming-broker-mesh) | Python | Event streaming brokers (Kafka and NATS JetStream): MurmurHash3 and consistent-hash partitioned broker (60,738 events/sec, 0.011 ms p50), Kafka and NATS adapters with wildcard subscriptions and Confluent framing, versioned Schema Registry with backward-compatibility checks, dead-letter queue with exponential backoff, 100% poison-pill isolation and redrive, and non-destructive offset and timestamp replay (4.39M events/sec), plus 6 polyglot ports | Standalone synthetic project | 32/32 pytest | Passing |
| 43 | [**bdd-contract-chaos-suite**](https://github.com/lois4801/bdd-contract-chaos-suite) | Python | Testing depth: 8 Gherkin behavior scenarios run with pytest-bdd, a Pact-style consumer-driven contract verifier (36 assertions, 3/3 breaking regressions caught), and 5/5 chaos and fault-injection drills (100.0% fallback success under a 50% HTTP 503 storm, 37.3 ms mean time to recovery), plus 6 polyglot ports | Standalone synthetic project | 31/31 pytest | Passing |
| 44 | [**active-learning-annotation-hub**](https://github.com/lois4801/active-learning-annotation-hub) | Python | Data labelling and active-learning annotation pipeline: 4 uncertainty and diversity samplers (45.45% label savings, 96 active vs. 176 random labels to reach 95% accuracy; 96.67% accuracy, 0.9664 macro-F1), a human-in-the-loop priority lease queue, exact Cohen's kappa (0.8002) and Fleiss' kappa (0.8000 -> 0.9111 after adjudication), and immutable SHA-256 golden-dataset promotion (0.14 ms), plus 6 polyglot ports | Standalone synthetic project | 32/32 pytest | Passing |

### Additional Observability and Machine Learning Proof

These three standalone repositories extend domains 4, 6, and 7 of the existing matrix with additional public engineering proof:

| Public repository & role tracks | Verified coverage & results | Merged Pull Requests | Visual theme & architecture |
| --- | --- | --- | --- |
| [ai-observability-otel-langfuse-k8s](https://github.com/lois4801/ai-observability-otel-langfuse-k8s)<br>`AI, ML, SWE` (Domain 4) | 97.05% coverage; Ruff, strict mypy, helm lint, and helm template clean | [PR #1](https://github.com/lois4801/ai-observability-otel-langfuse-k8s/pull/1) · [PR #2](https://github.com/lois4801/ai-observability-otel-langfuse-k8s/pull/2) · [PR #3](https://github.com/lois4801/ai-observability-otel-langfuse-k8s/pull/3) | Royal Amethyst & Cyan Telemetry<br>[Banner](https://github.com/lois4801/ai-observability-otel-langfuse-k8s/blob/main/docs/banner.svg) · [Animated architecture](https://github.com/lois4801/ai-observability-otel-langfuse-k8s/blob/main/docs/architecture.gif) |
| [pytorch-lora-llm-finetuning-lab](https://github.com/lois4801/pytorch-lora-llm-finetuning-lab)<br>`ML, Gen AI` (Domain 7) | 97.05% coverage; Ruff and strict mypy clean; LoRA perplexity 6686.39 -> 5.79 with 5.86% trainable parameters and 91.69% checkpoint disk savings; Int8 QLoRA perplexity 1.78; distilled student perplexity 1.0092 | [PR #1](https://github.com/lois4801/pytorch-lora-llm-finetuning-lab/pull/1) · [PR #2](https://github.com/lois4801/pytorch-lora-llm-finetuning-lab/pull/2) | Cobalt Sapphire & Electric Coral<br>[Banner](https://github.com/lois4801/pytorch-lora-llm-finetuning-lab/blob/main/docs/banner.svg) · [Animated architecture](https://github.com/lois4801/pytorch-lora-llm-finetuning-lab/blob/main/docs/architecture.gif) |
| [classical-ml-ranking-forecasting-anomaly](https://github.com/lois4801/classical-ml-ranking-forecasting-anomaly)<br>`ML, AI` (Domain 6) | 95.60% coverage; Ruff and mypy clean across Python 3.10-3.12; pairwise ranking NDCG@10 0.9415; residual ensemble forecasting MAE 3.7227; anomaly detection PR-AUC 0.9907 | [PR #1](https://github.com/lois4801/classical-ml-ranking-forecasting-anomaly/pull/1) · [PR #2](https://github.com/lois4801/classical-ml-ranking-forecasting-anomaly/pull/2) | Deep Emerald & Warm Gold<br>[Banner](https://github.com/lois4801/classical-ml-ranking-forecasting-anomaly/blob/main/docs/banner.svg) · [Animated architecture](https://github.com/lois4801/classical-ml-ranking-forecasting-anomaly/blob/main/docs/architecture.gif) |

The commercial Lodeeka applications stay private. These public repositories contain the generic utility layer only, with no private Lodeeka source code, credentials, or customer data.

---

## 4B. Earlier Analytics, GIS, Business Intelligence, and AWS Projects

These **6 earlier public projects** demonstrate Geographic Information System (GIS), data analytics, Business Intelligence (BI), safety analysis, and Amazon Web Services (AWS) work. They are listed separately from the 37 proof repositories above.

| Earlier public repository | What it demonstrates |
| --- | --- |
| [**Geospatial.Data-Projects_and_Journey**](https://github.com/lois4801/Geospatial.Data-Projects_and_Journey) | Geographic Information System (GIS) projects: watershed delineation, Nova Scotia temperature interpolation, ArcPy geoprocessing, and fire hydrant inspection |
| [**HR_Analysis--SQLtoPOWERBI**](https://github.com/lois4801/HR_Analysis--SQLtoPOWERBI) | Human Resources (HR) analysis: 22,215 records cleaned in MySQL and visualized across three Power BI dashboards |
| [**Altor.Pizza-ER.Modeling.and.Schema-to-GoogleLookerStudio**](https://github.com/lois4801/Altor.Pizza-ER.Modeling.and.Schema-to-GoogleLookerStudio) | Pizzeria business analysis: Entity-Relationship (ER) modeling, a MySQL schema, and a Google Looker Studio pipeline |
| [**Bike.Store.Performance.Analysis--Excel.PowerQuery-To-ExcelVisualization**](https://github.com/lois4801/Bike.Store.Performance.Analysis--Excel.PowerQuery-To-ExcelVisualization) | Bike store performance analysis: 1,026 records processed with Excel and Power Query, plus a Pivot dashboard |
| [**AWS.Cloud.Projects**](https://github.com/lois4801/AWS.Cloud.Projects) | Amazon Web Services (AWS) cloud projects |
| [**SIF_Project-Safety-AI**](https://github.com/lois4801/SIF_Project-Safety-AI) | Serious Injury and Fatality (SIF) safety project analyzing hazard and risk factors for prevention |

---

## 4C. Architecture Trade-Offs & Production Failure Modes

Senior reviewers often ask why a design was chosen, what broke after release, and how it was fixed. This section summarizes the main trade-offs behind the public proof repositories and the deterministic fixes used for common production failure modes.

### Retrieval-Augmented Generation (RAG) vs. Fine-Tuning vs. Prompting

| Approach | Best when | Main trade-off | Cost and maintenance |
| --- | --- | --- | --- |
| Prompting (instructions and few-shot examples) | The task is well defined and the needed facts already fit in the prompt | Fastest to ship, but limited by context size and can drift on edge cases | Lowest upfront cost; prompt versions must be tracked and evaluated |
| Retrieval-Augmented Generation (RAG) | Answers must cite current, private, or frequently changing documents | Adds retrieval latency and depends on chunking, indexing, and ranking quality | Moderate cost; re-indexing is cheaper than retraining when knowledge changes |
| Fine-tuning, including Low-Rank Adaptation (LoRA) | The model must learn a stable style, format, or domain vocabulary | Improves consistency, but new facts still require retraining and evaluation | Highest upfront cost; needs dataset lineage, evaluation gates, and rollback |

**Decision rule used across these repositories:** start with prompting plus a golden evaluation set, add RAG when answers must be grounded in changing documents, and fine-tune only when prompting and retrieval cannot reach the required format or quality. Hybrid designs are common: RAG supplies facts, and a small adapter enforces output format.

### Semantic Caching Trade-Offs

| Benefit | Risk | Mitigation |
| --- | --- | --- |
| Lower latency and model spend for repeated or paraphrased questions | A loose similarity threshold can return a cached answer for a different question | Set the similarity threshold from an evaluation set, and include tenant, language, and prompt version in the cache key |
| Absorbs traffic spikes | Stale answers after a document or policy update | Version the cache namespace and invalidate it when source documents or prompts change |
| Protects downstream model providers | Cached Personal Information (PII) could leak across users | Redact PII before caching and scope cache entries per tenant |

### Real-Time Voice: Latency vs. Accuracy

| Choice | Latency effect | Accuracy effect |
| --- | --- | --- |
| Smaller streaming speech model | Faster first audio response | More errors on accents, numbers, and names |
| Larger speech model | Higher transcription delay | Better accuracy on difficult audio |
| Early turn-taking (short silence threshold) | Feels more responsive | Can cut off customers who pause mid-sentence |
| Longer end-of-turn detection | Slightly slower replies | Fewer interruptions and better intent capture |

**Balance used:** stream partial transcripts, confirm critical values such as dates, phone numbers, and booking references, and measure time-to-first-token (TTFT) and p95 latency alongside task success so speed never hides accuracy loss.

### Production Failure Modes and Deterministic Fixes

| Failure mode | What happened | Deterministic fix |
| --- | --- | --- |
| Ungrounded answer | The model stated a number or policy that was not in the approved sources | Check each answer sentence against source text and reject unsupported numbers before responding |
| Prompt injection through retrieved text | A document contained instructions that tried to override system rules | Treat retrieved content as untrusted data, sanitize it, and apply guardrail checks before and after generation |
| Personal information in prompts or logs | Customer identifiers reached model calls or logs | Redact PII before any model call, including Arabic-Indic digits, and store only masked audit records |
| Provider timeout or outage | One model provider slowed down or failed | Use timeouts, retries with backoff, circuit breakers, and failover to a secondary provider or grounded fallback |
| Schema drift in structured output | The model returned JSON missing required fields | Validate against a schema and run a bounded deterministic repair loop before failing closed |
| Silent quality regression after a model change | A new model version reduced evaluation pass rates | Gate releases on evaluation thresholds, run shadow or canary evaluation, and keep one-click rollback to the previous version |
| Data drift | Live inputs moved away from the training distribution | Monitor Population Stability Index (PSI) drift and trigger review or retraining when thresholds are crossed |
| Broken README images | An unescaped ampersand made Scalable Vector Graphics (SVG) banners invalid XML | Escape every ampersand as an XML entity and validate every SVG with a strict XML parser in Continuous Integration (CI) |
| Cost overrun | Traffic growth or always-on infrastructure exceeded the monthly budget | Enforce budget alerts, cost ceilings, and tagging in Infrastructure-as-Code (IaC) policy checks |

---

## 5. Agile & Scrum Delivery Evidence

- **Live Agile Delivery & Release Log**: [engrjaylois.lodeeka.com/#agile-delivery](https://engrjaylois.lodeeka.com/#agile-delivery) — numbered Sprints 1–7, interactive status filters, Feedback-to-Feature loop cards, and Definition of Done checklist (**36/36** automated Hub tests).
- **Sanitized Public Sprint Board**: [Notion Sprint Board](https://app.notion.com/p/4476084bf28d817cb4c4d323838fe22a) — backlog, sprint goals, acceptance criteria, and shipped release records.

---

## 6. Pull Request (PR) Breakdown of This Repository

This flagship hub was built and expanded through small, single-responsibility Pull Requests:

| Pull Request | Scope | Key Files |
| --- | --- | --- |
| [**PR #1 — Typed 12-Domain Dossier Schema & Catalog**](https://github.com/lois4801/ai-engineering-proof-hub/pull/1) | Strict Python dataclasses, HTTPS URL validation, and the complete 12-domain JSON catalog | `src/proof_hub/schemas.py`, `data/technical_proof_dossier.json`, `tests/test_schemas.py` |
| [**PR #2 — Verifier Engine, Invariants & Role-Filtered CLI**](https://github.com/lois4801/ai-engineering-proof-hub/pull/2) | 12-domain completeness verifier, branding/privacy invariant checks, Markdown matrix renderer, and CLI | `src/proof_hub/verifier.py`, `src/proof_hub/cli.py`, `tests/test_verifier_cli.py` |
| [**PR #3 — Studio-Grade Animated Architecture & Workflow GIFs**](https://github.com/lois4801/ai-engineering-proof-hub/pull/3) | 3 high-resolution animated visual walkthroughs (ecosystem flow, Agile/Scrum loop, role decision tree) | `assets/lodeeka-ecosystem-flow.gif`, `assets/agile-scrum-pr-workflow.gif`, `assets/recruiter-proof-decision-tree.gif` |
| [**PR #4 — Executive Technical Proof Dossier README & CI Gate**](https://github.com/lois4801/ai-engineering-proof-hub/pull/4) | Full recruiter-ready walkthrough, 12-domain matrix, plain-English GIF explanations, and automated README CI check | `README.md`, `.github/workflows/ci.yml`, `tests/test_verifier_cli.py` |

---

## 7. Quickstart & Local Verification CLI

```bash
git clone https://github.com/lois4801/ai-engineering-proof-hub.git
cd ai-engineering-proof-hub
pip install -e ".[dev]"
pytest -v
```

Run the deterministic Command-Line Interface (CLI) to verify dossier completeness and render role-filtered proof tables:

```bash
# Verify all 12 domains, 4 utility repos, honest scope notes, and README invariants
proof-hub verify --check-readme README.md

# Emit machine-readable JSON verification output
proof-hub verify --json

# Render a role-filtered proof matrix (All, AI, ML, FDE, Gen AI, SWE)
proof-hub matrix --role AI
proof-hub matrix --role ML
proof-hub matrix --role SWE
```

---

## License

MIT License — Copyright (c) 2026 **Jay Lois**.
