"""
Email validation utilities.

Provides syntactic validation for email addresses.
Future versions will add DNS, MX, SPF and DMARC validation.
"""

from __future__ import annotations

from dataclasses import dataclass

from email_validator import EmailNotValidError, validate_email


@dataclass(slots=True)
class ValidationResult:
    """Represents the result of an email validation."""

    email: str
    valid: bool
    normalized: str | None = None
    reason: str | None = None


class EmailValidator:
    """Validate email addresses."""

    @staticmethod
    def validate(email: str) -> ValidationResult:
        """
        Validate a single email address.

        Parameters
        ----------
        email : str
            Email address to validate.

        Returns
        -------
        ValidationResult
        """

        try:
            result = validate_email(
                email,
                check_deliverability=False,
            )

            return ValidationResult(
                email=email,
                valid=True,
                normalized=result.normalized,
                reason=None,
            )

        except EmailNotValidError as exc:

            return ValidationResult(
                email=email,
                valid=False,
                normalized=None,
                reason=str(exc),
            )

    @classmethod
    def validate_many(
        cls,
        emails: list[str],
    ) -> list[ValidationResult]:
        """Validate a collection of email addresses."""

        return [cls.validate(email) for email in emails]
