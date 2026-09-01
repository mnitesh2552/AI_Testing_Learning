# CrewAI + Jira MCP QA Pipeline

A multi-agent pipeline that turns a Jira ticket into QA planning and automation-design artifacts.

## Workflow

```text
Jira ticket via MCP
  -> requirement analysis
  -> twelve-section test plan
  -> Jira-importable test cases
  -> Playwright-oriented automation design
```

## Implementation

`crew.py` defines the agents and task dependencies; `main.py` supplies the ticket identifier and starts the crew. The task chain writes generated artifacts to the project output path.

## QA relevance

The pipeline demonstrates traceable task handoff between analysis, planning, test design, and automation recommendations. Generated artifacts are drafts and should be reviewed against acceptance criteria and existing regression coverage.

## Runtime notes

This chapter does not include a dependency manifest, MCP server configuration, environment template, or committed output directory. Those runtime prerequisites cannot be reconstructed safely from the available files.
