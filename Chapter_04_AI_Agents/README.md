# AI Agent: Test Plan Generation

A full-stack prototype that retrieves a Jira or Azure DevOps work item and uses an LLM to generate a structured B.L.A.S.T. test plan in Markdown.

## Workflow

```text
Jira or Azure DevOps work item
        -> credential validation and fetch
        -> requirement context
        -> LLM test-plan generation
        -> Markdown preview or export
```

## Implementation

- Express API for Jira and Azure DevOps connectivity and document generation
- React/Vite frontend for provider configuration and generated-plan review
- Ollama, Groq, and Grok provider branches in the API
- Architecture SOPs for ticket retrieval, LLM generation, and document generation
- UI screenshots and a sample generated plan

## QA relevance

The prototype applies agentic orchestration to requirement analysis while preserving a reviewable Markdown artifact. Jira/ADO credentials and generated output should be validated by a QA owner before use.

## Runtime notes

The project contains independent root and frontend Node manifests. The backend reads Jira/ADO credentials from request bodies (session-scoped, not stored); supply credentials only through local, untracked configuration.
