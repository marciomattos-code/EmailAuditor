"""
Logging utilities for EmailAuditor.
"""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


class LoggerFactory:
    """Creates configured application loggers."""

    _configured = False

    @classmethod
    def get_logger(
        cls,
        name: str = "emailauditor",
        log_dir: str | Path = "logs",
        level: int = logging.INFO,
    ) -> logging.Logger:
        """Return a configured logger instance."""
        log_path = Path(log_dir)
        log_path.mkdir(parents=True, exist_ok=True)

        logger = logging.getLogger(name)

        if cls._configured:
            return logger

        logger.setLevel(level)

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        file_handler = RotatingFileHandler(
            log_path / "emailauditor.log",
            maxBytes=5 * 1024 * 1024,
            backupCount=5,
            encoding="utf-8",
        )
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        cls._configured = True

        return logger
