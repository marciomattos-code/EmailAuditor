"""
Disposable email domain detection.
"""

from __future__ import annotations


class DisposableDomainDetector:
    """Detect known disposable email providers."""

    _DOMAINS = {
        "10minutemail.com",
        "guerrillamail.com",
        "mailinator.com",
        "temp-mail.org",
        "tempmail.com",
        "yopmail.com",
        "trashmail.com",
        "dispostable.com",
    }

    @classmethod
    def is_disposable(cls, domain: str) -> bool:
        """Return True if the domain is a known disposable provider."""
        return domain.strip().lower() in cls._DOMAINS

    @classmethod
    def add_domain(cls, domain: str) -> None:
        """Register an additional disposable domain."""
        cls._DOMAINS.add(domain.strip().lower())

    @classmethod
    def domains(cls) -> set[str]:
        """Return a copy of the disposable domain list."""
        return set(cls._DOMAINS)
