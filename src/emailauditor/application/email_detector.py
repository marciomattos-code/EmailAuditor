"""
Automatic email column detection.
"""

from __future__ import annotations

import re

import pandas as pd


class EmailColumnNotFoundError(Exception):
    """Raised when no email column can be identified."""


class EmailColumnDetector:
    """Detect the email column using headers and content."""

    COMMON_NAMES = {
        "email",
        "e-mail",
        "e_mail",
        "correio eletrônico",
        "correio eletronico",
        "mail",
    }

    EMAIL_PATTERN = re.compile(
        r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    )

    @classmethod
    def detect(cls, dataframe: pd.DataFrame) -> str:
        """Return the detected email column name."""

        # 1. Header-based detection
        for column in dataframe.columns:
            if str(column).strip().lower() in cls.COMMON_NAMES:
                return column

        # 2. Content-based detection
        best_column = None
        best_score = 0

        for column in dataframe.columns:

            values = dataframe[column].dropna().astype(str).head(100)

            if values.empty:
                continue

            matches = sum(
                bool(cls.EMAIL_PATTERN.match(value.strip()))
                for value in values
            )

            score = matches / len(values)

            if score > best_score:
                best_score = score
                best_column = column

        if best_column is None or best_score < 0.5:
            raise EmailColumnNotFoundError(
                "No email column could be identified."
            )

        return str(best_column)
