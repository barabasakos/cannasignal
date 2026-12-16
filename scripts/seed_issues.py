"""Dry run by default; use --apply to create missing GitHub issues."""
import argparse
import csv
import json
import subprocess
from pathlib import Path


def gh(*args):
    # Fixed GitHub CLI executable with separate arguments, never a shell command.
    return subprocess.check_output(["gh", *args], text=True).strip()  # noqa: S603, S607


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1] / "backlog.csv"
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if args.apply:
        repo = gh("repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner")
        print("Target:", repo)
        existing = {i["title"] for i in json.loads(gh("issue", "list", "--repo", repo, "--state", "all", "--limit", "1000", "--json", "title"))}
    else:
        existing = set()
    for row in rows:
        title = f'{row["id"]}: {row["title"]}'
        body = (f'Epic: {row["epic"]} | Sprint: {row["sprint"]} | Priority: {row["priority"]}\n\n'
                f'Estimate: {row["estimate_hours"]}h (range {row["low_hours"]}-{row["high_hours"]}h)\n'
                f'Depends on: {row["depends_on"] or "None"}\n\n'
                f'## Acceptance criteria\n- [ ] {row["acceptance_criteria"]}\n')
        if title in existing:
            print("Skip:", title)
        elif args.apply:
            print(gh("issue", "create", "--repo", repo, "--title", title, "--body", body))
            existing.add(title)
        else:
            print(title, f'({row["estimate_hours"]}h)')

if __name__ == "__main__":
    main()
