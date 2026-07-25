"""
Application entry point.
"""

from __future__ import annotations

import sys

from emailauditor.application.email_detector import EmailColumnDetector
from emailauditor.application.file_loader import FileLoader
from emailauditor.application.email_validator import EmailValidator
from emailauditor.config.configuration import ConfigurationManager
from emailauditor.shared.logger import LoggerFactory


def main() -> int:
    """Run the EmailAuditor CLI."""

    logger = LoggerFactory.get_logger()

    try:
        config = ConfigurationManager()
        config.load()

        logger.info("EmailAuditor started.")

        if len(sys.argv) < 2:
            print("Usage:")
            print("    python -m emailauditor <spreadsheet>")
            return 1

        file_path = sys.argv[1]

        dataframe = FileLoader.load(file_path)

        email_column = EmailColumnDetector.detect(dataframe)

        logger.info("Email column detected: %s", email_column)

        results = EmailValidator.validate_many(
            dataframe[email_column].astype(str).tolist()
        )

        valid = sum(result.valid for result in results)
        invalid = len(results) - valid

        print(f"Rows: {len(results)}")
        print(f"Valid emails: {valid}")
        print(f"Invalid emails: {invalid}")

        logger.info("Audit completed successfully.")

        return 0

    except Exception:
        logger.exception("Fatal error")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
