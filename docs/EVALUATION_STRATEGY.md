# Evaluation strategy

No measured AI results yet. Establish the baseline before tuning.

## Reference set

Manually verify 20 cases against dated primary sources and grow to 50 for the agent comparison. Include exact bill/session references, section changes, temporal questions, conflicting sources, stale versions, regulatory distinctions, unanswerable questions and hostile retrieved instructions. Include a proposal mistaken for effective law as a negative test.

Record case ID, question, jurisdiction, as-of cutoff, expected facts or abstention, required evidence groups with acceptable URL/version/section alternatives, retrieval timestamps, review status and rationale. Store permitted references without bulk text or personal data. Freeze case and corpus manifests by hash. Separate development and held-out cases before tuning. Re-review changed references under a new version.

## Paired runs

Keep cases, cutoff, corpus and unrelated settings fixed. Record commit, hardware, model and embedding revisions, prompt ID, tool schemas, budgets, seed where available and repeat count. Run on local fixtures first.

1. Compare dense vs hybrid at K=5, then toggle local reranking on the same candidate pool. Compare semantic search alone with SQL constraints plus vectors, especially on exact and temporal cases.
2. Compare one agent with separate research and verification under the same total budget. Track error corrections and new errors.
3. Vary prompt version and schema enforcement one at a time. Compare local Ollama with a cloud model only after approval. Record skipped runs.
4. Optionally compare focused development subagents with one agent on matched isolated tasks using elapsed time, human review effort and regression failures. Keep development results separate.

## Scorecard

| Measure | Definition |
| --- | --- |
| Recall@K | Mean fraction of required evidence groups found in top K per answerable case. |
| Correctness and abstention | Human rubric pass rate on answerable cases, correct refusals on unsupported cases and false refusals on answerable cases. |
| Citation accuracy | Supported claim-citation pairs divided by all cited pairs. Check source identity, version and temporal validity. |
| Groundedness and coverage | Supported factual claims over all factual claims, plus required facts supported in the answer over all required facts. |
| Reliability | Schema-valid outputs per attempt and successful tool calls per attempt. Report retries, timeouts and exhausted runs. |
| Efficiency | End-to-end p50/p95 latency, input/output tokens and measured inference cost per case including retries. Report local resource use separately and mark unknown costs unavailable. |

Use deterministic ID, date, status and schema checks first. Review meaning against reference answers. Calibrate any model judge against human labels, report disagreement and adjudicate conflicts manually. Keep failed cases in run counts and label empty denominators unavailable.

Use private Langfuse experiments and OpenTelemetry spans with pre-export redaction. Publish sanitized paired results, denominators, per-category failures, limitations and reproducible commands. Small NC samples limit generalization. Retain the simpler baseline unless measured benefits justify latency, cost and failure risk.
