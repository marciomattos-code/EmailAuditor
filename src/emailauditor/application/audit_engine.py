"""
Audit engine.

Runs the first stage of the email audit.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from emailauditor.application.email_detector import EmailColumnDetector
from emailauditor.application.email_validator import (
    EmailValidator,
    ValidationResult,
)


@dataclass(slots=True)
class AuditSummary:
    total_rows: int
    valid_emails: int
    invalid_emails: int
    duplicate_emails: int


class AuditEngine:
    """Execute the first-stage audit."""

    @staticmethod
    def run(dataframe: pd.DataFrame) -> tuple[AuditSummary, list[ValidationResult]]:
        email_column = EmailColumnDetector.detect(dataframe)

        emails = dataframe[email_column].astype(str).str.strip()

        duplicate_count = int(emails.duplicated().sum())

        results = EmailValidator.validate_many(emails.tolist())

        valid = sum(r.valid for r in results)
        invalid = len(results) - valid

        summary = AuditSummary(
            total_rows=len(emails),
            valid_emails=valid,
            invalid_emails=invalid,
            duplicate_emails=duplicate_count,
        )

        return summary, results
