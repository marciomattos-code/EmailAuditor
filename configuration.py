"""
Configuration manager for EmailAuditor.

Loads, validates and exposes application settings from config.yaml.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


class ConfigurationError(Exception):
    """Raised when configuration is invalid."""


class ConfigurationManager:
    """Loads and provides access to application configuration."""

    REQUIRED_DIRECTORIES = (
        "output",
        "logs",
        "cache",
    )

    def __init__(self, config_file: str | Path = "config.yaml") -> None:
        self.config_file = Path(config_file)
        self._config: dict[str, Any] = {}

    @property
    def config(self) -> dict[str, Any]:
        """Return the full configuration dictionary."""
        return self._config

    def load(self) -> None:
        """Load configuration from YAML file."""
        if not self.config_file.exists():
            raise ConfigurationError(
                f"Configuration file not found: {self.config_file}"
            )

        with self.config_file.open("r", encoding="utf-8") as fp:
            data = yaml.safe_load(fp)

        if not isinstance(data, dict):
            raise ConfigurationError("Configuration file is invalid.")

        self._config = data
        self._create_directories()

    def get(self, key: str, default: Any = None) -> Any:
        """Return nested configuration using dot notation."""
        value: Any = self._config
        for part in key.split("."):
            if not isinstance(value, dict):
                return default
            if part not in value:
                return default
            value = value[part]
        return value

    def _create_directories(self) -> None:
        """Create required directories if they do not exist."""
        paths = self._config.get("paths", {})
        for directory in self.REQUIRED_DIRECTORIES:
            path = Path(paths.get(directory, directory))
            path.mkdir(parents=True, exist_ok=True)
