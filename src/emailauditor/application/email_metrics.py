"""
Audit metrics.
"""

from __future__ import annotations

from emailauditor.application.email_validator import ValidationResult


class EmailMetrics:

    @staticmethod
    def invalid_rate(results:list[ValidationResult])->float:
        if not results:
            return 0.0
        invalid=sum(not r.valid for r in results)
        return invalid/len(results)

    @staticmethod
    def valid_rate(results:list[ValidationResult])->float:
        if not results:
            return 0.0
        valid=sum(r.valid for r in results)
        return valid/len(results)
