# CannaSignal
A source-grounded legislative intelligence application, starting with North Carolina cannabis and hemp policy. This repository is a starter, not a completed AI platform.

## First run (no API keys or paid services)
From an existing checkout, use Python 3.11+ and the standard library. Check `python --version` first. If needed, substitute a versioned command such as `python3.12` below.
```sh
python -m unittest discover -s tests -v
python -m cannasignal.demo
```
The sample is deliberately synthetic, not a real NC bill. The demo produces a deterministic version diff and content hashes. Keep the fixture for offline regression tests as authorized connectors arrive.

## Roadmap
Start with [project context](docs/PROJECT_CONTEXT.md), [architecture](docs/architecture.md) and [agent instructions](AGENTS.md). [GitHub issues](https://github.com/barabasakos/cannasignal/issues) define approved scope, dependencies and estimates. The [approved backlog](docs/BACKLOG_PROPOSAL.md) records the planning baseline.

## Development workflow
Follow the [development workflow](docs/DEVELOPMENT_WORKFLOW.md) for one approved issue per branch. Both CSVs are historical planning inputs. Tests validate `backlog.csv` fields, IDs, dependencies, cycles and whole-hour ranges. The seeder matches exact titles only. Never rerun it to reconcile renamed issues.

## Automated checks
Review every check before merging. CI runs on pull requests, pushes to `main`, manual dispatch and Mondays at 07:23 UTC. Feature branch pushes without a PR do not run CI.

- Python 3.11–3.15: tests with warnings treated as errors, then the synthetic demo.
- Python quality: Ruff bug and security checks, ty type checking, and at least 90% combined line and branch coverage for `cannasignal`.
- Workflow and secret checks: actionlint validates workflows; Gitleaks scans history reachable from the checked-out commit with redaction. If a real credential is detected, revoke or rotate it immediately; deleting it in a later commit is not enough.

CI runs with read-only repository access and no application keys. `ci/requirements.txt` pins CI-only Python wheels for Linux x86-64 on Python 3.12. Dependabot checks these packages and GitHub Actions weekly. Review updates before merging; update the actionlint and Gitleaks release URLs and SHA-256 checksums together manually.

## One-time setup for a new repository only
Skip this section for an existing checkout. For a fresh archive without Git history, install Git and the GitHub CLI, then run:
```sh
gh auth login
git init -b main
git add .
git commit -m "chore: bootstrap CannaSignal"
gh repo create cannasignal --private --source=. --remote=origin --push
python scripts/seed_issues.py
```
The seed command previews titles without writing to GitHub. Verify the target with `gh repo view` before running `python scripts/seed_issues.py --apply` with issue write access. It skips exact title matches, including closed issues. It does not update existing issues or configure Projects.

## GitHub Project setup
Check for an existing CannaSignal project before creating a private one with the Board template. Link the repository and add its existing issues. Verify the board has these fields:

- Single select: Priority, Sprint, Epic
- Number: Low (hours), Estimate (hours), High (hours)
- Text: Dependencies (`depends_on`)

Copy Priority, Epic, Estimate and Dependencies from the current GitHub issues. The approved revision omits Sprint and Low/High estimates. Leave missing values blank pending approval and preserve any existing entries for review.

Use Status to track Backlog → Ready → In Progress → In Review → Done. Move a ticket to Ready only after its dependencies are complete. Keep issue descriptions and board fields in sync manually when approved estimates or scope change. The GitHub CLI needs `read:project` to inspect the board or `project` to edit it.

## Status
Implemented: synthetic data fixture, deterministic diff, tests, CI checks, backlog and issue seeder. Planned: real data connector, database, RAG, Hermes/MCP, Langfuse and website. No live endpoints or API credentials included.

## Data policy
Primary source: https://www.ncleg.gov/Legislation/Legislation. Discovery: https://legiscan.com/datasets. Preserve attribution, source versions and official links. No legal advice; do not present proposals as law. No secrets or bulk third-party data in Git.
