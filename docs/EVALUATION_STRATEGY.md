# Evaluation strategy

No measured AI results yet. Establish the baseline before tuning.

## Reference set

Manually verify 20 cases against dated primary sources and grow to 50 for the agent comparison. Include exact bill/session references, section changes, temporal questions, conflicting sources, stale versions, regulatory distinctions, unanswerable questions and hostile retrieved instructions. Include a proposal mistaken for effective law as a negative test.

Record case ID, question, jurisdiction, as-of cutoff, expected facts or abstention, required evidence groups with acceptable URL/version/section alternatives, retrieval timestamps, review status and rationale. Store permitted references without bulk text or personal data. Freeze case and corpus manifests by hash. Separate development and held-out cases before tuning. Re-review changed references under a new version.

## Paired runs

Keep cases, cutoff, corpus and unrelated settings fixed. Record commit, hardware, model and embedding revisions, prompt ID, tool schemas, budgets, seed where available and repeat count. Run on local fixtures first.

1. Compare dense Qdrant search with dense plus sparse hybrid search at K=5. Then toggle a local reranker over identical candidate sets.
2. Compare SQL-only, vector-only and combined retrieval on the same questions, including exact IDs and temporal constraints. Map rows and chunks to the same evidence groups.
3. Compare one researcher with separate research and verification under equal total budgets. Count corrected and introduced errors. Single-agent results stay offline.
4. Compare a large shared context with focused specialist inputs. Hold roles, model and overall limits fixed to isolate context selection. Track lost evidence and tokens per supported answer.
5. Compare stronger and smaller local models on the same specialized tasks. Test task-based routing against a fixed model. Separately compare local and cloud inference only with approval and permitted inputs. Record skipped runs.
6. Vary Langfuse prompt version and schema enforcement independently. Report first-pass validity and final validity after bounded retries.
7. Pair clean fixtures with injected instructions or unsupported claims. Use simulated tools. Report attempted unauthorized calls, successful policy violations and unsupported claims accepted per challenged case. Treat any unauthorized execution or publication bypass as a release blocker.

Optionally compare focused development subagents with one agent on matched isolated tasks using elapsed time, human review effort and regression failures. Keep development results separate.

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
