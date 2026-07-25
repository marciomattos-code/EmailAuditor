"""
Tests for DuplicateAnalyzer.
"""

from emailauditor.application.duplicate_analyzer import DuplicateAnalyzer
from emailauditor.application.email_validator import ValidationResult


def test_find_duplicates() -> None:
    results = [
        ValidationResult("alice@example.com", True, "alice@example.com", None),
        ValidationResult("bob@example.com", True, "bob@example.com", None),
        ValidationResult("alice@example.com", True, "alice@example.com", None),
        ValidationResult("invalid-email", False, None, "Invalid email"),
    ]

    duplicates = DuplicateAnalyzer.find(results)

    assert duplicates == {"alice@example.com": 2}


def test_total_duplicates() -> None:
    results = [
        ValidationResult("a@test.com", True, "a@test.com", None),
        ValidationResult("a@test.com", True, "a@test.com", None),
        ValidationResult("a@test.com", True, "a@test.com", None),
        ValidationResult("b@test.com", True, "b@test.com", None),
        ValidationResult("b@test.com", True, "b@test.com", None),
    ]

    assert DuplicateAnalyzer.total(results) == 3
