"""
Audit service.

Coordinates loading, auditing and report generation.
"""

from __future__ import annotations

from pathlib import Path

from emailauditor.application.audit_engine import AuditEngine
from emailauditor.application.file_loader import FileLoader
from emailauditor.reports.excel_report import ExcelReport


class AuditService:
    """High-level service used by the CLI and future GUI."""

    @staticmethod
    def run(
        input_file: str | Path,
        output_file: str | Path = "output/email_audit_report.xlsx",
    ) -> None:
        """
        Execute a complete audit workflow.
        """
        dataframe = FileLoader.load(input_file)

        summary, results = AuditEngine.run(dataframe)

        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        ExcelReport.save(
            output_file=output_path,
            summary=summary,
            results=results,
        )
