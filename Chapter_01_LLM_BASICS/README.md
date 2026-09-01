# LLM Foundations for Test Engineering

Reference material and a local-LLM test-generation prototype that establish the testing concepts used throughout this repository.

## Contents

- LLM, ML, and model-behaviour reference notes
- Prompt verification, anti-hallucination, and QA checklists
- PRD-to-test-case guides and practical exercises
- `Project_01_LocalLLMTestGenerator_Antigravity/`: React/TypeScript and Node/TypeScript prototype for generating test artifacts with a local or hosted LLM
- `Selenium to Playwright Conversion.md`: agent-assisted migration notes for converting a Selenium framework to Playwright

## Projects

### Local LLM Test Generator (Antigravity)

A full-stack prototype (Express + TypeScript backend, React + Vite + Tailwind frontend) that generates structured test cases in a Jira-style format from a free-text requirement. It supports four providers — Ollama (local), OpenAI, Groq, and Claude — with provider keys stored in a local SQLite database.

```text
Requirement text
      ↓
Provider selection (Ollama / OpenAI / Groq / Claude)
      ↓
LLM generation with a strict Jira-ticket system prompt
      ↓
Structured test cases (Summary / Type / Description / Steps / Expected / Priority)
```

**Run locally:**

```bash
# backend
cd Project_01_LocalLLMTestGenerator_Antigravity/backend
npm install
cp .env.example .env     # add provider keys you want to use
npm run dev              # http://localhost:3001

# frontend (separate terminal)
cd ../frontend
npm install
npm run dev              # http://localhost:5173
```

## QA relevance

The chapter focuses on treating a model response as a testable system output: define expected behaviour, supply controlled context, evaluate unsupported claims, and review generated test cases before adoption. The anti-hallucination rules and verification checklists encode this review discipline.
