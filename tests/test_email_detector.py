"""
Tests for EmailColumnDetector.
"""

import pandas as pd
import pytest

from emailauditor.application.email_detector import (
    EmailColumnDetector,
    EmailColumnNotFoundError,
)


def test_detect_by_header() -> None:
    df = pd.DataFrame(
        {
            "Nome": ["Ana", "João"],
            "Email": ["ana@example.com", "joao@example.com"],
        }
    )

    assert EmailColumnDetector.detect(df) == "Email"


def test_detect_by_content() -> None:
    df = pd.DataFrame(
        {
            "coluna1": ["Ana", "João"],
            "contato": [
                "ana@example.com",
                "joao@example.com",
            ],
        }
    )

    assert EmailColumnDetector.detect(df) == "contato"


def test_email_column_not_found() -> None:
    df = pd.DataFrame(
        {
            "nome": ["Ana", "João"],
            "cidade": ["Brasília", "Goiânia"],
        }
    )

    with pytest.raises(EmailColumnNotFoundError):
        EmailColumnDetector.detect(df)
