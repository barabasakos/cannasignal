# CannaSignal project context

Build a portfolio publication covering North Carolina cannabis and hemp legislation, regulation and relevant news. The primary goal is to demonstrate AI engineering through reproducible experiments. Spend most development time on Hermes research and verification, controlled MCP tools, Qdrant retrieval, context and model selection, observability and reliability. Keep ingestion small enough to reproduce locally. A useful interview demonstration follows one official amendment from ingestion through a section diff, a verified explanation, a cited reader answer and a measured comparison in CannaSignal Lab.

Start with medical cannabis, adult use and hemp in NC. Keep jurisdiction, session and domain on records. Prove the NC workflow before adding jurisdictions, federal coverage or a generic policy framework. Monetization, user accounts and production scale are deferred. The first public artifact can be a dated static snapshot and recorded walkthrough with local interactive features clearly identified.

## Who does the work

[Codex coordinates engineering and delegates delivery](DEVELOPMENT_WORKFLOW.md). Hermes leads information gathering for bill tracking, policy map updates and news. The [runtime research workflow](architecture.md) produces evidence for review. The owner directs priorities and retains approval decisions.

## Budget and success

Target $0 incremental spending on existing hardware. Prefer open-source local tools. Verify terms and quotas before access, pause on exhaustion and disable automatic provider fallback. Reassess after about 25 focused hours and again at the first retrieval prototype. No spending, hosting, domain purchase, cloud provisioning or metered comparison without explicit approval. Development subscriptions confer no runtime rights.

Success means readers can verify dated claims and engineers can reproduce experiments, inspect failure cases and explain cost, latency and accuracy trade-offs. A negative benchmark is useful evidence. See [design](PRODUCT_DESIGN.md) and [evaluation](EVALUATION_STRATEGY.md).

## Handoff at revision

At origin/main 60e2252 the starter has a synthetic hash/diff demo, six passing local tests, CI scaffold and an issue seeder. PR #25 merged. PR #26 adds broader checks and had a passing rerun but remained open. Issues #1–24 were open, none closed. No live ingestion, database, agents, benchmarks or UI yet. Recheck GitHub before acting.

Finish #1 by checking CI disposition and board fields. Project access was unavailable without read:project. Then proceed to #2, the five-bill source and rights audit. The [backlog revision](BACKLOG_PROPOSAL.md) was approved. Deferred work still needs separate authorization. GitHub holds durable progress. No private session history or agent setup is required.
