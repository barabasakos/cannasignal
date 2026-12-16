# CannaSignal
A source-grounded legislative intelligence application, starting with North Carolina cannabis and hemp policy. This repository is a starter, not a completed AI platform.

## First run (no API keys or paid services)
From an existing checkout, use Python 3.11+ and the standard library. Check `python --version` first. If needed, substitute a versioned command such as `python3.12` below.
```sh
python -m unittest discover -s tests -v
python -m cannasignal.demo
```
The sample is deliberately synthetic, not a real NC bill. The demo produces a deterministic version diff and content hashes. Replace the fixture with authorized sources in CS-03/04.

## Roadmap
See `backlog.csv` for 24 planned tickets, acceptance criteria, dependencies and estimates. `docs/architecture.md` records initial decisions. `AGENTS.md` provides guidance for coding assistants.

## Development workflow
Work on one unblocked ticket per branch. Add tests, run both first-run commands, and open a pull request against `main` referencing the issue. Wait for CI and review before merging. Verify the acceptance criteria before closing the issue.

`backlog.csv` is the source of truth for ticket definitions and estimates. Edit it rather than `CannaSignal_Backlog.csv`, the original snapshot. Tests check required fields, unique IDs, dependency references and cycles, and ordered whole-hour estimates. Separate multiple dependencies with commas inside a quoted CSV field.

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
Check for an existing CannaSignal project before creating a private one with the Board template. Link the repository and add its existing issues. Copy these fields from `backlog.csv`:

- Single select: Priority, Sprint, Epic
- Number: Low (hours), Estimate (hours), High (hours)
- Text: Dependencies (`depends_on`)

Use Status to track Backlog → Ready → In Progress → In Review → Done. Move a ticket to Ready only after its dependencies are complete. Keep issue descriptions and board fields in sync manually when the CSV changes. The GitHub CLI needs `read:project` to inspect the board or `project` to edit it.

## Status
Implemented: synthetic data fixture, deterministic diff, tests, CI scaffold, backlog and issue seeder. Planned: real data connector, database, RAG, Hermes/MCP, Langfuse and website. No live endpoints or API credentials included.

## Data policy
Primary source: https://www.ncleg.gov/Legislation/Legislation. Discovery: https://legiscan.com/datasets. Preserve attribution, source versions and official links. No legal advice; do not present proposals as law. No secrets or bulk third-party data in Git.
