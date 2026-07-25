"""
Excel report generation.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from emailauditor.application.audit_engine import AuditSummary
from emailauditor.application.email_validator import ValidationResult


class ExcelReport:
    """Generate the first Excel audit report."""

    @staticmethod
    def save(
        output_file: str | Path,
        summary: AuditSummary,
        results: list[ValidationResult],
    ) -> None:
        """Save audit results to an Excel workbook."""

        output_path = Path(output_file)

        summary_df = pd.DataFrame(
            {
                "Metric": [
                    "Total rows",
                    "Valid emails",
                    "Invalid emails",
                    "Duplicate emails",
                ],
                "Value": [
                    summary.total_rows,
                    summary.valid_emails,
                    summary.invalid_emails,
                    summary.duplicate_emails,
                ],
            }
        )

        results_df = pd.DataFrame(
            [
                {
                    "Email": result.email,
                    "Valid": result.valid,
                    "Normalized": result.normalized,
                    "Reason": result.reason,
                }
                for result in results
            ]
        )

        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            summary_df.to_excel(
                writer,
                sheet_name="Summary",
                index=False,
            )

            results_df.to_excel(
                writer,
                sheet_name="Validation",
                index=False,
            )
