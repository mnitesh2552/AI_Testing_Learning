# AI-Assisted Job and Content Workflows

This chapter groups practical AI-assisted productivity workflows: a browser-based job tracker, prompt assets for job-application preparation, and content-production examples.

## Components

- `JobTrackerAI/`: Vite, React, and TypeScript job-tracking UI with Kanban-style components, job cards, modal editing, and local data utilities
- `EasyApplyAgent/`: workflow instructions for assisted job applications
- `ResumeFixes/`: prompt assets for resume refinement
- `LinekedInContent/`: LinkedIn, Medium, and image-prompt examples

## Engineering relevance

The chapter demonstrates applying prompt structure and UI state management to operational workflows. It is adjacent to, rather than a replacement for, QA automation work.

## Runtime notes

The tracker has a `package.json` and lock file. `EasyApplyAgent/.env` is a gitignored credentials template — copy it and supply your own values; never commit real credentials.
