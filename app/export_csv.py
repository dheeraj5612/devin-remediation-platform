"""Spreadsheet export of the run ledger shown on the dashboard."""

import csv
import io
from typing import Any

COLUMNS = (
    "id",
    "issue_number",
    "case_id",
    "case_kind",
    "status",
    "correction_count",
    "candidate_sha",
    "validated_sha",
    "created_at",
)


def _cell(value: Any) -> str:
    """Stop spreadsheet apps from evaluating a stored value as a formula."""
    text = "" if value is None else str(value)
    return f"'{text}" if text.startswith(("=", "+", "-", "@", "\t", "\r")) else text


def runs_csv(jobs: list[dict[str, Any]], mode: str) -> str:
    """Render one row per run, labelled with the execution mode."""
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\r\n")
    writer.writerow(("mode", *COLUMNS))
    for job in jobs:
        writer.writerow((mode, *(_cell(job.get(name)) for name in COLUMNS)))
    return out.getvalue()
