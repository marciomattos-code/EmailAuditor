"""
File loading utilities.

Supports CSV and Excel files.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


class UnsupportedFileError(Exception):
    """Raised when the input file type is not supported."""


class FileLoader:
    """Load tabular files into a pandas DataFrame."""

    SUPPORTED_EXTENSIONS = {
        ".csv",
        ".xlsx",
        ".xls",
    }

    @classmethod
    def load(cls, file_path: str | Path) -> pd.DataFrame:
        """
        Load a CSV or Excel file.

        Parameters
        ----------
        file_path
            Path to the input file.

        Returns
        -------
        pandas.DataFrame
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(path)

        suffix = path.suffix.lower()

        if suffix not in cls.SUPPORTED_EXTENSIONS:
            raise UnsupportedFileError(
                f"Unsupported file type: {suffix}"
            )

        if suffix == ".csv":
            return cls._load_csv(path)

        return pd.read_excel(path)

    @staticmethod
    def _load_csv(path: Path) -> pd.DataFrame:
        """
        Load CSV using automatic separator detection.
        """
        separators = [",", ";", "\t", "|"]

        for separator in separators:
            try:
                df = pd.read_csv(path, sep=separator)
                if len(df.columns) > 1:
                    return df
            except Exception:
                continue

        return pd.read_csv(path)
