# LangChain QA Agents and QA Copilot

Python and Streamlit implementations that apply LangChain to QA triage, test design, root-cause analysis, and RAG-grounded assistance.

## Components

- Bug-triage, test-designer, and RCA agent examples across local and production-oriented variants
- `rag/`: ingestion, Jira-source, and Chroma knowledge-base modules
- `src/app.py`: Streamlit triage UI with local settings and knowledge-base rebuild controls
- `src/QACopilot_Final/`: CLI/UI core that routes requests to triage, design, or RCA capabilities
- Sample bug reports, test-case CSV, prompt/design documentation, and an HTML architecture reference

## QA relevance

The chapter combines deterministic QA artefacts (bug reports and test cases) with RAG-backed model decisions. It provides a useful boundary for evaluating both retrieval quality and the quality of downstream triage or test-design output.

## Runtime notes

`requirements.txt` pins the LangChain, provider, ChromaDB, Streamlit, and Ollama dependencies. A local `.env` is expected by the applications but an `.env.example` is not provided. Jira access and provider credentials must be configured locally.
