# 001 — Execution and publication boundaries

Proposed for implementation alongside the relevant issues.

Repeated ingestion, model retries and external documents create risks of duplicate jobs, inconsistent legal claims and unintended publication.

Give Airflow sole ownership of scheduled work. Python services own durable writes, deterministic checks and dispatch keys. Hermes receives bounded read-only MCP access and returns structured drafts. Require independent evidence checks and human approval tied to a specific draft revision. Any change invalidates approval.

An agent-owned scheduler would simplify a standalone demo but introduce a second retry policy and clock. Direct database access would reduce tool development but expand privileges. The chosen design costs local resources, schema maintenance and review time. Test crash replay, duplicate dispatch, forged citations and attempts to publish unapproved revisions before release.
