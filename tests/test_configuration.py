"""
Tests for ConfigurationManager.
"""

from pathlib import Path

import pytest
import yaml

from emailauditor.config.configuration import (
    ConfigurationError,
    ConfigurationManager,
)


def test_load_configuration(tmp_path: Path) -> None:
    config = {
        "general": {"workers": 4},
        "paths": {
            "output": str(tmp_path / "output"),
            "logs": str(tmp_path / "logs"),
            "cache": str(tmp_path / "cache"),
        },
    }

    config_file = tmp_path / "config.yaml"

    with config_file.open("w", encoding="utf-8") as fp:
        yaml.safe_dump(config, fp)

    manager = ConfigurationManager(config_file)
    manager.load()

    assert manager.get("general.workers") == 4
    assert (tmp_path / "output").exists()
    assert (tmp_path / "logs").exists()
    assert (tmp_path / "cache").exists()


def test_missing_configuration_file(tmp_path: Path) -> None:
    manager = ConfigurationManager(tmp_path / "missing.yaml")

    with pytest.raises(ConfigurationError):
        manager.load()
