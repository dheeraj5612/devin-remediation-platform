import csv
import io

from app.export_csv import COLUMNS, runs_csv


def test_runs_csv_labels_mode_and_neutralises_formulas():
    text = runs_csv([{"id": "a", "issue_number": 7, "case_id": "=HYPERLINK(1)", "candidate_sha": None}], "SIMULATION")
    header, row = list(csv.reader(io.StringIO(text)))
    assert header == ["mode", *COLUMNS]
    record = dict(zip(header, row, strict=True))
    assert record["mode"] == "SIMULATION"
    assert record["case_id"] == "'=HYPERLINK(1)"
    assert record["candidate_sha"] == ""


def test_runs_csv_with_no_jobs_is_header_only():
    assert runs_csv([], "LIVE").count("\r\n") == 1
