# CrewAI QA Pipeline with Review UI

An application-oriented extension of the Jira MCP QA pipeline. It orchestrates ticket analysis and test-artifact generation, then presents captured output through a lightweight Starlette UI.

## Workflow

```text
Ticket IDs
  -> CrewAI + Jira MCP orchestration
  -> test plan, CSV test cases, and automation assets
  -> per-ticket run snapshot
  -> browser review interface
```

## Key components

- `crew.py`: agent and task orchestration
- `main.py`: command-line entry point
- `PROMPTS.md` and `templates/testplan.md`: reusable generation guidance
- `ui/app.py`: Starlette application that runs tickets, snapshots output, previews CSV/Markdown, and blocks path traversal when serving artifacts
- `docs/ARCHITECTURE.html`: implementation architecture reference

## QA relevance

The project focuses on producing inspectable QA artifacts rather than a chat response alone. Its run snapshots make it easier to review outputs by ticket and compare what was generated.

## Runtime notes

No requirements file, `.env.example`, or MCP configuration is included, although the source imports CrewAI, Starlette, Jinja2, and dotenv. These missing runtime assets should be supplied before treating the project as runnable.
