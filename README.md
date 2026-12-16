# CannaSignal
A source-grounded legislative intelligence application, starting with North Carolina cannabis and hemp policy. This repository is a starter, not a completed AI platform.

## First run (no API keys or paid services)
Python 3.11+ and Git are sufficient. From this directory:
```sh
python -m unittest discover -s tests -v
python -m cannasignal.demo
```
The sample is deliberately synthetic, not a real NC bill. The demo produces a deterministic version diff and content hashes. Replace the fixture with authorized sources in CS-03/04.

## Roadmap
See `backlog.csv` for 24 planned tickets, acceptance criteria, dependencies and estimates. `docs/architecture.md` records initial decisions. `AGENTS.md` provides guidance for coding assistants.

## Start your repository
After extracting the archive, run (use `python3` instead of `python` on macOS if needed):
```sh
gh auth login
git init -b main
git add .
git commit -m "chore: bootstrap CannaSignal"
gh repo create cannasignal --private --source=. --remote=origin --push
python scripts/seed_issues.py
python scripts/seed_issues.py --apply
```
The first seed command is a dry run. The second creates issues in the current GitHub repository; it skips exact matching titles on repeat runs. Requires `gh` and authenticated issue write access. Create a GitHub Project using the Board template and add the issues to it; the seed script does not create a project or set its custom fields.

## Status
Implemented: synthetic data fixture, deterministic diff, tests, CI scaffold, backlog and issue seeder. Planned: real data connector, database, RAG, Hermes/MCP, Langfuse and website. No live endpoints or API credentials included.

## Data policy
Primary source: https://www.ncleg.gov/Legislation/Legislation. Discovery: https://legiscan.com/datasets. Preserve attribution, source versions and official links. No legal advice; do not present proposals as law. No secrets or bulk third-party data in Git.
