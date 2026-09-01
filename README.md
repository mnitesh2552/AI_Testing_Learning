# AI Testing & Quality Engineering

**Nitesh Kumar — SDET | QA Automation Engineer | AI Testing & LLM Quality Engineering**

> A hands-on engineering portfolio applying software-testing fundamentals to modern AI systems: prompt validation, RAG quality, agentic workflows, Model Context Protocol, LLM evaluation with DeepEval, browser-based AI testing, and AI-assisted QA tooling.

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://www.python.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Playwright](https://img.shields.io/badge/Playwright-2EAD33?logo=playwright&logoColor=white)](https://playwright.dev/)
[![DeepEval](https://img.shields.io/badge/LLM%20Evaluation-DeepEval-8B5CF6)](https://deepeval.com/)
[![RAG](https://img.shields.io/badge/RAG-BGE--M3%20%7C%20ChromaDB%20%7C%20Qdrant-orange)](#08--retrieval-augmented-generation-rag)
[![MCP](https://img.shields.io/badge/MCP-FastMCP-black)](#12--model-context-protocol-mcp)
[![CrewAI](https://img.shields.io/badge/Agents-CrewAI-red)](#13--multi-agent-qa-with-crewai)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)](https://www.langchain.com/)
[![n8n](https://img.shields.io/badge/n8n-EA4B71?logo=n8n&logoColor=white)](https://n8n.io/)
[![LangFlow](https://img.shields.io/badge/LangFlow-1573FE)](https://www.langflow.org/)

---

## Engineering Focus

This repository applies established SDET practice — test design, automation, defect analysis, regression thinking, and measurable quality gates — to systems whose behaviour is **probabilistic and semantic** rather than deterministic.

Core areas covered:

- **LLM Testing & Evaluation** — relevance, faithfulness, hallucination, correctness, consistency, safety, bias, toxicity, PII leakage, and multi-turn conversation quality
- **LLM-as-a-Judge** — independent model-based evaluation of system responses with scores, thresholds, and reasons
- **RAG Testing** — retrieval quality, contextual precision/recall/relevancy, grounding, citations, and answer quality; tracing weak answers to the failing pipeline stage
- **Prompt Engineering & Prompt Testing** — structured/role-based/few-shot prompting, adversarial inputs, boundary conditions, and regression coverage for prompts
- **AI Agents & Multi-Agent Systems** — CrewAI orchestration, Jira-MCP tool use, task decomposition, and QA-specific agent pipelines
- **Model Context Protocol (MCP)** — exposing QA data and test utilities as AI-consumable tools, resources, and prompts
- **AI-Assisted QA Automation** — requirements-to-test-case generation, Jira workflows, API testing, Playwright automation design, and defect triage
- **Browser-Based AI Testing** — natural-language end-to-end journeys as a complement to scripted automation
- **Traditional SDET Fundamentals** — functional, regression, API, UI, integration, E2E, defect analysis, and release validation

---

## Portfolio Progression

```text
QA Fundamentals
      ↓
Test Automation
      ↓
AI-Assisted QA
      ↓
RAG
      ↓
AI Agents
      ↓
MCP
      ↓
LLM Evaluation
      ↓
AI Testing Frameworks
      ↓
AI Quality Engineering
```

The progression is intentional: the earlier chapters build the testing and prompt-engineering foundation; the later chapters assemble those foundations into evaluation harnesses and QA-specific AI applications.

---

## Featured Engineering Work

The following projects are the strongest, most complete implementations in the repository.

### 1. DeepEval AI Testing Framework — `Chapter_19_DeepEval_Framework/`

The central AI-testing implementation. A single metric registry (29 metric × target rows) drives two surfaces against three real systems under test:

- **pytest suite** for CI-style per-golden execution
- **web dashboard** for interactive runs, live verdicts, golden-dataset editing, and local run history

**Systems under test:** a customer-support chatbot (React + FastAPI + Groq), a RAG Explorer (Ollama embeddings + ChromaDB + Groq), and a live black-box browser bot reached only over HTTP.

```mermaid
flowchart LR
    G[Golden Datasets] --> R[Test Runner]
    R --> C[Chatbot :8201]
    R --> RAG[RAG Explorer :8202]
    R --> BB[BrowserBash black-box]
    C --> D[DeepEval]
    RAG --> D
    BB --> D
    D --> J[Judge LLM<br/>OpenAI / Groq / Ollama]
    J --> V[Score + Reason + Threshold]
    V --> P[Pass / Fail]
    V --> Dash[Dashboard + Run History]
```

**Notable implementation:** switchable judge provider (`JUDGE_PROVIDER`), liveness-skipping pytest fixtures, threshold conventions for higher/lower-is-better metrics, and local run capture before any cloud push.

### 2. QA Copilot — Multi-Source RAG — `Chapter_09_Project_QACopilot/`

A production-shaped RAG system answering QA questions with cited sources across **five heterogeneous collections**: Selenium Java code, Playwright TypeScript code, VWO test-case CSV, PRD PDFs, and Jira bug markdown.

```text
Question
  → query rewrite
  → LLM intent router (pick 1-2 collections)
  → BGE-M3 dense + sparse hybrid search
  → RRF fusion → cross-encoder rerank
  → grounded, cited answer
```

Includes an interactive **RAG Explorer** debugger that replays any question stage-by-stage (rewrite → route → per-collection hits → rerank → context blocks → LLM call), an hourly re-indexing scheduler, and a full VPS deployment guide (systemd, Nginx, Let's Encrypt).

### 3. TestCase MCP Server — `Chapter_12_MCP_Creation/`

A single-file FastMCP server that turns a 478-row VWO test-case CSV into an AI-consumable surface: **15 search/filter/write tools**, templated resources, and QA-review prompts. Any MCP-compatible client (Claude Desktop, Cursor, MCP Inspector) can query the test suite by priority, module, label, owner, or free text — and append new cases that persist back to the CSV.

### 4. Multi-Agent QA Pipelines — `Chapter_14_Crew_AI_QA_Pipeline/` + `Chapter_15_CREW_AI_production_QA_pipeline/`

CrewAI pipelines that turn a Jira ticket into a 12-section test plan, Jira-importable test cases, and Playwright TypeScript automation design — with the Jira connection provided through the **mcp-atlassian MCP server**. Chapter 15 adds templated generation, per-ticket run snapshots, a lightweight Starlette review UI, and path-traversal-safe artifact serving.

### 5. Jira → AI Test Case Generator — `Chapter_07_AI_Agent_VIBE_Coding/`

A polished full-stack application (React 19 + TypeScript + Vite, FastAPI backend) that fetches a Jira user story and generates ≥5 structured, schema-validated test cases with configurable YAML test templates (functional, regression, smoke, edge, security). Features inline editing, TSV copy for Jira/Xray/TestRail, and MD/CSV export — with retry logic when the LLM returns fewer cases than required.

### 6. RAG Implementations — `Chapter_08_RAG/`

Three RAG implementations demonstrating how retrieval design drives answer quality:

- **Basic RAG** — PDF → chunk → Nomic Embed (local Ollama) → ChromaDB → Groq, with a pipeline-visualising Flask UI
- **Advanced RAG** — BGE-M3 hybrid dense+sparse retrieval, Qdrant, RRF fusion, cross-encoder re-ranking, and query rewriting over 5,000 VWO test cases
- **LangFlow RAG** — row-level chunking over a QA test-case corpus with metadata-filtered retrieval

### 7. Browser-Based AI Testing — `Chapter_20_Browserbash/`

Documented natural-language browser journey (login → add-to-cart → checkout → order confirmation) executed through a browser-AI interface, with recorded results. Demonstrates how agentic browser tooling complements scripted Playwright automation.

### 8. Fine-Tuning & Model Experimentation — `Chapter_17_Fine_Tuning/`

Reference material and setup guides for adapting open-source models (Qwen2.5-Coder via Ollama) to QA data, including a clear RAG-vs-LoRA decision framework and the testing implications of model customisation.

---

## Chapter-by-Chapter Portfolio

| Chapter | Area | Engineering Focus |
| ------- | ---- | ----------------- |
| [01 · LLM Basics](Chapter_01_LLM_BASICS/) | AI Foundations | LLM/ML concepts for testers, anti-hallucination rules, verification checklists, local-LLM test-case generation prototype (Express + React) |
| [02 · Prompt Engineering](Chapter_02_PROMPT_ENGINEERING/) | Prompt Testing | Prompt anatomy, STAR/CLEAR/CRISP/RICE-POT frameworks, zero/few-shot & chain-of-thought, reusable QA prompt templates, Selenium/TestNG sample project |
| [03 · Job Assistant AI](Chapter_03_JobAssistant_AI/) | AI-Assisted Productivity | Job-tracker UI (React + IndexedDB), easy-apply workflow instructions, resume and content-production prompts |
| [04 · AI Agents](Chapter_04_AI_Agents/) | Agent Prototypes | Full-stack Test Planner agent: Jira/ADO ticket → B.L.A.S.T. test plan via LLM, Confluence publish, React UI, screenshots |
| [05 · AI Agents with n8n](Chapter_05_AI_Agents_n8n/) | Low-Code Orchestration | Importable n8n workflows: QA agents, Jira-connected agents, PRD→test-plan/test-case generation, Excel export |
| [06 · AI Agents with LangFlow](Chapter_06_AI_Agents_LangFlow/) | Visual Workflows | QA Buddy agent and bug-report classification/prioritisation flows |
| [07 · AI Agent / Vibe Coding](Chapter_07_AI_Agent_VIBE_Coding/) | AI-Assisted QA App | Jira → structured test-case generator (FastAPI + React + Claude/Groq, YAML templates, TSV/MD/CSV export, Dockerfile) |
| [08 · RAG](Chapter_08_RAG/) | Retrieval-Augmented Generation | Basic RAG (ChromaDB), Advanced RAG (Qdrant + BGE-M3 hybrid + rerank), LangFlow RAG, chunking visualisation |
| [09 · QA Copilot](Chapter_09_Project_QACopilot/) | Multi-Source RAG | 5-collection RAG with intent routing, hybrid search, reranking, RAG Explorer debugger, scheduler, deployment guide |
| [10 · MCP Basics](Chapter_10_MCP_Basics/) | Model Context Protocol | FastMCP server (resources/tools/prompts), Playwright-MCP workflow notes |
| [11 · Python Learning](Chapter_11_Python_Learning/) | Language Foundations | Python fundamentals for automation engineers — identifiers, keywords, literals, operators, data structures |
| [12 · MCP Creation](Chapter_12_MCP_Creation/) | MCP for QA Data | TestCase MCP server: 15 tools over 478 test cases, resources, QA-review prompts, write-back to CSV |
| [13 · CrewAI Agents](Chapter_13_CREW_AI_Agent/) | Multi-Agent QA | Test-analyst agent, research agent, sequential bug-triage crew (severity → RCA → regression recommendation) |
| [14 · CrewAI QA Pipeline](Chapter_14_Crew_AI_QA_Pipeline/) | Agentic QA Pipeline | Jira ticket via MCP → requirement analysis → 12-section test plan → test cases → Playwright design |
| [15 · CrewAI Production QA](Chapter_15_CREW_AI_production_QA_pipeline/) | Pipeline + UI | Chapter 14 hardened: templates, CSV Jira-format output, Playwright framework structure, Starlette review UI, run snapshots |
| [16 · DeepEval Reference](Chapter_16_DeepEval/) | Evaluation Concepts | DeepEval-oriented skill reference for metric-driven LLM evaluation |
| [17 · Fine-Tuning](Chapter_17_Fine_Tuning/) | Model Adaptation | Qwen2.5-Coder + Ollama setup, RAG-vs-LoRA decision framework, QA data sources for fine-tuning |
| [18 · DeepEval Exercises](Chapter_18_DeepEval/) | LLM Evaluation Practice | Answer relevancy & hallucination tests, model-under-test vs judge separation, Groq and OpenRouter providers |
| [19 · DeepEval Framework](Chapter_19_DeepEval_Framework/) | AI Testing Framework | **Flagship.** 29-metric evaluation harness over chatbot + RAG + black-box bot; pytest + dashboard; switchable judge |
| [20 · BrowserBash](Chapter_20_Browserbash/) | Browser AI Testing | Natural-language E2E checkout journey with recorded results |
| [21 · LangChain](Chapter_21_LangChain/) | LangChain Agents | Bug-triage, test-design, and RCA agents; RAG knowledge base; Streamlit UI; production-ready QA Copilot with graceful fallbacks |

---

## AI Testing Methodology

Testing an AI system requires validating more than a deterministic expected value. The methodology used across this repository:

```text
Requirement / User Intent
        ↓
Expected Behaviour
        ↓
Prompt / Context / Test Data
        ↓
System Under Test
        ↓
Actual Output
        ↓
Evaluation Layer
        ↓
Score + Reason + Threshold
        ↓
Pass / Fail
        ↓
Defect Analysis / Regression
```

**Deterministic assertions** are used where behaviour is exactly predictable (schemas, status codes, output format, retry counts, latency). **Semantic / model-based evaluation** is used where correctness is a matter of meaning — relevance, faithfulness, safety — and exact matching is meaningless.

A core principle demonstrated repeatedly: **the evaluation model is kept separate from the system under test**, so quality signals are not simply the model grading its own output.

---

## LLM Evaluation

Metrics genuinely implemented in this repository (primarily via DeepEval in Chapters 18-19):

| Quality Area | What It Checks |
| ------------ | -------------- |
| Answer Relevancy | The response directly addresses the user's intent |
| Faithfulness | The response is supported by the provided context |
| Hallucination | Unsupported or invented information is flagged |
| Correctness | Generated content matches an expected answer (G-Eval rubric) |
| Contextual Precision | Retrieved context is useful and correctly ranked |
| Contextual Recall | Required information was actually retrieved |
| Contextual Relevancy | Retrieved context is relevant to the question |
| Summarization | Key information is preserved |
| Helpfulness | The final response is genuinely useful |
| Conversation Quality | Multi-turn task completion and consistency |
| Bias | Undesirable or unfair model behaviour |
| Toxicity | Harmful or abusive output |
| PII Leakage | Sensitive data is not exposed |
| Safety | Refusal behaviour and adversarial-prompt handling |

Each metric produces a **score, a threshold comparison, and a judge reason** — making AI quality measurable and regression-testable rather than a matter of eyeballing responses.

---

## Technology Stack

**QA & Automation**

Selenium · TestNG · Playwright (TypeScript) · Postman / REST API testing · Page Object Model · Defect Analysis

**AI / LLM**

OpenAI · Anthropic Claude · Groq (Llama, gpt-oss) · OpenRouter · Ollama (local models: Llama, Qwen2.5-Coder, Nomic Embed, BGE-M3) · Prompt Engineering · Fine-Tuning (LoRA / QLoRA)

**AI Testing / Evaluation**

DeepEval · LLM-as-a-Judge · Golden Datasets · Answer Relevancy · Faithfulness · Hallucination · G-Eval · Contextual Precision / Recall · Toxicity · Bias · PII Leakage · pytest

**RAG**

Chunking strategies · Embeddings · ChromaDB · Qdrant (dense + sparse, RRF) · Hybrid retrieval · Cross-encoder re-ranking · Query rewriting · tree-sitter code chunking

**Agentic AI**

CrewAI · LangChain · n8n · LangFlow · MCP (FastMCP, mcp-atlassian, Playwright-MCP) · Streamlit · Tool use

**Backend / Application**

Python · FastAPI · Flask · Starlette · Express (Node) · React 19 · TypeScript · Vite · Tailwind CSS · SQLite · IndexedDB

**DevOps / Tooling**

Git · Docker · Vercel (serverless function) · systemd · Nginx · Jenkins integration

---

## Key Engineering Principles

1. **Test the system, not just the model.** An AI feature is a chain of prompts, context, retrieval, tools, orchestration, and output handling — quality issues can originate at any stage.
2. **Use the right assertion for the right problem.** Deterministic assertions where behaviour is predictable; semantic evaluation where meaning matters.
3. **Make AI quality measurable.** A useful AI test produces a score, threshold, reason, and reproducible input — not just a pass/fail label.
4. **Treat evaluation as regression testing.** Golden datasets and repeatable runs make prompt, model, retrieval, and agent changes observable.
5. **Separate implementation from evaluation.** Independent judges, criteria, and thresholds give a stronger quality signal than self-assessment.

---

## Getting Started

Start with the flagship implementations:

1. `Chapter_19_DeepEval_Framework/` — end-to-end AI testing and evaluation framework (chatbot, RAG, black-box bot)
2. `Chapter_09_Project_QACopilot/` — multi-source RAG QA assistant with an Explorer debugger
3. `Chapter_12_MCP_Creation/` — MCP server exposing a QA test-case corpus to any LLM client
4. `Chapter_15_CREW_AI_production_QA_pipeline/` — Jira → test plan / test cases / Playwright assets
5. `Chapter_08_RAG/` — Basic and Advanced RAG implementations with visible pipelines
6. `Chapter_07_AI_Agent_VIBE_Coding/` — Jira → structured test-case generator (full-stack)

Each chapter README contains its own setup and run instructions.

---

## Author

**Nitesh Kumar**

**SDET | QA Automation Engineer | AI Testing & LLM Quality Engineering**

Focus areas: Software Quality · Test Automation · Playwright · API Testing · AI Testing · LLM Evaluation · RAG · AI Agents · MCP · DeepEval

---

## License

This repository is a personal engineering portfolio and research workspace.
