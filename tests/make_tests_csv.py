"""Writes docs/tests.csv from real test-result JSON files plus manual test rows.

Usage: .venv/Scripts/python tests/make_tests_csv.py deployed [local]
Automated rows keep their IDs (T-01..); local-only runs get the prefix L-.
Manual rows come from docs/manual-tests.csv if it exists (same columns).
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
COLS = ["test_id", "ac_id", "category", "steps", "expected", "actual", "result", "date",
        "evidence", "fix"]
# Earlier failures and what fixed them (from the first local run, test-results-v1local.json)
FIXES = {
    "T-03": "v1 FAIL: [TO CONFIRM] placeholders; fixed by replacing them with confirmed facts (commit c17dbbd)",
    "T-04": "v1 FAIL: repository link 404; fixed by creating the public GitHub repository",
    "T-07": "v1 FAIL caused by the checker (did not read data-mailto); checker fixed",
    "T-12": "v1 FAIL caused by the checker (read window.CONTENT); checker fixed",
}
rows = []
for i, label in enumerate(sys.argv[1:]):
    data = json.loads((ROOT / "docs" / "evidence" / f"test-results-{label}.json")
                      .read_text("utf-8"))
    for r in data:
        r = dict(r)
        if i > 0:
            r["test_id"] = "L-" + r["test_id"][2:]
            r["steps"] = f"[local {label}] " + r["steps"]
        else:
            r["steps"] = f"[{label}] " + r["steps"]
        r["fix"] = r.get("fix") or (FIXES.get(r["test_id"], "") if i == 0 else "")
        rows.append({c: r.get(c, "") for c in COLS})
manual = ROOT / "docs" / "manual-tests.csv"
if manual.exists():
    rows += list(csv.DictReader(manual.open(encoding="utf-8")))
with (ROOT / "docs" / "tests.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    w.writerows(rows)
print(len(rows), "rows;", sum(r["result"] == "PASS" for r in rows), "PASS")
