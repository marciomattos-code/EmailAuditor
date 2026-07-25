"""
Tests for DomainStatistics.
"""

from emailauditor.application.domain_statistics import DomainStatistics
from emailauditor.application.email_validator import ValidationResult


def test_count_domains() -> None:
    results = [
        ValidationResult(
            email="alice@gmail.com",
            valid=True,
            normalized="alice@gmail.com",
            reason=None,
        ),
        ValidationResult(
            email="bob@gmail.com",
            valid=True,
            normalized="bob@gmail.com",
            reason=None,
        ),
        ValidationResult(
            email="carol@example.org",
            valid=True,
            normalized="carol@example.org",
            reason=None,
        ),
        ValidationResult(
            email="invalid-email",
            valid=False,
            normalized=None,
            reason="Invalid email",
        ),
    ]

    counts = DomainStatistics.count(results)

    assert counts["gmail.com"] == 2
    assert counts["example.org"] == 1
    assert "invalid-email" not in counts


def test_top_domains() -> None:
    results = [
        ValidationResult("a@gmail.com", True, "a@gmail.com", None),
        ValidationResult("b@gmail.com", True, "b@gmail.com", None),
        ValidationResult("c@yahoo.com", True, "c@yahoo.com", None),
    ]

    top = DomainStatistics.top(results)

    assert top[0] == ("gmail.com", 2)
    assert top[1] == ("yahoo.com", 1)
