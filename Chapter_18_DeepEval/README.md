# DeepEval Metric Exercises

Focused Python examples that introduce automated LLM evaluation with DeepEval.

## Included exercises

- Answer relevancy and hallucination checks using an `LLMTestCase`
- Comparison of a model under test with a separately configured judge model
- OpenRouter-based judge configuration example

## QA relevance

The examples show the transition from manual review to threshold-based, semantic evaluation. They distinguish the system response from the evaluation model and use metrics appropriate to non-deterministic LLM output.

## Runtime notes

The source imports `deepeval` and provider SDKs but no dependency manifest or environment template is included. API keys and judge-model selection must be configured locally.
