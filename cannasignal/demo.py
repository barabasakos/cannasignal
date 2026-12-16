"""Offline synthetic bill-version demonstration. Not actual legislation."""
import difflib
import hashlib
import json
from pathlib import Path


def content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def version_diff(old: str, new: str) -> str:
    return "\n".join(difflib.unified_diff(old.splitlines(), new.splitlines(),
                                           fromfile="v1", tofile="v2", lineterm=""))


def main():
    fixture = Path(__file__).resolve().parents[1] / "data" / "fixtures" / "synthetic_bill.json"
    bill = json.loads(fixture.read_text(encoding="utf-8"))
    print("SYNTHETIC DEMO — NOT LAW:", bill["bill_id"])
    for version in bill["versions"]:
        print(version["id"], content_hash(version["text"]))
    print(version_diff(*(v["text"] for v in bill["versions"])))


if __name__ == "__main__":
    main()
