"""
Domain classification utilities.
"""

from __future__ import annotations


class DomainClassifier:
    """Classify email domains into broad categories."""

    FREE_PROVIDERS = {
        "gmail.com",
        "outlook.com",
        "hotmail.com",
        "live.com",
        "yahoo.com",
        "icloud.com",
        "proton.me",
        "protonmail.com",
    }

    GOVERNMENT_SUFFIXES = (
        ".gov",
        ".gov.br",
    )

    EDUCATION_SUFFIXES = (
        ".edu",
        ".edu.br",
    )

    @classmethod
    def classify(cls, domain: str) -> str:
        domain = domain.lower().strip()

        if domain in cls.FREE_PROVIDERS:
            return "Free Provider"

        if domain.endswith(cls.GOVERNMENT_SUFFIXES):
            return "Government"

        if domain.endswith(cls.EDUCATION_SUFFIXES):
            return "Education"

        return "Corporate / Other"
