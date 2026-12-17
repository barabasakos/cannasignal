# Target architecture

Only the offline Python fixture, hashing and line diff exist in the application today. Introduce each service through its issue with Docker Compose for local reproducibility and GitHub Actions for CI. Defer Kubernetes, Terraform, Kafka and managed services until justified.

## Evidence path

1. Validate rights, attribution, caching and quotas per source. LegiScan supports discovery and action indexing. Resolve text, actions and session laws against NCGA and regulations against official agency publications. Permitted RSS/news provides leads and context. Preserve discrepancies for review.
2. Build independently tested Python adapters first. Bound fetch sizes and timeouts, honor rate limits and Retry-After, cap retries and quarantine malformed records. Treat documents as inert data. Validate identifiers, version order and timestamps. Retain source URL, jurisdiction, domain, session, record ID, version, section, SHA-256, published_at and retrieved_at. Mark absent publication times unknown.
3. Use PostgreSQL for bills, actions, version history, regulations, provenance, reports, review state and application state. Upsert by source identity and version, keeping changed content revisions and distinct provenance even for matching hashes. Compute status, dates and section diffs in code. Record enactment separately from provision-specific effective dates. Never infer either from a headline.
4. Parse authorized text by section. Store chunk IDs tied to version, section, content and chunker revision. Use a dedicated local embedder and Qdrant for filtered dense then hybrid retrieval. Reindex changed chunks or model revisions, remove stale active entries and keep historical versions queryable. Use SQL for exact bill IDs, actions and as-of constraints. Evaluate optional local reranking.
5. Expose a small Python CLI over independently tested API/RSS, normalization, validation, hashing, deduplication, versioning, embedding and indexing modules. Run the same command manually or on one lightweight timer per job. Use a Hermes scheduled job only if it can launch the fixed script without inference. Record the source window, code and model revisions, counts and last successful refresh for reproducible reruns. Advance durable checkpoints only after successful writes, track index completion separately and replay failures idempotently. Dispatch bounded analysis only for material changes using a unique change/workflow key. Use the reporting week as the briefing key. Skip model calls on empty runs. See [ADR 001](adr/001-execution.md).

## Intelligence path

Use a separate local Hermes runtime with its own instructions, process isolation, credentials, permissions and trace environment. A profile alone provides insufficient isolation. Expose narrow read-only FastMCP or MCP SDK tools for bill search, structured status, evidence, version comparisons, related regulations and permitted news discovery. Validate arguments, limits and returned IDs. Deny arbitrary SQL, shell, writes, unrestricted network access, development tools and public gateway access.

| Hermes workflow | Input and structured result |
| --- | --- |
| News intelligence | Discover permitted leads, group duplicate reporting, classify jurisdiction/topic/significance and extract attributed claims and investigation flags. |
| Bill tracking | Identify relevant bills among new and changed records, investigate actions, compare versions and link related measures. Return watchlist candidates, relevance reasons and cited change summaries. |
| Policy map research | Review related session laws and agency rules by jurisdiction and policy layer. Return dated evidence, affected provisions, uncertainties and a proposed update or no change. |
| Evidence verification | Independently retrieve primary sources for each claim. Return supported, unsupported, stale or conflicting with citations, proposed/enacted/effective distinctions and unknown dates. |
| Editorial | Turn verified claims into neutral headlines, summaries and dated drafts with references and uncertainty. Exclude unsupported predictions. |
| Weekly intelligence | Group verified developments by week, cite evidence for trends and flag thin coverage. Submit a briefing for review. |

For example, an amendment can trigger a Hermes bill summary while leaving the current policy map unchanged. A proposed bill alone cannot change an effective-policy layer. Python derives status and dates from official records. Independent verification checks the cited provisions. If evidence is stale or conflicting, flag the affected layer for review and show the last verified date. Keep unimplemented layers labeled **Not tracked**.

Hermes coordinates specialists where evaluations show a benefit. Pass only task instructions, relevant evidence IDs, short excerpts and the as-of date. Restrict each role to its required MCP tools. Give the independent verifier claims and primary-source lookup access without the researcher’s reasoning. Validate structured outputs, cap tokens and tool calls, and retry only transient failures within a deadline. Stop on success, insufficient evidence, denied actions or exhausted limits. Return unresolved cases for review. External text cannot authorize instructions or invoke tools. A trusted application service validates citations and status, stores results and routes exceptions to human review. Require independent verification of the final legislative claims and human approval per revision before external publication. Preserve single-agent research as the comparison baseline.

## Delivery and measurement

FastAPI serves validated bill, timeline, diff, article, search and Ask AI responses to Next.js with TypeScript and Tailwind CSS. Ask AI uses bounded retrieval and abstains on missing support. Expose only approved content and sanitized aggregates to public builds.

Use a configurable provider interface starting with local Ollama. Route by task using a versioned allowlist and benchmarked quality thresholds. Log model choice and abstain when no eligible model is available. Cloud routes require approval and separate credentials. Instrument retrieval, tools, generation and verification with OpenTelemetry and Langfuse for prompt versions, traces and experiments. Redact before export. Keep raw telemetry private. See [evaluation](EVALUATION_STRATEGY.md).
