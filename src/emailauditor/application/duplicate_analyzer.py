"""
Duplicate email analysis.
"""

from __future__ import annotations

from collections import Counter

from emailauditor.application.email_validator import ValidationResult


class DuplicateAnalyzer:
    """Identify duplicate valid email addresses."""

    @staticmethod
    def find(results: list[ValidationResult]) -> dict[str, int]:
        emails = [
            result.normalized.lower()
            for result in results
            if result.valid and result.normalized
        ]

        counts = Counter(emails)

        return {
            email: count
            for email, count in counts.items()
            if count > 1
        }

    @staticmethod
    def total(results: list[ValidationResult]) -> int:
        """Return the number of duplicate occurrences."""
        return sum(
            count - 1
            for count in DuplicateAnalyzer.find(results).values()
        )
