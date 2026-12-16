# Proposed backlog revision · approval pending

Snapshot of #1–24 at review. All open, no closed issues. Keep existing IDs and completed work. Update in place after approval, checking for intervening changes first. New IDs are tentative CS identifiers, independent of GitHub numbering. Never reseed. Both CSVs retain the original 80-hour plan.

Rows give proposed prerequisites and acceptance changes. Keep compatible existing checks. Hours estimate remaining focused work for one developer including tests, review and docs, excluding waiting, this planning pass and completed work. Assume five sample bills, limited authorized feeds, a local Mac, one jurisdiction and a dated demo. Re-estimate after rights checks, first index and first model run. Parsing variations, hardware limits and manual review are the largest uncertainties.

## Existing issues

| CS | After (CS) | Hours | Proposed scope |
|---|---|---:|---|
| 01 | – | 1 | Finish only. Private visibility verified. Confirm board fields and CI disposition for #26. Retain merged #25. |
| 02 | 01 | 6 | Audit five NC bills, versions, links, source hierarchy, terms, quotas and storage/redistribution boundaries including rules and RSS. |
| 03 | 02 | 8 | LegiScan discovery and actions, cache, redact, test throttling and retry limits. Move official text to 25. |
| 04 | 03,25 | 8 | Normalize versions, actions, dates and provenance. Verify hash deduplication and repeat runs. |
| 05 | 04 | 8 | Local Compose PostgreSQL, migrations, reproducible seed and historical upserts. |
| 06 | 05 | 12 | Section chunks, local embeddings and Compose Qdrant. Test version and jurisdiction filters. |
| 07 | 06 | 6 | Dense top-k baseline with stable evidence IDs and linked excerpts. |
| 08 | 07 | 10 | Freeze 20 human-reviewed cases and report Recall@5 before tuning. |
| 09 | 07 | 8 | Isolate runtime Hermes and local Ollama provider. Verify denied shell, writes and paid fallback. |
| 10 | 09 | 10 | Read-only MCP bill search, status and evidence tools. Test schema and permission failures. |
| 11 | 08,10 | 10 | Single-agent cited research with deterministic status and abstention. |
| 12 | 11 | 10 | Local Langfuse and OpenTelemetry, prompt IDs, redacted trace and latency checks. |
| 13 | 05 | 6 | Extend synthetic diff to stored section insertions, edits and deletions with amendment tests. |
| 14 | 11,13 | 8 | Add MCP comparison and related-bill lookup for Hermes bill tracking. Test watchlist relevance and dated change summaries. Split verifier to 27. |
| 15 | 11,13 | 10 | FastAPI health, bills, versions, diff and ask with validation, limits and timeouts. |
| 16 | 15 | 12 | Replace dashboard framing with responsive editorial shell and searchable bill tracker, official links and freshness. |
| 17 | 16 | 8 | Bill timeline and responsive comparison. Split Ask AI to 32. |
| 18 | 06,13 | 10 | Incremental Python sync, checkpoint replay, changed vectors only and daily change log. Move scheduling to 26. |
| 19 | 08,12 | 14 | Compare dense/hybrid and local reranking, then SQL-only, vector-only and combined evidence retrieval. Report paired failures. |
| 20 | 19,35 | 22 | Expand to 50 reviewed cases. Compare single vs multi-agent research and verification, then large vs focused contexts under equal budgets. |
| 21 | 20,26,30,31,32,33,34 | 14 | Measure injection resistance and unsupported-claim acceptance against clean controls. Test budgets, rate limits, secrets, approval bypass and public data leaks. |
| 22 | 21 | 8 | Prepare dated static demo, diagram, walkthrough and measured results. Require approval before publishing. |
| 23 | 22 | 24 | Defer private beta. Separate approval for hosting, authentication, budgets, limits and restart checks. |
| 24 | 22 | 4 | Reproducibility guide, measured interview evidence and retrospective. |

## New work and splits

| CS | After (CS) | Hours | Proposed acceptance |
|---|---|---:|---|
| 25 | 03 | 10 | Acquire authorized official NC text and version links. Parse sections and quarantine malformed inputs. |
| 26 | 18,27 | 4 | Trigger the Python sync on one lightweight timer. Verify missed-run recovery, unique dispatch, freshness reporting and zero inference on unchanged input. |
| 27 | 14 | 10 | Independent evidence verifier returns structured support, conflicts, stale evidence and uncertain dates. Reject invalid IDs. |
| 28 | 05,10 | 12 | Permitted RSS adapters and MCP discovery. News agent groups duplicates, classifies significance and returns attributed leads and flags. |
| 29 | 27,28,35 | 12 | Editorial agent produces cited drafts. Persist reports and approval history. Require independent verification and human approval of the final draft before publication. Edits invalidate both. |
| 30 | 26,29 | 8 | Reuse script scheduling for RSS and rules. Test replay and one cited briefing per week with verified developments, independent checks and human review. Skip inference on empty weeks. |
| 31 | 16,29 | 16 | Approved article API, featured home feed, searchable archive, labeled articles, provenance and methodology. Test mobile and keyboard use. |
| 32 | 17 | 8 | Ask AI with dated queries, linked answers, conflicting evidence and unavailable states. |
| 33 | 16,35 | 14 | NC overview, searchable library and accessible US map with three policy layers, approved Hermes research, verification dates and explicit untracked states. |
| 34 | 16,20,26,36 | 12 | CannaSignal Lab shows sanitized ingestion health, freshness, index coverage, agent outcomes and experiments. Test redaction and unavailable metrics. |
| 35 | 27 | 12 | Ingest approved agency rules, distinguish effective dates, expose cited lookup and test Hermes map research against proposals and conflicting rules. |
| 36 | 12 | 10 | Compare local prompt versions, schema reliability and small vs strong models per task. Test allowlisted routing and report quality, tokens and latency. |
| 37 | 36 | 6 | Optional approved cloud comparison with fixed cases and spending cap. |
| 38 | 24 | 6 | Optional development experiment on matched tasks with isolated branches and human review time. |

## Proposed priority and forecast

- P0 first milestone (69 h) covers 01–08 and 25 through the measured retrieval baseline. Keep 02 next after foundation acceptance.
- P0 next covers 09–15, 18–20, 26–27 and 35–36. Prove bounded research and evaluation before expanding presentation.
- P1 completes the portfolio with 16–17, 28–34, then 21–22 and 24. These remain required for the full release. Security checks start with each feature.
- P2 defers 23, 37 and 38. None blocks release.

The revised core totals **341 hours**. Scheduling and briefing work (26, 30) drops by 10 hours. Broader retrieval, context, security and routing experiments (19, 20, 21, 36) add 12 hours. The net change is +2 hours.

AI-focused tickets (06–12, 14, 19–21, 27–30, 32, 36) account for 184 hours, about 54% of core effort. This groups whole tickets by primary purpose, including some integration and security work.

Optional beta (24 h), cloud comparison (6 h) and tooling study (6 h) bring the all-in estimate to **377 hours**. At 6–10 focused hours per week the core takes roughly 34–57 weeks. These are planning estimates, not measured productivity. The original estimate omitted substantial integration, editorial, evaluation and review work.
