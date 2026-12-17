# Development workflow

Codex CLI and Hermes are interchangeable in a local macOS terminal. Keep commands portable where practical. Use GitHub issues for acceptance, dependencies and effort, Projects for their status view, PRs for verification and this repository for durable decisions.

1. Start a fresh session per major issue or coherent group of small tasks. Check git status, fetch current main, inspect worktrees, issues, PRs and CI. Confirm one approved unblocked issue. Load only relevant docs beyond the required brief.
2. Propose files, approach, acceptance checks, permissions, estimate and cost. Surface scope changes separately. Create a feature branch from current main or an isolated worktree.
3. Implement the smallest testable increment. Use deterministic scripts for polling, dependency checks, ingestion, validation, deduplication, queries and tests. Reserve models for language, research and reasoning.
4. Run README tests and demo plus affected unit, integration and regression checks. Inspect the diff. Ask an independent reviewer to check meaningful changes against acceptance, data rights, security and budgets. Resolve findings and rerun affected checks.
5. Update relevant docs and ADRs. Open a linked draft PR against main for approved work, report CI and update the issue within authorization. Record estimated vs actual focused hours when known. Review checks and wait for human merge approval. Verify acceptance before closure.
6. Explain the engineering principle, alternatives, trade-offs and reproduction steps. Before compaction, reset or handoff, persist issue, branch, commit or pending files, decisions, test commands/outcomes, failures, blockers and next action in the PR, issue or local handoff if posting is restricted.

## AI experiment scope

For an AI change, specify the failure case, baseline, variable, dataset and success measures before implementation. Delegate independent grading or adversarial tests where useful. Record token limits, tool permissions, stop conditions and measured trade-offs in the PR. Keep mandatory independent publication checks even when testing a single-agent baseline offline.

Use existing tools first. Consider LangGraph for complex agent state, LiteLLM for provider routing, Ragas or Promptfoo for evaluation gaps, or vLLM for measured local serving bottlenecks only when an approved issue identifies a concrete need. Document the simpler alternative, incremental cost and comparison before adopting a dependency.

## Default ownership

Codex leads delivery from approved issue to reviewed draft PR. It coordinates implementation, tests, review, documentation and handoffs. Either CLI can take over an issue. Record one active lead and the next action in GitHub so both assistants avoid duplicate work. The owner sets priorities and approves scope changes, spending, permission changes, merges and external releases. Agents handle routine execution and bring unresolved decisions back with evidence and a recommendation.

Assign source gathering to Hermes when available. For CS-02, give development Hermes a read-only research brief covering five NC bills, official version links, terms, quotas and unresolved access questions. Return a source table with retrieval times and evidence links. Codex checks the references and integrates the audit. Until runtime tools exist, keep this a supervised research task. Never rely on a private chat or assume a running Hermes process.

## Delegation

Handle simple edits directly. For independent work the lead can run two or three workers in parallel. Pair an explorer mapping constraints with a researcher checking official sources, or a developer with QA designing fixtures. Use a separate reviewer and a documentation agent when useful. Assign disjoint writes in separate worktrees. The lead integrates, resolves conflicts, validates the complete result and reports it.

Each assignment specifies objective, issue context, file boundaries, acceptance checks, allowed tools and permissions, expected output and when to stop. Return concise findings with file references, evidence, test results and blockers. Stop at completion, ambiguity, budget or permission boundaries. Share only required context. Prefer smaller models for routine work when supported and stronger reasoning for architecture, debugging and review.

## Local capabilities and automation

At review Codex CLI 0.178.0 advertised resume, fork and --worktree. Hermes 1.0.4 advertised --resume and --worktree. Delegation worked in this Codex session. Check installed help, available tools and context controls before configuring either assistant. Hermes delegation and compaction parity remain unverified. Use Git worktrees and explicit handoffs as a portable fallback.

Start supervised for two or three reviewed issues. Consider read-only scheduled checks next. Any later unattended writes need explicit scope, isolated account or container, minimal mounts, repo-scoped permissions, bounded attempts and human merge review. Local schedules require an awake machine. Never share development profiles, memory, credentials or tool grants with runtime Hermes.
