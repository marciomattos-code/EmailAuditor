"""
Tests for ExcelReport.
"""

from pathlib import Path

import openpyxl

from emailauditor.application.audit_engine import AuditSummary
from emailauditor.application.email_validator import ValidationResult
from emailauditor.reports.excel_report import ExcelReport


def test_excel_report_generation(tmp_path: Path) -> None:
    report_file = tmp_path / "report.xlsx"

    summary = AuditSummary(
        total_rows=10,
        valid_emails=8,
        invalid_emails=2,
        duplicate_emails=1,
    )

    results = [
        ValidationResult(
            email="john@example.com",
            valid=True,
            normalized="john@example.com",
            reason=None,
        ),
        ValidationResult(
            email="invalid-email",
            valid=False,
            normalized=None,
            reason="Invalid email",
        ),
    ]

    ExcelReport.save(report_file, summary, results)

    assert report_file.exists()

    workbook = openpyxl.load_workbook(report_file)

    assert "Summary" in workbook.sheetnames
    assert "Validation" in workbook.sheetnames

    summary_sheet = workbook["Summary"]

    assert summary_sheet["A2"].value == "Total rows"
    assert summary_sheet["B2"].value == 10
