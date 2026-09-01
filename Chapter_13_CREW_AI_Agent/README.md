# CrewAI QA Agent Experiments

Python examples of specialised CrewAI agents for requirement analysis, research, and bug triage.

## Included implementations

- Test-analyst agent that drafts test cases from a feature description
- Research and writing agent example
- Sequential bug-triage crew: severity classification, likely root-cause investigation, and regression-test recommendations

## QA relevance

The bug-triage example mirrors a practical QA handoff: classify the report, identify likely affected layers, then recommend verification and regression coverage. The implementations use Groq-compatible model calls and Jira REST access through environment variables.

## Runtime notes

No `requirements.txt` or `.env.example` is present. Dependencies and credentials must be established locally before execution; the code should be reviewed for its hard-coded sample Jira identifiers before use.
