"""
Domain statistics module.
"""

from __future__ import annotations

from collections import Counter

from emailauditor.application.email_validator import ValidationResult


class DomainStatistics:
    """Compute domain-level statistics from validated emails."""

    @staticmethod
    def count(results: list[ValidationResult]) -> dict[str, int]:
        counter: Counter[str] = Counter()

        for result in results:
            if not result.valid or not result.normalized:
                continue

            try:
                domain = result.normalized.split("@", 1)[1].lower()
            except IndexError:
                continue

            counter[domain] += 1

        return dict(counter)

    @staticmethod
    def top(results: list[ValidationResult], limit: int = 20) -> list[tuple[str, int]]:
        counts = DomainStatistics.count(results)
        return sorted(
            counts.items(),
            key=lambda item: (-item[1], item[0]),
        )[:limit]
