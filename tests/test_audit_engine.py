"""
Tests for AuditEngine.
"""

import pandas as pd

from emailauditor.application.audit_engine import AuditEngine


def test_audit_engine_summary() -> None:
    df = pd.DataFrame(
        {
            "Email": [
                "alice@example.com",
                "bob@example.com",
                "alice@example.com",
                "invalid-email",
            ]
        }
    )

    summary, results = AuditEngine.run(df)

    assert summary.total_rows == 4
    assert summary.duplicate_emails == 1
    assert summary.valid_emails == 3
    assert summary.invalid_emails == 1

    assert len(results) == 4
    assert results[0].valid is True
    assert results[-1].valid is False
