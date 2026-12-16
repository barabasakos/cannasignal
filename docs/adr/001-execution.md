# 001 — Lightweight scheduling and publication boundaries

Accepted direction. Implementation remains pending.

Small incremental NC feeds need reproducible replay and safe dispatch. Use an OS timer or a verified script-only Hermes schedule, with one trigger per job. Keep the Python command runnable on demand. Avoid dedicated data orchestration frameworks. Scheduling and retries never require language inference.

Python owns checkpoints, durable writes and deterministic checks. Prevent overlapping runs, resume missed windows from the last committed checkpoint and track pending index updates separately. Claim a unique dispatch key before analysis. Reuse completed results and flag ambiguous interrupted calls for review. Hermes agents receive read-only MCP permissions. Require independent verification and human approval of each external legislative draft. Edits invalidate prior approval.

This reduces setup and local resource use. The host must be awake for timely execution, and scripts must report freshness and handle recovery. Test missed schedules, crash replay, duplicate dispatch, unchanged runs with zero model calls, forged citations and unapproved revisions. Reassess only if measured recovery or coordination problems exceed these controls.
